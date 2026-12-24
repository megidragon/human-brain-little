# -*- coding: utf-8 -*-
"""
Motor de la red en la GPU (CUDA, con numba-cuda).

Es el mismo modelo que cerebro/nucleo.py escrito para la tarjeta gráfica: las mismas neuronas, sinapsis,
reglas de plasticidad, crecimiento, poda y homeostasis, con las mismas constantes y el mismo generador de
azar.  Cambia la manera de repartir el trabajo, y eso deja cuatro diferencias pequeñas:

* Lo que llega a una misma neurona en el mismo milisegundo se suma en un orden cualquiera (sumas atómicas) y
  las cuentas se hacen en float32 de principio a fin: el resultado no es idéntico bit a bit al de la CPU,
  aunque sí en lo estadístico.
* Una célula granulosa suma todo lo que le llega en un milisegundo antes de compararlo con el umbral, así que
  dispara como mucho una vez por milisegundo (en la CPU, entrada a entrada, podía disparar dos).
* El anillo de espigas guarda las de cada población en un tramo propio (en la CPU, todas seguidas); al
  guardar o al leerlo desde fuera se pasa al formato de la CPU, y un estado guardado vale en los dos.
* En el crecimiento, el tope de contactos de cada neurona de destino se lleva con sumas atómicas desde muchas
  neuronas de origen a la vez (en la CPU, en orden).

El estado vive en la tarjeta.  Cada ciclo de 10 ms es un solo lanzamiento de un núcleo cooperativo que hace
los 10 pasos con dos sincronizaciones de toda la rejilla por paso.  Antes se sube un paquete con lo que se
cambia desde fuera (tasas de los receptores, efectos de la química, ganancias...) y después se baja otro con
la cuenta de espigas de cada población y la de las neuronas vigiladas (los nervios de salida).  Lo demás
(pesos, historias, anillo) solo se baja cuando alguien lo pide: al guardar, al medir, al leer los pesos.
"""
import math
import os

import numpy as np

from . import nucleo as nk

try:
    from numba import cuda, float32, float64, int32, int64, uint64
except ImportError:                               # numba sin soporte de CUDA
    cuda = None

BLOQUE = 256            # hilos por bloque
GS = 16                 # hilos de un grupo del reparto: cada grupo lleva una tarea (16 mide mejor que 8 o 32)
CARGA_TAREA = 32.0      # sinapsis por tarea y paso, en media, al trocear las proyecciones con mucho tráfico
VUELTAS = 4             # vueltas de un grupo sobre las sinapsis de una espiga antes de partirlas entre grupos
MAX_TROZOS = 4096
# Lista de tareas activas: se usa mientras tengan espigas menos de UMBRAL_LISTA de las tareas de cada paso (en
# una RTX 3060 la lista ahorra un 20 % a escala 0,02, con un 12 % de tareas activas, y cuesta un 5 % a escala 1,
# con un 76 %).  Sin lista se vuelve a medir con ella cada SONDEO_LISTA ciclos.
UMBRAL_LISTA = 0.5
SONDEO_LISTA = 500
CAB = 16                # cabecera del paquete de parámetros
T0 = 32                 # cabecera del área de trabajo

_f = np.float32
F0, F1, F05 = _f(0.0), _f(1.0), _f(0.5)
F_MS = _f(0.001)
DEC_A, DEC_N, DEC_I, DEC_B = _f(nk.DEC_A), _f(nk.DEC_N), _f(nk.DEC_I), _f(nk.DEC_B)
E_INH, E_INH_B = _f(nk.E_INH), _f(nk.E_INH_B)
E_MAX = _f(nk.E_MAX)
V_PICO, V_SUELO = _f(30.0), _f(-100.0)
K_NMDA = _f(0.016666667)
IZ_A, IZ_B, IZ_C = _f(0.04), _f(5.0), _f(140.0)
F80 = _f(80.0)
F2 = _f(2.0)
F_EPS = _f(1e-3)
F_CONS_MIN, F_CONS_MAX = _f(nk.CONS_MIN), _f(nk.CONS_MAX)
# Las entradas de cada paso se suman en coma fija (enteros de 32 bits, resolución 2^-20 ≈ 1e-6, techo ±2048 por
# neurona y paso; una espiga aporta como mucho 0,63).  La suma entera no depende del orden en que llegan las
# espigas, así que dos simulaciones desde el mismo estado dan las mismas espigas; con sumas atómicas en coma
# flotante no, porque el redondeo cambia con el orden.
F_FIJO, F_DEFIJO = _f(2.0 ** 20), _f(2.0 ** -20)
F_UNENS = _f(1.0 / nk.UNO_ENS)

# Filas de los paquetes de la tarjeta
# POBI (int64, P+1):  0 inicio, 1 n, 2 modo, 3 índice de granulosas, 4 alto, 5 tope exc., 6 tope inh.,
#                     7 inicio en el anillo, 8 sitio en el anillo (por paso)
# PROI (int64, Q):    0 origen, 1 destino, 2 K, 3 off, 4 coff, 5 eoff, 6 canal, 7 retardo, 8 regla, 9 L,
#                     10 hebbiana, 11 único, 12 hilos por espiga
# PROF (float32, Q):  0 wmax, 1 alfa, 2 w0, 3 vigor, 4 peso de poda, 5 recambio
# PROD (float64, Q):  0 sigma, 1 o0, 2 o1, 3 d0, 4 d1
# TAREA (int32, NT):  0 proyección, 1 visita (0 entrega, 1 plasticidad), 2 primera espiga, 3 salto entre espigas,
#                     4 corte, 5 cortes (las sinapsis de cada espiga se reparten entre `cortes` grupos),
#                     6 población de origen, 7 retardo de la visita (d, o d + L en la de plasticidad).
#                     Primero todas las entregas y después las plasticidades, que se hacen tras una sincronización
#                     (como en la CPU, la entrega lee el peso de antes de la plasticidad del mismo paso)
# PAR (float32):      cabecera CAB | 13 filas por población | 2 por proyección (ganancia, eta) | gr_esc | tasa_ent
#                     cabecera: 0-1 t (dos trozos de 20 bits), 2 ruido, 3 umbral granulosa, 4 pasos
# GR (float32, n_gr × 2): potencial y hora de la última actualización (como red.gr: las dos en el mismo sector)
# ACU (int32, n_din): entradas del paso en coma fija: 0 g_a, 1 g_n, 2 g_i, 3 g_b; 4 llegadas de fibra trepadora, en
#      partes de 1/UNO_ENS (las del músculo contrario, C_CONTRARIA, ponen el pr_alfa de su proyección: -1, restan).
#                     La fase B las pasa a la neurona y las deja a cero
# ENT (int32, n_gr):  entrada del paso de cada granulosa en coma fija (≠ 0: hay que ponerla al día en la fase B)
# TRAB (int64):       0 semilla, 1 n_fuente, 2 n_din, 3 n_pop_din, 4 G, 5 n_gr, 6 W, 7 P, 8 Q, 9 tareas de entrega,
#                     10 con lista de tareas activas (1) o sin ella (0), 12-13 anillo lleno (paso par/impar),
#                     14-15 entregas activas y 16-17 plasticidades activas (paso par/impar) | T0.. vigiladas
# LIS (int32, NT):    tareas activas del paso: las entregas desde 0 y las plasticidades desde NT0
# SAL (int64):        pop_cuenta (P) | desbordes | tareas activas en el ciclo (con lista) | 2 libres |
#                     cuentas de las vigiladas (W)
FILAS_PP = ('pp_a', 'pp_b', 'pp_c', 'pp_d', 'pp_kn', 'pp_rp', 'pp_rw', 'pp_imod', 'pp_gan', 'pp_ginh',
            'pp_obj', 'pp_hmodo', 'pp_hf')
NPP = len(FILAS_PP)


def disponible():
    """(True, nombre de la tarjeta) si se puede usar la GPU; si no, (False, motivo)."""
    if cuda is None:
        return False, 'numba no trae CUDA'
    try:
        import numba_cuda  # noqa: F401
    except ImportError:
        return False, 'falta numba-cuda (pip install "numba-cuda[cu12]")'
    try:
        if not cuda.is_available():
            return False, 'no hay una tarjeta NVIDIA con CUDA, o falta su controlador'
        dev = cuda.get_current_device()
        nombre = dev.name.decode() if isinstance(dev.name, bytes) else str(dev.name)
        if dev.compute_capability < (6, 0):
            return False, f'{nombre}: hace falta capacidad de cómputo 6.0 o más'
        return True, nombre
    except Exception as e:                                       # controlador roto, etc.
        return False, f'CUDA no responde ({e})'


def normalizar(dispositivo):
    """'cpu' o 'gpu' a partir de lo que escriba el usuario.  None: el de la variable de entorno
    CEREBRO_DISPOSITIVO (así los experimentos y los ejemplos corren en la GPU sin tocarlos), o 'cpu'."""
    d = (dispositivo or os.environ.get('CEREBRO_DISPOSITIVO') or 'cpu').strip().lower()
    if d not in ('cpu', 'gpu'):
        raise ValueError(f'dispositivo desconocido: {dispositivo!r} (cpu o gpu)')
    return d


