# -*- coding: utf-8 -*-
"""P119. Banco de la cadena que lleva a los músculos lo que aprende una microzona.

Purkinje -> núcleo -> núcleo rojo -> premotoras -> motoneuronas -> músculo -> articulación, para los dos músculos de una
articulación, con las neuronas y las sinapsis del motor (cerebro/nucleo.py), los tamaños de la red al 10 % y las espigas de
granulosas grabadas en el cerebro de verdad mientras el maestro le lleva las piernas (p118_codigo.py).  Las fibras paralelas
traen ya aprendido el momento del paso (con la regla y una trepadora ideal).  Sirve para poner números a cada eslabón: cuánto de
esa orden llega a la articulación y cuánto temblor la acompaña, sin esperar a que se desarrolle un cerebro.

    python p119_cadena.py p118_gp5 "pcn=0.5,nuc=5" "pcn=0.12,nuc=25,rojo=12" ...      (cada cadena, una variante sobre BASE)

npre, nmn: neuronas premotoras y motoneuronas por músculo (0: como los demás eslabones, `nz`).
curva=1: en vez del paso, la postura: con lo aprendido cada vez más lejos de su sitio (las fibras de un músculo a 0,5 - d y las del
otro a 0,5 + d), dónde se queda el codo y cuánto tiembla, con los músculos de `gan` y `largo` (cuerpo.Esqueleto).  «posturas»: cuántas
sabe distinguir, contando una por cada dos desviaciones del temblor.  Entre corchetes, eslabón a eslabón, la señal de una postura (lo que
cambia el flexor menos el extensor al pasar de d = 0 a 0,08) en veces su temblor, con el filtro del músculo.

Columnas: tasa media (Hz), «golpes» (variación en 10 ms, en veces la del azar), vaivén con el paso (Hz) y limpieza de cada
eslabón, y de la articulación la amplitud del vaivén aprendido y el temblor (desviación de lo que no sigue al paso).  La limpieza
es la que tendría una cadera movida en línea recta por ese eslabón: desviación de lo que sigue al paso entre la de lo demás.
"""
import math
import os
import sys

import numpy as np
from numba import njit
from scipy.signal import lfilter

DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos')
LOBULOS = (1000, 400, 300, 300)
BASE = dict(pfw=0.1, eta=0.04, amp=6.0, plazo=80.0, momento=0.25,          # lo que aprende la fibra paralela
            mli=0.02, mlp=0.06, mlg=500, mlk=200, nmli=600, tmli=12.0,
            pcn=0.5, pck=20, nuc=5.0, nz=32, tpc=40.0, musg=0.05,
            nr=0.05, nrk=10, rojo=3.0, pred=1.0,
            sal=0.07, salk=8, m1w=0.0175, m1k=24, m1hz=4.2, pre=1.5, pru=0.15, rec=0.0105, reck=6, iaw=0.07, salia=0.2,
            pmw=0.15, pmk=20, mn=3.0, mru=0.1, otras=0.036, otrask=30, otrashz=5.0,
            tono=0.0, tonomn=0.0, nmda=1.0, dpre=8.0, dmn=8.0, bpre=0.2, bmn=0.2, apre=0.02, amn=0.02, nmmn=1.0,
            pfl=1.0, nmr=1.0, iare=1.0,                                # «pfl»: parte de las fibras de VI y Crus I que se queda; «nmr»: NMDA del rojo
            lento=0.0, tlento=100.0, elento=-70.0,                     # parte de la inhibición de las Purkinje sobre el núcleo que es lenta, y en cuánto decae
            jit=0,                                                     # las espigas de cada Purkinje llegan al núcleo repartidas en `jit` ms
            nmpc=1.0, nmml=1.0,                                        # NMDA (parte lenta de la entrada) de las Purkinje y las interneuronas
            npre=0, nmn=0, gan=5.0, largo=0.0, curva=0,
            nfs=0, rfs=0, dn=2.0, dr=2.0, nru=1.0)                         # núcleo y rojo de disparo gradual (FS) en vez de talámico (TCP)


