# -*- coding: utf-8 -*-
"""
Núcleo numérico de la red (numba, CPU, paso de 1 ms).

Dos regímenes de simulación conviven en el mismo espacio de índices:

* Neuronas dinámicas (corteza, tálamo, ganglios basales, límbico, tronco,
  Purkinje, Golgi, núcleos cerebelosos, oliva...): modelo de Izhikevich con
  sinapsis de conductancia (AMPA, NMDA, GABA_A, GABA_B).
* Neuronas por eventos (células granulosas del cerebelo): integrador con fuga
  que solo se actualiza cuando le llega una espiga (decaimiento perezoso).
* Neuronas fuente (receptoras): procesos de Poisson cuya tasa fija el exterior.

Las sinapsis se guardan por proyección en filas de capacidad fija por neurona
de origen.  Todo el reparto se hace en paralelo por «bins» de poblaciones
destino disjuntas, de modo que no hay carreras de escritura.

Cada espiga presináptica se visita dos veces:
  A) al llegar al destino (tras el retardo axonal) entrega su conductancia;
  B) L ms después se vuelve a visitar para aplicar la plasticidad, leyendo la
     historia de espigas (64 bits) de la neurona destino.
"""
import math

import numpy as np
from numba import njit, prange

# --------------------------------------------------------------------------
# Constantes compartidas
# --------------------------------------------------------------------------
R_ANILLO = 128            # ranuras del anillo de espigas (ms).  Potencia de 2; Red lo dobla si alguna vía mira más atrás, y los
                          # núcleos leen cuántas hay en el propio anillo
L_STDP = 24               # retardo de la visita B para STDP (ms)
L_CB = 80                 # retardo de la visita B en fibra paralela->Purkinje (si la proyección no trae su `plazo`)
RET_MAX = 40              # retardo axonal máximo (ms)

# canales sinápticos
# C_CONTRARIA: la trepadora del músculo contrario.  No despolariza: resta de la traza de enseñanza lo que la propia suma.
# Las trepadoras excitan a las interneuronas de la capa molecular, que frenan a las Purkinje vecinas (Coddington y cols.
# 2013), y ese freno le da la vuelta a lo que enseña la trepadora (Rowan y cols. 2018).  Que la vecina sea la del músculo
# contrario es una elección del modelo.  Cuánto resta es el pr_alfa de su proyección: -1, tanto como suma la propia; con más de
# -1, el error de cualquiera de los dos músculos acaba tensando a los dos (Cerebro.activar_memoria, coac_cb)
C_EXC, C_INH, C_INH_LENTA, C_NMDA, C_TREPADORA, C_CONTRARIA = 0, 1, 2, 3, 4, 5
# reglas de plasticidad
R_FIJA, R_STDP, R_DA_D1, R_DA_D2, R_CEREBELO, R_INH = 0, 1, 2, 3, 4, 5
# modos de simulación de una población
M_DIN, M_FUENTE, M_EVENTOS = 0, 1, 2

TAU_A, TAU_N, TAU_I, TAU_B = 5.0, 100.0, 6.0, 150.0   # ms
DEC_A = math.exp(-1.0 / TAU_A)
DEC_N = math.exp(-1.0 / TAU_N)
DEC_I = math.exp(-1.0 / TAU_I)
DEC_B = math.exp(-1.0 / TAU_B)
E_INH = -70.0
E_INH_B = -90.0
E_MAX = 4.0               # tope de la traza de elegibilidad
# topes de la consigna aprendida (nucleo.consigna): de un cuarto a doce veces la tasa de la población.  El de arriba
# era 4: la salida de M1 no pasaba de 15 Hz y las motoneuronas de 7 Hz, por debajo de lo que hace falta para mover un
# brazo (estudio, apartado 22).  Con 12 la salida de M1 llega a 30 Hz, lo que dispara una neurona corticoespinal al
# mover (Evarts 1968).  Con el tope de abajo más ancho (1/8) la consigna de algunas neuronas se disparaba
CONS_MIN, CONS_MAX = 0.25, 12.0
TAU_ENS = 50.0            # traza de enseñanza de la fibra trepadora (ms)
UNO_ENS = 256             # en cuántas partes cuenta la GPU una espiga de trepadora (suma enteros); la contraria pone un número entero de ellas
TAU_GR = 8.0              # constante de membrana de la célula granulosa (ms)
# Hora de las trazas (ens: enseñanza de la fibra trepadora; gr: potencial de las granulosas).  Se guarda
# en float32 módulo RELOJ = 2^24 ms (≈ 4,66 h), que float32 representa sin redondeo, y la edad de una
# traza es (t - hora) & RELOJ_M.  Esa edad es la verdadera mientras no pase de RELOJ; por eso, cada
# BARRIDO ms, barrer_trazas pone a cero las trazas que ya no cuentan, y una de hace horas no puede
# pasar por reciente.  El barrido no cambia la dinámica: el núcleo ya las lee como cero.  Con la hora
# entera en float32, pasadas 2^24 ms se redondeaba a 2, 4, 8… ms: la edad salía negativa o de más.
RELOJ = 1 << 24
RELOJ_M = RELOJ - 1
BARRIDO = 1 << 22         # ≈ 70 min; ha de ser menor que RELOJ - 256
EDAD_ENS = 256            # edad desde la que la traza de enseñanza cuenta como cero (ms)
EDAD_GR = 512             # ídem, el potencial de la granulosa (la tabla vale cero desde 8 constantes de tiempo)


# espigas (bits a 1) de cada byte de la historia postsináptica: el filtro de ráfaga de la regla hebbiana
BITS = np.array([bin(i).count('1') for i in range(256)], np.int64)


