# -*- coding: utf-8 -*-
"""
Construye los arrays de la red a partir del genoma.

La red nace SIN sinapsis: aquí solo se reserva la capacidad de cada neurona de
origen en cada proyección permitida.  El orden global de índices es
[ fuentes (entradas) | neuronas dinámicas | células granulosas por eventos ].
"""
import math
import os
import time

import numba
import numpy as np

from . import nucleo as nk
from .genoma import construir_genoma
from .genoma.base import TIPOS

CANAL = {'exc': nk.C_EXC, 'inh': nk.C_INH, 'inh_lenta': nk.C_INH_LENTA,
         'nmda': nk.C_NMDA, 'trepadora': nk.C_TREPADORA, 'contraria': nk.C_CONTRARIA}
MODO = {'dinamica': nk.M_DIN, 'fuente': nk.M_FUENTE, 'eventos': nk.M_EVENTOS}
VEL_MM_MS = 6.0          # velocidad de conducción efectiva para los retardos
RUIDO_P = 0.2            # probabilidad por ms de un evento de fondo (200 Hz)
RUIDO_W = 0.03           # conductancia de cada evento de fondo
VENTANA_INH = 0.032      # s, integral de la ventana de coincidencia de la regla inhibitoria
ALFA_CB = 0.05           # potenciación basal de la sinapsis paralela-Purkinje
GR_THETA = 1.0           # umbral de la célula granulosa
PREC_AZAR = 0.002        # recambio al azar de una sinapsis plástica en cada poda (1 s) durante el desarrollo;
                         # en las inhibitorias, la mitad.  El del adulto lo fija Cerebro._recambio
# Escalas globales (ajustadas a escala reducida; ver docs/ARQUITECTURA.md)
AJUSTE = dict(
    g_exc=0.5,           # pesos excitadores sobre neuronas dinámicas
    g_inh=1.0,           # pesos inhibidores rápidos (GABA_A)
    g_inh_lenta=1.0,     # pesos inhibidores lentos (GABA_B)
)


def tasa_activa(base):
    """Tasa (Hz) que usa `Cerebro.estimular` por omisión para un receptor de tasa basal `base`."""
    return min(80.0, max(4.0 * base, 25.0))


def _divisor_cercano(m):
    """Divisor de m más próximo a sqrt(m) (0 si no hay uno razonable)."""
    r = int(math.sqrt(m))
    for h in range(r, 0, -1):
        if m % h == 0:
            return h if h * 3 >= r else 0
    return 0


def _geometria(p, escala):
    """Devuelve (n, alto, [(grupo, ini, fin)]) de una población a la escala dada."""
    if p.grupos:
        g = len(p.grupos)
        # 'm_min' (extra): neuronas mínimas por grupo; sin él, 2 (n_min no cuenta en las poblaciones con grupos)
        m = max(2, int(p.extra.get('m_min', 0)), int(round(p.n / g * escala)))
        if p.forma == 'columna':
            alto = m
        elif p.forma == 'linea':
            alto = 1
        else:
            alto = _divisor_cercano(m)
            if not alto:
                alto = max(1, int(round(math.sqrt(m))))
                m = alto * max(1, int(round(m / alto)))
        grupos = [(nom, i * m, (i + 1) * m) for i, nom in enumerate(p.grupos)]
        return g * m, alto, grupos
    n = max(p.n_min, int(round(p.n * escala)))
    alto = 1 if p.forma in ('linea', 'columna') else max(1, int(round(math.sqrt(n))))
    return n, alto, []


def disposicion(G, escala):
    """Orden global de las poblaciones y de sus neuronas a una escala dada:
    (poblaciones, nº de neuronas, alto de la lámina, grupos, índice inicial)."""
    orden = {'fuente': 0, 'dinamica': 1, 'eventos': 2}
    pobs = sorted(G.pobs.values(), key=lambda p: orden[p.modo])   # orden estable
    P = len(pobs)
    pop_n = np.zeros(P, np.int64)
    pop_alto = np.zeros(P, np.int32)
    grupos = {}
    for i, p in enumerate(pobs):
        pop_n[i], pop_alto[i], gr = _geometria(p, escala)
        if gr:
            grupos[p.nombre] = gr
    pop_ini = np.zeros(P + 1, np.int64)
    pop_ini[1:] = np.cumsum(pop_n)
    return pobs, pop_n, pop_alto, grupos, pop_ini