G_EXC = 0.5              # red.AJUSTE: todos los pesos excitadores del genoma, a la mitad


def exp_f(x):
    return math.exp(-1.0 / x)


@njit(fastmath=True, cache=True)
def _suma(t, w, T, g, i):
    for k in range(t.shape[0]):
        g[t[k], i] += w


@njit(fastmath=True, cache=True)
def _paso(v, u, ga, gn, gi, esc, bias, a, b, c, d, kn, rw, ini, fin, azar):
    """Un ms de las neuronas [ini, fin) (nucleo.actualizar).  Devuelve las que disparan, en `azar` (se reutiliza)."""
    n = 0
    for i in range(ini, fin):
        g = ga[i]
        if np.random.random() < 0.2:
            g += rw
        gN = gn[i] * 0.9900498337 + kn * g
        vv, uu = v[i], u[i]
        x = max(0.0, (vv + 80.0) / 60.0)
        bm = x * x / (1.0 + x * x)
        ge = esc[i] * (g + gN * bm)
        gt = 0.5 * (ge + gi[i])
        i0 = bias[i] + gi[i] * -70.0
        vv = (vv + 0.5 * (0.04 * vv * vv + 5.0 * vv + 140.0 - uu + i0)) / (1.0 + gt)
        if vv < 30.0:
            vv = (vv + 0.5 * (0.04 * vv * vv + 5.0 * vv + 140.0 - uu + i0)) / (1.0 + gt)
        if vv < -100.0:
            vv = -100.0
        uu += a * (b * vv - uu)
        if vv >= 30.0:
            vv = c
            uu += d
            azar[n] = i
            n += 1
        v[i], u[i] = vv, uu
        ga[i] = g * 0.8187307531
        gn[i] = gN
        gi[i] *= 0.8464817249
    return n


