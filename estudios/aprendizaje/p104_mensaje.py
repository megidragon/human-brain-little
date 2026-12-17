# -*- coding: utf-8 -*-
"""¿Lleva la dopamina a M1 el mensaje de la gota?  Lo que escribe en el mapa frente a lo que escribiría un premio perfecto.
    python p104_mensaje.py SALIDA   (una sesión de p95 con traza=1)"""
import sys

import numpy as np

z, T = np.load(f'datos/p95_{sys.argv[1]}.npz'), np.load(f'datos/p95_{sys.argv[1]}_traza.npy')
t, d, M = T[:, 0], T[:, 1:3], T[:, 3:]
n = M.shape[1] // 2
hemi = [np.arange(0, M.shape[1], 2), np.arange(1, M.shape[1], 2)]
dt = 50
g = z['gotas'] * 50 - (len(z['av']) * 50 - (t[-1] - t[0])) + t[0] if False else None
ini = t[0] - z['ini'] if 'ini' in z else t[0]
k_gota = (z['gotas'] - z['gotas'].min())
k0 = int(round(float(sys.argv[2]) * 60 / 0.05)) if len(sys.argv) > 2 else 1200
G = (z['gotas'] - k0).astype(int)
G = G[(G > 0) & (G < len(t) - 40)]
tras = np.zeros(len(t), bool)
for k in G:
    tras[k:k + 40] = True
for h in (0, 1):
    X, D = M[:, hemi[h]], d[:, h]
    ideal = X[G].sum(0)
    real, bien, mal = (D[:, None] * X).sum(0), (D[tras, None] * X[tras]).sum(0), (D[~tras, None] * X[~tras]).sum(0)
    por = np.array([D[k:k + 40].sum() for k in G])
    print(f'M1 {"ID"[h]}: {len(G)} gotas, dosis por gota {por.mean():.1f} ± {por.std():.1f}; fuera de las gotas +{D[~tras].clip(0).sum():.0f} {D[~tras].clip(max=0).sum():.0f}')
    print(f'      parecido de lo escrito con lo ideal: todo {np.corrcoef(real, ideal)[0, 1]:+.2f}   en las gotas {np.corrcoef(bien, ideal)[0, 1]:+.2f}   fuera {np.corrcoef(mal, ideal)[0, 1]:+.2f}'
          f'   tamaño: gotas {np.linalg.norm(bien):.1f}  fuera {np.linalg.norm(mal):.1f}  ideal x dosis {np.linalg.norm(ideal) * por.mean():.1f}')
