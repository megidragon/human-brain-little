# -*- coding: utf-8 -*-
"""
¿Qué escribe la dopamina en la corteza motora: el premio o sus propias subidas y bajadas?

El cuerpo suelto, con una gota cada 15 s a hora fija.  Apunta cada 50 ms la dopamina fásica de M1 y lo que escribe, y
reparte lo escrito entre los 2 s que siguen a cada gota y el resto.

    ... python p100_dopamina.py [minutos=4]
"""
import sys

import numpy as np

from p38_imitacion import preparar
from entrenamiento.premio import Premio
from entrenamiento.sesion import PRESION_TONICA

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
cu, s = preparar('')
c, m, q = cu.c, s.m, cu.c.q
c.sueno.fija = PRESION_TONICA
m.libre, m._decidir_postura = (lambda x, z: True), (lambda: None)
m.colocar(20.0, 34.0, 0.0)
k = q.c_idx[('m1', 'I')]
kv = [q.c_idx[x] for x in q.c_idx if x[0] == 'accumbens']
pr = Premio('dulce', np.random.default_rng(0))
vta = np.concatenate([np.arange(*c.red.rango(n)) for n in c.red.buscar('gb.vta.*.DA')])
c.vigilar(vta)
D, A, V, G = [], [], [], []
orig = q.tick
ac = []


def tick(T):
    orig(T)
    if c.t % 50 == 0 and q.d_fasica is not None:
        ac.append(float(q.d_fasica[k]))


q.tick = tick
n = int(float(op.get('minutos', 4)) * 1200)
c0 = c.cuentas(vta).sum()
for i in range(n):
    obs = m.observar()
    pr.observacion(obs)
    ac.clear()
    a = cu.paso(obs)
    m.tras_accion(a)
    cab = a['cabeza']
    m.paso(np.stack([cu.esqueleto.q[l] for l in 'ID']), np.array([cab['giro'], cab['cabeceo'], cab['ladeo']]))
    if pr.desde is not None:
        pr.desde += 1
    if i > 400 and i % 300 == 0:
        pr.desde = 0
        G.append(i)
    c1 = c.cuentas(vta).sum()
    V.append((c1 - c0) / vta.size / 0.05)
    c0 = c1
    D.append(sum(ac))
    A.append((a.get('animo') or {}).get('DA_accumbens', np.nan))
D, V, G = np.array(D), np.array(V), np.array(G)
tras = np.zeros(n, bool)
for g in G:
    tras[g:g + 40] = True
sel = np.arange(n) > 400
print(f'neuronas de dopamina del ATV: {vta.size}; disparo {V[sel].mean():.1f} Hz, tras la gota (0,2-0,8 s) {np.mean([V[g + 4:g + 16].mean() for g in G]):.1f} Hz')
for nom, x in (('en los 2 s tras una gota', tras & sel), ('el resto', ~tras & sel)):
    print(f'{nom:26s} {x.sum() * 0.05 / 60:4.1f} min   escribe +{D[x & (D > 0)].sum():6.2f}  {D[x & (D < 0)].sum():6.2f}   tics que escriben {100 * (D[x] != 0).mean():.0f} %')
print('por gota:', ' '.join(f'{D[g:g + 40].sum():+.2f}' for g in G))
print('curva media tras la gota (cada 0,2 s):', ' '.join(f'{np.mean([D[g + j:g + j + 4].sum() for g in G]):+.2f}' for j in range(0, 40, 4)))
i = np.nonzero((D != 0) & ~tras & sel)[0]
print('fuera de las gotas, primeros sucesos (s):', np.round(i[:30] * 0.05, 1), np.round(D[i[:30]], 2))
