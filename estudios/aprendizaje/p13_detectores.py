# -*- coding: utf-8 -*-
"""Compara, sobre una grabación de p13_grabar.py, señales candidatas a dar permiso para consolidar.

    python p13_detectores.py p13_senal

Para cada candidata: el permiso medio en reposo (fracción del tiempo abierta), los segundos de permiso que da
una gota (en los 3 s siguientes, descontado el reposo) y cuántos segundos de reposo hacen falta para juntar el
permiso de una gota.  Cuanto mayor es esto último, mejor elige."""
import sys

import numpy as np

from comun import guardar


def filtro(x, tau_s, dt):
    if tau_s <= 0:
        return x
    k = 1.0 - np.exp(-dt / tau_s)
    y = np.empty_like(x)
    a = x[0] * 0
    for i in range(x.shape[0]):
        a = a + k * (x[i] - a)
        y[i] = a
    return y


def main():
    Z = np.load(f'datos/{sys.argv[1]}.npz')
    D, NA, G = Z['D'].astype(np.float64), Z['NA'].astype(np.float64), Z['G']
    k0, k1, dt = int(Z['k0']), int(Z['k1']), float(Z['dt']) / 1000.0
    comp = [str(x) for x in Z['comp']]
    rep = slice(k0, k1)
    act = np.nonzero(D[rep].std(0) > 0.01)[0]
    lados = {h: [i for i in act if comp[i].endswith('.' + h)] for h in 'ID'}
    g = np.nonzero(G)[0]
    n3 = int(3.0 / dt)
    post = np.zeros(D.shape[0], bool)
    for i in g:
        post[i:i + n3] = True
    out = {}

    def medir(nombre, P):
        """P: permiso por tic, (tics, compartimentos activos) o (tics,)."""
        P = P.reshape(P.shape[0], -1)
        r = P[rep].mean()
        por_gota = np.mean([(P[i:i + n3].mean(1) - r).sum() * dt for i in g])
        sin = np.mean([(P[i:i + n3].mean(1)).sum() * dt < 0.05 for i in g])
        equiv = por_gota / r if r > 0 else float('inf')
        out[nombre] = dict(reposo=float(r), s_por_gota=float(por_gota), reposo_equivalente_s=float(equiv), gotas_sin_permiso=float(sin))
        print(f'{nombre:58s} {100 * r:8.3f} % {por_gota:9.3f} s {equiv:10.0f} s {100 * sin:6.0f} %')

    print(f"{'candidata':58s} {'reposo':>10s} {'por gota':>11s} {'equivale a':>12s} {'gotas sin':>8s}")
    da = D[:, act]
    na = NA[:, act]
    for b in (0.35, 0.5):
        medir(f'hoy: |d| sobre {b} + NA sobre 0,5, por sitio', np.minimum(1, np.maximum(np.abs(da) - b, 0) + np.maximum(na - 0.5, 0)))
        medir(f'solo dopamina: |d| sobre {b}, por sitio', np.minimum(1, np.maximum(np.abs(da) - b, 0)))
    medir('solo noradrenalina sobre 0,5, por sitio', np.minimum(1, np.maximum(na - 0.5, 0)))
    mI, mD = D[:, lados['I']].mean(1), D[:, lados['D']].mean(1)
    glob = 0.5 * (mI + mD)
    for tau in (0.0, 0.3, 1.0):
        fI, fD, fG = filtro(mI, tau, dt), filtro(mD, tau, dt), filtro(glob, tau, dt)
        sdl, sdg = 0.5 * (fI[rep].std() + fD[rep].std()), fG[rep].std()
        for z in (2.0, 3.0, 4.0):
            medir(f'por lado, filtro {tau} s, sobre {z:g} d.t. ({z * sdl:.2f})',
                  np.stack([np.minimum(1, np.maximum(np.abs(fI) - z * sdl, 0)), np.minimum(1, np.maximum(np.abs(fD) - z * sdl, 0))], 1))
            medir(f'los dos lados juntos, filtro {tau} s, sobre {z:g} d.t. ({z * sdg:.2f})', np.minimum(1, np.maximum(np.abs(fG) - z * sdg, 0)))
            medir(f'el menor de los dos lados, filtro {tau} s, sobre {z:g} d.t. ({z * sdl:.2f})',
                  np.minimum(1, np.maximum(np.minimum(fI, fD) - z * sdl, 0)))
    print('d.t. en reposo: un lado %.3f, los dos juntos %.3f; correlación entre lados %.2f' % (mI[rep].std(), glob[rep].std(), np.corrcoef(mI[rep], mD[rep])[0, 1]))
    print('máximo medio tras la gota: un lado %.2f, los dos juntos %.2f' % (np.mean([mI[i:i + n3].max() for i in g]), np.mean([glob[i:i + n3].max() for i in g])))
    guardar('p13_detectores', out)


if __name__ == '__main__':
    main()
