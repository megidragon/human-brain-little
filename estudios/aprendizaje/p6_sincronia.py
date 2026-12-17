# -*- coding: utf-8 -*-
"""Qué poblaciones de todo el encéfalo disparan a la vez que las neuronas de dopamina (o justo antes).

    [P6_N_DA=60 P6_AFER=1] python p6_sincronia.py [segundos=120]
"""
import sys

import numpy as np

import comun
from comun import cerebro, guardar


def main():
    seg = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    c = cerebro(hilos=6)
    r = c.red
    c.sueno.fija = 0.0
    P = len(r.nombres)
    pasos = int(seg * 100)
    X = np.zeros((pasos, P), np.float32)
    prev = r.pop_cuenta[:P].copy()
    for k in range(pasos):
        c.avanzar(10)
        X[k] = r.pop_cuenta[:P] - prev
        prev = r.pop_cuenta[:P].copy()
    X = X[500:]
    y = X[:, r.nombres.index('gb.vta.I.DA')]
    n = int(r.pop_n[r.nombres.index('gb.vta.I.DA')])
    print(f'gb.vta.I.DA: {n} neuronas, {y.mean() / n * 100:.2f} Hz; espigas por tramo de 10 ms: media {y.mean():.2f}, '
          f'varianza {y.var():.2f} (Poisson: {y.mean():.2f}); tramos con más de {n // 4} espigas: {100 * (y > n // 4).mean():.2f} %')
    filas = []
    for i, nom in enumerate(r.nombres):
        x = X[:, i]
        if x.std() == 0 or x.sum() < 200:
            continue
        cs = [float(np.corrcoef(x[:x.size - d], y[d:])[0, 1]) for d in (0, 1, 2, 3)]
        filas.append((max(cs, key=abs), nom, int(r.pop_n[i]), float(x.mean() / r.pop_n[i] * 100), cs))
    filas.sort(key=lambda f: -abs(f[0]))
    print('Las 30 poblaciones más correlacionadas (tramos de 10 ms; desfases 0, 10, 20 y 30 ms antes):')
    for _, nom, npob, hz, cs in filas[:30]:
        print(f'  {nom:34s} n {npob:6d} {hz:7.2f} Hz   r = ' + ', '.join(f'{v:+.2f}' for v in cs))
    por = {}
    for m, nom, *_ in filas:
        por.setdefault(nom.split('.')[0], []).append(abs(m))
    print('Correlación media (valor absoluto) por división: ' + ', '.join(f'{k} {np.mean(v):.2f} ({len(v)})' for k, v in sorted(por.items())))
    guardar(f'p6_sincronia_{comun.ETIQUETA if comun.N_DA else 6}', [dict(pob=nom, n=npob, hz=hz, r=cs) for _, nom, npob, hz, cs in filas[:60]])


if __name__ == '__main__':
    main()
