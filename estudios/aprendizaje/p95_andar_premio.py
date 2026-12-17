# -*- coding: utf-8 -*-
"""
¿Enseña el premio a andar?  El cerebro entero, suelto en campo abierto, sin maestro.

El cuerpo recibe una gota dulce cuando en el último segundo (una zancada) ha avanzado más que de costumbre (por encima
del percentil 80 de su último minuto).  Con o sin un ritmo innato flojo en la médula (provisional: una corriente de dos
tiempos en la capa premotora, igual para los seis músculos de cada pierna, como en p94_palanca.py).
  contingente  la gota sigue al avance
  acoplado     las gotas de otra sesión (gotas=SALIDA), corridas 7,3 s: las mismas, sin relación con lo que hace

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo python p95_andar_premio.py SALIDA MODO [ritmo=4] [minutos=14] [linea=3] [cola=3] [gotas=SALIDA]
"""
import collections
import math
import sys
import time

import numpy as np

from p38_imitacion import grupos, preparar
from p91_marcha_cerebro import JUNTAS
from p94_palanca import TIPOS, paso_innato

SALIDA, MODO = sys.argv[1], sys.argv[2]
op = dict(x.split('=') for x in sys.argv[3:])
RITMO, LINEA, MIN, COLA = float(op.get('ritmo', 4)), float(op.get('linea', 3)), float(op.get('minutos', 14)), float(op.get('cola', 3))
MEDIA, PCT = float(op.get('media', 1)), float(op.get('pct', 80))      # s de avance que juzga la gota, y su listón
TIC = 0.05
TRAZA = []


