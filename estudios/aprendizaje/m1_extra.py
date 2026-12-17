# -*- coding: utf-8 -*-
"""Complemento de m1_analizar: de dónde sale el ruido de la dopamina y de dónde el movimiento."""
import os

import numpy as np

from comun import DATOS, guardar

z = np.load(os.path.join(DATOS, 'm1_nada.npz'))
X, cols = z['X'], [str(c) for c in z['cols']]
col = {n: i for i, n in enumerate(cols)}
s = 20.0
out = {}
# ---- dopamina sin premio
d = X[:, col['d_putamen_I']]
da = X[:, col['DA_putamen_I']]
ac = [float(np.corrcoef(d[:-k], d[k:])[0, 1]) for k in (2, 5, 10, 20, 40, 100)]
print(f'sin premio: d del putamen I media {d.mean():+.3f}, desviación {d.std():.3f}; dopamina (1 = tónica) media {da.mean():.3f}, '
      f'desviación {da.std():.3f}, mín {da.min():.2f}, máx {da.max():.2f}')
print('  autocorrelación de d a 0,1 0,25 0,5 1 2 5 s:', [round(a, 2) for a in ac])
print(f'  fracción del tiempo con |d| > 0,2: {(np.abs(d) > 0.2).mean():.2f}; con d > 0,3: {(d > 0.3).mean():.2f}')
for k in ('vta_I', 'snc_I'):
    x = X[:, col[f'hz_{k}']]
    xs = np.convolve(x, np.ones(10) / 10, 'same')
    print(f'  {k}: tasa en ventanas de 0,5 s: media {xs.mean():.2f} Hz, desviación {xs.std():.2f} Hz (6 neuronas; Poisson daría {np.sqrt(xs.mean() / (0.5 * 6)):.2f})')
out['d_sin_premio'] = dict(media=float(d.mean()), desv=float(d.std()), autocorr=ac, da_desv=float(da.std()))
# ---- el movimiento: ¿qué estación explica la tasa de las motoneuronas del brazo?
mot = X[:, col['hz_moto_hombro_flexor_D']] + X[:, col['hz_moto_codo_flexor_D']]
print('\ncorrelación cruzada con la tasa de los flexores del brazo derecho (la estación va por delante `lag`):')
out['cruzada'] = {}
for k in ('m1_et_brazo_I', 'm1_et_I', 'm1_it_I', 'vl_I', 'gpi_I', 'put_d1_I', 'put_d2_I'):
    x = X[:, col[f'hz_{k}']]
    fila = []
    for lag in (0, 1, 2, 4, 6, 10, 20):
        a, b = (x[:-lag], mot[lag:]) if lag else (x, mot)
        fila.append(round(float(np.corrcoef(a, b)[0, 1]), 3))
    out['cruzada'][k] = fila
    print(f'  {k:16s} lag 0, 50, 100, 200, 300, 500, 1000 ms: {fila}')
# la mano: cuánto tiempo pasa levantada
for lado in 'DI':
    m = X[:, col[f'mano_{lado}']]
    print(f'mano {lado}: media {m.mean():.4f}, p50 {np.percentile(m, 50):.4f}, p90 {np.percentile(m, 90):.4f}, p99 {np.percentile(m, 99):.4f}, máx {m.max():.3f}')
# varianza de la tasa de las motoneuronas en ventanas de 250 ms frente a Poisson
for k in ('moto_hombro_flexor_D', 'moto_codo_flexor_D'):
    x = X[:, col[f'hz_{k}']]
    xs = x.reshape(-1, 5)[: x.size // 5].mean(1) if x.size % 5 == 0 else x[: x.size // 5 * 5].reshape(-1, 5).mean(1)
    print(f'{k}: en ventanas de 250 ms, media {xs.mean():.2f} Hz, desviación {xs.std():.2f} (Poisson con 2 neuronas: {np.sqrt(xs.mean() / (0.25 * 2)):.2f})')
guardar('m1_extra', out)
