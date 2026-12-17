# -*- coding: utf-8 -*-
"""Con la grabación de p22_credito.py: cuánto escribiría la regla de premio en cada grupo de M1 según la forma de
la traza de elegibilidad.  La traza de un grupo se aproxima por su tasa filtrada con el núcleo; el cambio de peso,
por la suma de dopamina (fuera de su banda y menos su media) por traza.  Se da el cambio del mapa de los flexores
del brazo y el de los extensores en relación con el del resto: lo que importa es que se separen.

    python p22_nucleo.py GRABACION"""
import os
import sys

import numpy as np

from comun import DATOS

DT = 0.05


def nucleo(t1, t2, n=120):
    t = np.arange(n) * DT
    if t1 <= 0:
        k = np.exp(-t / t2)
    else:
        k = np.exp(-t / t2) - np.exp(-t / t1)
    return k / k.sum()


def main():
    z = np.load(os.path.join(DATOS, sys.argv[1] + '.npz'))
    X, claves = z['X'], [str(x) for x in z['claves']]
    col = {k: 3 + i for i, k in enumerate(claves)}
    d = X[:, col['da_m1']].astype(np.float64)
    print('núcleo (subida, caída) s     banda  media   brazo/resto   ext/resto   (brazo-ext)/|resto|')
    for banda in (0.0, 0.5):
        for media in (False, True):
            dd = np.sign(d) * np.maximum(np.abs(d) - banda, 0.0)
            if media:
                m = np.zeros_like(dd)
                a = 0.0
                for i in range(len(dd)):
                    a += (dd[i] - a) * (DT / 60.0)
                    m[i] = a
                dd = dd - m
            for t1, t2 in ((0, 0.6), (0, 1.5), (0.3, 1.0), (0.5, 1.5), (1.0, 2.0), (0.3, 0.6)):
                k = nucleo(t1, t2)
                dw = {}
                for g in ('brazo', 'ext', 'resto'):
                    x = X[:, col[g]].astype(np.float64)
                    e = np.convolve(x, k)[:len(x)]
                    dw[g] = float((dd * e).sum())
                print(f'   {t1:4.1f} {t2:4.1f}              {banda:4.1f}   {"sí" if media else "no"}   '
                      f'{dw["brazo"] / dw["resto"]:+9.3f}   {dw["ext"] / dw["resto"]:+9.3f}   {(dw["brazo"] - dw["ext"]) / abs(dw["resto"]):+9.3f}   (resto {dw["resto"]:+.1f})')


if __name__ == '__main__':
    main()