def construir_luts(tau_mas=17.0, tau_menos=34.0, a_menos=0.55, tau_sim=20.0, tau_gr=TAU_GR):
    """Tablas por byte para evaluar STDP sobre una historia de 64 bits.

    El bit m de la historia desplazada corresponde a una espiga postsináptica
    en t-1-m.  La espiga presináptica llegó en t-L, así que
    rel = (L-1) - m es «post menos pre»: rel > 0 potencia, rel <= 0 deprime.
    Constantes de Bi y Poo citadas en la base de conocimiento (17 / 34 ms).
    """
    L = L_STDP
    lut_p = np.zeros((8, 256), np.float32)
    lut_d = np.zeros((8, 256), np.float32)
    lut_s = np.zeros((8, 256), np.float32)
    for b in range(8):
        for val in range(256):
            sp = sd = ss = 0.0
            for k in range(8):
                if (val >> k) & 1:
                    m = 8 * b + k
                    rel = (L - 1) - m
                    if rel > 0:
                        sp += math.exp(-rel / tau_mas)
                    else:
                        sd += a_menos * math.exp(rel / tau_menos)
                    ss += math.exp(-abs(rel) / tau_sim)
            lut_p[b, val] = sp
            lut_d[b, val] = sd
            lut_s[b, val] = ss
    lut_ens = np.exp(-np.arange(EDAD_ENS) / TAU_ENS).astype(np.float32)
    lut_gr = np.exp(-np.arange(EDAD_GR) / tau_gr).astype(np.float32)
    lut_gr[int(8 * tau_gr):] = 0.0
    return lut_p, lut_d, lut_s, lut_ens, lut_gr


# --------------------------------------------------------------------------
# Generador pseudoaleatorio sin estado (hash de contador)
# --------------------------------------------------------------------------
@njit(inline='always')
def _h64(i, t, s):
    x = (np.uint64(i) * np.uint64(0x9E3779B97F4A7C15)
         + np.uint64(t) * np.uint64(0xD1B54A32D192ED03)
         + np.uint64(s) * np.uint64(0x8CB92BA72F3D8DD7))
    x ^= x >> np.uint64(30)
    x *= np.uint64(0xBF58476D1CE4E5B9)
    x ^= x >> np.uint64(27)
    x *= np.uint64(0x94D049BB133111EB)
    x ^= x >> np.uint64(31)
    return x


@njit(inline='always')
def u01(i, t, s):
    """Uniforme en [0,1) que solo depende de (i, t, s): reproducible con
    cualquier número de hilos."""
    return np.float32(_h64(i, t, s) >> np.uint64(40)) * np.float32(5.9604645e-08)


