# -*- coding: utf-8 -*-
"""¿Qué queda escrito en el mapa muscular y en el tono tras una sesión, y cuánto depende de las gotas?

Solo lee los vectores y resúmenes versionados en estudios/aprendizaje/datos; no simula ni escribe nada.

    python docs/coordinacion/claude/analisis_mapas.py

1. Parecido (coseno) entre lo aprendido en las cuatro sesiones de mapa6.sh (p95_k_*): con premio y con las mismas
   gotas a destiempo, semillas 1 y 2.
2. Sobre la traza de una sesión real (p95_tr_traza.npy: dopamina fásica y exploración cada 50 ms), lo que escribe la
   regla del motor (Cerebro._mapa_marca con Cerebro._mensaje) frente a lo que escribiría con las mismas subidas de
   dopamina corridas en el tiempo, y con una línea de base restada.
3. Las series por minuto del par mano1: cuánto se mueven a la vez la sesión con premio y su control.
"""
import json
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[3] / 'estudios' / 'aprendizaje' / 'datos'


def cos(a, b):
    a, b = np.ravel(a), np.ravel(b)
    return float(a @ b / np.linalg.norm(a) / np.linalg.norm(b))


print('1. Parecido entre lo aprendido (coseno; 1 = el mismo vector, 0 = sin relación)')
ses = ('con1', 'aco1', 'con2', 'aco2')
M = {k: np.load(D / f'p95_k_{k}_mapa.npy') for k in ses}
T = {k: np.load(D / f'p95_k_{k}_tono.npy') for k in ses}
for i, a in enumerate(ses):
    for b in ses[i + 1:]:
        print(f'   {a}-{b}: mapa {cos(M[a], M[b]):+.2f}   tono {cos(T[a], T[b]):+.2f}')
otra = np.load(D / 'p95_i_sinplast_mapa.npy')
print('   otra sesión de otro día (p95_i_sinplast) con cada una: ' + '  '.join(f'{k} {cos(otra, M[k]):+.2f}' for k in ses))
print('   |mapa| medio: ' + '  '.join(f'{k} {np.abs(M[k]).mean():.2f}' for k in ses)
      + '   en el tope (-3 o 2): ' + '  '.join(f'{k} {int(((M[k] <= -2.9) | (M[k] >= 1.9)).sum())}' for k in ses) + ' de 160')
P = {k: np.load(D / f'p102_w1_{k}.npy') for k in ('premio', 'premio_s1', 'azar', 'azar_s1')}
print('   p102 (premio perfecto, 6 x 7): premio-premio_s1 %+.2f (tono %+.2f)   azar-azar_s1 %+.2f   premio-azar %+.2f   premio_s1-azar_s1 %+.2f'
      % (cos(P['premio'], P['premio_s1']), cos(P['premio'][:, 0], P['premio_s1'][:, 0]), cos(P['azar'], P['azar_s1']),
         cos(P['premio'], P['azar']), cos(P['premio_s1'], P['azar_s1'])))
print('   |W| medio en p102: ' + '  '.join(f'{k} {np.abs(v).mean():.2f}' for k, v in P.items()))

print('\n2. La regla sobre una traza real (p95_tr_traza.npy)')
tr = np.load(D / 'p95_tr_traza.npy').astype(np.float64)
t, d, X = tr[:, 0], tr[:, 1:3], tr[:, 3:]
print(f'   {len(t)} pasos de {t[1] - t[0]:.0f} ms ({len(t) * (t[1] - t[0]) / 60000:.0f} min); dopamina fásica > 0 el {100 * (d > 0).mean():.0f} % del tiempo')
msg = np.maximum(d, 0.0)
msg = msg / (msg + 0.5)                                   # Cerebro._mensaje


def ac(lag):
    a, b = X[:-lag] - X[:-lag].mean(0), X[lag:] - X[lag:].mean(0)
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


print('   la exploración se parece a sí misma: ' + '  '.join(f'{s:g} s {ac(int(round(s / 0.05))):+.2f}' for s in (2, 4, 7.3, 15, 30, 60))
      + f'   (teoría a 7,3 s: {5 * np.exp(-7.3 / 5) - 4 * np.exp(-7.3 / 4):+.2f})')
for h in (0, 1):
    x, m = X[:, h::2], msg[:, h]                          # las conexiones de un hemisferio y su dopamina
    w = (m[:, None] * x).sum(0)
    alto = m > 0.5
    print(f'   hemisferio {"ID"[h]}: parecido de lo escrito con la suma de la exploración sin más {cos(w, x.sum(0)):+.2f}; '
          f'escrito con el mensaje por encima de 0,5 ({100 * alto.mean():.0f} % del tiempo) {np.linalg.norm((m[alto, None] * x[alto]).sum(0)):.0f}, '
          f'en el resto {np.linalg.norm((m[~alto, None] * x[~alto]).sum(0)):.0f}')
    base = m - m.mean()
    wb = (base[:, None] * x).sum(0)
    for s in (7.3, 30, 120):
        k = int(round(s / 0.05))
        print(f'      mismas subidas corridas {s:5.1f} s: parecido con lo escrito {cos(w, (np.roll(m, k)[:, None] * x).sum(0)):+.2f}'
              f'   restando la media de la dopamina: {cos(wb, (np.roll(base, k)[:, None] * x).sum(0)):+.2f}')
    print(f'      tamaño de lo escrito: {np.linalg.norm(w):.0f}; restando la media: {np.linalg.norm(wb):.0f}')

print('\n3. El par mano1 (regla nueva, sin consigna), minuto a minuto')
F = {k: json.loads((D / f'mano1_{k}.json').read_text(encoding='utf-8'))['filas'] for k in ('con', 'aco')}
S = {(k, c): np.array([f[c] for f in F[k]]) for k in F for c in ('mano', 'control', 'hecho', 'hecho_control')}
for c in ('mano', 'control'):
    print(f'   {c}: correlación entre la sesión con premio y su control, minutos 3 a 20: {np.corrcoef(S["con", c][2:], S["aco", c][2:])[0, 1]:+.2f}'
          f'; de los cambios de un minuto al siguiente: {np.corrcoef(np.diff(S["con", c]), np.diff(S["aco", c]))[0, 1]:+.2f}')
for k in ('con', 'aco'):
    dif = S[k, 'hecho'] - S[k, 'hecho_control']
    i = int(np.argmax(dif))
    print(f'   {k}: tiempo sobre el listón, mano premiada menos la otra, máximo en el minuto {i + 1}: '
          f'{S[k, "hecho"][i]:.2f} frente a {S[k, "hecho_control"][i]:.2f}; media de los minutos 3 a 18: {dif[2:18].mean():+.2f}')