@njit(fastmath=True, cache=True)
def simula(T, Gpc, Gml, pops, par, conex, pesos, retardos, objetivo, modo, v, u, ga, gn, gi, esc, bias, tasa, eta, semilla, poisson, sal, jitter, lento=0.0, tlento=100.0, elento=-70.0):
    """pops: [ini, fin) de cada población; conex[q] = (origen, destino, inhibidora); la lista de destinos de cada neurona de
    origen va en `pesos` como matriz dispersa (indptr, indices).  sal[t // 10, población y mitad]: espigas."""
    np.random.seed(semilla)
    P = pops.shape[0]
    indptr, indices, wq, inh = pesos
    disp = np.empty(v.shape[0], np.int64)
    cuenta = np.zeros(v.shape[0])
    anillo_n = np.zeros((8, P), np.int64)
    anillo = np.zeros((8, P, 4000), np.int64)
    J = int(jitter)                                               # las espigas de las Purkinje llegan al núcleo repartidas en J ms
    gb, kb = np.zeros(v.shape[0]), math.exp(-1.0 / tlento)        # la parte «lento» de la inhibición de las Purkinje, por un canal que decae en tlento ms
    jn, js = np.zeros(128, np.int64), np.zeros((128, 20000), np.int64)
    for t in range(T):
        # entrega (retardo 2 ms)
        s = (t - 2) % 8
        if t >= 2:
            for q in range(conex.shape[0]):
                o = conex[q, 0]
                w = wq[q]
                if J > 0 and o == 1:
                    for k in range(jn[t % 128]):
                        j = js[t % 128, k]
                        for z in range(indptr[q, j], indptr[q, j + 1]):
                            gi[indices[z]] += w
                    continue
                for k in range(anillo_n[s, o]):
                    j = anillo[s, o, k] - pops[o, 0]
                    for z in range(indptr[q, j], indptr[q, j + 1]):
                        if inh[q] and o == 1 and lento > 0:
                            gi[indices[z]] += w * (1.0 - lento)
                            gb[indices[z]] += w * lento * 6.0 / tlento
                        elif inh[q]:
                            gi[indices[z]] += w
                        else:
                            ga[indices[z]] += w
        jn[t % 128] = 0
        sl = t % 8
        for i in range(Gml.shape[1]):
            ga[pops[0, 0] + i] += Gml[t, i]
        for i in range(Gpc.shape[1]):
            ga[pops[1, 0] + i] += Gpc[t, i]
        for p in range(P):
            # entradas de fondo de cada población, como Poisson: número de sinapsis x tasa, y peso
            lam, w = poisson[p, 0], poisson[p, 1]
            if lam > 0:
                for i in range(pops[p, 0], pops[p, 1]):
                    n = np.random.poisson(lam)
                    if n:
                        ga[i] += w * n
            if p == 2 and lento > 0:                              # el canal lento entra como el rápido (misma inversión), sin gastarse en _paso
                for i in range(pops[p, 0], pops[p, 1]):
                    gi[i] += gb[i]
                    bias[i] += gb[i] * (elento + 70.0)
            n = _paso(v, u, ga, gn, gi, esc, bias, par[p, 0], par[p, 1], par[p, 2], par[p, 3], par[p, 4], par[p, 5], pops[p, 0], pops[p, 1], disp)
            if p == 2 and lento > 0:
                for i in range(pops[p, 0], pops[p, 1]):
                    gi[i] -= gb[i] * 0.8464817249
                    bias[i] -= gb[i] * (elento + 70.0)
                    gb[i] *= kb
            anillo_n[sl, p] = n
            mitad = (pops[p, 0] + pops[p, 1]) // 2
            for k in range(n):
                anillo[sl, p, k] = disp[k]
                if J > 0 and p == 1:
                    d = (t + 2 + np.random.randint(0, J)) % 128
                    js[d, jn[d]] = disp[k] - pops[1, 0]
                    jn[d] += 1
                cuenta[disp[k]] += 1
                sal[t // 10, p, 0 if disp[k] < mitad else 1] += 1
        if eta > 0 and t % 250 == 249:
            for p in range(P):
                for i in range(pops[p, 0], pops[p, 1]):
                    tasa[i] += 0.1 * (cuenta[i] * 4.0 - tasa[i])
                    cuenta[i] = 0
                    e = max(-1.5, (objetivo[p] - tasa[i]) / objetivo[p])
                    if modo[p]:
                        bias[i] = min(80.0, max(-8.0, bias[i] + eta * e))
                    else:
                        esc[i] = min(40.0, max(0.02, esc[i] * math.exp(0.15 * eta * e)))


class Entrada:
    """Las espigas de las granulosas, la fase del paso y los pesos aprendidos."""

    def __init__(self, nombre, semilla=1):
        z = np.load(os.path.join(DATOS, nombre + '.npz'))
        t0, fases = int(z['fases'][0, 0]), z['fases']
        self.T = T = int(fases[-1, 0]) + 50 - t0
        t = z['t'] - t0
        f = np.full(T, np.nan)
        for (a, x), (_, sig) in zip(fases[:-1], fases[1:]):
            if np.isfinite(x) and np.isfinite(sig):
                f[int(a) - t0:int(a) - t0 + 50] = x + np.arange(50) / 50.0 * 0.0625
        self.f = f % 1.0
        self.n, self.base = z['n'], np.concatenate([[0], np.cumsum(z['n'])])
        g = self.base[z['b']] + z['j']
        ok = (t >= 0) & (t < T)
        t, g = t[ok], g[ok]
        o = np.argsort(g, kind='stable')
        self.t, g = t[o].astype(np.int64), g[o]
        self.a = np.searchsorted(g, np.arange(self.base[-1]))
        self.b = np.searchsorted(g, np.arange(self.base[-1]), side='right')
        self.rng = np.random.default_rng(semilla)

    def fibras(self, ks):
        return np.concatenate([self.base[i] + self.rng.choice(self.n[i], int(k), replace=False) for i, k in enumerate(ks)])

    def suma(self, listas, pesos):
        """Conductancia que llega en cada ms a cada neurona (listas de fibras y sus pesos)."""
        G = np.zeros((self.T, len(listas)), np.float32)
        for i, (ff, w) in enumerate(zip(listas, pesos)):
            n = self.b[ff] - self.a[ff]
            k = np.repeat(self.a[ff] - np.concatenate([[0], np.cumsum(n)[:-1]]), n) + np.arange(n.sum())
            G[:, i] = np.bincount(self.t[k], np.repeat(np.broadcast_to(w, ff.shape), n), minlength=self.T)
        return G

    def aprende(self, listas, signo, op):
        """Los pesos (0-1) que deja la regla con signo y una trepadora que dispara con el momento del paso."""
        T, L, tau = self.T, int(op['plazo']), 50.0
        fina = np.isfinite(self.f)
        c = np.where(fina, np.cos(2 * np.pi * (np.nan_to_num(self.f) - op['momento'])), 0.0)
        W = []
        for ff, sg in zip(listas, signo):
            tr = np.zeros(T)
            for s in (1.0, -1.0):
                hz = np.maximum(0.0, 1.0 + s * sg * op['amp'] * c)
                x = (self.rng.random(T) < hz * 1e-3).astype(float)
                tr += s * _traza(x, exp_f(tau))
            W.append(_regla(ff.astype(np.int64), self.a, self.b, self.t, tr, T, L, op['eta']))
        return W


@njit(cache=True)
def _traza(x, k):
    y, a = np.empty(x.shape[0]), 0.0
    for i in range(x.shape[0]):
        a = a * k + x[i]
        y[i] = a
    return y


@njit(cache=True)
def _regla(ff, a, b, t, tr, T, L, eta):
    w = np.full(ff.shape[0], 0.5)
    for i in range(ff.shape[0]):
        for k in range(a[ff[i]], b[ff[i]]):
            u = t[k] + L
            if u < T:
                w[i] = min(1.0, max(0.0, w[i] - eta * tr[u]))
    return w


FS, TCP, RS = (0.1, 0.2, -65.0, 2.0), (0.02, 0.25, -65.0, 0.05), (0.02, 0.2, -65.0, 8.0)
NOMBRES = ('MLI', 'Purkinje', 'núcleo', 'rojo', 'premotora', 'Ia', 'motoneurona')


def esqueleto(fuerza, hz, zeta=0.8, dt=0.01, gan=5.0, largo=0.0, q0=0.0):
    """El ángulo de una articulación con el par de sus dos músculos (cuerpo.Esqueleto), cada 10 ms."""
    om, q, w, out = 2 * math.pi * hz, q0, 0.0, np.empty(len(fuerza))
    for i, (f, e) in enumerate(fuerza):
        p, k = f - e, 1.0 + (f + e - abs(f - e))
        kl = gan * largo * (f + e)
        w += dt * (om * om * (gan * p - k * (q - q0) - kl * q) - 2 * zeta * om * math.sqrt(k + kl) * w)
        q = min(1.0, max(-1.0, q + dt * w))
        if abs(q) >= 1.0:
            w = 0.0
        out[i] = q
    return out


def corre(E, op, semilla=1, mira=None):
    rng = np.random.default_rng(semilla)
    nz = int(op['nz'])
    npre, nmn = int(op['npre']) or nz, int(op['nmn']) or nz
    tam = [int(op['nmli']), 2 * nz, 2 * nz, 2 * nz, 2 * npre, 2 * npre, 2 * nmn]
    ini = np.concatenate([[0], np.cumsum(tam)])
    pops = np.stack([ini[:-1], ini[1:]], 1).astype(np.int64)
    N = int(ini[-1])
    kn = op['nmda'] / 100.0
    PR, MN = (op['apre'], op['bpre'], -65.0, op['dpre']), (op['amn'], op['bmn'], -65.0, op['dmn'])
    par = np.array([(*FS, 0.01 * op['nmml'], 0.03), (*FS, 0.01 * op['nmpc'], 0.03), (*((0.1, 0.2, -65.0, op['dn']) if op['nfs'] else TCP), 0.01, 0.03 * op['nru']), (*((0.1, 0.2, -65.0, op['dr']) if op['rfs'] else TCP), 0.01 * op['nmr'], 0.03 * op['pred']), (*PR, kn, 0.03 * op['pru']), (*FS, 0.01, 0.03), (*MN, op['nmmn'] / 100.0, 0.03 * op['mru'])])
    lat = op['pfl']
    lob = np.array((1000 + 430 * (1 - lat), 400 + 170 * (1 - lat), 300 * lat, 300 * lat))
    fml = [E.fibras(lob * op['mlg'] / 2000.0) for _ in range(tam[0])]
    fpc = [E.fibras(lob) for _ in range(2 * nz)]
    Gml = E.suma(fml, [op['mlp'] * G_EXC] * tam[0])
    G0 = E.suma(fpc, [op['pfw'] * G_EXC * 0.5] * (2 * nz))
    W = E.aprende(fpc, [1.0] * nz + [-1.0] * nz, op)
    G1 = E.suma(fpc, [op['pfw'] * G_EXC * w for w in W])
    # conexiones: (origen, destino, inhibidora, sinapsis por neurona de destino, peso, reparto)
    propia, contraria, todas = 0, 1, 2
    lista = [(0, 1, 1, op['mlk'], op['mli'], todas), (1, 2, 1, op['pck'], op['pcn'], propia), (2, 3, 0, op['nrk'], op['nr'], propia),
             (3, 4, 0, op['salk'], op['sal'], propia), (3, 5, 0, op['salk'], op['salia'], propia), (4, 4, 0, op['reck'], op['rec'], propia),
             (4, 5, 0, 6, 0.15, propia), (5, 4, 1, 6, op['iaw'], contraria), (4, 6, 0, op['pmk'], op['pmw'], propia), (5, 6, 1, 6, op['iaw'], contraria)]
    conex = np.array([(o, d) for o, d, *_ in lista], np.int64)
    indptr, idx = np.zeros((len(lista), max(tam) + 1), np.int64), []
    base = 0
    for q, (o, d, _, k, _, rep) in enumerate(lista):
        nO, nD, k = tam[o], tam[d], int(k)
        dest, orig = [], []
        for i in range(nD):
            if rep == todas:
                c = rng.choice(nO, k, replace=False)
            else:
                m = (i >= nD // 2) ^ (rep == contraria)
                c = rng.choice(nO // 2, k, replace=k > nO // 2) + (nO // 2 if m else 0)
            orig.append(c)
            dest.append(np.full(k, i))
        orig, dest = np.concatenate(orig), np.concatenate(dest)
        o_ = np.argsort(orig, kind='stable')
        idx.append(dest[o_] + pops[d, 0])
        indptr[q, :nO + 1] = base + np.concatenate([[0], np.cumsum(np.bincount(orig, minlength=nO))])
        indptr[q, nO + 1:] = indptr[q, nO]
        base += len(orig)
    pesos = (indptr, np.concatenate(idx), np.array([x[4] * (1.0 if x[2] else G_EXC) for x in lista], float), np.array([x[2] for x in lista], np.int64))
    objetivo = np.array([op['tmli'], op['tpc'], op['nuc'], op['rojo'], op['pre'], 3.0, op['mn']])
    modo = np.array([0, 1, 1, 1, 1, 0, 1], np.int64)
    f = 1e-3
    poisson = np.array([(0, 0), (0, 0), (12 * 7 * f, op['musg']), (0, 0), (op['m1k'] * op['m1hz'] * f, op['m1w']), (0, 0), (op['otrask'] * op['otrashz'] * f, op['otras'])], float)
    poisson[:, 1] *= G_EXC
    v, u = np.full(N, -65.0), np.full(N, -13.0)
    ga, gn, gi, esc, bias, tasa = np.zeros(N), np.zeros(N), np.zeros(N), np.ones(N), np.zeros(N), np.repeat(objetivo, tam).astype(float)
    bias[pops[1, 0]:pops[1, 1]] = 10.0
    est = (v, u, ga, gn, gi, esc, bias, tasa)
    T = E.T
    for e in (3.0, 1.0, 0.3):                                    # el desarrollo: cada neurona busca su tasa con los pesos de nacer
        sal = np.zeros((T // 10 + 1, 7, 2))
        simula(T, G0, Gml, pops, par, conex, pesos, None, objetivo, modo, *est, e, semilla, poisson, sal, op['jit'], op['lento'], op['tlento'], op['elento'])
    nacer = sal[200:T // 10].copy()
    if op['curva']:
        k, umbral, puntos = math.exp(-10.0 / 80.0), 3.0 + 0.5 * math.sqrt(3.0 / (2 * 0.08 * nmn)), []
        pares = []
        for d in (0.0, 0.04, 0.08, 0.12, 0.17):
            G2 = E.suma(fpc, [op['pfw'] * G_EXC * (0.5 - d)] * nz + [op['pfw'] * G_EXC * (0.5 + d)] * nz)
            sal2 = np.zeros((T // 10 + 1, 7, 2))
            simula(T, G2, Gml, pops, par, conex, pesos, None, objetivo, modo, *est, 0.0, semilla + 2, poisson, sal2, op['jit'], op['lento'], op['tlento'], op['elento'])
            y, x = np.array([op['mn'], op['mn']], float), sal2[:T // 10, 6] / nmn * 100.0
            f2 = np.empty((len(x), 2))
            for i in range(len(x)):
                y = y * k + x[i] * (1 - k)
                s = np.maximum(y - umbral, 0.0) ** 2
                f2[i] = s / (s + 100.0)
            q = esqueleto(f2, 1.8, gan=op['gan'], largo=op['largo'], q0=-35.0 / 60.0)[200:]
            puntos.append((d, q.mean(), q.std(), sal2[200:T // 10, 6, 0].mean() / nmn * 100.0))
            z = lfilter([1 - k], [1, -k], (sal2[:T // 10, 1:, 0] - sal2[:T // 10, 1:, 1]) / (np.array(tam[1:]) / 2) * 100.0, axis=0)[200:]
            pares.append((z.mean(0), z.std(0), sal2[200:T // 10, 1:, 0].std(0) / np.sqrt(np.maximum(sal2[200:T // 10, 1:, 0].mean(0), 1e-9))))
        return dict(curva=puntos, eslabones=(pares[2][0] - pares[0][0], pares[0][1], pares[2][1], pares[2][2]))
    if op['tono'] > 0:                                           # impulso tónico del generador sobre las premotoras (mV/ms)
        bias[pops[4, 0]:pops[4, 1]] += op['tono']
    if op['tonomn']:
        bias[pops[6, 0]:pops[6, 1]] += op['tonomn']
    sal = np.zeros((T // 10 + 1, 7, 2))
    simula(T, G1, Gml, pops, par, conex, pesos, None, objetivo, modo, *est, 0.0, semilla + 1, poisson, sal, op['jit'], op['lento'], op['tlento'], op['elento'])
    sal = sal[:T // 10]
    fase = E.f[::10][:len(sal)]
    ok = np.isfinite(fase) & (np.arange(len(fase)) > 200)
    e = np.exp(-2j * np.pi * fase[ok])
    out = {}
    dt, om = 0.01, 2 * math.pi * 1.2                             # el esqueleto, en línea recta: w += dt·(om²·(x - q) - 1,6·om·w); q += dt·w
    cad = ([dt * dt * om * om], [1.0, -(2.0 - dt * 1.6 * om - dt * dt * om * om), 1.0 - dt * 1.6 * om])
    for p, nom in enumerate(NOMBRES):
        x = sal[:, p] / (tam[p] / 2) * 100.0                     # Hz en 10 ms
        n = sal[ok][:, p]
        golpes = np.mean([n[:, m].std() / math.sqrt(max(n[:, m].mean(), 1e-9)) for m in (0, 1)])
        h = 2 * ((x[ok, 0] - x[ok, 1]) * e).mean() / 2           # vaivén de cada músculo, media de los dos en oposición
        y, k = x[:, 0] - x[:, 1], math.exp(-10.0 / 80.0)         # limpieza: filtro del músculo y una cadera sin topes ni curva
        y = lfilter([1 - k], [1, -k], y)
        y = lfilter(*cad, y)[ok]
        a = 2 * (y * e).mean()
        r = y - y.mean() - (a * np.conj(e)).real
        out[nom] = (x[ok].mean(), golpes, abs(h), abs(a) / math.sqrt(2) / r.std())
    # músculo: filtro de 80 ms, umbral de reclutamiento y fuerza (efectores.Musculos)
    x = sal[:, 6] / nmn * 100.0
    k = math.exp(-10.0 / 80.0)
    umbral = 3.0 + 0.5 * math.sqrt(3.0 / (2 * 0.08 * nmn))
    y, fz = np.array([op['mn'], op['mn']], float), np.empty((len(x), 2))
    for i in range(len(x)):
        y = y * k + x[i] * (1 - k)
        s = np.maximum(y - umbral, 0.0) ** 2
        fz[i] = s / (s + 100.0)
    for nom, hz in (('cadera', 1.2), ('tobillo', 3.0)):
        q = esqueleto(fz, hz)
        h = 2 * (q[ok] * e).mean()
        r = q[ok] - q[ok].mean() - (h * np.conj(e)).real
        out[nom] = (abs(h), math.degrees(np.angle(h)), r.std(), q[ok].mean())
    out['fuerza'] = fz[ok].mean()
    if op.get('est'):
        # la postura sostenida: las fibras de un músculo a 0,5 - est y las del otro a 0,5 + est (en el cerebro, el codo que
        # aprende a llevar la mano a la boca acaba en 0,34 y 0,66).  Mando: 5·(flexor - extensor)/rigidez, sin topes
        for clave, d in (('reposo', 0.0), ('mando', op['est'])):
            G2 = E.suma(fpc, [op['pfw'] * G_EXC * (0.5 - d)] * nz + [op['pfw'] * G_EXC * (0.5 + d)] * nz)
            sal2 = np.zeros((T // 10 + 1, 7, 2))
            simula(T, G2, Gml, pops, par, conex, pesos, None, objetivo, modo, *est, 0.0, semilla + 2, poisson, sal2, op['jit'], op['lento'], op['tlento'], op['elento'])
            y, x = np.array([op['mn'], op['mn']], float), sal2[:T // 10, 6] / nmn * 100.0
            f2 = np.empty((len(x), 2))
            for i in range(len(x)):
                y = y * k + x[i] * (1 - k)
                s = np.maximum(y - umbral, 0.0) ** 2
                f2[i] = s / (s + 100.0)
            m = 5.0 * (f2[:, 0] - f2[:, 1]) / (1.0 + 2.0 * f2.min(1))
            m = lfilter([1 - math.exp(-0.01 / 0.15)], [1, -math.exp(-0.01 / 0.15)], m)[200:]
            if clave == 'reposo':
                # y el temblor de un paso del tamaño justo: lo aprendido, a la medida (g) que mece la cadera 0,2
                lo, hi = 0.0, 1.0
                for _ in range(5):
                    g = 0.5 * (lo + hi)
                    G3 = E.suma(fpc, [op['pfw'] * G_EXC * (0.5 + g * (w - 0.5)) for w in W])
                    sal3 = np.zeros((T // 10 + 1, 7, 2))
                    simula(T, G3, Gml, pops, par, conex, pesos, None, objetivo, modo, *est, 0.0, semilla + 3, poisson, sal3, op['jit'], op['lento'], op['tlento'], op['elento'])
                    y, x = np.array([op['mn'], op['mn']], float), sal3[:T // 10, 6] / nmn * 100.0
                    f3 = np.empty((len(x), 2))
                    for i in range(len(x)):
                        y = y * k + x[i] * (1 - k)
                        s = np.maximum(y - umbral, 0.0) ** 2
                        f3[i] = s / (s + 100.0)
                    q = esqueleto(f3, 1.2)
                    h = 2 * (q[ok] * e).mean()
                    r = q[ok] - q[ok].mean() - (h * np.conj(e)).real
                    out['paso'] = (abs(h), r.std(), g)
                    lo, hi = (g, hi) if abs(h) < 0.2 else (lo, g)
            out[clave] = (m.mean(), m.std(), [sal2[200:T // 10, q, 0].mean() / (tam[q] / 2) * 100.0 for q in (2, 3, 4, 6)], esqueleto(f2, 1.2)[200:].std())
    out['nacer'] = nacer.mean((0, 2)) / (np.array(tam) / 2) * 100.0
    out['sesgos'] = [bias[pops[p, 0]:pops[p, 1]].mean() for p in range(7)]
    return out


def main(nombre, variantes):
    E = Entrada(nombre)
    print(f'{nombre}: {E.T / 1000:.0f} s')
    print(f"{'':<58}" + ''.join(f'{n:>20}' for n in NOMBRES[1:]) + '      cadera            tobillo')
    for v in variantes or ['']:
        op = dict(BASE)
        op.update({k: float(x) for k, x in (y.split('=') for y in v.split(',') if '=' in y)})
        r = corre(E, op, int(op.get('semilla', 1)))
        if 'curva' in r:
            c = r['curva']
            n = sum(abs(b[1] - a[1]) / (a[2] + b[2]) for a, b in zip(c[:-1], c[1:]))
            print(f"{v:<58}" + '  '.join(f'{q:+.2f}±{s:.2f}' for _, q, s, _ in c) + f"   mando {' '.join(f'{x:.1f}' for *_, x in c)} Hz   posturas {n:.1f}"
                  + '   [' + ' '.join(f'{nom[:4]} {abs(a):.1f}/{b:.1f}={abs(a) / b:.1f} g{g:.1f}' for nom, a, b, g in zip(NOMBRES[1:], r['eslabones'][0], r['eslabones'][2], r['eslabones'][3])) + ']', flush=True)
            continue
        print(f"{v or '(como G5)':<58}" + ''.join(f'{r[n][0]:5.1f}{r[n][1]:5.1f}{r[n][2]:5.1f}{r[n][3]:5.1f}' for n in NOMBRES[1:]) +
              f"  {r['cadera'][0]:.2f} ({r['cadera'][1]:+.0f}°) ±{r['cadera'][2]:.2f}  {r['tobillo'][0]:.2f} ±{r['tobillo'][2]:.2f}   fuerza {r['fuerza']:.3f}" +
              (f"   mando {r['mando'][0]:.2f} ±{r['mando'][1]:.2f} ({' '.join(f'{x:.0f}' for x in r['mando'][2])} Hz)  en reposo tiembla {r['reposo'][3]:.3f}"
               f" ({' '.join(f'{x:.0f}' for x in r['reposo'][2])} Hz)  paso {r['paso'][0]:.2f} ±{r['paso'][1]:.3f} (x{r['paso'][2]:.2f})" if 'mando' in r else ''), flush=True)
        if op.get('ver'):
            print('      al nacer: ' + ' '.join(f'{n} {x:.1f}' for n, x in zip(NOMBRES, r['nacer'])) + '   sesgos ' + ' '.join(f'{x:.1f}' for x in r['sesgos']))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
