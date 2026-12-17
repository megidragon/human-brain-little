# -*- coding: utf-8 -*-
"""Qué parámetros de Izhikevich dan ráfagas largas (cientos de ms) separadas por silencios.

Una neurona suelta con el mismo paso de integración del núcleo, corriente constante y ruido blanco.  Para cada
juego (a, c, d) busca la corriente que da unos 4 Hz de media y dice cómo se reparten sus espigas: cuánto duran
las ráfagas (espigas separadas menos de 60 ms), cuántas espigas tienen y cada cuánto llegan.

    python p18_rafagas.py"""
import numpy as np
from numba import njit


@njit(cache=True)
def simular(a, b, c, d, i0, sig, n, semilla):
    np.random.seed(semilla)
    v, u = -65.0, -13.0
    esp = np.zeros(n, np.bool_)
    for t in range(n):
        ii = i0 + sig * np.random.randn()
        v = v + 0.5 * (0.04 * v * v + 5.0 * v + 140.0 - u + ii)
        if v < 30.0:
            v = v + 0.5 * (0.04 * v * v + 5.0 * v + 140.0 - u + ii)
        if v < -100.0:
            v = -100.0
        u += a * (b * v - u)
        if v >= 30.0:
            v = c
            u += d
            esp[t] = True
    return esp


def resumen(esp):
    t = np.nonzero(esp)[0]
    if t.size < 5:
        return None
    hz = t.size / (esp.size / 1000.0)
    corte = np.nonzero(np.diff(t) > 60)[0]
    ini = np.concatenate(([0], corte + 1))
    fin = np.concatenate((corte, [t.size - 1]))
    n = fin - ini + 1
    dur = t[fin] - t[ini]
    larg = n >= 4
    return hz, float(np.mean(n)), float(np.mean(esp.size / max(1, larg.sum()))) / 1000.0, \
        float(np.median(dur[larg])) if larg.any() else 0.0, float(np.median(n[larg])) if larg.any() else 0.0, \
        float(n[larg].sum() / t.size)


def main():
    T = 120000
    print(' a      b     c     d    ruido   I    Hz   esp/ráf  s entre ráfagas  dur. ráfaga ms  esp en ella  parte en ráfagas')
    for (a, b, c, d) in ((0.02, 0.2, -55, 4), (0.02, 0.2, -50, 2), (0.005, 0.2, -50, 1), (0.002, 0.2, -50, 0.5),
                         (0.002, 0.2, -50, 1), (0.002, 0.2, -45, 0.5), (0.001, 0.2, -50, 0.5), (0.002, 0.2, -50, 0.25),
                         (0.001, 0.2, -45, 0.25), (0.0005, 0.2, -50, 0.25), (0.002, 0.25, -50, 0.5)):
        for sig in (1.0, 3.0):
            lo, hi = -2.0, 20.0
            for _ in range(18):
                mid = 0.5 * (lo + hi)
                r = simular(a, b, c, d, mid, sig, 30000, 1).sum() / 30.0
                if r > 4.0:
                    hi = mid
                else:
                    lo = mid
            r = resumen(simular(a, b, c, d, hi, sig, T, 2))
            if r:
                print(f'{a:6.4f} {b:4.2f} {c:5.0f} {d:5.2f} {sig:5.1f} {hi:6.2f} {r[0]:5.1f} {r[1]:7.1f} {r[2]:12.1f} {r[3]:14.0f} {r[4]:12.0f} {r[5]:12.2f}')


if __name__ == '__main__':
    main()