# --------------------------------------------------------------------------
# Reparto de espigas (visita A) y plasticidad (visita B)
# --------------------------------------------------------------------------
@njit(parallel=True, fastmath=True, cache=True)
def entregar(t, n_din, gr_theta, BIN, POB, PRO, SIN, EST, GRA, anillo, anillo_off, LUT, n_raf, s_ld=-1.0):
    # s_ld: el signo con el que la coincidencia post-antes-que-pre entra en la traza de la regla de premio.
    # -1 (como siempre): resta, como en la regla hebbiana.  +1: suma; con dopamina la coincidencia potencia en
    # los dos órdenes (Zhang y otros 2009; Brzosko, Schultz y Paulsen 2015), y la traza mide cuánto han
    # coincidido las dos neuronas, no cuál fue antes.
    # n_raf: espigas postsinápticas que ha de haber en la ventana de 64 ms para que la regla hebbiana
    # escriba (1 = como siempre; ver Cerebro.activar_memoria)
    bin_off, bin_pr, ch_ini = BIN
    pop_ini, pop_n, pop_modo, pop_gidx, pop_alto, pop_cap_e, pop_cap_i = POB
    (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret,
     pr_regla, pr_L, pr_gan, pr_eta, pr_wmax, pr_alfa) = PRO
    syn_tgt, syn_w, syn_e, syn_cnt = SIN
    (v, u, g_a, g_n, g_i, g_b, esc, ibias, pop_de, tasa_ent, hist, ens,
     cuenta) = EST
    gr, gbuf, gbuf_n, gr_esc = GRA
    lut_p, lut_d, lut_s, lut_ens, lut_gr = LUT
    nb = bin_off.shape[0] - 1
    gcap = gbuf.shape[1]
    mascara = anillo_off.shape[0] - 1
    for b in prange(nb):
        for qq in range(bin_off[b], bin_off[b + 1]):
            p = bin_pr[qq]
            S = pr_src[p]
            iniS = pop_ini[S]
            K = np.int64(pr_K[p])
            off = pr_off[p]
            coff = pr_coff[p]
            d = pr_ret[p]
            canal = pr_canal[p]
            # ---------------- visita A: entrega ----------------
            slot = (t - d) & mascara
            i0 = anillo_off[slot, S]
            i1 = anillo_off[slot, S + 1]
            if i1 > i0:
                gan = pr_gan[p]
                T = pr_dst[p]
                if pop_modo[T] == M_EVENTOS:
                    q = pop_gidx[T]
                    m = gbuf_n[q]
                    if canal == C_EXC:
                        sg = gan * gr_esc[q]
                    else:
                        sg = -gan
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            j = syn_tgt[base + k]
                            g = j - n_din
                            vv = gr[g, 0]
                            dtg = (t - np.int64(gr[g, 1])) & RELOJ_M
                            if dtg > 0:
                                if dtg < EDAD_GR:
                                    vv *= lut_gr[dtg]
                                else:
                                    vv = 0.0
                            vv += sg * syn_w[base + k]
                            if vv >= gr_theta:
                                vv = -0.5 * gr_theta
                                if m < gcap:
                                    gbuf[q, m] = j
                                    m += 1
                            elif vv < -2.0 * gr_theta:
                                vv = -2.0 * gr_theta
                            gr[g, 0] = vv
                            gr[g, 1] = t & RELOJ_M
                    gbuf_n[q] = m
                elif canal == C_EXC:
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            g_a[syn_tgt[base + k]] += gan * syn_w[base + k]
                elif canal == C_INH:
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            g_i[syn_tgt[base + k]] += gan * syn_w[base + k]
                elif canal == C_INH_LENTA:
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            g_b[syn_tgt[base + k]] += gan * syn_w[base + k]
                elif canal == C_NMDA:
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            g_n[syn_tgt[base + k]] += gan * syn_w[base + k]
                elif canal == C_CONTRARIA:
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            j = syn_tgt[base + k]
                            tr = ens[j, 0]
                            dte = (t - np.int64(ens[j, 1])) & RELOJ_M
                            if dte < EDAD_ENS:
                                tr *= lut_ens[dte]
                            else:
                                tr = 0.0
                            ens[j, 0] = tr + pr_alfa[p]
                            ens[j, 1] = t & RELOJ_M
                else:   # fibra trepadora: despolarización fuerte + traza de enseñanza
                    for kk in range(i0, i1):
                        s = anillo[slot, kk] - iniS
                        base = off + s * K
                        n = syn_cnt[coff + s]
                        for k in range(n):
                            j = syn_tgt[base + k]
                            g_a[j] += gan * syn_w[base + k]
                            tr = ens[j, 0]
                            dte = (t - np.int64(ens[j, 1])) & RELOJ_M
                            if dte < EDAD_ENS:
                                tr *= lut_ens[dte]
                            else:
                                tr = 0.0
                            ens[j, 0] = tr + 1.0
                            ens[j, 1] = t & RELOJ_M
            # ---------------- visita B: plasticidad ----------------
            regla = pr_regla[p]
            if regla == R_FIJA:
                continue
            slot2 = (t - d - pr_L[p]) & mascara
            j0 = anillo_off[slot2, S]
            j1 = anillo_off[slot2, S + 1]
            if j1 <= j0:
                continue
            eta = pr_eta[p]
            wmax = pr_wmax[p]
            if regla == R_STDP:
                if eta <= 0.0:
                    continue
                for kk in range(j0, j1):
                    s = anillo[slot2, kk] - iniS
                    base = off + s * K
                    n = syn_cnt[coff + s]
                    for k in range(n):
                        j = syn_tgt[base + k]
                        bits = hist[j, 0]
                        if bits == 0:
                            continue
                        sh = np.int64(t - 1) - np.int64(hist[j, 1])
                        if sh >= 64:
                            continue
                        h = bits << np.uint64(sh)
                        if h == 0:
                            continue
                        lp = 0.0
                        ld = 0.0
                        ne = 0
                        for bb in range(8):
                            by = np.int64((h >> np.uint64(8 * bb)) & np.uint64(255))
                            if by != 0:
                                lp += lut_p[bb, by]
                                ld += lut_d[bb, by]
                                ne += BITS[by]
                        if ne < n_raf:
                            continue
                        w = syn_w[base + k]
                        w += eta * (lp * (wmax - w) - ld * w)
                        if w < 0.0:
                            w = 0.0
                        elif w > wmax:
                            w = wmax
                        syn_w[base + k] = w
            elif regla == R_DA_D1 or regla == R_DA_D2:
                eoff = pr_eoff[p]
                # con la coincidencia sin signo, cada llegada resta lo que se espera de una neurona de destino
                # que dispara a su tasa de siempre (pr_alfa, que esta regla no usa para otra cosa): la traza
                # mide lo que la coincidencia se aparta de lo habitual, y en reposo vale cero de media
                theta = pr_alfa[p] if s_ld > 0.0 else 0.0
                for kk in range(j0, j1):
                    s = anillo[slot2, kk] - iniS
                    base = off + s * K
                    eb = eoff + s * K
                    n = syn_cnt[coff + s]
                    for k in range(n):
                        j = syn_tgt[base + k]
                        bits = hist[j, 0]
                        h = np.uint64(0)
                        if bits != 0:
                            sh = np.int64(t - 1) - np.int64(hist[j, 1])
                            if sh < 64:
                                h = bits << np.uint64(sh)
                        if h == 0:
                            if theta > 0.0:
                                e = syn_e[eb + k] - theta
                                if e < -E_MAX:
                                    e = -E_MAX
                                syn_e[eb + k] = e
                            continue
                        lp = 0.0
                        ld = 0.0
                        for bb in range(8):
                            by = np.int64((h >> np.uint64(8 * bb)) & np.uint64(255))
                            if by != 0:
                                lp += lut_p[bb, by]
                                ld += lut_d[bb, by]
                        e = syn_e[eb + k] + (lp + s_ld * ld) - theta
                        if e > E_MAX:
                            e = E_MAX
                        elif e < -E_MAX:
                            e = -E_MAX
                        syn_e[eb + k] = e
            elif regla == R_CEREBELO:
                if eta <= 0.0:
                    continue
                alfa = pr_alfa[p]
                for kk in range(j0, j1):
                    s = anillo[slot2, kk] - iniS
                    base = off + s * K
                    n = syn_cnt[coff + s]
                    for k in range(n):
                        j = syn_tgt[base + k]
                        tr = ens[j, 0]
                        if tr != 0.0:
                            dte = (t - np.int64(ens[j, 1])) & RELOJ_M
                            if dte < EDAD_ENS:
                                tr *= lut_ens[dte]
                            else:
                                tr = 0.0
                        w = syn_w[base + k]
                        if alfa > 0.0:
                            w += eta * (alfa * (wmax - w) - tr * w)
                        elif alfa < 0.0:    # regla con signo ('cerebelo_signo') y afloja_cb: sin error, sube
                            w -= eta * wmax * (tr + alfa)
                        else:               # con signo: sin error, ni sube ni baja.  Aparte de la de arriba: con alfa = 0 redondeaba distinto
                            w -= eta * wmax * tr
                        if w < 0.0:
                            w = 0.0
                        elif w > wmax:
                            w = wmax
                        syn_w[base + k] = w
            else:   # R_INH: plasticidad inhibitoria homeostática (tipo Vogels)
                if eta <= 0.0:
                    continue
                alfa = pr_alfa[p]
                for kk in range(j0, j1):
                    s = anillo[slot2, kk] - iniS
                    base = off + s * K
                    n = syn_cnt[coff + s]
                    for k in range(n):
                        j = syn_tgt[base + k]
                        ss = 0.0
                        bits = hist[j, 0]
                        if bits != 0:
                            sh = np.int64(t - 1) - np.int64(hist[j, 1])
                            if sh < 64:
                                h = bits << np.uint64(sh)
                                for bb in range(8):
                                    by = np.int64((h >> np.uint64(8 * bb)) & np.uint64(255))
                                    if by != 0:
                                        ss += lut_s[bb, by]
                        w = syn_w[base + k] + eta * wmax * (ss - alfa)
                        if w < 0.0:
                            w = 0.0
                        elif w > wmax:
                            w = wmax
                        syn_w[base + k] = w