def main():
    from entrenamiento.premio import Premio
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.sueno.fija = PRESION_TONICA
    if 'plast' in op:                                   # velocidad del resto del aprendizaje (0: solo explora y aprende M1)
        c.q.plast = float(op['plast'])
    if 'semilla' in op:                                 # otro ruido y otra exploración en el mismo cerebro
        r.semilla = int(op['semilla'])
    m.libre = lambda x, z: True
    m._decidir_postura = lambda: None                   # en campo abierto no hay donde sentarse
    m.colocar(20.0, 34.0, 0.0)
    G = grupos(r)
    pm = {(j, t, h): G[f'pm_{j}_{t}_{h}'] for j in JUNTAS for t in TIPOS for h in 'ID'}
    et = {(j, t): np.concatenate([G[f"et_{'flex' if t == 'flexor' else 'ext'}_{j}_{h}"] for h in 'ID']) for j in JUNTAS for t in TIPOS}
    mo = {(j, t): np.concatenate([G[f'moto_{j}_{t}_{h}'] for h in 'ID']) for j in JUNTAS for t in TIPOS}
    todo = np.concatenate(list(et.values()) + list(mo.values()))
    cortes = np.concatenate([[0], np.cumsum([v.size for v in list(et.values()) + list(mo.values())])[:-1]])
    tam = np.array([v.size for v in list(et.values()) + list(mo.values())])
    c.vigilar(todo)
    premio = Premio('dulce', np.random.default_rng(7))
    n_lin, n_pre, n_col = (int(x * 60 / TIC) for x in (LINEA, MIN, COLA))
    n_bor = n_col if c._mapa is not None else 0          # al final se borra lo aprendido en el mapa muscular
    n = n_lin + n_pre + n_col + n_bor
    ajenas = None
    if MODO == 'acoplado':
        g = np.load(f'datos/p95_{op["gotas"]}.npz')['gotas'].astype(int)
        ajenas = set((n_lin + (g - n_lin + int(7.3 / TIC)) % n_pre).tolist())
    c.al_dia('ibias')
    puesto = np.zeros(r.ibias.size, r.ibias.dtype)
    tramos = [(int(v[0]), int(v[-1]) + 1) for v in pm.values()]
    dosis = [0.0]
    if c._mapa is not None:                             # cuánta dopamina escribe en M1
        orig_m = c._mapa_marca

        def marca_m(T):
            if c.aprendizaje and c.q.d_fasica is not None:
                dosis[0] += float(c.q.d_fasica[c._mapa['comp'][0]])
            orig_m(T)
            if 'traza' in op and c.aprendizaje:
                TRAZA.append((c.t, *[float(c.q.d_fasica[c._mapa['comp'][i]]) for i in (0, -1)], *c._mapa['media']))
        c._mapa_marca = marca_m
    elif c._expl is not None:
        orig = c._explora_marca

        def marca(T):
            if c.aprendizaje and c.q.d_fasica is not None:
                dosis[0] += float(c.q.d_fasica[c._expl['comp'][0]])
            orig(T)
        c._explora_marca = marca
    ventana, historia = collections.deque(maxlen=int(MEDIA / TIC)), collections.deque(maxlen=1200)
    av, gotas, espera = np.zeros(n), [], 0
    cuenta0, filas, t0 = np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes), [], time.time()
    flags = c.aprendizaje, c.estructural
    for k in range(n):
        dentro = n_lin <= k < n_lin + n_pre
        c.aprendizaje, c.estructural = flags if dentro else (False, False)
        if n_bor and k == n - n_bor:
            if op.get('guardar'):
                c.guardar(f'datos/estado_p95_{SALIDA}')
            np.save(f'datos/p95_{SALIDA}_mapa.npy', c._mapa['w'])
            c._mapa['w'][:] = 0.0
            if c._expl is not None:
                np.save(f'datos/p95_{SALIDA}_tono.npy', c._expl['tono'])
                c._expl['tono'][:] = 0.0
        if RITMO:
            for i, I in paso_innato(k * TIC, pm, RITMO):
                if I != puesto[i[0]]:                   # solo esas neuronas: la homeostasis y la exploración tocan las demás
                    r.ibias[i] += I - puesto[i[0]]
                    puesto[i] = I
            c.gpu.subir_tramos('ibias', tramos)
        obs = m.observar()
        premio.observacion(obs)
        accion = cu.paso(obs)
        m.tras_accion(accion)
        cab = accion['cabeza']
        m.paso(np.stack([cu.esqueleto.q[l] for l in 'ID']), np.array([cab['giro'], cab['cabeceo'], cab['ladeo']]))
        av[k] = m.v * TIC
        ventana.append(av[k])
        x = sum(ventana)
        if premio.desde is not None:
            premio.desde += 1
        espera = max(0, espera - 1)
        if dentro:
            if ajenas is not None:
                dar = k in ajenas
            else:
                dar = espera == 0 and len(historia) >= 400 and x > 0 and x > np.percentile(np.fromiter(historia, float), PCT)
            if dar:
                gotas.append(k)
                premio.desde, espera = 0, 60
        historia.append(x)
        if (k + 1) % 1200 == 0:
            cta = np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes)
            hz = (cta - cuenta0) / tam / 60.0
            cuenta0 = cta
            dosis_min, dosis[0] = dosis[0], 0.0
            cons = getattr(c, 'consigna', None)
            cs = [] if cons is None else [float(np.mean(cons[v])) for v in et.values()]
            fase = 'línea' if k < n_lin else 'premio' if dentro else 'borra' if n_bor and k >= n - n_bor else 'cola'
            mm = av[k - 1199:k + 1].sum()
            filas.append(np.r_[(k + 1) / 1200, mm, hz, cs])
            print(f'{(k + 1) // 1200:3d} {fase:6s} {mm:+6.1f} m  gotas {sum(1 for g in gotas if g > k - 1200):2d}  M1 ' + ' '.join(f'{v:4.1f}' for v in hz[:6])
                  + f'  dosis {dosis_min:5.1f}' + '  moto ' + ' '.join(f'{v:4.1f}' for v in hz[6:]) + ('  consigna ' + ' '.join(f'{v:4.2f}' for v in cs) if cs else '') + (f"  |mapa| {np.abs(c._mapa['w']).mean():.2f}" if c._mapa is not None else '') + f'  ({time.time() - t0:.0f} s)', flush=True)
    np.savez_compressed(f'datos/p95_{SALIDA}.npz', av=av, gotas=np.array(gotas), filas=np.array(filas))
    if TRAZA:
        np.save(f'datos/p95_{SALIDA}_traza.npy', np.array(TRAZA, np.float32))
    f = np.array(filas)[:, 1]
    a, b = int(LINEA), int(LINEA + MIN)
    print(f'{SALIDA} {MODO} ritmo {RITMO:g}: antes {f[:a].mean():+.1f}   últimos 4 min con premio {f[b - 4:b].mean():+.1f}   después, sin premio {f[b:b + int(COLA)].mean():+.1f}' + (f'   borrado {f[b + int(COLA):].mean():+.1f}' if n_bor else '') + ' m/min')


if __name__ == '__main__':
    main()