class Red:
    def __init__(self, genoma=None, escala=1.0, semilla=1, hilos=None, verbose=True):
        t0 = time.time()
        self.genoma = G = genoma or construir_genoma()
        self.escala = float(escala)
        self.semilla = int(semilla)
        self.hilos = int(hilos or numba.get_num_threads())
        rng = np.random.default_rng(semilla)

        # ------------------------------------------------------------ poblaciones
        pobs, pop_n, pop_alto, self.grupos, pop_ini = disposicion(G, escala)
        P = len(pobs)
        self.pobs = pobs
        self.nombres = [p.nombre for p in pobs]
        self.idx = {p.nombre: i for i, p in enumerate(pobs)}
        modos = np.array([MODO[p.modo] for p in pobs], np.int32)
        self.n_fuente = int(pop_n[modos == nk.M_FUENTE].sum())
        self.n_din = int(pop_n[modos != nk.M_EVENTOS].sum())
        self.n_gr = int(pop_n[modos == nk.M_EVENTOS].sum())
        self.N = self.n_din + self.n_gr
        self.n_pop = P
        self.n_pop_din = int((modos != nk.M_EVENTOS).sum())
        self.n_pop_gr = P - self.n_pop_din
        pop_gidx = np.full(P, -1, np.int32)
        pop_gidx[self.n_pop_din:] = np.arange(self.n_pop_gr)
        self.pop_n, self.pop_ini, self.pop_modo = pop_n, pop_ini, modos
        self.pop_alto, self.pop_gidx = pop_alto, pop_gidx

        tipos = [TIPOS[p.tipo] for p in pobs]
        f32 = np.float32
        self.pp_a = np.array([t.abcd[0] for t in tipos], f32)
        self.pp_b = np.array([t.abcd[1] for t in tipos], f32)
        self.pp_c = np.array([t.abcd[2] for t in tipos], f32)
        self.pp_d = np.array([t.abcd[3] for t in tipos], f32)
        self.kn0 = np.array([t.nmda / nk.TAU_N for t in tipos], f32)
        self.pp_kn = self.kn0.copy()
        self.pp_rp = np.full(P, RUIDO_P, f32)
        self.pp_rw = np.array([RUIDO_W * t.ruido for t in tipos], f32)
        self.pp_imod = np.zeros(P, f32)
        self.pp_gan = np.ones(P, f32)
        self.pp_ginh = np.ones(P, f32)
        self.pp_obj = np.array([p.tasa if p.tasa is not None else t.tasa
                                for p, t in zip(pobs, tipos)], f32)
        self.pp_hmodo = np.array([1 if t.homeo == 'intrinseca' else 0 for t in tipos], np.int32)
        self.pp_hf = np.array([p.homeostasis for p in pobs], f32)      # solo actúa en la fase adulta
        # 'innata' (extra): circuito que nace con sus valores; tampoco lo ajusta la homeostasis del desarrollo
        self.pp_hf1 = np.array([0.0 if p.extra.get('innata') else 1.0 for p in pobs], f32)
        self.pp_iext = np.zeros(P, f32)
        self.pop_mni = np.array([p.mni for p in pobs], np.float32)

        # ------------------------------------------------------------ neuronas
        nd = self.n_din
        self.pop_de = np.zeros(nd, np.int16)
        self.v = np.zeros(nd, f32)
        self.u = np.zeros(nd, f32)
        self.ibias = np.zeros(nd, f32)
        for i in range(self.n_pop_din):
            a, b = pop_ini[i], pop_ini[i + 1]
            self.pop_de[a:b] = i
            if modos[i] == nk.M_DIN:
                self.v[a:b] = -70.0 + 10.0 * rng.random(b - a)
                self.u[a:b] = self.pp_b[i] * self.v[a:b]
                self.ibias[a:b] = tipos[i].sesgo + 0.3 * rng.standard_normal(b - a)
        self.g_a = np.zeros(nd, f32)
        self.g_n = np.zeros(nd, f32)
        self.g_i = np.zeros(nd, f32)
        self.g_b = np.zeros(nd, f32)
        self.esc = np.ones(nd, f32)
        self.hist = np.zeros((nd, 2), np.uint64)
        self.ens = np.zeros((nd, 2), f32)
        self.cuenta = np.zeros(nd, np.int32)
        self.cuenta_prev = np.zeros(nd, np.int32)
        self.tasa = np.zeros(nd, f32)
        self.muerta = np.zeros(nd, np.uint8)
        self.tasa_ent = np.zeros(max(1, self.n_fuente), f32)
        self.tasa_base = np.zeros(max(1, self.n_fuente), f32)
        for i in range(P):
            if modos[i] == nk.M_FUENTE:
                self.tasa_base[pop_ini[i]:pop_ini[i + 1]] = pobs[i].extra.get('tasa_base', 2.0)
        self.tasa_base0 = self.tasa_base.copy()            # la del genoma (una lesión de receptores cambia la otra)
        self.tasa_ent[:] = self.tasa_base
        self.grado_e = np.zeros(self.N, np.int32)
        self.grado_i = np.zeros(self.N, np.int32)
        self.marca = np.zeros(self.N, np.uint8)
        self.gr = np.zeros((max(1, self.n_gr), 2), f32)
        self.reloj_guardado = nk.RELOJ     # formato de la hora de las trazas (ajustar_reloj_trazas)
        self.gr_esc = np.ones(max(1, self.n_pop_gr), f32)

        # ------------------------------------------------------------ proyecciones
        proys = [pr for pr in G.proys]
        Q = len(proys)
        self.proys = proys
        i32, i64, f64 = np.int32, np.int64, np.float64
        pr_src = np.array([self.idx[pr.origen] for pr in proys], i32)
        pr_dst = np.array([self.idx[pr.destino] for pr in proys], i32)
        pr_K = np.zeros(Q, i32)
        pr_off = np.zeros(Q, i64)
        pr_coff = np.zeros(Q, i64)
        pr_eoff = np.full(Q, -1, i64)
        pr_canal = np.array([CANAL[pr.canal] for pr in proys], i32)
        pr_ret = np.zeros(Q, i32)
        pr_regla = np.zeros(Q, i32)
        pr_L = np.full(Q, nk.L_STDP, i32)
        pr_gan = np.ones(Q, f32)
        pr_eta0 = np.array([pr.eta for pr in proys], f32)
        pr_wmax = np.array([pr.w for pr in proys], f32)
        pr_alfa = np.zeros(Q, f32)
        pr_w0 = np.array([pr.w0 for pr in proys], f32)
        pr_vigor = np.array([pr.vigor for pr in proys], f32)
        pr_sigma = np.array([pr.sigma for pr in proys], f64)
        pr_o0 = np.array([pr.o[0] for pr in proys], f64)
        pr_o1 = np.array([pr.o[1] for pr in proys], f64)
        pr_d0 = np.array([pr.d[0] for pr in proys], f64)
        pr_d1 = np.array([pr.d[1] for pr in proys], f64)
        pr_hebb = np.array([1 if pr.hebb else 0 for pr in proys], np.uint8)
        pr_unico = np.array([1 if pr.unico else 0 for pr in proys], np.uint8)
        pr_sobre = np.array([pr.sobre for pr in proys], f64)
        pr_obj0 = np.zeros(Q, f64)
        pr_wpoda = np.zeros(Q, f32)
        pr_prec = np.zeros(Q, f32)
        carga = np.zeros(Q, f64)
        cap_e = np.zeros(P, f64)
        cap_i = np.zeros(P, f64)
        off = coff = eoff = 0
        self.subintervalos_ajustados = 0
        for q, pr in enumerate(proys):
            S, T = pr_src[q], pr_dst[q]
            nS, nT = int(pop_n[S]), int(pop_n[T])
            WS = int(math.ceil(nS / float(pop_alto[S])))
            if not any(pr.o[0] <= (x + 0.5) / WS < pr.o[1] for x in range(WS)):
                x = min(WS - 1, int(0.5 * (pr.o[0] + pr.o[1]) * WS))
                pr_o0[q], pr_o1[q] = x / WS, (x + 1.0) / WS
                self.subintervalos_ajustados += 1
            fo = pr_o1[q] - pr_o0[q]
            fd = pr.d[1] - pr.d[0]
            # con pocas neuronas de origen al alcance se admiten contactos múltiples
            alcance = 1.0 if pr.sigma >= 1.0 else min(1.0, 4.9 * pr.sigma)
            if nS * fo * alcance ** (2 if pop_alto[S] > 1 else 1) < 3.0 * pr.k:
                pr_unico[q] |= 2
            obj = pr.k * nT * fd
            pr_obj0[q] = obj
            K = int(math.ceil(obj * (1.0 + pr.sobre) / max(1.0, nS * fo)))
            K = max(1, min(K, 65535))
            pr_K[q] = K
            pr_off[q] = off
            pr_coff[q] = coff
            off += nS * K
            coff += nS
            td = TIPOS[pobs[T].tipo]
            if modos[T] == nk.M_DIN:
                g = {'exc': AJUSTE['g_exc'], 'nmda': AJUSTE['g_exc'], 'inh': AJUSTE['g_inh'],
                     'inh_lenta': AJUSTE['g_inh_lenta'], 'trepadora': 1.0, 'contraria': 1.0}[pr.canal]
                pr_wmax[q] *= g
                pr_w0[q] *= g
            if pr.regla == 'da':
                pr_regla[q] = nk.R_DA_D2 if td.nombre == 'MSN_D2' else nk.R_DA_D1
                pr_eoff[q] = eoff
                eoff += nS * K
            else:
                pr_regla[q] = {'fija': nk.R_FIJA, 'stdp': nk.R_STDP, 'cerebelo': nk.R_CEREBELO,
                               'cerebelo_signo': nk.R_CEREBELO, 'inh': nk.R_INH}[pr.regla]
            if pr_regla[q] == nk.R_CEREBELO:
                pr_L[q] = nk.L_CB if pr.plazo is None else int(pr.plazo)
                # con signo: aprende la diferencia entre su trepadora y la del músculo contrario, y no tiende a ningún peso
                pr_alfa[q] = 0.0 if pr.regla == 'cerebelo_signo' else ALFA_CB
            elif pr_regla[q] == nk.R_INH:
                # punto de equilibrio: disparo asíncrono a la tasa objetivo del destino
                pr_alfa[q] = self.pp_obj[T] * VENTANA_INH
            elif pr.canal == 'contraria':
                pr_alfa[q] = -1.0            # lo que la trepadora del músculo contrario pone en la traza de enseñanza
            if pr.regla in ('stdp', 'da'):
                pr_wpoda[q] = 0.06 * pr_wmax[q]
                pr_prec[q] = PREC_AZAR
            elif pr.regla == 'inh':
                pr_prec[q] = 0.5 * PREC_AZAR
            if pr.retardo is not None:
                ret = int(pr.retardo)
            else:
                dist = float(np.linalg.norm(self.pop_mni[S] - self.pop_mni[T]))
                ret = min(int(round(1.0 + dist / VEL_MM_MS)), nk.RET_MAX)
            pr_ret[q] = max(1, ret)
            if pr.canal in ('inh', 'inh_lenta'):
                cap_i[T] += pr.k
            else:
                cap_e[T] += pr.k
            tasa_s = pobs[S].extra.get('tasa_base', 0.0) if modos[S] == nk.M_FUENTE else self.pp_obj[S]
            c = nS * fo * max(tasa_s, 0.5) * min(K, obj / max(1.0, nS * fo) + 1.0)
            if pr_regla[q] != nk.R_FIJA:
                c *= 2.0
            if modos[T] == nk.M_EVENTOS:
                c *= 2.0
            carga[q] = c
        self.r_anillo = nk.R_ANILLO                            # ranuras del anillo: las que pida la vía que mira más atrás
        while int((pr_ret + pr_L).max()) >= self.r_anillo:
            self.r_anillo *= 2
        self.n_sin_cap = off
        self.n_proy = Q
        pop_cap_e = np.array([p.cap_e if p.cap_e else int(math.ceil(cap_e[i] * 1.6)) + 2
                              for i, p in enumerate(pobs)], i32)
        pop_cap_i = np.array([p.cap_i if p.cap_i else int(math.ceil(cap_i[i] * 1.6)) + 2
                              for i, p in enumerate(pobs)], i32)
        self.pop_cap_e, self.pop_cap_i = pop_cap_e, pop_cap_i

        self.syn_tgt = np.zeros(max(1, off), i32)
        self.syn_w = np.zeros(max(1, off), f32)
        self.syn_e = np.zeros(max(1, eoff), f32)
        self.syn_cnt = np.zeros(max(1, coff), np.uint16)
        self.pr_nsin = np.zeros(Q, i64)
        self.pr_obj = np.zeros(Q, i64)
        self.pr_obj0, self.pr_sobre = pr_obj0, pr_sobre
        self.pr_eta0 = pr_eta0
        self.pr_eta = pr_eta0.copy()
        self.pr_gan = pr_gan
        self.pr_src, self.pr_dst, self.pr_K = pr_src, pr_dst, pr_K
        self.pr_regla, self.pr_canal, self.pr_ret = pr_regla, pr_canal, pr_ret
        self.pr_off, self.pr_coff, self.pr_eoff = pr_off, pr_coff, pr_eoff
        self.pr_wmax, self.pr_w0 = pr_wmax, pr_w0
        self.pr_vigor = pr_vigor
        self.fijar_sobreproduccion(1.0)
        self.lista_da = np.nonzero(pr_eoff >= 0)[0].astype(i32)
        self.pr_fda = np.zeros(Q, f32)
        self.pr_puerta = np.zeros(Q, f32)      # 1: dopamina en fase en el destino (compuerta de la marca de premio)
        self.pr_dece = np.ones(Q, f32)

        # ------------------------------------------------------------ bins (paralelismo sin carreras)
        nb = self.hilos
        carga_pop = np.zeros(P)
        np.add.at(carga_pop, pr_dst, carga)
        bin_de_pop = np.zeros(P, i32)
        peso_bin = np.zeros(nb)
        for i in np.argsort(-carga_pop):
            b = int(np.argmin(peso_bin))
            bin_de_pop[i] = b
            peso_bin[b] += carga_pop[i]
        bin_de_pr = bin_de_pop[pr_dst]
        orden_pr = np.lexsort((pr_src, pr_dst, bin_de_pr)).astype(i32)
        bin_off = np.zeros(nb + 1, i32)
        for b in range(nb):
            bin_off[b + 1] = bin_off[b] + int((bin_de_pr == b).sum())
        self.equilibrio_bins = float(peso_bin.max() / max(1e-9, peso_bin.mean()))
        nch = 4 * self.hilos
        ch_ini = np.linspace(0, nd, nch + 1).astype(np.int64)
        self.BIN = (bin_off, orden_pr, ch_ini)

        # ------------------------------------------------------------ anillo de espigas
        cap = max(8192, nd // 8 + self.n_gr // 64)
        self.anillo = np.zeros((self.r_anillo, cap), i32)
        self.anillo_off = np.zeros((self.r_anillo, P + 1), i32)
        cap_c = int(np.diff(ch_ini).max()) + 1
        self.spk_tmp = np.zeros((nch, cap_c), i32)
        self.spk_n = np.zeros(nch, i32)
        self.pop_cuenta = np.zeros(P, i64)
        gmax = int(pop_n[self.n_pop_din:].max()) if self.n_pop_gr else 1
        self.gbuf = np.zeros((max(1, self.n_pop_gr), max(256, gmax // 8)), i32)
        self.gbuf_n = np.zeros(max(1, self.n_pop_gr), i32)

        # ------------------------------------------------------------ tuplas para numba
        # cuánto integra una granulosa (`tau_gr` en el extra de su población): una tabla para todas
        taus = {p.extra.get('tau_gr', nk.TAU_GR) for p in pobs[self.n_pop_din:]} or {nk.TAU_GR}
        if len(taus) > 1:
            raise ValueError('las granulosas comparten constante de tiempo (tau_gr)')
        self.tau_gr = float(taus.pop())
        self.LUT = nk.construir_luts(tau_gr=self.tau_gr)
        self.POB = (pop_ini, pop_n, modos, pop_gidx, pop_alto, pop_cap_e, pop_cap_i)
        self.PP = (self.pp_a, self.pp_b, self.pp_c, self.pp_d, self.pp_kn, self.pp_rp, self.pp_rw,
                   self.pp_imod, self.pp_gan, self.pp_ginh)
        self.PRO = (pr_src, pr_dst, pr_K, pr_off, pr_coff, pr_eoff, pr_canal, pr_ret, pr_regla,
                    pr_L, self.pr_gan, self.pr_eta, pr_wmax, pr_alfa)
        self.CRE = (pr_w0, pr_vigor, pr_sigma, pr_o0, pr_o1, pr_d0, pr_d1, pr_hebb, pr_unico,
                    self.pr_obj, self.pr_nsin, pr_wpoda, pr_prec)
        self.SIN = (self.syn_tgt, self.syn_w, self.syn_e, self.syn_cnt)
        self.EST = (self.v, self.u, self.g_a, self.g_n, self.g_i, self.g_b, self.esc, self.ibias,
                    self.pop_de, self.tasa_ent, self.hist, self.ens, self.cuenta)
        self.GRA = (self.gr, self.gbuf, self.gbuf_n, self.gr_esc)
        self.ANI = (self.anillo, self.anillo_off, self.spk_tmp, self.spk_n, self.pop_cuenta)
        self.t_construccion = time.time() - t0
        if verbose:
            print(self.resumen())

    # ------------------------------------------------------------------
    def fijar_sobreproduccion(self, factor):
        """Objetivo de sinapsis de cada proyección = k·n·(1 + sobre·factor)."""
        self.pr_obj[:] = np.round(self.pr_obj0 * (1.0 + self.pr_sobre * factor)).astype(np.int64)

    def rango(self, nombre, grupo=None):
        """Rango global [ini, fin) de una población o de uno de sus grupos."""
        i = self.idx[nombre]
        a = int(self.pop_ini[i])
        if grupo is None:
            return a, int(self.pop_ini[i + 1])
        for nom, g0, g1 in self.grupos[nombre]:
            if nom == grupo:
                return a + g0, a + g1
        raise KeyError(f'{nombre} no tiene el grupo {grupo}')

    def buscar(self, patron):
        import fnmatch
        return [n for n in self.nombres if fnmatch.fnmatchcase(n, patron)]

    def memoria_mb(self):
        total = 0
        for v in self.__dict__.values():
            if isinstance(v, np.ndarray):
                total += v.nbytes
        return total / 2 ** 20

    def resumen(self):
        def m(x):
            return f'{int(x):,}'.replace(',', '.')
        return (f'Red: {m(self.N)} neuronas ({m(self.n_fuente)} de entrada, '
                f'{m(self.n_din - self.n_fuente)} dinámicas, {m(self.n_gr)} granulosas por eventos) | '
                f'{self.n_pop} poblaciones | {self.n_proy} proyecciones | '
                f'capacidad {self.n_sin_cap / 1e6:.1f} M sinapsis | '
                f'{self.memoria_mb():.0f} MB | {self.hilos} hilos '
                f'(desequilibrio {self.equilibrio_bins:.2f}) | {self.t_construccion:.1f} s')

    # ------------------------------------------------------------------
    ESTADO = ('syn_tgt', 'syn_w', 'syn_e', 'syn_cnt', 'pr_nsin', 'pr_obj', 'v', 'u', 'g_a', 'g_n',
              'g_i', 'g_b', 'esc', 'ibias', 'hist', 'ens', 'cuenta', 'cuenta_prev', 'tasa', 'muerta',
              'grado_e', 'grado_i', 'marca', 'gr', 'gr_esc', 'anillo', 'anillo_off', 'pop_cuenta',
              'tasa_ent')

    def firma(self):
        """Huella del genoma, la escala y los ajustes: un estado guardado solo
        es válido para la red que lo produjo."""
        import hashlib
        h = hashlib.sha1()
        h.update(repr((self.escala, self.semilla, sorted(AJUSTE.items()), RUIDO_P, RUIDO_W,
                       VENTANA_INH, ALFA_CB, GR_THETA, VEL_MM_MS)).encode())
        for p in self.pobs:
            h.update(repr((p.nombre, p.tipo, p.n, p.tasa, p.grupos, p.forma, p.homeostasis)).encode())
            for ajuste in ('golgi', 'tau_gr'):
                if p.extra.get(ajuste):
                    h.update(repr((ajuste, p.extra[ajuste])).encode())
        from .genoma.aprendizaje import TIPOS_NUEVOS
        aprende = getattr(self.genoma, 'aprende', False)
        for t in sorted(TIPOS.values(), key=lambda t: t.nombre):
            if t.nombre in TIPOS_NUEVOS and not aprende:
                continue
            h.update(repr((t.nombre, t.abcd, t.signo, t.tasa, t.homeo, t.sesgo, t.nmda, t.ruido)).encode())
        for pr in self.proys:
            h.update(repr((pr.origen, pr.destino, pr.k, pr.canal, pr.regla, pr.w, pr.w0, pr.sigma,
                           pr.o, pr.d, pr.eta, pr.retardo, pr.unico, pr.sobre)).encode())
            if pr.plazo is not None:
                h.update(repr(('plazo', pr.plazo)).encode())
        # la química en la que maduró la red forma parte de ella (la homeostasis se ajustó con ella)
        Q = self.genoma.quimica
        h.update(repr((Q.SUSTANCIAS, Q.LIBERACION, Q.RECEPTORES, Q.PERFIL)).encode())
        return h.hexdigest()

    def guardar(self, carpeta):
        os.makedirs(carpeta, exist_ok=True)
        for nom in self.ESTADO:
            np.save(os.path.join(carpeta, nom + '.npy'), getattr(self, nom))
        with open(os.path.join(carpeta, 'meta.txt'), 'w', encoding='utf-8') as f:
            f.write(f'escala={self.escala}\nsemilla={self.semilla}\nN={self.N}\nfirma={self.firma()}\n'
                    f'reloj_trazas={nk.RELOJ}\n')
            if getattr(self.genoma, 'aprende', False):
                f.write('variante=aprende\n')

    def cargar(self, carpeta, firma=True):
        """firma=False: también el estado de otro genoma, si la estructura es la misma (cerebro/adaptar.py)."""
        with open(os.path.join(carpeta, 'meta.txt'), encoding='utf-8') as f:
            meta = dict(l.strip().split('=', 1) for l in f if '=' in l)
        if firma and meta.get('firma') != self.firma():
            raise ValueError('el estado guardado corresponde a otro genoma, otra escala u otros ajustes')
        for nom in self.ESTADO:
            a = np.load(os.path.join(carpeta, nom + '.npy'))
            dest = getattr(self, nom)
            if a.shape != dest.shape:
                raise ValueError(f'{nom}: forma {a.shape} distinta de {dest.shape} (¿otra escala u otra estructura?)')
            dest[...] = a
        self.reloj_guardado = int(meta['reloj_trazas']) if 'reloj_trazas' in meta else None

    def ajustar_reloj_trazas(self, t):
        """Tras cargar un estado en el instante t.  Los guardados antes del reloj módulo nk.RELOJ tienen la hora
        de las trazas entera en float32 (pasadas 2^24 ms, redondeada; una edad negativa se toma por cero): la
        pasa a ese reloj y barre las que ya no cuentan.  Los guardados con él se dejan como están, así que
        cargar y volver a guardar deja los mismos archivos: los barrieron hace menos de nk.BARRIDO ms, y el
        barrido siguiente (nk.BARRIDO ms después de cargarlos) llega antes de que la hora de ninguna traza
        dé la vuelta."""
        if self.reloj_guardado == nk.RELOJ:
            return
        for a, edad_max in ((self.ens, nk.EDAD_ENS), (self.gr, nk.EDAD_GR)):
            edad = np.maximum(t - a[:, 1].astype(np.int64), 0)
            a[edad >= edad_max, 0] = 0.0
            a[:, 1] = (t - np.minimum(edad, edad_max)) & nk.RELOJ_M
        self.reloj_guardado = nk.RELOJ