# --------------------------------------------------------------------------
# Integración de las neuronas dinámicas y de las fuentes
# --------------------------------------------------------------------------
@njit(parallel=True, fastmath=True, cache=True)
def actualizar(t, semilla, ruido_f, n_fuente, ch_ini, EST, PP, spk_tmp, spk_n):
    (v, u, g_a, g_n, g_i, g_b, esc, ibias, pop_de, tasa_ent, hist, ens,
     cuenta) = EST
    (pp_a, pp_b, pp_c, pp_d, pp_kn, pp_rp, pp_rw, pp_imod, pp_gan,
     pp_ginh) = PP
    nch = ch_ini.shape[0] - 1
    cap = spk_tmp.shape[1]
    for c in prange(nch):
        ns = 0
        for i in range(ch_ini[c], ch_ini[c + 1]):
            disparo = False
            if i < n_fuente:
                if u01(i, t, semilla) < tasa_ent[i] * 0.001:
                    disparo = True
            else:
                p = pop_de[i]
                ga = g_a[i]
                if u01(i, t, semilla) < pp_rp[p]:
                    ga += pp_rw[p] * ruido_f
                gn = g_n[i] * DEC_N + pp_kn[p] * ga
                gi = g_i[i]
                gb = g_b[i]
                vv = v[i]
                uu = u[i]
                x = (vv + 80.0) * 0.016666667
                if x < 0.0:
                    x = 0.0
                bm = x * x / (1.0 + x * x)            # desbloqueo del NMDA por voltaje
                ge = esc[i] * pp_gan[p] * (ga + gn * bm)
                gI = pp_ginh[p] * gi
                gt = 0.5 * (ge + gI + gb)
                i0 = ibias[i] + pp_imod[p] + gI * E_INH + gb * E_INH_B
                # dos medios pasos; la parte de conductancia es implícita (estable)
                vv = (vv + 0.5 * (0.04 * vv * vv + 5.0 * vv + 140.0 - uu + i0)) / (1.0 + gt)
                if vv < 30.0:
                    vv = (vv + 0.5 * (0.04 * vv * vv + 5.0 * vv + 140.0 - uu + i0)) / (1.0 + gt)
                if vv < -100.0:
                    vv = -100.0
                uu += pp_a[p] * (pp_b[p] * vv - uu)
                if vv >= 30.0:
                    vv = pp_c[p]
                    uu += pp_d[p]
                    disparo = True
                v[i] = vv
                u[i] = uu
                g_a[i] = ga * DEC_A
                g_n[i] = gn
                g_i[i] = gi * DEC_I
                g_b[i] = gb * DEC_B
            if disparo:
                bits = hist[i, 0]
                dtl = np.int64(t) - np.int64(hist[i, 1])
                if bits != 0 and dtl < 64:
                    hist[i, 0] = (bits << np.uint64(dtl)) | np.uint64(1)
                else:
                    hist[i, 0] = np.uint64(1)
                hist[i, 1] = np.uint64(t)
                cuenta[i] += 1
                if ns < cap:
                    spk_tmp[c, ns] = i
                    ns += 1
        spk_n[c] = ns


