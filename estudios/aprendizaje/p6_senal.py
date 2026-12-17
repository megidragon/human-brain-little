# -*- coding: utf-8 -*-
"""Premio frente a ruido en la señal de dopamina de dos grabaciones (con gotas y sin ellas).

    python p6_senal.py CON_GOTAS SIN_GOTAS [minutos_que_se_descartan=1]
"""
import sys

import numpy as np

from comun import DATOS, guardar
import os


def carga(n):
    D = np.load(os.path.join(DATOS, n + '.npz'))
    return D['X'], list(D['cols']), float(D['dt_ms'])


def main():
    con, sin = sys.argv[1], sys.argv[2]
    desc = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    out = {}
    Xc, cols, dt = carga(con)
    Xs, _, _ = carga(sin)
    k0 = int(desc * 60000 / dt)
    gotas = np.nonzero(Xc[:, cols.index('gota')] > 0)[0]
    gotas = gotas[(gotas > k0) & (gotas < Xc.shape[0] - int(3000 / dt))]
    print(f'{con}: {gotas.size} gotas en {(Xc.shape[0] - k0) * dt / 60000:.0f} min; {sin}: sin gotas')
    for k in [c for c in cols if c.startswith('d_')]:
        i = cols.index(k)
        ds, dc = Xs[k0:, i], Xc[:, i]
        sd = float(ds.std())
        n_post = int(1500 / dt)
        curva = np.mean([dc[g:g + n_post] for g in gotas], axis=0)
        pico, t_pico = float(curva.max()), float(curva.argmax() * dt / 1000)
        # el pico de cada gota (máximo en 1 s) frente al máximo de ventanas de 1 s tomadas al azar sin gotas
        n1 = int(1000 / dt)
        mg = np.array([dc[g:g + n1].max() for g in gotas])
        rng = np.random.default_rng(1)
        az = rng.integers(0, ds.size - n1, 2000)
        ma = np.array([ds[a:a + n1].max() for a in az])
        res = dict(sd_reposo=sd, pico_medio=pico, t_pico_s=t_pico, pico_sobre_sd=pico / sd,
                   fuera={f'{b:g}': float((np.abs(ds) > b).mean()) for b in (0.15, 0.2, 0.3, 0.5)},
                   gotas_sobre={f'{b:g}': float((mg > b).mean()) for b in (0.15, 0.2, 0.3, 0.5)},
                   azar_sobre={f'{b:g}': float((ma > b).mean()) for b in (0.15, 0.2, 0.3, 0.5)},
                   auc=float((mg[:, None] > ma[None, :]).mean()))
        out[k] = res
        print(f"  {k:16s} ruido (d. t.) {sd:.3f}  pico tras la gota {pico:+.3f} a {t_pico:.2f} s  = {pico / sd:.1f} veces el ruido;"
              f"  separación gota/azar {res['auc']:.2f}")
        print('      |d| en reposo por encima de  ' + '  '.join(f"{b}: {100 * v:.1f} %" for b, v in res['fuera'].items()))
        print('      gotas cuyo pico pasa de      ' + '  '.join(f"{b}: {100 * v:.0f} %" for b, v in res['gotas_sobre'].items()))
        print('      ventanas al azar que pasan   ' + '  '.join(f"{b}: {100 * v:.0f} %" for b, v in res['azar_sobre'].items()))
    for k in [c for c in cols if c.startswith('hz_vta') or c.startswith('hz_snc')]:
        i = cols.index(k)
        x = Xs[k0:, i]
        n = int(500 / dt)
        v = x[:x.size // n * n].reshape(-1, n).mean(1)
        print(f'  {k}: {x.mean():.2f} Hz, d. t. en ventanas de 0,5 s {v.std():.2f} Hz')
        out[k] = dict(hz=float(x.mean()), sd_05s=float(v.std()))
    guardar(f'p6_senal_{con}', out)


if __name__ == '__main__':
    main()
