# -*- coding: utf-8 -*-
"""
El generador de pasos en pequeño: cuatro medios centros (flexor y extensor de cada pierna) con las ecuaciones del motor.

Cada medio centro es un grupo de neuronas excitadoras que se cansan (adaptación lenta) y se excitan entre sí; con sus
interneuronas inhibidoras frena al otro medio centro de su pierna y, cruzando la médula, al del mismo tipo de la otra.
Mide el periodo, lo hondo que alterna, y si flexor y extensor, y las dos piernas, van en contrafase.

    python p98_medios_centros.py
"""
import itertools
import math
import os
import sys

import numpy as np
from numba import njit

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from cerebro import nucleo as nk  # noqa: E402

DA, DN, DI = float(nk.DEC_A), float(nk.DEC_N), float(nk.DEC_I)
EI = float(nk.E_INH)


@njit(cache=True)
def correr(T, n, m, a, d, I, wr, kr, wei, wie, wcr, kn, rw, rp, semilla):
    """Grupos 0 F_izq, 1 E_izq, 2 F_der, 3 E_der.  Devuelve espigas por grupo y ms."""
    np.random.seed(semilla)
    N, M = 4 * n, 4 * m
    v, u = -65.0 * np.ones(N + M), np.zeros(N + M)
    u[:N] = -13.0 + 8 * np.random.random(N)
    u[N:] = -13.0
    ga, gn, gi = np.zeros(N + M), np.zeros(N + M), np.zeros(N + M)
    out = np.zeros((T, 4))
    nI = I + 0.4 * np.random.standard_normal(N)
    for t in range(T):
        fire = np.zeros(N + M, np.bool_)
        for i in range(N + M):
            g = i // n if i < N else (i - N) // m
            if np.random.random() < rp:
                ga[i] += rw
            gn[i] = gn[i] * DN + (kn if i < N else 0.3 * kn) * ga[i]
            x = max(0.0, (v[i] + 80) / 60)
            bm = x * x / (1 + x * x)
            ge = ga[i] + gn[i] * bm
            gt = 0.5 * (ge + gi[i])
            i0 = (nI[i] if i < N else 0.0) + gi[i] * EI
            A, B, C, D = (a, 0.2, -50.0, d) if i < N else (0.1, 0.2, -65.0, 2.0)
            vv = (v[i] + 0.5 * (0.04 * v[i] ** 2 + 5 * v[i] + 140 - u[i] + i0)) / (1 + gt)
            if vv < 30:
                vv = (vv + 0.5 * (0.04 * vv * vv + 5 * vv + 140 - u[i] + i0)) / (1 + gt)
            vv = max(vv, -100.0)
            u[i] += A * (B * vv - u[i])
            if vv >= 30:
                vv = C
                u[i] += D
                fire[i] = True
                if i < N:
                    out[t, g] += 1
            v[i] = vv
            ga[i] *= DA
            gi[i] *= DI
        for i in range(N + M):
            if not fire[i]:
                continue
            if i < N:
                g = i // n
                for _ in range(kr):                                  # recurrencia del medio centro
                    ga[g * n + np.random.randint(n)] += wr
                for _ in range(6):                                   # sobre sus interneuronas
                    ga[N + g * m + np.random.randint(m)] += wei
            else:
                g = (i - N) // m
                otro = g ^ 1                                         # el antagonista de la misma pierna
                cruz = g ^ 2                                         # el mismo músculo de la otra pierna
                for _ in range(12):
                    gi[otro * n + np.random.randint(n)] += wie
                for _ in range(12):
                    gi[cruz * n + np.random.randint(n)] += wcr
    return out


def medir(out, n):
    k = np.exp(-np.arange(0, 400) / 60.0)
    y = np.stack([np.convolve(out[:, g], k / k.sum())[:len(out)] for g in range(4)], 1)[3000:] / n * 1000
    z = y - y.mean(0)
    f = np.abs(np.fft.rfft(z[:, 0] - z[:, 1])) ** 2
    fr = np.fft.rfftfreq(len(z), 1e-3)
    s = (fr > 0.2) & (fr < 5)
    p = fr[s][np.argmax(f[s])]
    cerca = np.abs(fr - p) < 0.15
    c = np.corrcoef(y.T) if y.std(0).min() > 0 else np.zeros((4, 4))
    return y.mean(), y.std(0).mean() / max(y.mean(), 1e-9), p, f[cerca].sum() / f[1:].sum(), c[0, 1], c[0, 2], c[0, 3]


if __name__ == '__main__':
    kn, rw, rp = 0.05, 0.0, 0.0
    print('   a     d    I   recur  inh  cruz | Hz medio  alterna  ritmo Hz  pureza   r(F,E)  r(izq,der)  r(F izq,E der)')
    op = dict(x.split("=") for x in sys.argv[1:] if "=" in x)
    L = lambda k, v: [float(x) for x in op.get(k, v).split(",")]
    for a, d, I, wr, wie, wcr in itertools.product(L("a", "0.002,0.004"), L("d", "0.5,1"), L("I", "4,6"), L("wr", "0.05,0.15"), L("wie", "0.1,0.3"), L("wcr", "0.05,0.15")):
        r = np.mean([medir(correr(18000, 30, 16, a, d, I, wr, 8, 0.25, wie, wcr, kn, rw, rp, s), 30) for s in range(2)], 0)
        if r[1] > 0.5 and 0.5 < r[2] < 2 and r[4] < -0.2 and r[5] < -0.2:
            print(f'{a:6.3f} {d:4.1f} {I:4.1f}  {wr:5.2f} {wie:5.2f} {wcr:5.2f} | {r[0]:6.1f}   {r[1]:6.2f}   {r[2]:6.2f}   {r[3]:6.2f}   {r[4]:+6.2f}   {r[5]:+6.2f}   {r[6]:+6.2f}', flush=True)