@njit(cache=True)
def volcar(slot, n_pop_din, pop_ini, anillo, anillo_off, spk_tmp, spk_n,
           pop_cuenta, gbuf, gbuf_n):
    """Pasa las espigas del paso al anillo, ordenadas por población."""
    cap = anillo.shape[1]
    pos = 0
    for c in range(spk_n.shape[0]):
        m = spk_n[c]
        if pos + m > cap:
            m = cap - pos
        for k in range(m):
            anillo[slot, pos + k] = spk_tmp[c, k]
        pos += m
    k = 0
    for p in range(n_pop_din):
        ini = pop_ini[p]
        while k < pos and anillo[slot, k] < ini:
            k += 1
        anillo_off[slot, p] = k
    anillo_off[slot, n_pop_din] = pos
    ng = gbuf_n.shape[0]
    for q in range(ng):
        m = gbuf_n[q]
        if pos + m > cap:
            m = cap - pos
        for k2 in range(m):
            anillo[slot, pos + k2] = gbuf[q, k2]
        pos += m
        anillo_off[slot, n_pop_din + q + 1] = pos
        gbuf_n[q] = 0
    for p in range(n_pop_din + ng):
        pop_cuenta[p] += anillo_off[slot, p + 1] - anillo_off[slot, p]
    return pos


@njit(cache=True)
def correr(t0, npasos, semilla, ruido_f, n_fuente, n_din, n_pop_din, gr_theta,
           BIN, POB, PP, PRO, SIN, EST, GRA, ANI, LUT, n_raf=1, s_ld=-1.0):
    """Avanza npasos milisegundos.  Devuelve cuántos pasos saturaron el anillo."""
    anillo, anillo_off, spk_tmp, spk_n, pop_cuenta = ANI
    gr, gbuf, gbuf_n, gr_esc = GRA
    bin_off, bin_pr, ch_ini = BIN
    pop_ini = POB[0]
    desbordes = 0
    for t in range(t0, t0 + npasos):
        entregar(t, n_din, gr_theta, BIN, POB, PRO, SIN, EST, GRA, anillo, anillo_off, LUT, n_raf, s_ld)
        actualizar(t, semilla, ruido_f, n_fuente, ch_ini, EST, PP, spk_tmp, spk_n)
        pos = volcar(t & (anillo_off.shape[0] - 1), n_pop_din, pop_ini, anillo, anillo_off,
                     spk_tmp, spk_n, pop_cuenta, gbuf, gbuf_n)
        if pos >= anillo.shape[1]:
            desbordes += 1
    return desbordes


@njit(parallel=True, cache=True)
def barrer_trazas(t, ens, gr):
    """Pone a cero las trazas que ya no cuentan en t (ver RELOJ).  Hay que llamarlo al menos cada BARRIDO ms."""
    for j in prange(ens.shape[0]):
        if ens[j, 0] != 0.0 and ((t - np.int64(ens[j, 1])) & RELOJ_M) >= EDAD_ENS:
            ens[j, 0] = 0.0
    for g in prange(gr.shape[0]):
        if gr[g, 0] != 0.0 and ((t - np.int64(gr[g, 1])) & RELOJ_M) >= EDAD_GR:
            gr[g, 0] = 0.0


# --------------------------------------------------------------------------
# Tercer factor: consolidación de la elegibilidad por dopamina
# --------------------------------------------------------------------------
@njit(parallel=True, fastmath=True, cache=True)
def consolidar(lista, pr_fda, pr_dece, pop_n, PRO, SIN, syn_e2, dec1, pr_puerta):
    """Con dec1 > 0 (Cerebro.activar_memoria, marca_s) la traza tiene dos etapas.  La coincidencia deja una
    marca (syn_e) que decae con dec1 y, al decaer, pasa a la traza que lee la dopamina (syn_e2); mientras la
    dopamina de esa proyección está en fase (pr_puerta) la marca no pasa: la dopamina solo consolida lo que
    estaba marcado antes de que llegara (Yagishita y otros 2014)."""
    (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret,
     pr_regla, pr_L, pr_gan, pr_eta, pr_wmax, pr_alfa) = PRO
    syn_tgt, syn_w, syn_e, syn_cnt = SIN
    for q in prange(lista.shape[0]):
        p = lista[q]
        nS = pop_n[pr_src[p]]
        K = np.int64(pr_K[p])
        off = pr_off[p]
        coff = pr_coff[p]
        eoff = pr_eoff[p]
        f = pr_fda[p]
        dec = pr_dece[p]
        wmax = pr_wmax[p]
        if dec1 > 0.0:
            abierta = pr_puerta[p] == 0.0
            for s in range(nS):
                n = syn_cnt[coff + s]
                if n == 0:
                    continue
                base = off + s * K
                eb = eoff + s * K
                for k in range(n):
                    e1 = syn_e[eb + k]
                    e2 = syn_e2[eb + k]
                    if e1 != 0.0:
                        tr = e1 * (1.0 - dec1)
                        e1 -= tr
                        if abs(e1) < 1e-3:
                            e1 = 0.0
                        syn_e[eb + k] = e1
                        if abierta:
                            e2 += tr
                            if e2 > E_MAX:
                                e2 = E_MAX
                            elif e2 < -E_MAX:
                                e2 = -E_MAX
                    if e2 != 0.0:
                        if f != 0.0:
                            w = syn_w[base + k]
                            dw = f * e2
                            if dw > 0.0:
                                w += dw * (wmax - w)
                            else:
                                w += dw * w
                            if w < 0.0:
                                w = 0.0
                            elif w > wmax:
                                w = wmax
                            syn_w[base + k] = w
                        e2 *= dec
                        if abs(e2) < 1e-3:
                            e2 = 0.0
                        syn_e2[eb + k] = e2
            continue
        for s in range(nS):
            n = syn_cnt[coff + s]
            if n == 0:
                continue
            base = off + s * K
            eb = eoff + s * K
            for k in range(n):
                e = syn_e[eb + k]
                if e != 0.0:
                    if f != 0.0:
                        w = syn_w[base + k]
                        dw = f * e
                        if dw > 0.0:
                            w += dw * (wmax - w)
                        else:
                            w += dw * w
                        if w < 0.0:
                            w = 0.0
                        elif w > wmax:
                            w = wmax
                        syn_w[base + k] = w
                    e *= dec
                    if abs(e) < 1e-3:
                        e = 0.0
                    syn_e[eb + k] = e