if cuda is not None:
    # ----------------------------------------------------------------------------------- azar
    @cuda.jit(device=True)
    def _h64(i, t, s):
        x = (uint64(i) * uint64(0x9E3779B97F4A7C15)
             + uint64(t) * uint64(0xD1B54A32D192ED03)
             + uint64(s) * uint64(0x8CB92BA72F3D8DD7))
        x ^= x >> uint64(30)
        x *= uint64(0xBF58476D1CE4E5B9)
        x ^= x >> uint64(27)
        x *= uint64(0x94D049BB133111EB)
        x ^= x >> uint64(31)
        return x

    @cuda.jit(device=True)
    def _u01(i, t, s):
        return float32(_h64(i, t, s) >> uint64(40)) * float32(5.9604645e-08)

    @cuda.jit(device=True)
    def _proy_de_fila(PROI, Q, g):
        """Proyección a la que pertenece la fila g de syn_cnt (la última con coff <= g)."""
        lo = int64(0)
        hi = int64(Q - 1)
        while lo < hi:
            mid = (lo + hi + 1) >> 1
            if PROI[4, mid] <= g:
                lo = mid
            else:
                hi = mid - 1
        return lo

    # ----------------------------------------------------------------------------------- un ciclo
    @cuda.jit(device=True)
    def _registrar(j, p, slot, par, POBI, ANI, CNT, TRAB):
        pos = cuda.atomic.add(CNT, (slot, p), int32(1))
        if pos < POBI[8, p]:
            ANI[slot, POBI[7, p] + pos] = j
        else:
            TRAB[12 + par] = 1

    @cuda.jit(device=True)
    def _cuentas(tp, tid, nth, P, POBI, CNT, TRAB, SAL):
        """Suma a pop_cuenta las espigas que entraron en el anillo en el paso tp."""
        sl = tp & (CNT.shape[0] - 1)
        for p in range(tid, P, nth):
            c = int64(CNT[sl, p])
            rc = POBI[8, p]
            if c > rc:
                c = rc
            SAL[p] += c
        if tid == 0:
            f = 12 + (tp & 1)
            if TRAB[f] != 0:
                SAL[P] += 1
                TRAB[f] = 0

    @cuda.jit(device=True, fastmath=True)
    def _granulo(gi, ei, vv, hora, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR):
        """Pone al día una granulosa que recibió entrada en este paso (vv y hora: su estado, ya leído).  Su tabla
        (nucleo.construir_luts) es la última de LUT y mide nk.EDAD_GR."""
        ENT[gi] = 0
        dtg = (t - int64(hora)) & nk.RELOJ_M
        if dtg > 0:
            if dtg < nk.EDAD_GR:
                vv *= LUT[6400 + dtg]
            else:
                vv = F0
        vv += float32(ei) * F_DEFIJO
        if vv >= theta:
            vv = -F05 * theta
            i = n_din + gi
            p = n_pop_din
            while p + 1 < P and POBI[0, p + 1] <= i:
                p += 1
            _registrar(i, p, slot, par, POBI, ANI, CNT, TRAB)
        elif vv < -F2 * theta:
            vv = -F2 * theta
        GR[gi, 0] = vv
        GR[gi, 1] = float32(t & nk.RELOJ_M)

    @cuda.jit(device=True)
    def _fijo(x):
        """x en coma fija, redondeado al más cercano."""
        if x >= F0:
            return int32(x * F_FIJO + F05)
        return int32(x * F_FIJO - F05)

    @cuda.jit(device=True, fastmath=True)
    def _tarea(t, tk, carril, n_din, o_q, o_g, Q, POBI, PROI, PROF, TAREA, PAR, LUT, ACU, ENT, HIST, ENS,
               STGT, SW, SE, SCNT, ANI, CNT):
        """Una tarea del reparto, hecha por los GS hilos de un grupo: `lps` hilos por espiga y GS / lps
        espigas a la vez."""
        S = int64(TAREA[6, tk])
        sl = (t - TAREA[7, tk]) & (CNT.shape[0] - 1)
        r = int64(TAREA[2, tk])
        nsp = int64(CNT[sl, S])
        rc = POBI[8, S]
        if nsp > rc:
            nsp = rc
        p = int64(TAREA[0, tk])
        vis = TAREA[1, tk]
        regla = PROI[8, p]
        eta = PAR[o_q + Q + p]
        n_raf = int64(PAR[5])
        s_ld = PAR[6]
        if vis == 1 and eta <= F0 and regla != nk.R_DA_D1 and regla != nk.R_DA_D2:
            return
        paso = int64(TAREA[3, tk])
        lps = PROI[12, p]
        ncor = int64(TAREA[5, tk])
        k0 = int64(TAREA[4, tk]) * lps
        dk = lps * ncor
        nsub = GS // lps
        sub = carril // lps
        k0 += carril - sub * lps
        rb = POBI[7, S]
        iniS = POBI[0, S]
        K = PROI[2, p]
        off = PROI[3, p]
        coff = PROI[4, p]
        if vis == 0:
            T = PROI[1, p]
            canal = PROI[6, p]
            gan = PAR[o_q + p]
            if POBI[2, T] == nk.M_EVENTOS:
                q = POBI[3, T]
                if canal == nk.C_EXC:
                    sg = gan * PAR[o_g + q]
                else:
                    sg = -gan
                for kk in range(r + sub * paso, nsp, paso * nsub):
                    s = ANI[sl, rb + kk] - iniS
                    base = off + s * K
                    n = int64(SCNT[coff + s])
                    for k in range(k0, n, dk):
                        cuda.atomic.add(ENT, STGT[base + k] - n_din, _fijo(sg * SW[base + k]))
            elif canal == nk.C_TREPADORA:
                for kk in range(r + sub * paso, nsp, paso * nsub):
                    s = ANI[sl, rb + kk] - iniS
                    base = off + s * K
                    n = int64(SCNT[coff + s])
                    for k in range(k0, n, dk):
                        j = STGT[base + k]
                        cuda.atomic.add(ACU, (0, j), _fijo(gan * SW[base + k]))
                        cuda.atomic.add(ACU, (4, j), int32(nk.UNO_ENS))     # la traza de enseñanza, en la fase B
            elif canal == nk.C_CONTRARIA:
                contra = int32(PROF[1, p] * float32(nk.UNO_ENS))
                for kk in range(r + sub * paso, nsp, paso * nsub):
                    s = ANI[sl, rb + kk] - iniS
                    base = off + s * K
                    n = int64(SCNT[coff + s])
                    for k in range(k0, n, dk):
                        cuda.atomic.add(ACU, (4, STGT[base + k]), contra)
            else:
                if canal == nk.C_EXC:
                    fila = 0
                elif canal == nk.C_NMDA:
                    fila = 1
                elif canal == nk.C_INH:
                    fila = 2
                else:
                    fila = 3
                for kk in range(r + sub * paso, nsp, paso * nsub):
                    s = ANI[sl, rb + kk] - iniS
                    base = off + s * K
                    n = int64(SCNT[coff + s])
                    for k in range(k0, n, dk):
                        cuda.atomic.add(ACU, (fila, STGT[base + k]), _fijo(gan * SW[base + k]))
        else:
            wmax = PROF[0, p]
            alfa = PROF[1, p]
            eoff = PROI[5, p]
            for kk in range(r + sub * paso, nsp, paso * nsub):
                s = ANI[sl, rb + kk] - iniS
                base = off + s * K
                eb = eoff + s * K
                n = int64(SCNT[coff + s])
                for k in range(k0, n, dk):
                    j = STGT[base + k]
                    if regla == nk.R_CEREBELO:
                        tr = ENS[j, 0]
                        if tr != F0:
                            dte = (t - int64(ENS[j, 1])) & nk.RELOJ_M
                            if dte < nk.EDAD_ENS:
                                tr *= LUT[6144 + dte]
                            else:
                                tr = F0
                        w = SW[base + k]
                        if alfa > F0:
                            w += eta * (alfa * (wmax - w) - tr * w)
                        elif alfa < F0:                        # con signo ('cerebelo_signo') y afloja_cb: sin error, sube
                            w -= eta * wmax * (tr + alfa)
                        else:                                  # con signo: sin error, quieta
                            w -= eta * wmax * tr
                        if w < F0:
                            w = F0
                        elif w > wmax:
                            w = wmax
                        SW[base + k] = w
                        continue
                    bits = HIST[j, 0]
                    h = uint64(0)
                    if bits != 0:
                        sh = (t - 1) - int64(HIST[j, 1])
                        if sh < 64:
                            h = bits << uint64(sh)
                    if regla == nk.R_INH:
                        ss = F0
                        if h != 0:
                            for bb in range(8):
                                by = int64((h >> uint64(8 * bb)) & uint64(255))
                                if by != 0:
                                    ss += LUT[4096 + bb * 256 + by]
                        w = SW[base + k] + eta * wmax * (ss - alfa)
                        if w < F0:
                            w = F0
                        elif w > wmax:
                            w = wmax
                        SW[base + k] = w
                        continue
                    if h == 0:
                        if s_ld > F0 and alfa > F0 and regla != nk.R_STDP:   # umbral de la coincidencia sin signo
                            e = SE[eb + k] - alfa
                            if e < -E_MAX:
                                e = -E_MAX
                            SE[eb + k] = e
                        continue
                    lp = F0
                    ld = F0
                    for bb in range(8):
                        by = int64((h >> uint64(8 * bb)) & uint64(255))
                        if by != 0:
                            lp += LUT[bb * 256 + by]
                            ld += LUT[2048 + bb * 256 + by]
                    if regla == nk.R_STDP:
                        if n_raf > 1 and cuda.popc(h) < n_raf:      # ensayo de la memoria: sin ráfaga no escribe
                            continue
                        w = SW[base + k]
                        w += eta * (lp * (wmax - w) - ld * w)
                        if w < F0:
                            w = F0
                        elif w > wmax:
                            w = wmax
                        SW[base + k] = w
                    else:                       # R_DA_D1 / R_DA_D2: traza de elegibilidad
                        e = SE[eb + k] + (lp + s_ld * ld)
                        if s_ld > F0:
                            e -= alfa
                        if e > E_MAX:
                            e = E_MAX
                        elif e < -E_MAX:
                            e = -E_MAX
                        SE[eb + k] = e

    # con 128 registros por hilo caben dos bloques por multiprocesador: mide mejor que dejar al compilador
    @cuda.jit(fastmath=True, cache=True, max_registers=128)
    def k_ciclo(POBI, PROI, PROF, TAREA, LIS, PAR, LUT, EF, EI, HIST, ENS, GR, ACU, ENT, STGT, SW, SE, SCNT,
                ANI, CNT, TRAB, SAL):
        rejilla = cuda.cg.this_grid()
        tid = cuda.grid(1)
        nth = cuda.gridsize(1)
        P = POBI.shape[1] - 1
        Q = PROI.shape[1]
        NT = TAREA.shape[1]
        semilla = TRAB[0]
        n_fuente = TRAB[1]
        n_din = TRAB[2]
        n_pop_din = TRAB[3]
        G = TRAB[4]
        n_gr = TRAB[5]
        W = TRAB[6]
        NT0 = TRAB[9]
        lista = TRAB[10]
        if tid == 0:
            SAL[P + 1] = 0                                       # tareas activas en este ciclo (solo con lista)
        t0 = int64(PAR[0]) * 1048576 + int64(PAR[1])
        ruido_f = PAR[2]
        theta = PAR[3]
        npasos = int64(PAR[4])
        o_pp = CAB
        o_q = CAB + NPP * P
        o_g = o_q + 2 * Q
        o_te = o_g + G
        grupo = tid // GS
        ngrupos = nth // GS
        carril = tid - grupo * GS
        mascara = CNT.shape[0] - 1
        for t in range(t0, t0 + npasos):
            slot = t & mascara
            par = t & 1
            # ================= fase A: cuentas del paso anterior, reparto (visita A) y plasticidad (visita B)
            if t > t0:
                _cuentas(t - 1, tid, nth, P, POBI, CNT, TRAB, SAL)
            for p in range(tid, P, nth):
                CNT[slot, p] = 0
            # Con lista: las tareas con espigas en este paso las mira toda la rejilla a la vez (una por hilo) y
            # apunta las activas en LIS (entregas al principio, plasticidades desde NT0), así ningún grupo recorre
            # una a una las suyas vacías, que en una red pequeña son casi todas.  Sin lista, cada grupo mira las
            # suyas: cuando casi todas tienen espigas (la red completa) la lista solo añade trabajo.  Las dos
            # maneras dan lo mismo: las entregas se suman en coma fija y cada sinapsis tiene una sola visita de
            # plasticidad por paso, así que el orden no importa.
            if lista != 0:
                if tid == 0:                                     # las cuentas del paso siguiente (la otra paridad)
                    TRAB[14 + 1 - par] = 0
                    TRAB[16 + 1 - par] = 0
                for tk in range(tid, NT, nth):
                    S = int64(TAREA[6, tk])
                    r = TAREA[2, tk]
                    if r < CNT[(t - TAREA[7, tk]) & mascara, S] and r < POBI[8, S]:
                        if tk < NT0:
                            LIS[cuda.atomic.add(TRAB, 14 + par, int64(1))] = tk
                        else:
                            LIS[NT0 + cuda.atomic.add(TRAB, 16 + par, int64(1))] = tk
                rejilla.sync()
                n_e = TRAB[14 + par]
                n_p = TRAB[16 + par]
                if tid == 0:
                    SAL[P + 1] += n_e + n_p
            else:
                n_e = NT0
                n_p = NT - NT0
            for k in range(grupo, n_e, ngrupos):                  # entregas
                if lista != 0:
                    tk = int64(LIS[k])
                else:
                    tk = k
                    S = int64(TAREA[6, tk])
                    r = TAREA[2, tk]
                    if r >= CNT[(t - TAREA[7, tk]) & mascara, S] or r >= POBI[8, S]:
                        continue
                _tarea(t, tk, carril, n_din, o_q, o_g, Q, POBI, PROI, PROF, TAREA, PAR, LUT, ACU, ENT, HIST, ENS,
                       STGT, SW, SE, SCNT, ANI, CNT)
            rejilla.sync()
            for k in range(grupo, n_p, ngrupos):                  # plasticidad
                if lista != 0:
                    tk = int64(LIS[NT0 + k])
                else:
                    tk = NT0 + k
                    S = int64(TAREA[6, tk])
                    r = TAREA[2, tk]
                    if r >= CNT[(t - TAREA[7, tk]) & mascara, S] or r >= POBI[8, S]:
                        continue
                _tarea(t, tk, carril, n_din, o_q, o_g, Q, POBI, PROI, PROF, TAREA, PAR, LUT, ACU, ENT, HIST, ENS,
                       STGT, SW, SE, SCNT, ANI, CNT)
            rejilla.sync()
            # ================= fase B: neuronas dinámicas y fuentes, y granulosas que recibieron algo
            # Cada hilo pide de una vez todo lo que va a leer de una neurona y solo después decide y escribe:
            # una lectura que espera a la anterior deja al hilo parado un viaje entero a la memoria.
            for i in range(tid, n_din, nth):
                disparo = False
                if i < n_fuente:
                    if _u01(i, t, semilla) < PAR[o_te + i] * F_MS:
                        disparo = True
                else:
                    p = EI[0, i]
                    vv = EF[0, i]
                    uu = EF[1, i]
                    ga = EF[2, i]
                    gn = EF[3, i]
                    gin = EF[4, i]
                    gb = EF[5, i]
                    esc = EF[6, i]
                    ib = EF[7, i]
                    q0 = ACU[0, i]
                    q1 = ACU[1, i]
                    q2 = ACU[2, i]
                    q3 = ACU[3, i]
                    q4 = ACU[4, i]
                    pa = PAR[o_pp + p]
                    pb = PAR[o_pp + P + p]
                    pkn = PAR[o_pp + 4 * P + p]
                    prp = PAR[o_pp + 5 * P + p]
                    prw = PAR[o_pp + 6 * P + p]
                    pim = PAR[o_pp + 7 * P + p]
                    pgan = PAR[o_pp + 8 * P + p]
                    pginh = PAR[o_pp + 9 * P + p]
                    if q0 != 0:
                        ga += float32(q0) * F_DEFIJO
                    if q1 != 0:
                        gn += float32(q1) * F_DEFIJO
                    if q2 != 0:
                        gin += float32(q2) * F_DEFIJO
                    if q3 != 0:
                        gb += float32(q3) * F_DEFIJO
                    if _u01(i, t, semilla) < prp:
                        ga += prw * ruido_f
                    gn = gn * DEC_N + pkn * ga
                    x = (vv + F80) * K_NMDA
                    if x < F0:
                        x = F0
                    bm = x * x / (F1 + x * x)                  # desbloqueo del NMDA por voltaje
                    ge = esc * pgan * (ga + gn * bm)
                    gI = pginh * gin
                    gt = F05 * (ge + gI + gb)
                    i0 = ib + pim + gI * E_INH + gb * E_INH_B
                    vv = (vv + F05 * (IZ_A * vv * vv + IZ_B * vv + IZ_C - uu + i0)) / (F1 + gt)
                    if vv < V_PICO:
                        vv = (vv + F05 * (IZ_A * vv * vv + IZ_B * vv + IZ_C - uu + i0)) / (F1 + gt)
                    if vv < V_SUELO:
                        vv = V_SUELO
                    uu += pa * (pb * vv - uu)
                    if vv >= V_PICO:
                        vv = PAR[o_pp + 2 * P + p]
                        uu += PAR[o_pp + 3 * P + p]
                        disparo = True
                    EF[0, i] = vv
                    EF[1, i] = uu
                    EF[2, i] = ga * DEC_A
                    EF[3, i] = gn
                    EF[4, i] = gin * DEC_I
                    EF[5, i] = gb * DEC_B
                    if q0 != 0:
                        ACU[0, i] = 0
                    if q1 != 0:
                        ACU[1, i] = 0
                    if q2 != 0:
                        ACU[2, i] = 0
                    if q3 != 0:
                        ACU[3, i] = 0
                    if q4 != 0:                                # fibras trepadoras: la traza de enseñanza
                        ACU[4, i] = 0
                        tr = ENS[i, 0]
                        dte = (t - int64(ENS[i, 1])) & nk.RELOJ_M
                        if dte < nk.EDAD_ENS:
                            tr *= LUT[6144 + dte]
                        else:
                            tr = F0
                        ENS[i, 0] = tr + float32(q4) * F_UNENS
                        ENS[i, 1] = float32(t & nk.RELOJ_M)
                if disparo:
                    bits = HIST[i, 0]
                    dtl = t - int64(HIST[i, 1])
                    if bits != 0 and dtl < 64:
                        HIST[i, 0] = (bits << uint64(dtl)) | uint64(1)
                    else:
                        HIST[i, 0] = uint64(1)
                    HIST[i, 1] = uint64(t)
                    EI[1, i] += 1
                    _registrar(i, EI[0, i], slot, par, POBI, ANI, CNT, TRAB)
            # granulosas: casi todas sin entrada en cada paso (a escala 1 la recibe un 7 %).  Se miran de 8 en 8 y el
            # estado de las que recibieron algo se pide de una vez, antes de ponerlas al día: así cada vuelta espera
            # dos viajes a la memoria y no nueve (de 8 en 8 mide un 4 % mejor que de 4 en 4 a escala 1)
            for g0 in range(tid, n_gr, 8 * nth):
                g1 = g0 + nth
                g2 = g1 + nth
                g3 = g2 + nth
                g4 = g3 + nth
                g5 = g4 + nth
                g6 = g5 + nth
                g7 = g6 + nth
                e0 = ENT[g0]
                e1 = int32(0)
                if g1 < n_gr:
                    e1 = ENT[g1]
                e2 = int32(0)
                if g2 < n_gr:
                    e2 = ENT[g2]
                e3 = int32(0)
                if g3 < n_gr:
                    e3 = ENT[g3]
                e4 = int32(0)
                if g4 < n_gr:
                    e4 = ENT[g4]
                e5 = int32(0)
                if g5 < n_gr:
                    e5 = ENT[g5]
                e6 = int32(0)
                if g6 < n_gr:
                    e6 = ENT[g6]
                e7 = int32(0)
                if g7 < n_gr:
                    e7 = ENT[g7]
                v0 = F0
                h0 = F0
                v1 = F0
                h1 = F0
                v2 = F0
                h2 = F0
                v3 = F0
                h3 = F0
                v4 = F0
                h4 = F0
                v5 = F0
                h5 = F0
                v6 = F0
                h6 = F0
                v7 = F0
                h7 = F0
                if e0 != 0:
                    v0 = GR[g0, 0]
                    h0 = GR[g0, 1]
                if e1 != 0:
                    v1 = GR[g1, 0]
                    h1 = GR[g1, 1]
                if e2 != 0:
                    v2 = GR[g2, 0]
                    h2 = GR[g2, 1]
                if e3 != 0:
                    v3 = GR[g3, 0]
                    h3 = GR[g3, 1]
                if e4 != 0:
                    v4 = GR[g4, 0]
                    h4 = GR[g4, 1]
                if e5 != 0:
                    v5 = GR[g5, 0]
                    h5 = GR[g5, 1]
                if e6 != 0:
                    v6 = GR[g6, 0]
                    h6 = GR[g6, 1]
                if e7 != 0:
                    v7 = GR[g7, 0]
                    h7 = GR[g7, 1]
                if e0 != 0:
                    _granulo(g0, e0, v0, h0, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e1 != 0:
                    _granulo(g1, e1, v1, h1, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e2 != 0:
                    _granulo(g2, e2, v2, h2, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e3 != 0:
                    _granulo(g3, e3, v3, h3, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e4 != 0:
                    _granulo(g4, e4, v4, h4, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e5 != 0:
                    _granulo(g5, e5, v5, h5, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e6 != 0:
                    _granulo(g6, e6, v6, h6, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
                if e7 != 0:
                    _granulo(g7, e7, v7, h7, t, theta, n_din, n_pop_din, P, slot, par, POBI, ANI, CNT, TRAB, LUT, ENT, GR)
            rejilla.sync()
        if npasos > 0:
            _cuentas(t0 + npasos - 1, tid, nth, P, POBI, CNT, TRAB, SAL)
        if tid == 0:                                             # el ciclo siguiente puede empezar en otra paridad
            TRAB[14] = 0
            TRAB[15] = 0
            TRAB[16] = 0
            TRAB[17] = 0
        for k in range(tid, W, nth):
            SAL[P + 4 + k] = EI[1, TRAB[T0 + k]]

    # ----------------------------------------------------------------------------------- de vez en cuando
    @cuda.jit(fastmath=True, cache=True)
    def k_consolidar(LDA, DPOS, PROI, PROF, PARQ, SW, SE, SCNT, SE2, dec1):
        nl = LDA.shape[0]
        tot = DPOS[nl]
        for g in range(cuda.grid(1), tot, cuda.gridsize(1)):
            lo = int64(0)
            hi = int64(nl - 1)
            while lo < hi:
                mid = (lo + hi + 1) >> 1
                if DPOS[mid] <= g:
                    lo = mid
                else:
                    hi = mid - 1
            p = int64(LDA[lo])
            s = g - DPOS[lo]
            n = int64(SCNT[PROI[4, p] + s])
            if n == 0:
                continue
            K = PROI[2, p]
            base = PROI[3, p] + s * K
            eb = PROI[5, p] + s * K
            f = PARQ[0, p]
            dec = PARQ[1, p]
            wmax = PROF[0, p]
            if dec1 > F0:                              # traza en dos etapas (nucleo.consolidar)
                abierta = PARQ[2, p] == F0
                for k in range(n):
                    e1 = SE[eb + k]
                    e2 = SE2[eb + k]
                    if e1 != F0:
                        tr = e1 * (float32(1.0) - dec1)
                        e1 -= tr
                        if abs(e1) < F_EPS:
                            e1 = F0
                        SE[eb + k] = e1
                        if abierta:
                            e2 += tr
                            if e2 > E_MAX:
                                e2 = E_MAX
                            elif e2 < -E_MAX:
                                e2 = -E_MAX
                    if e2 != F0:
                        if f != F0:
                            w = SW[base + k]
                            dw = f * e2
                            if dw > F0:
                                w += dw * (wmax - w)
                            else:
                                w += dw * w
                            if w < F0:
                                w = F0
                            elif w > wmax:
                                w = wmax
                            SW[base + k] = w
                        e2 *= dec
                        if abs(e2) < F_EPS:
                            e2 = F0
                        SE2[eb + k] = e2
                continue
            for k in range(n):
                e = SE[eb + k]
                if e != F0:
                    if f != F0:
                        w = SW[base + k]
                        dw = f * e
                        if dw > F0:
                            w += dw * (wmax - w)
                        else:
                            w += dw * w
                        if w < F0:
                            w = F0
                        elif w > wmax:
                            w = wmax
                        SW[base + k] = w
                    e *= dec
                    if abs(e) < F_EPS:
                        e = F0
                    SE[eb + k] = e

    @cuda.jit(fastmath=True, cache=True)
    def k_asentar(LPL, DPOS, PROI, KC, KV, SW, SL, SCNT):
        """Peso lento (nucleo.asentar): un hilo por neurona de origen de las proyecciones plásticas."""
        nl = LPL.shape[0]
        tot = DPOS[nl]
        for g in range(cuda.grid(1), tot, cuda.gridsize(1)):
            lo = int64(0)
            hi = int64(nl - 1)
            while lo < hi:
                mid = (lo + hi + 1) >> 1
                if DPOS[mid] <= g:
                    lo = mid
                else:
                    hi = mid - 1
            p = int64(LPL[lo])
            s = g - DPOS[lo]
            n = int64(SCNT[PROI[4, p] + s])
            if n == 0:
                continue
            base = PROI[3, p] + s * PROI[2, p]
            kc = KC[p]
            kv = KV[p]
            for k in range(n):
                w = SW[base + k]
                wl = SL[base + k]
                wl += kc * (w - wl)
                SL[base + k] = wl
                SW[base + k] = w + kv * (wl - w)

    @cuda.jit(fastmath=True, cache=True)
    def k_consigna(T_ms, dec1, dec2, PPF, EF, EI, TRAB, CPREV, Z, CONS):
        """La consigna aprendida (nucleo.consigna).  PPF: fila 0 la dopamina por población, fila 1 su compuerta."""
        n_fuente = TRAB[1]
        n_din = TRAB[2]
        k = float32(T_ms * 1e-3)
        for i in range(cuda.grid(1), n_din, cuda.gridsize(1)):
            if i < n_fuente:
                continue
            p = EI[0, i]
            c = EI[1, i]
            x = float32(c - CPREV[i])
            CPREV[i] = c
            f = PPF[0, p]
            if f == F0 and PPF[1, p] < F0:
                continue
            a = Z[0, i] + x - EF[8, i] * k
            tr = a * (float32(1.0) - dec1)
            Z[0, i] = a - tr
            b = Z[1, i]
            if PPF[1, p] == F0:
                b += tr
            if f != F0:
                m = CONS[i] * float32(math.exp(f * b))
                if m < F_CONS_MIN:
                    m = F_CONS_MIN
                elif m > F_CONS_MAX:
                    m = F_CONS_MAX
                CONS[i] = m
            Z[1, i] = b * dec2

    @cuda.jit(cache=True)
    def k_homeostasis(T_ms, alfa, eta_e, eta_i, f_sube, f_baja, PAR, EF, EI, TRAB, CONS):
        n_fuente = TRAB[1]
        n_din = TRAB[2]
        P = TRAB[7]
        f = 1000.0 / T_ms
        for i in range(cuda.grid(1), n_din, cuda.gridsize(1)):
            c = EI[1, i]
            rr = float64(c - EI[2, i]) * f
            EI[2, i] = c
            ta = float64(EF[8, i])
            EF[8, i] = ta + alfa * (rr - ta)
            if i < n_fuente or EI[3, i] != 0:
                continue
            p = EI[0, i]
            obj = float64(PAR[CAB + 10 * P + p] * CONS[i])
            if obj <= 0.0:
                continue
            err = (obj - float64(EF[8, i])) / obj
            if err < -1.5:
                err = -1.5
            err *= float64(PAR[CAB + 12 * P + p]) * (f_sube if err > 0.0 else f_baja)
            if PAR[CAB + 11 * P + p] == F0:
                if eta_e > 0.0:
                    e = float64(EF[6, i]) * math.exp(eta_e * err)
                    if e < 0.02:
                        e = 0.02
                    elif e > 40.0:
                        e = 40.0
                    EF[6, i] = e
            else:
                if eta_i > 0.0:
                    bb = float64(EF[7, i]) + eta_i * err
                    if bb < -8.0:
                        bb = -8.0
                    elif bb > 80.0:
                        bb = 80.0
                    EF[7, i] = bb

    @cuda.jit(cache=True)
    def k_crecer(t, semilla, t_act, p_base, POBI, PROI, PROF, PROD, NS, HIST, GRAD, STGT, SW, SE, SCNT, SL, lento, PIDE, pasada):
        """Un hilo por neurona de origen y proyección; el resto, como nucleo.crecer.

        En dos pasadas, para que el resultado no dependa de qué hilo llega antes: en la primera (pasada 0) cada intento se apunta en
        su destino; en la segunda, si piden sitio más de los que caben, cada uno entra con la misma probabilidad, según su propio
        número al azar (el destino puede pasarse de su tope en unos pocos contactos, y entonces no admite más).  Donde solo cabe uno
        (`unico`) entra el del número más bajo.  PIDE lo deja listo k_pide."""
        Q = PROI.shape[1]
        nfil = SCNT.shape[0]
        for g in range(cuda.grid(1), nfil, cuda.gridsize(1)):
            p = _proy_de_fila(PROI, Q, g)
            S = PROI[0, p]
            T = PROI[1, p]
            nS = POBI[1, S]
            s = g - PROI[4, p]
            if s >= nS:
                continue
            falta = NS[1, p] - NS[0, p]
            vig = PROF[3, p]
            if falta <= 0 or vig <= 0.0:
                continue
            K = PROI[2, p]
            n = int64(SCNT[g])
            if n >= K:
                continue
            HS = POBI[4, S]
            WS = (nS + HS - 1) // HS
            o0 = PROD[1, p]
            o1 = PROD[2, p]
            px = (s // HS + 0.5) / WS
            if px < o0 or px >= o1:
                continue
            nT = POBI[1, T]
            iniS = POBI[0, S]
            iniT = POBI[0, T]
            HT = POBI[4, T]
            WT = (nT + HT - 1) // HT
            d0 = PROD[3, p]
            d1 = PROD[4, p]
            sigma = PROD[0, p]
            w0 = PROF[2, p]
            off = PROI[3, p]
            eoff = PROI[5, p]
            hebb = PROI[10, p] != 0
            unico = (PROI[11, p] & 1) != 0
            sello = int32(2) if PROI[6, p] == nk.C_CONTRARIA else int32(1)      # como nucleo.crecer
            multiple = (PROI[11, p] & 2) != 0
            canal = PROI[6, p]
            inhib = (canal == nk.C_INH) or (canal == nk.C_INH_LENTA)
            if inhib:
                capT = POBI[6, T]
                fila = 1
            else:
                capT = POBI[5, T]
                fila = 0
            din_T = POBI[2, T] != nk.M_EVENTOS
            din_S = POBI[2, S] != nk.M_EVENTOS
            n_elig = nS * (o1 - o0)
            if n_elig < 1.0:
                n_elig = 1.0
            x = vig * falta / n_elig
            sem = semilla + p * 7919
            sg = iniS + s
            xs = x
            if hebb and din_S:
                if HIST[sg, 0] == 0 or (t - int64(HIST[sg, 1])) > t_act:
                    xs = x * p_base
            ni = int64(xs)
            if _u01(sg, t, sem) < xs - ni:
                ni += 1
            if ni <= 0:
                continue
            if ni > K - n:
                ni = K - n
            py = (s % HS + 0.5) / HS
            cx = d0 + (px - o0) / (o1 - o0) * (d1 - d0)
            base = off + s * K
            nuevos = 0
            for a in range(ni):
                hh = _h64(sg, t * 64 + a, sem + 1)
                ra = float32(hh & uint64(0xFFFF)) * float32(1.52587890625e-05)
                rb = float32((hh >> uint64(16)) & uint64(0xFFFF)) * float32(1.52587890625e-05)
                rc = float32((hh >> uint64(32)) & uint64(0xFFFF)) * float32(1.52587890625e-05)
                rd = float32((hh >> uint64(48)) & uint64(0xFFFF)) * float32(1.52587890625e-05)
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
                xi = int64(tx * WT)
                if xi >= WT:
                    xi = WT - 1
                yi = int64(ty * HT)
                if yi >= HT:
                    yi = HT - 1
                j = xi * HT + yi
                if j >= nT or j < 0:
                    continue
                jg = iniT + j
                if jg == sg:
                    continue
                libres = capT - PIDE[4 + fila, jg]
                if libres <= 0:
                    continue
                if unico and (GRAD[2, jg] & sello) != 0:
                    continue
                if hebb and din_T:
                    if HIST[jg, 0] == 0 or (t - int64(HIST[jg, 1])) > t_act:
                        if _u01(jg, t * 64 + a, sem + 2) > p_base:
                            continue
                if K <= 64 and not multiple:
                    dup = False
                    for k in range(n):
                        if STGT[base + k] == jg:
                            dup = True
                            break
                    if dup:
                        continue
                if unico:
                    num = int32(_h64(sg, t * 64 + a, sem + 3) >> uint64(33))
                    if pasada == 0:
                        cuda.atomic.min(PIDE, (1 + sello, jg), num)
                        continue
                    if PIDE[1 + sello, jg] != num or (cuda.atomic.or_(GRAD, (2, jg), sello) & sello) != 0:
                        continue
                else:
                    if pasada == 0:
                        cuda.atomic.add(PIDE, (fila, jg), int32(1))
                        continue
                    piden = PIDE[fila, jg]
                    if piden > libres and _u01(sg, t * 64 + a, sem + 3) * piden >= libres:
                        continue
                cuda.atomic.add(GRAD, (fila, jg), int32(1))
                STGT[base + n] = jg
                SW[base + n] = w0
                if lento != 0:
                    SL[base + n] = w0
                if eoff >= 0:
                    SE[eoff + s * K + n] = 0.0
                n += 1
                nuevos += 1
                if n >= K:
                    break
            if nuevos:
                SCNT[g] = n
                cuda.atomic.add(NS, (2, p), nuevos)

    @cuda.jit(cache=True)
    def k_podar(t, semilla, f_azar, k_estable, POBI, PROI, PROF, NS, GRAD, STGT, SW, SE, SCNT, SL, lento):
        """Un hilo por neurona de origen y proyección; el resto, como nucleo.podar."""
        Q = PROI.shape[1]
        nfil = SCNT.shape[0]
        for g in range(cuda.grid(1), nfil, cuda.gridsize(1)):
            n = int64(SCNT[g])
            if n == 0:
                continue
            p = _proy_de_fila(PROI, Q, g)
            nsin = NS[0, p]
            if nsin <= 0:
                continue
            exceso = nsin - NS[1, p]
            pe = 0.0
            if exceso > 0:
                pe = 1.2 * exceso / nsin
                if pe > 0.5:
                    pe = 0.5
            prec = PROF[5, p] * f_azar
            wpoda = PROF[4, p]
            if pe == 0.0 and prec == 0.0 and wpoda <= 0.0:
                continue
            wmax = PROF[0, p]
            w0 = PROF[2, p]
            dw = wmax - w0
            s = g - PROI[4, p]
            K = PROI[2, p]
            base = PROI[3, p] + s * K
            eoff = PROI[5, p]
            unico = (PROI[11, p] & 1) != 0
            sello = int32(2) if PROI[6, p] == nk.C_CONTRARIA else int32(1)      # como nucleo.crecer
            canal = PROI[6, p]
            fila = 1 if (canal == nk.C_INH or canal == nk.C_INH_LENTA) else 0
            sem = semilla + p * 104729
            quitados = 0
            k = 0
            intento = 0
            while k < n:
                w = SW[base + k]
                pa = prec
                wp = w
                if lento != 0:                      # la protección lee el peso lento
                    wp = SL[base + k]
                if k_estable > 0.0 and pa > 0.0 and dw > 0.0 and wp > w0:
                    u = (wp - w0) / dw
                    if u > 1.0:
                        u = 1.0
                    pa = pa * math.exp(-k_estable * u)
                pq = pa + pe * (0.25 + 1.75 * (1.0 - w / wmax))
                if w < wpoda:
                    pq += 0.5
                intento += 1
                if pq > 0.0 and _u01(base + k, t * 4096 + intento, sem) < pq:
                    j = STGT[base + k]
                    cuda.atomic.sub(GRAD, (fila, j), int32(1))
                    if unico:
                        cuda.atomic.and_(GRAD, (2, j), ~sello)
                    n -= 1
                    STGT[base + k] = STGT[base + n]
                    SW[base + k] = SW[base + n]
                    if lento != 0:
                        SL[base + k] = SL[base + n]
                    if eoff >= 0:
                        SE[eoff + s * K + k] = SE[eoff + s * K + n]
                    quitados += 1
                else:
                    k += 1
            SCNT[g] = n
            if quitados:
                cuda.atomic.sub(NS, (2, p), quitados)

    @cuda.jit(cache=True)
    def k_pesos(POBI, PROI, SW, SCNT, SUMA, CUE):
        Q = PROI.shape[1]
        nfil = SCNT.shape[0]
        for g in range(cuda.grid(1), nfil, cuda.gridsize(1)):
            n = int64(SCNT[g])
            if n == 0:
                continue
            p = _proy_de_fila(PROI, Q, g)
            s = g - PROI[4, p]
            base = PROI[3, p] + s * PROI[2, p]
            a = 0.0
            for k in range(n):
                a += SW[base + k]
            cuda.atomic.add(SUMA, p, a)
            cuda.atomic.add(CUE, p, n)


def _controlador():
    """El módulo del controlador de CUDA de cuda-python, o None."""
    try:
        import cuda.bindings.driver as cu
        return cu
    except Exception:
        return None


class _Lanzador:
    """Lanza un núcleo una y otra vez con los mismos argumentos.  numba-cuda prepara los argumentos en cada
    lanzamiento (unos 7 µs por array); aquí se preparan una vez y luego solo se lanza, directamente con el
    controlador (unos 10 µs) o, si no se puede, con cuda.core (unos 17 µs).  Si la versión de numba-cuda no
    deja hacer ninguna de las dos cosas, se lanza por el camino normal."""

    def __init__(self, nucleo, kd, args, bloques, hilos, flujo):
        self.nucleo, self.args, self.conf = nucleo, args, (bloques, hilos, flujo)
        self._rapido = self._directo = None
        try:
            from cuda.core import LaunchConfig, launch
            from numba.cuda.cudadrv import driver as drv
            kargs, retr = [], []
            for ty, v in zip(kd.argument_types, args):
                kd._prepare_args(ty, v, flujo, retr, kargs)
            cfg = LaunchConfig(grid=(bloques, 1, 1), block=(hilos, 1, 1), shmem_size=0,
                               is_cooperative=bool(kd.cooperative))
            kernel = kd._codelibrary.get_cufunc().kernel
            self._rapido = (launch, drv._to_core_stream(flujo), cfg, kernel, kargs)
            cu = _controlador()
            if cu is not None and kd.cooperative:
                import ctypes
                tipos = {4: ctypes.c_uint32, 8: ctypes.c_uint64}
                info = kernel.arguments_info
                if len(info) == len(kargs) and all(p.size in tipos for p in info):
                    self._valores = [tipos[p.size](int(v) & ((1 << (8 * p.size)) - 1)) for p, v in zip(info, kargs)]
                    self._punteros = (ctypes.c_void_p * len(kargs))(*[ctypes.addressof(a) for a in self._valores])
                    self._directo = (cu.cuLaunchCooperativeKernel, cu.CUfunction(int(kernel.handle)), bloques,
                                     hilos, flujo.handle, ctypes.addressof(self._punteros), cu.CUresult.CUDA_SUCCESS)
        except Exception:
            self._rapido = self._directo = None

    def __call__(self):
        if self._directo is not None:
            lanzar, f, b, h, st, params, ok = self._directo
            r = lanzar(f, b, 1, 1, h, 1, 1, 0, st, params)
            if r[0] != ok:
                raise RuntimeError(f'no se pudo lanzar el ciclo en la GPU: {r[0]}')
        elif self._rapido is not None:
            launch, st, cfg, kernel, kargs = self._rapido
            launch(st, cfg, kernel, *kargs)
        else:
            b, h, f = self.conf
            self.nucleo[b, h, f](*self.args)


class _Copia:
    """Copia asíncrona entre un array fijado de la CPU y un array de la tarjeta del mismo tamaño, en un flujo.
    Con el controlador cuesta unos 13 µs; con numba-cuda, que la prepara cada vez, unos 120.  Si no se puede,
    por el camino normal."""

    def __init__(self, anfitrion, tarjeta, flujo, a_la_tarjeta):
        self.h, self.d, self.flujo, self.subir = anfitrion, tarjeta, flujo, a_la_tarjeta
        self._directo = None
        cu = _controlador()
        if cu is not None and anfitrion.nbytes == tarjeta.nbytes and anfitrion.flags.c_contiguous:
            try:
                fn = cu.cuMemcpyHtoDAsync if a_la_tarjeta else cu.cuMemcpyDtoHAsync
                pd, ph = int(tarjeta.device_ctypes_pointer.value), int(anfitrion.ctypes.data)
                origen, destino = (ph, pd) if a_la_tarjeta else (pd, ph)
                self._directo = (fn, destino, origen, int(anfitrion.nbytes), flujo.handle, cu.CUresult.CUDA_SUCCESS)
            except Exception:
                self._directo = None

    def __call__(self):
        if self._directo is not None:
            fn, destino, origen, n, st, ok = self._directo
            r = fn(destino, origen, n, st)
            if r[0] != ok:
                raise RuntimeError(f'no se pudo copiar entre la CPU y la GPU: {r[0]}')
        elif self.subir:
            self.d.copy_to_device(self.h, stream=self.flujo)
        else:
            self.d.copy_to_host(self.h, stream=self.flujo)


@cuda.jit(cache=True)
def k_barrer(t, ENS, GR):
    """Pone a cero las trazas que ya no cuentan en t (nucleo.barrer_trazas)."""
    i0 = cuda.grid(1)
    paso = cuda.gridsize(1)
    for i in range(i0, ENS.shape[0], paso):
        if ENS[i, 0] != F0 and ((t - int64(ENS[i, 1])) & nk.RELOJ_M) >= nk.EDAD_ENS:
            ENS[i, 0] = F0
    for i in range(i0, GR.shape[0], paso):
        if GR[i, 0] != F0 and ((t - int64(GR[i, 1])) & nk.RELOJ_M) >= nk.EDAD_GR:
            GR[i, 0] = F0


@cuda.jit(cache=True)
def k_pide(PIDE, GRAD):
    """Antes de crecer: nadie ha pedido sitio todavía (filas 0-1, cuántos; 2-3, el número más bajo) y cuánto tiene ya cada neurona (4-5)."""
    for i in range(cuda.grid(1), PIDE.shape[1], cuda.gridsize(1)):
        PIDE[0, i] = 0
        PIDE[1, i] = 0
        PIDE[2, i] = 2147483647
        PIDE[3, i] = 2147483647
        PIDE[4, i] = GRAD[0, i]
        PIDE[5, i] = GRAD[1, i]


class MotorGPU:
    """Estado de una `Red` en la tarjeta y los núcleos que lo hacen avanzar.

    La red de la CPU (`Red`) sigue existiendo: sus arrays pequeños (parámetros, tasas de los receptores,
    número de sinapsis por proyección, pop_cuenta) mandan y se suben en cada ciclo; los grandes viven en la
    tarjeta y su copia en la CPU solo se pone al día con `bajar`."""

    EF = dict(v=0, u=1, g_a=2, g_n=3, g_i=4, g_b=5, esc=6, ibias=7, tasa=8)
    EI = dict(pop_de=0, cuenta=1, cuenta_prev=2, muerta=3)
    GRAD = dict(grado_e=0, grado_i=1, marca=2)
    SUELTOS = ('hist', 'ens', 'gr', 'syn_tgt', 'syn_w', 'syn_e', 'syn_cnt', 'anillo', 'anillo_off', 'pop_cuenta')
    NOMBRES = tuple(EF) + tuple(EI) + tuple(GRAD) + SUELTOS
    CAMBIA = dict(
        ciclo={'v', 'u', 'g_a', 'g_n', 'g_i', 'g_b', 'hist', 'ens', 'cuenta', 'gr', 'syn_w', 'syn_e',
               'anillo', 'anillo_off'},
        homeostasis={'tasa', 'esc', 'ibias', 'cuenta_prev'},
        consolidar={'syn_w', 'syn_e'},
        estructura={'syn_tgt', 'syn_w', 'syn_e', 'syn_cnt', 'grado_e', 'grado_i', 'marca'},
    )

    def __init__(self, red, bloques=None, verbose=False):
        ok, motivo = disponible()
        if not ok:
            raise RuntimeError(f'no se puede usar la GPU: {motivo}')
        self.tarjeta = motivo
        self.red = r = red
        if (r.pop_modo[r.pr_dst] == nk.M_FUENTE).any():
            # la fase B no recoge entradas de las neuronas receptoras: se acumularían sin fin en ACU
            raise RuntimeError('el genoma tiene proyecciones hacia neuronas receptoras: el motor de la GPU no las admite')
        P, Q = r.n_pop, r.n_proy
        self.P, self.Q, self.nd = P, Q, r.n_din
        self.ngr = max(1, r.n_gr)
        self.G = max(1, r.n_pop_gr)
        self.flujo = st = cuda.stream()
        dev = cuda.get_current_device()
        self.n_sm = int(dev.MULTIPROCESSOR_COUNT)

        # ------------------------------------------------ anillo: un tramo por población
        # Sitio para toda la población en cada paso: en la corteza, una ráfaga sincrónica llega a un 30 % de
        # ella en 1 ms (medido a escala 1).  Las granulosas, muchas y de tasa muy baja, con sitio para 1/8: con
        # una entrada musgosa sincrónica llegan a un 3 % en 1 ms.
        n = r.pop_n.astype(np.int64)
        rcap = np.where(r.pop_modo == nk.M_EVENTOS, np.minimum(n, np.maximum(512, n // 8)), n).astype(np.int64)
        self.rcap = rcap
        self.rbase = np.zeros(P + 1, np.int64)
        self.rbase[1:] = np.cumsum(rcap)
        self.RC = int(self.rbase[-1])

        # ------------------------------------------------ constantes de poblaciones y proyecciones
        POBI = np.zeros((9, P + 1), np.int64)
        POBI[0] = r.pop_ini
        POBI[1, :P] = r.pop_n
        POBI[2, :P] = r.pop_modo
        POBI[3, :P] = r.pop_gidx
        POBI[4, :P] = r.pop_alto
        POBI[5, :P] = r.pop_cap_e
        POBI[6, :P] = r.pop_cap_i
        POBI[7] = self.rbase
        POBI[8, :P] = rcap
        (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret, pr_regla, pr_L,
         _gan, _eta, pr_wmax, pr_alfa) = r.PRO
        (pr_w0, pr_vigor, pr_sigma, pr_o0, pr_o1, pr_d0, pr_d1, pr_hebb, pr_unico,
         _obj, _nsin, pr_wpoda, pr_prec) = r.CRE
        nS = r.pop_n[pr_src].astype(np.float64)
        por_espiga = np.minimum(pr_K, r.pr_obj0 * (1.0 + r.pr_sobre) / np.maximum(nS, 1.0) + 1.0)
        lps = np.ones(Q, np.int64)
        while True:
            m = (lps < GS) & (lps < por_espiga)
            if not m.any():
                break
            lps[m] *= 2
        PROI = np.stack([pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret, pr_regla, pr_L,
                         pr_hebb, pr_unico, lps]).astype(np.int64)
        PROF = np.stack([pr_wmax, pr_alfa, pr_w0, pr_vigor, pr_wpoda, pr_prec]).astype(np.float32)
        PROD = np.stack([pr_sigma, pr_o0, pr_o1, pr_d0, pr_d1]).astype(np.float64)

        # ------------------------------------------------ tareas del reparto: las vías con más tráfico, en trozos
        # Cada tarea lleva las espigas r, r + trozos, r + 2·trozos... de una vía en un paso y, de cada espiga,
        # las sinapsis de su corte; las vías cuyas espigas tocan muchas sinapsis (fibras musgosas o Golgi sobre
        # las granulosas: miles) se parten en cortes para que no las recorra un solo grupo.
        tasa = np.array([np.mean(r.tasa_base[r.pop_ini[i]:r.pop_ini[i + 1]]) if r.pop_modo[i] == nk.M_FUENTE
                         else r.pp_obj[i] for i in range(P)], np.float64)
        cortes = np.clip(np.ceil(por_espiga / (lps * VUELTAS)), 1, MAX_TROZOS).astype(np.int64)
        carga = nS * np.maximum(tasa[pr_src], 0.5) * 1e-3 * por_espiga / cortes
        trozos = np.clip(np.ceil(carga / CARGA_TAREA), 1, MAX_TROZOS).astype(np.int64)
        visitas = np.where(pr_regla == nk.R_FIJA, 1, 2)
        filas = []
        for vis in (0, 1):
            sel = np.nonzero(visitas > vis)[0]
            nt = trozos[sel] * cortes[sel]
            p = np.repeat(sel, nt)
            i = np.arange(int(nt.sum())) - np.repeat(np.cumsum(nt) - nt, nt)
            nc = cortes[p]
            ret = pr_ret[p] + (pr_L[p] if vis else 0)
            filas.append(np.stack([p, np.full(p.size, vis), i // nc, trozos[p], i % nc, nc, pr_src[p], ret]))
        TAREA = np.concatenate(filas, axis=1)
        orden = np.lexsort((TAREA[4], TAREA[2], TAREA[0], TAREA[1]))      # entregas primero
        TAREA = np.ascontiguousarray(TAREA[:, orden]).astype(np.int32)
        self.n_tareas = TAREA.shape[1]
        self.n_entregas = int((TAREA[1] == 0).sum())
        LUT = np.concatenate([a.ravel() for a in r.LUT]).astype(np.float32)

        # ------------------------------------------------ memoria de la tarjeta
        d = cuda.to_device
        nd, ngr = self.nd, self.ngr
        self.d_POBI, self.d_PROI, self.d_PROF = d(POBI, st), d(PROI, st), d(PROF, st)
        self.d_PROD, self.d_TAREA, self.d_LUT = d(PROD, st), d(TAREA, st), d(LUT, st)
        self.d_LIS = cuda.device_array(max(1, self.n_tareas), np.int32, stream=st)
        self.d_EF = cuda.device_array((len(self.EF), nd), np.float32, stream=st)
        self.d_EI = cuda.device_array((len(self.EI), nd), np.int32, stream=st)
        self.d_HIST = cuda.device_array(r.hist.shape, np.uint64, stream=st)
        self.d_ENS = cuda.device_array(r.ens.shape, np.float32, stream=st)
        self.d_GR = d(np.zeros((ngr, 2), np.float32), st)
        self.d_ACU = d(np.zeros((5, nd), np.int32), st)
        self.d_ENT = d(np.zeros(ngr, np.int32), st)
        self.d_GRAD = cuda.device_array((3, r.N), np.int32, stream=st)
        self.d_PIDE = None                                # quién pide sitio al crecer (crecer)
        self.d_STGT = cuda.device_array(r.syn_tgt.shape, np.int32, stream=st)
        self.d_SW = cuda.device_array(r.syn_w.shape, np.float32, stream=st)
        self.d_SE = cuda.device_array(r.syn_e.shape, np.float32, stream=st)
        self.d_SCNT = cuda.device_array(r.syn_cnt.shape, np.uint16, stream=st)
        self.d_ANI = cuda.device_array((r.r_anillo, max(1, self.RC)), np.int32, stream=st)
        self.d_CNT = cuda.device_array((r.r_anillo, P), np.int32, stream=st)
        self.n_par = CAB + NPP * P + 2 * Q + self.G + max(1, r.n_fuente)
        self.h_PAR = cuda.pinned_array(self.n_par, np.float32)
        self.h_PAR[:] = 0.0
        self.d_PAR = d(self.h_PAR, st)
        self.h_PARQ = cuda.pinned_array((3, Q), np.float32)
        self.d_PARQ = d(np.zeros((3, Q), np.float32), st)
        self.d_SE2 = d(np.zeros(1, np.float32), st)      # la traza de la segunda etapa (activar_marca)
        self.d_CONS = d(np.ones(nd, np.float32), st)     # la consigna de cada neurona (activar_consigna)
        self.dec1 = 0.0
        self.d_LDA = d(r.lista_da.astype(np.int64) if r.lista_da.size else np.zeros(1, np.int64), st)
        dpos = np.zeros(r.lista_da.size + 1, np.int64)
        dpos[1:] = np.cumsum(r.pop_n[pr_src[r.lista_da]])
        self.d_DPOS = d(dpos, st)
        self.h_NS = cuda.pinned_array((3, Q), np.int64)
        self.d_NS = d(np.zeros((3, Q), np.int64), st)
        self.d_SUMA = cuda.device_array(Q, np.float64, stream=st)
        self.d_CUE = cuda.device_array(Q, np.int64, stream=st)
        self.al_dia = set()                       # nombres cuya copia en la CPU está al día
        self.n_raf = 1                            # ensayo de la memoria (Cerebro.activar_memoria): apagado
        self.s_ld = -1.0                          # signo de la coincidencia inversa en la traza de premio
        self.lento = 0
        self.d_SL = d(np.zeros(1, np.float32), st)
        self._bloques_pedidos = bloques
        self._vig = np.zeros(0, np.int64)
        self._desb = 0
        self.subir()
        self.lista = True                         # lista de tareas activas (ver UMBRAL_LISTA)
        self.lista_auto = True                    # False: se queda como esté self.lista (para pruebas)
        self._sin_lista = 0
        self._vigilancia(self._vig)               # crea TRAB y SAL y prepara el lanzamiento
        self.bloques_aux = self.n_sm * 8
        if verbose:
            print(self.resumen(), flush=True)

    # ------------------------------------------------------------------ lanzamiento del ciclo
    def _vigilancia(self, idx):
        """(Re)crea el área de trabajo y la de salida para vigilar las neuronas `idx` y prepara el lanzamiento."""
        r, P = self.red, self.P
        W = len(idx)
        TRAB = np.zeros(T0 + W, np.int64)
        TRAB[:11] = (r.semilla, r.n_fuente, r.n_din, r.n_pop_din, self.G, r.n_gr, W, P, self.Q, self.n_entregas,
                     int(self.lista))
        self._semilla = int(r.semilla)
        TRAB[T0:] = idx
        prev = self.h_SAL[P] if hasattr(self, 'h_SAL') else 0
        self.h_SAL = cuda.pinned_array(P + 4 + W, np.int64)
        self.h_SAL[:] = 0
        self.h_SAL[:P] = r.pop_cuenta
        self.h_SAL[P] = prev
        if W:
            self.bajar(('cuenta',))
            self.h_SAL[P + 4:] = r.cuenta[idx]
        self.d_TRAB = cuda.to_device(TRAB, self.flujo)
        self.d_SAL = cuda.to_device(self.h_SAL, self.flujo)
        self._vig = np.asarray(idx, np.int64)
        args = (self.d_POBI, self.d_PROI, self.d_PROF, self.d_TAREA, self.d_LIS, self.d_PAR, self.d_LUT, self.d_EF,
                self.d_EI, self.d_HIST, self.d_ENS, self.d_GR, self.d_ACU, self.d_ENT, self.d_STGT, self.d_SW,
                self.d_SE, self.d_SCNT,
                self.d_ANI, self.d_CNT, self.d_TRAB, self.d_SAL)
        kd = k_ciclo.compile(tuple(k_ciclo.typeof_pyval(a) for a in args))   # o lo lee de la caché
        maximo = int(kd.max_cooperative_grid_blocks(BLOQUE))
        if maximo < 1:
            raise RuntimeError('la tarjeta no admite este núcleo cooperativo')
        pedidos = self._bloques_pedidos
        self.bloques = maximo if pedidos is None else int(min(maximo, pedidos))
        self.bloques_max = maximo
        self.flujo.synchronize()
        self._lanzar = _Lanzador(k_ciclo, kd, args, self.bloques, BLOQUE, self.flujo)
        self._subir_PAR = _Copia(self.h_PAR, self.d_PAR, self.flujo, True)
        self._bajar_SAL = _Copia(self.h_SAL, self.d_SAL, self.flujo, False)

    def fijar_lista(self, lista):
        """Usar (True) o no la lista de tareas activas en los ciclos siguientes.  No cambia el resultado."""
        self.lista = bool(lista)
        self._sin_lista = 0
        self.d_TRAB[10:11].copy_to_device(np.array([int(self.lista)], np.int64), stream=self.flujo)

    def vigilar(self, idx):
        """Neuronas cuya cuenta de espigas se baja en cada ciclo (las de los nervios de salida)."""
        self._vigilancia(np.asarray(idx, np.int64))

    def cuentas(self, idx):
        """Espigas acumuladas por las neuronas `idx` (rápido si son las vigiladas)."""
        idx = np.asarray(idx)
        if idx.shape == self._vig.shape and (idx is self._vig or np.array_equal(idx, self._vig)):
            return self.h_SAL[self.P + 4:].astype(np.int32)
        self.bajar(('cuenta',))
        return self.red.cuenta[idx]

    def _empaquetar(self, t, npasos, ruido_f, gr_theta, adulto):
        r, h, P, Q = self.red, self.h_PAR, self.P, self.Q
        t = int(t)
        h[0] = t >> 20
        h[1] = t & 0xFFFFF
        h[2] = ruido_f
        h[3] = gr_theta
        h[4] = npasos
        h[5] = self.n_raf
        h[6] = self.s_ld
        o = CAB
        for nombre in FILAS_PP:
            if nombre == 'pp_hf' and not adulto:
                nombre = 'pp_hf1'
            h[o:o + P] = getattr(r, nombre)
            o += P
        h[o:o + Q] = r.pr_gan
        h[o + Q:o + 2 * Q] = r.pr_eta
        o += 2 * Q
        h[o:o + self.G] = r.gr_esc
        o += self.G
        h[o:o + r.tasa_ent.size] = r.tasa_ent

    def ciclo(self, t, npasos, ruido_f, gr_theta, adulto):
        """Avanza npasos ms desde t.  Devuelve cuántos pasos saturaron el anillo."""
        self._empaquetar(t, npasos, ruido_f, gr_theta, adulto)
        if int(self.red.semilla) != self._semilla:     # p. ej. otra realización del ruido (experimentos/comun.py)
            self._semilla = int(self.red.semilla)
            self.d_TRAB[0:1].copy_to_device(np.array([self._semilla], np.int64), stream=self.flujo)
        self._subir_PAR()
        self._lanzar()
        self._bajar_SAL()
        self.flujo.synchronize()
        self.al_dia -= self.CAMBIA['ciclo']
        if self.lista_auto and npasos > 0:
            if self.lista:
                if self.h_SAL[self.P + 1] > UMBRAL_LISTA * npasos * self.n_tareas:
                    self.fijar_lista(False)
            else:
                self._sin_lista += 1
                if self._sin_lista >= SONDEO_LISTA:
                    self.fijar_lista(True)                 # el ciclo siguiente vuelve a medir
        P = self.P
        self.red.pop_cuenta[:] = self.h_SAL[:P]
        d = int(self.h_SAL[P]) - self._desb
        self._desb = int(self.h_SAL[P])
        return d

    # ------------------------------------------------------------------ cada cierto tiempo
    def consolidar(self):
        r = self.red
        if not r.lista_da.size:
            return
        self.h_PARQ[0] = r.pr_fda
        self.h_PARQ[1] = r.pr_dece
        self.h_PARQ[2] = r.pr_puerta
        self.d_PARQ.copy_to_device(self.h_PARQ, stream=self.flujo)
        k_consolidar[self.bloques_aux, BLOQUE, self.flujo](self.d_LDA, self.d_DPOS, self.d_PROI, self.d_PROF,
                                                            self.d_PARQ, self.d_SW, self.d_SE, self.d_SCNT,
                                                            self.d_SE2, np.float32(self.dec1))
        self.al_dia -= self.CAMBIA['consolidar']

    def homeostasis(self, T_ms, alfa, eta_e, eta_i, f_sube=1.0, f_baja=1.0):
        """Usa pp_obj, pp_hmodo y pp_hf (o pp_hf1) tal como se subieron en el último ciclo."""
        k_homeostasis[self.bloques_aux, BLOQUE, self.flujo](float(T_ms), float(alfa), float(eta_e), float(eta_i),
                                                             float(f_sube), float(f_baja),
                                                             self.d_PAR, self.d_EF, self.d_EI, self.d_TRAB,
                                                             self.d_CONS)
        self.al_dia -= self.CAMBIA['homeostasis']

    def activar_consigna(self, cons, previa, z):
        """La consigna aprendida (Cerebro.activar_memoria, consigna): su valor, la cuenta de espigas de la última
        vez que se miró y las dos trazas de cada neurona."""
        st = self.flujo
        self.d_CONS = cuda.to_device(np.ascontiguousarray(cons, np.float32), st)
        self.d_CPREV = cuda.to_device(np.ascontiguousarray(previa, np.int32), st)
        self.d_Z = cuda.to_device(np.ascontiguousarray(z, np.float32), st)
        self.h_PPF = np.zeros((2, self.red.n_pop), np.float32)
        self.d_PPF = cuda.to_device(self.h_PPF, st)
        st.synchronize()

    def consigna(self, T_ms, dec1, dec2, pp_f, pp_puerta):
        self.h_PPF[0] = pp_f
        self.h_PPF[1] = pp_puerta
        self.d_PPF.copy_to_device(self.h_PPF, stream=self.flujo)
        k_consigna[self.bloques_aux, BLOQUE, self.flujo](float(T_ms), np.float32(dec1), np.float32(dec2), self.d_PPF,
                                                          self.d_EF, self.d_EI, self.d_TRAB, self.d_CPREV, self.d_Z,
                                                          self.d_CONS)

    def subir_consigna(self, cons):
        self.d_CONS.copy_to_device(np.ascontiguousarray(cons, np.float32), stream=self.flujo)

    def bajar_consigna(self, destino):
        self.d_CONS.copy_to_host(destino, stream=self.flujo)
        self.flujo.synchronize()

    def bajar_trazas_consigna(self, previa, z):
        self.d_CPREV.copy_to_host(previa, stream=self.flujo)
        self.d_Z.copy_to_host(z, stream=self.flujo)
        self.flujo.synchronize()

    def _nsin(self, kernel, *args):
        r = self.red
        self.h_NS[0] = r.pr_nsin
        self.h_NS[1] = r.pr_obj
        self.h_NS[2] = 0
        self.d_NS.copy_to_device(self.h_NS, stream=self.flujo)
        kernel[self.bloques_aux, BLOQUE, self.flujo](*args)
        self.d_NS.copy_to_host(self.h_NS, stream=self.flujo)
        self.flujo.synchronize()
        r.pr_nsin += self.h_NS[2]
        self.al_dia -= self.CAMBIA['estructura']

    def barrer(self, t):
        """Pone a cero las trazas que ya no cuentan en t (nucleo.barrer_trazas)."""
        k_barrer[self.bloques_aux, BLOQUE, self.flujo](int(t), self.d_ENS, self.d_GR)
        self.flujo.synchronize()
        self.al_dia -= {'ens', 'gr'}

    def crecer(self, t, semilla, t_act, p_base):
        if self.d_PIDE is None:
            self.d_PIDE = cuda.device_array((6, self.red.N), np.int32, stream=self.flujo)
        k_pide[self.bloques_aux, BLOQUE, self.flujo](self.d_PIDE, self.d_GRAD)
        for pasada in (0, 1):
            self._nsin(k_crecer, int(t), int(semilla), int(t_act), float(p_base), self.d_POBI, self.d_PROI,
                       self.d_PROF, self.d_PROD, self.d_NS, self.d_HIST, self.d_GRAD, self.d_STGT, self.d_SW,
                       self.d_SE, self.d_SCNT, self.d_SL, self.lento, self.d_PIDE, pasada)

    def podar(self, t, semilla, f_azar, k_estable):
        self._nsin(k_podar, int(t), int(semilla), float(f_azar), float(k_estable), self.d_POBI, self.d_PROI,
                   self.d_PROF, self.d_NS, self.d_GRAD, self.d_STGT, self.d_SW, self.d_SE, self.d_SCNT,
                   self.d_SL, self.lento)

    # ------------------------------------------------------------------ ensayo de la memoria
    def activar_memoria(self, n_raf, lista, syn_l):
        """Enciende el filtro de ráfaga y el peso lento (Cerebro.activar_memoria)."""
        r, st = self.red, self.flujo
        self.n_raf = int(n_raf)
        self.lento = 1
        if self.d_SL.size == syn_l.size:         # al volver a cargar: el mismo sitio, sin pedir otro tanto de memoria
            self.d_SL.copy_to_device(np.ascontiguousarray(syn_l, np.float32), stream=st)
        else:
            self.d_SL = cuda.to_device(np.ascontiguousarray(syn_l, np.float32), st)
        self.d_LPL = cuda.to_device(lista.astype(np.int64), st)
        dpos = np.zeros(lista.size + 1, np.int64)
        dpos[1:] = np.cumsum(r.pop_n[r.pr_src[lista]])
        self.d_DPL = cuda.to_device(dpos, st)
        self.d_KC = cuda.to_device(np.zeros(self.Q, np.float32), st)
        self.d_KV = cuda.to_device(np.zeros(self.Q, np.float32), st)
        st.synchronize()

    def subir_umbral(self):
        """Sube pr_alfa: el umbral de la coincidencia sin signo de la regla de premio (Cerebro.activar_memoria)."""
        self.d_PROF[1].copy_to_device(np.ascontiguousarray(self.red.PRO[13], np.float32), stream=self.flujo)

    def activar_marca(self, dec1):
        """Traza de premio en dos etapas (Cerebro.activar_memoria, marca_s)."""
        self.dec1 = float(dec1)
        self.d_SE2 = cuda.to_device(np.zeros(self.red.syn_e.shape, np.float32), self.flujo)
        self.flujo.synchronize()

    def asentar(self, pr_kv, pr_kc):
        self.d_KC.copy_to_device(np.ascontiguousarray(pr_kc, np.float32), stream=self.flujo)
        self.d_KV.copy_to_device(np.ascontiguousarray(pr_kv, np.float32), stream=self.flujo)
        k_asentar[self.bloques_aux, BLOQUE, self.flujo](self.d_LPL, self.d_DPL, self.d_PROI, self.d_KC,
                                                         self.d_KV, self.d_SW, self.d_SL, self.d_SCNT)
        self.al_dia -= {'syn_w'}

    def bajar_lento(self, destino):
        self.d_SL.copy_to_host(destino, stream=self.flujo)
        self.flujo.synchronize()

    def subir_lento(self, origen):
        self.d_SL.copy_to_device(np.ascontiguousarray(origen, np.float32), stream=self.flujo)
        self.flujo.synchronize()

    def pesos(self):
        """(suma de pesos, número de sinapsis) por proyección, como nucleo.estadistica_pesos."""
        self.d_SUMA.copy_to_device(np.zeros(self.Q), stream=self.flujo)
        self.d_CUE.copy_to_device(np.zeros(self.Q, np.int64), stream=self.flujo)
        k_pesos[self.bloques_aux, BLOQUE, self.flujo](self.d_POBI, self.d_PROI, self.d_SW, self.d_SCNT,
                                                       self.d_SUMA, self.d_CUE)
        suma = self.d_SUMA.copy_to_host(stream=self.flujo)
        cuenta = self.d_CUE.copy_to_host(stream=self.flujo)
        self.flujo.synchronize()
        return suma, cuenta

    # ------------------------------------------------------------------ copias entre la CPU y la tarjeta
    def _pedidos(self, nombres):
        nombres = self.NOMBRES if nombres is None else tuple(nombres)
        malos = [n for n in nombres if n not in self.NOMBRES]
        if malos:
            raise KeyError(f'la tarjeta no guarda {malos}')
        return nombres

    def manda_la_cpu(self):
        """La copia de la CPU es la buena en todo (acaba de leerse un estado de disco): `bajar` ya no la pisa con lo
        que queda en la tarjeta del cerebro anterior.  Hay que subirla después (`subir`)."""
        self.al_dia = set(self.NOMBRES)

    def subir(self, nombres=None):
        """Copia a la tarjeta los arrays de la red de la CPU con esos nombres (todos si None)."""
        r, st = self.red, self.flujo
        nombres = self._pedidos(nombres)
        for pack, filas, dest in ((self.EF, self.d_EF, np.float32), (self.EI, self.d_EI, np.int32),
                                  (self.GRAD, self.d_GRAD, np.int32)):
            pedidos = [n for n in nombres if n in pack]
            if len(pedidos) == len(pack):
                filas.copy_to_device(np.stack([getattr(r, n).astype(dest, copy=False) for n in pack]), stream=st)
            else:
                for n in pedidos:
                    filas[pack[n]].copy_to_device(np.ascontiguousarray(getattr(r, n), dest), stream=st)
        directos = dict(hist=self.d_HIST, ens=self.d_ENS, syn_tgt=self.d_STGT, syn_w=self.d_SW,
                        syn_e=self.d_SE, syn_cnt=self.d_SCNT)
        for n in nombres:
            if n in directos:
                directos[n].copy_to_device(getattr(r, n), stream=st)
        if 'gr' in nombres:
            self.d_GR.copy_to_device(np.ascontiguousarray(r.gr, np.float32), stream=st)
        if 'anillo' in nombres or 'anillo_off' in nombres:
            self._anillo_a_tarjeta()
        if 'pop_cuenta' in nombres and hasattr(self, 'h_SAL'):
            self.h_SAL[:self.P] = r.pop_cuenta
            self.d_SAL[:self.P].copy_to_device(np.ascontiguousarray(r.pop_cuenta, np.int64), stream=st)
        if 'cuenta' in nombres and hasattr(self, 'h_SAL') and self._vig.size:     # las de las neuronas vigiladas
            self.h_SAL[self.P + 4:] = r.cuenta[self._vig]
            self.d_SAL[self.P + 4:].copy_to_device(np.ascontiguousarray(r.cuenta[self._vig], np.int64), stream=st)
        st.synchronize()
        self.al_dia |= set(nombres)

    def subir_tramos(self, nombre, tramos):
        """Copia a la tarjeta solo esos tramos [(desde, hasta)] de un array por neurona (en coma flotante)."""
        fila, v = self.d_EF[self.EF[nombre]], getattr(self.red, nombre)
        for a, b in tramos:
            fila[a:b].copy_to_device(np.ascontiguousarray(v[a:b], np.float32), stream=self.flujo)
        self.flujo.synchronize()

    def bajar(self, nombres=None):
        """Pone al día en la CPU los arrays con esos nombres (todos si None); los que ya lo están no se copian."""
        r, st = self.red, self.flujo
        nombres = [n for n in self._pedidos(nombres) if n not in self.al_dia]
        if not nombres:
            return
        for pack, filas in ((self.EF, self.d_EF), (self.EI, self.d_EI), (self.GRAD, self.d_GRAD)):
            pedidos = [n for n in nombres if n in pack]
            if len(pedidos) > 2:
                todo = filas.copy_to_host(stream=st)
                st.synchronize()
                for n in pedidos:
                    getattr(r, n)[...] = todo[pack[n]]
            else:
                for n in pedidos:
                    fila = filas[pack[n]].copy_to_host(stream=st)
                    st.synchronize()
                    getattr(r, n)[...] = fila
        directos = dict(hist=self.d_HIST, ens=self.d_ENS, syn_tgt=self.d_STGT, syn_w=self.d_SW,
                        syn_e=self.d_SE, syn_cnt=self.d_SCNT)
        for n in nombres:
            if n in directos:
                directos[n].copy_to_host(getattr(r, n), stream=st)
        if 'gr' in nombres:
            self.d_GR.copy_to_host(r.gr, stream=st)
        st.synchronize()
        if 'anillo' in nombres or 'anillo_off' in nombres:
            self._anillo_a_cpu()
            nombres += ['anillo', 'anillo_off']
        self.al_dia |= set(nombres)

    def bajar_cuentas(self, tramos):
        """Pone al día en la CPU solo la cuenta de espigas de las neuronas de esos tramos [(desde, hasta)]."""
        if 'cuenta' in self.al_dia:
            return
        fila = self.d_EI[self.EI['cuenta']]
        trozos = [fila[a:b].copy_to_host(stream=self.flujo) for a, b in tramos]
        self.flujo.synchronize()
        for (a, b), x in zip(tramos, trozos):
            self.red.cuenta[a:b] = x

    def _anillo_a_tarjeta(self):
        r, P = self.red, self.P
        A = np.zeros((r.r_anillo, max(1, self.RC)), np.int32)
        C = np.zeros((r.r_anillo, P), np.int32)
        for sl in range(r.r_anillo):
            off = r.anillo_off[sl].astype(np.int64)
            cnt = np.minimum(np.diff(off), self.rcap)
            C[sl] = cnt
            tot = int(cnt.sum())
            if tot:
                pob = np.repeat(np.arange(P), cnt)
                k = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
                A[sl, self.rbase[pob] + k] = r.anillo[sl, off[pob] + k]
        self.d_ANI.copy_to_device(A, stream=self.flujo)
        self.d_CNT.copy_to_device(C, stream=self.flujo)

    def _anillo_a_cpu(self, slots=None):
        """Pasa el anillo de la tarjeta (un tramo por población) al formato de la CPU (todas seguidas)."""
        r, P = self.red, self.P
        C = self.d_CNT.copy_to_host(stream=self.flujo)
        slots = range(r.r_anillo) if slots is None else slots
        filas = {sl: self.d_ANI[sl].copy_to_host(stream=self.flujo) for sl in slots}
        self.flujo.synchronize()
        cap = r.anillo.shape[1]
        for sl in slots:
            cnt = np.minimum(C[sl].astype(np.int64), self.rcap)
            fin = np.minimum(np.cumsum(cnt), cap)
            ini = np.concatenate([[0], fin[:-1]])
            cnt = fin - ini
            tot = int(fin[-1]) if P else 0
            if tot:
                pob = np.repeat(np.arange(P), cnt)
                k = np.arange(tot) - np.repeat(ini, cnt)
                r.anillo[sl, :tot] = filas[sl][self.rbase[pob] + k]
            r.anillo_off[sl, 0] = 0
            r.anillo_off[sl, 1:] = fin

    def anillo_reciente(self, slots):
        """Pone al día en la CPU solo esas ranuras del anillo (para el raster)."""
        if 'anillo' not in self.al_dia:
            self._anillo_a_cpu(list(slots))

    # ------------------------------------------------------------------ informe
    def memoria_mb(self):
        total = 0
        for v in self.__dict__.values():
            if hasattr(v, 'alloc_size'):
                total += v.alloc_size
        return total / 2 ** 20

    def resumen(self):
        libre, tot = cuda.current_context().get_memory_info()
        return (f'GPU {self.tarjeta}: {self.memoria_mb():.0f} MB de la red, {libre / 2 ** 30:.1f} de '
                f'{tot / 2 ** 30:.1f} GB libres | {self.bloques} bloques de {BLOQUE} hilos (máx. {self.bloques_max}) | '
                f'{self.n_tareas} tareas de reparto')
