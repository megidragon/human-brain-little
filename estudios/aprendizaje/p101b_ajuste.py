# -*- coding: utf-8 -*-
"""Banco p101 con el ruido del cerebro: ¿qué tamaño de exploración y qué paso aprenden mejor?   python p101b_ajuste.py [ruido=3]"""
import sys

import numpy as np

from p101_sentido import mascara, vida

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
RUIDO, MIN = float(op.get('ruido', 3)), float(op.get('minutos', 30))


def una(s, eta, semilla):
    o, W, g = vida(np.zeros((6, 7)), RUIDO, MIN, semilla, mascara('pierna'), False, s, eta)
    return o, vida(W, RUIDO, 2, 99)[0].mean()


if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(3) as P:
        R = {(s, e): [P.apply_async(una, (s, e, k)) for k in range(3)] for s in (0.5, 1.0, 2.0) for e in (0.05, 0.1, 0.2)}
        for (s, e), rs in R.items():
            v = [r.get() for r in rs]
            m = np.mean([x[0] for x in v], 0).reshape(6, -1).mean(1)
            print(f'exploración {s:g} paso {e:g}: ' + ' '.join(f'{x:5.1f}' for x in m) + '   sin explorar ' + ' '.join(f'{x[1]:.0f}' for x in v), flush=True)