@njit(parallel=True, fastmath=True, cache=True)
def asentar(lista, pr_kv, pr_kc, pop_n, PRO, SIN, syn_l):
    """Peso lento de las sinapsis plásticas (Cerebro.activar_memoria).

    El peso de siempre (el rápido, el que transmite) vuelve hacia el lento con la fracción pr_kv de su proyección, y el
    lento sigue al rápido con la fracción pr_kc de su proyección, que solo es mayor que cero cuando algo
    autoriza a consolidar (dopamina o noradrenalina fásicas, o el sueño)."""
    (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret,
     pr_regla, pr_L, pr_gan, pr_eta, pr_wmax, pr_alfa) = PRO
    syn_tgt, syn_w, syn_e, syn_cnt = SIN
    for q in prange(lista.shape[0]):
        p = lista[q]
        nS = pop_n[pr_src[p]]
        K = np.int64(pr_K[p])
        off = pr_off[p]
        coff = pr_coff[p]
        kc = pr_kc[p]
        kv = pr_kv[p]
        for s in range(nS):
            n = syn_cnt[coff + s]
            base = off + s * K
            for k in range(n):
                w = syn_w[base + k]
                wl = syn_l[base + k]
                wl += kc * (w - wl)
                syn_l[base + k] = wl
                syn_w[base + k] = w + kv * (wl - w)


# --------------------------------------------------------------------------
# Crecimiento y poda de sinapsis (cableado autoorganizado)
# --------------------------------------------------------------------------
@njit(parallel=True, cache=True)
def crecer(t, semilla, n_din, t_act, p_base, BIN, POB, PRO, CRE, SIN, hist,
           grado_e, grado_i, marca, syn_l, lento):
    """Cada neurona de origen con huecos libres lanza intentos de contacto
    hacia destinos permitidos por el genoma (topografía gaussiana).  Un
    contacto se acepta si el destino tiene sitio y, en las proyecciones
    hebbianas, con más probabilidad si ambas neuronas han disparado hace poco.
    """
    bin_off, bin_pr, ch_ini = BIN
    pop_ini, pop_n, pop_modo, pop_gidx, pop_alto, pop_cap_e, pop_cap_i = POB
    (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret,
     pr_regla, pr_L, pr_gan, pr_eta, pr_wmax, pr_alfa) = PRO
    (pr_w0, pr_vigor, pr_sigma, pr_o0, pr_o1, pr_d0, pr_d1, pr_hebb,
     pr_unico, pr_obj, pr_nsin, pr_wpoda, pr_prec) = CRE
    syn_tgt, syn_w, syn_e, syn_cnt = SIN
    nb = bin_off.shape[0] - 1
    for b in prange(nb):
        for qq in range(bin_off[b], bin_off[b + 1]):
            p = bin_pr[qq]
            falta = pr_obj[p] - pr_nsin[p]
            vig = pr_vigor[p]
            if falta <= 0 or vig <= 0.0:
                continue
            S = pr_src[p]
            T = pr_dst[p]
            nS = np.int64(pop_n[S])
            nT = np.int64(pop_n[T])
            iniS = np.int64(pop_ini[S])
            iniT = np.int64(pop_ini[T])
            K = np.int64(pr_K[p])
            off = pr_off[p]
            coff = pr_coff[p]
            eoff = pr_eoff[p]
            HS = np.int64(pop_alto[S])
            WS = (nS + HS - 1) // HS
            HT = np.int64(pop_alto[T])
            WT = (nT + HT - 1) // HT
            o0 = pr_o0[p]
            o1 = pr_o1[p]
            d0 = pr_d0[p]
            d1 = pr_d1[p]
            sigma = pr_sigma[p]
            w0 = pr_w0[p]
            hebb = pr_hebb[p] != 0
            unico = (pr_unico[p] & 1) != 0
            sello = 2 if pr_canal[p] == C_CONTRARIA else 1      # una trepadora propia y una contraria, cada una única
            multiple = (pr_unico[p] & 2) != 0
            inhib = (pr_canal[p] == C_INH) or (pr_canal[p] == C_INH_LENTA)
            if inhib:
                capT = pop_cap_i[T]
            else:
                capT = pop_cap_e[T]
            din_T = pop_modo[T] != M_EVENTOS
            din_S = pop_modo[S] != M_EVENTOS
            n_elig = nS * (o1 - o0)
            if n_elig < 1.0:
                n_elig = 1.0
            x = vig * falta / n_elig
            sem = semilla + p * 7919
            nuevos = 0
            for s in range(nS):
                n = np.int64(syn_cnt[coff + s])
                if n >= K:
                    continue
                px = (s // HS + 0.5) / WS
                if px < o0 or px >= o1:
                    continue
                sg = iniS + s
                xs = x
                if hebb and din_S:
                    if hist[sg, 0] == 0 or (t - np.int64(hist[sg, 1])) > t_act:
                        xs = x * p_base
                ni = np.int64(xs)
                if u01(sg, t, sem) < xs - ni:
                    ni += 1
                if ni <= 0:
                    continue
                if ni > K - n:
                    ni = K - n
                py = (s % HS + 0.5) / HS
                cx = d0 + (px - o0) / (o1 - o0) * (d1 - d0)
                base = off + s * K
                for a in range(ni):
                    hh = _h64(sg, t * 64 + a, sem + 1)
                    ra = np.float32(hh & np.uint64(0xFFFF)) * np.float32(1.52587890625e-05)
                    rb = np.float32((hh >> np.uint64(16)) & np.uint64(0xFFFF)) * np.float32(1.52587890625e-05)
                    rc = np.float32((hh >> np.uint64(32)) & np.uint64(0xFFFF)) * np.float32(1.52587890625e-05)
                    rd = np.float32((hh >> np.uint64(48)) & np.uint64(0xFFFF)) * np.float32(1.52587890625e-05)
                    if sigma >= 1.0:
                        tx = d0 + (ra + rb * 1.52587890625e-05) * (d1 - d0)
                        ty = rc + rd * 1.52587890625e-05
                    else:
                        tx = cx + sigma * (ra + rb - 1.0) * 2.449
                        ty = py + sigma * (rc + rd - 1.0) * 2.449
                        if tx < d0:
                            tx = 2.0 * d0 - tx
                        if tx >= d1:
                            tx = 2.0 * d1 - tx - 1e-6
                        if ty < 0.0:
                            ty = -ty
                        if ty >= 1.0:
                            ty = 2.0 - ty - 1e-6
                        if tx < d0 or tx >= d1 or ty < 0.0 or ty >= 1.0:
                            continue
                    xi = np.int64(tx * WT)
                    if xi >= WT:
                        xi = WT - 1
                    yi = np.int64(ty * HT)
                    if yi >= HT:
                        yi = HT - 1
                    j = xi * HT + yi
                    if j >= nT or j < 0:
                        continue
                    jg = iniT + j
                    if jg == sg:
                        continue
                    if inhib:
                        if grado_i[jg] >= capT:
                            continue
                    else:
                        if grado_e[jg] >= capT:
                            continue
                    if unico and (marca[jg] & sello) != 0:
                        continue
                    if hebb and din_T:
                        if hist[jg, 0] == 0 or (t - np.int64(hist[jg, 1])) > t_act:
                            if u01(jg, t * 64 + a, sem + 2) > p_base:
                                continue
                    if K <= 64 and not multiple:
                        dup = False
                        for k in range(n):
                            if syn_tgt[base + k] == jg:
                                dup = True
                                break
                        if dup:
                            continue
                    syn_tgt[base + n] = jg
                    syn_w[base + n] = w0
                    if lento:
                        syn_l[base + n] = w0
                    if eoff >= 0:
                        syn_e[eoff + s * K + n] = 0.0
                    n += 1
                    if inhib:
                        grado_i[jg] += 1
                    else:
                        grado_e[jg] += 1
                    if unico:
                        marca[jg] |= sello
                    nuevos += 1
                    if n >= K:
                        break
                syn_cnt[coff + s] = n
            pr_nsin[p] += nuevos


@njit(parallel=True, cache=True)
def podar(t, semilla, BIN, POB, PRO, CRE, SIN, grado_e, grado_i, marca, f_azar, k_estable, syn_l, lento):
    """Elimina sinapsis débiles, aplica recambio aleatorio y retira el exceso
    respecto al objetivo (las débiles con más probabilidad).

    f_azar      multiplica la probabilidad de recambio al azar de cada vía (1 en el desarrollo).
    k_estable   protección de las sinapsis reforzadas frente al recambio al azar: su probabilidad
                se multiplica por exp(-k_estable * u), con u = (w - w0) / (wmax - w0), que va de 0
                (el peso con que nace la sinapsis, o menos) a 1 (el máximo).  0 = sin protección.
    lento       con el peso lento (syn_l, Cerebro.activar_memoria), la protección lee ese y no el rápido."""
    bin_off, bin_pr, ch_ini = BIN
    pop_ini, pop_n, pop_modo, pop_gidx, pop_alto, pop_cap_e, pop_cap_i = POB
    (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret,
     pr_regla, pr_L, pr_gan, pr_eta, pr_wmax, pr_alfa) = PRO
    (pr_w0, pr_vigor, pr_sigma, pr_o0, pr_o1, pr_d0, pr_d1, pr_hebb,
     pr_unico, pr_obj, pr_nsin, pr_wpoda, pr_prec) = CRE
    syn_tgt, syn_w, syn_e, syn_cnt = SIN
    nb = bin_off.shape[0] - 1
    for b in prange(nb):
        for qq in range(bin_off[b], bin_off[b + 1]):
            p = bin_pr[qq]
            nsin = pr_nsin[p]
            if nsin <= 0:
                continue
            exceso = nsin - pr_obj[p]
            pe = 0.0
            if exceso > 0:
                pe = 1.2 * exceso / nsin
                if pe > 0.5:
                    pe = 0.5
            prec = pr_prec[p] * f_azar
            wpoda = pr_wpoda[p]
            if pe == 0.0 and prec == 0.0 and wpoda <= 0.0:
                continue
            wmax = pr_wmax[p]
            w0 = pr_w0[p]
            dw = wmax - w0
            S = pr_src[p]
            nS = np.int64(pop_n[S])
            K = np.int64(pr_K[p])
            off = pr_off[p]
            coff = pr_coff[p]
            eoff = pr_eoff[p]
            unico = (pr_unico[p] & 1) != 0
            sello = 2 if pr_canal[p] == C_CONTRARIA else 1
            inhib = (pr_canal[p] == C_INH) or (pr_canal[p] == C_INH_LENTA)
            sem = semilla + p * 104729
            quitados = 0
            for s in range(nS):
                n = np.int64(syn_cnt[coff + s])
                if n == 0:
                    continue
                base = off + s * K
                k = 0
                intento = 0
                while k < n:
                    w = syn_w[base + k]
                    pa = prec
                    wp = w
                    if lento:
                        wp = syn_l[base + k]
                    if k_estable > 0.0 and pa > 0.0 and dw > 0.0 and wp > w0:
                        u = (wp - w0) / dw
                        if u > 1.0:
                            u = 1.0
                        pa = pa * np.exp(-k_estable * u)
                    pq = pa + pe * (0.25 + 1.75 * (1.0 - w / wmax))
                    if w < wpoda:
                        pq += 0.5
                    intento += 1
                    if pq > 0.0 and u01(base + k, t * 4096 + intento, sem) < pq:
                        j = syn_tgt[base + k]
                        if inhib:
                            grado_i[j] -= 1
                        else:
                            grado_e[j] -= 1
                        if unico:
                            marca[j] &= ~sello
                        n -= 1
                        syn_tgt[base + k] = syn_tgt[base + n]
                        syn_w[base + k] = syn_w[base + n]
                        if lento:
                            syn_l[base + k] = syn_l[base + n]
                        if eoff >= 0:
                            syn_e[eoff + s * K + k] = syn_e[eoff + s * K + n]
                        quitados += 1
                    else:
                        k += 1
                syn_cnt[coff + s] = n
            pr_nsin[p] -= quitados


# --------------------------------------------------------------------------
# Homeostasis (escalado sináptico y excitabilidad intrínseca)
# --------------------------------------------------------------------------
@njit(parallel=True, fastmath=True, cache=True)
def consigna(n_fuente, n_din, T_ms, dec1, dec2, pop_de, pp_f, pp_puerta, cuenta, c_prev, tasa, z1, z2, cons):
    """La consigna aprendida (Cerebro.activar_memoria, consigna): la tasa a la que la homeostasis lleva a cada
    neurona, en proporción a la de su población.

    Cada T_ms, lo que la neurona ha disparado de más o de menos respecto a su tasa de siempre deja una marca
    (z1) que decae con dec1 y pasa a una traza (z2, que decae con dec2) mientras la dopamina de su sitio no
    está en fase (pp_puerta).  La dopamina (pp_f: su señal por la velocidad de aprendizaje de la población)
    multiplica la consigna según esa traza: sube la de las neuronas que dispararon de más antes del premio.
    Es el aprendizaje operante por excitabilidad propia (Brembs y otros 2002; Mozzachiodi y otros 2008)."""
    k = T_ms * 1e-3
    for i in prange(n_fuente, n_din):
        p = pop_de[i]
        c = cuenta[i]
        x = np.float32(c - c_prev[i])
        c_prev[i] = c
        if pp_f[p] == 0.0 and pp_puerta[p] < 0.0:
            continue
        a = z1[i] + x - tasa[i] * k
        tr = a * (1.0 - dec1)
        z1[i] = a - tr
        b = z2[i]
        if pp_puerta[p] == 0.0:
            b += tr
        f = pp_f[p]
        if f != 0.0:
            m = cons[i] * math.exp(f * b)
            if m < CONS_MIN:
                m = CONS_MIN
            elif m > CONS_MAX:
                m = CONS_MAX
            cons[i] = m
        z2[i] = b * dec2


@njit(parallel=True, fastmath=True, cache=True)
def homeostasis(n_fuente, n_din, T_ms, alfa, eta_e, eta_i, f_sube, f_baja, pop_de, pp_obj,
                pp_hmodo, pp_hf, cuenta, cuenta_prev, tasa, esc, ibias, muerta, cons):
    """f_sube y f_baja: cuánto actúa la corrección hacia arriba (la neurona dispara por debajo de su
    objetivo) y hacia abajo, según el estado de sueño o vigilia (cerebro/sueno.py)."""
    f = 1000.0 / T_ms
    for i in prange(n_din):
        c = cuenta[i]
        r = (c - cuenta_prev[i]) * f
        cuenta_prev[i] = c
        tasa[i] += alfa * (r - tasa[i])
        if i < n_fuente or muerta[i] != 0:
            continue
        p = pop_de[i]
        obj = pp_obj[p] * cons[i]
        if obj <= 0.0:
            continue
        err = (obj - tasa[i]) / obj
        if err < -1.5:
            err = -1.5
        err *= pp_hf[p] * (f_sube if err > 0.0 else f_baja)
        if pp_hmodo[p] == 0:
            if eta_e > 0.0:
                e = esc[i] * math.exp(eta_e * err)
                if e < 0.02:
                    e = 0.02
                elif e > 40.0:
                    e = 40.0
                esc[i] = e
        else:
            if eta_i > 0.0:
                bb = ibias[i] + eta_i * err
                if bb < -8.0:
                    bb = -8.0
                elif bb > 80.0:
                    bb = 80.0
                ibias[i] = bb


@njit(parallel=True, cache=True)
def estadistica_pesos(pop_n, PRO, SIN, suma, cuenta_s):
    """Suma de pesos y número de sinapsis por proyección."""
    (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret,
     pr_regla, pr_L, pr_gan, pr_eta, pr_wmax, pr_alfa) = PRO
    syn_tgt, syn_w, syn_e, syn_cnt = SIN
    for p in prange(pr_src.shape[0]):
        nS = pop_n[pr_src[p]]
        K = np.int64(pr_K[p])
        off = pr_off[p]
        coff = pr_coff[p]
        a = 0.0
        c = 0
        for s in range(nS):
            n = syn_cnt[coff + s]
            base = off + s * K
            for k in range(n):
                a += syn_w[base + k]
            c += n
        suma[p] = a
        cuenta_s[p] = c
