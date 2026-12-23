# -*- coding: utf-8 -*-
"""P128. Lo que se aprende en una postura, ¿cuánto se aplica también en las demás?

La regla del cerebelo cambia una sinapsis cuando la fibra paralela dispara y llega el error: el cambio es (error) x (lo que disparaba cada fibra).
Lo que una corrección aprendida en la postura A mueve en la postura B es, entonces, el producto de las dos actividades, y no hace falta enseñar nada
para saberlo: basta con grabar las fibras paralelas mientras el cuerpo pasa por posturas al azar.  De ahí salen dos números por población:

  contagio    lo que una corrección hace en una postura cualquiera, partido por lo que hace en la suya (1: la misma en todas; 0: solo en la suya)
  pendiente   cuánto más despacio que una orden constante se aprende una que cambia con la postura (de cada articulación): 1/pendiente veces.
              Es la parte de la actividad que sigue a la articulación, al cuadrado, partida por la que no sigue a nada

Los dos se sacan de momentos distintos (los pares A, B no comparten espigas), así que el azar de las espigas no los infla.

    CEREBRO_GUIA=... python p128_especificidad.py PLANTILLA LECCION[,LECCION…] [seg=120] [n=8000] [semilla=1] [salida=NOMBRE] [guarda=PREFIJO]
"""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)
import p127_informacion as p127                                  # noqa: E402

POBS = ['ent.propio.*.cuerpo', 'ent.tacto.*.cuerpo', 'pon.np.*.motor', 'cbl.ant.I.granulo', 'cbl.ant.D.granulo', 'cbl.VIII.I.granulo', 'cbl.VIII.D.granulo']
DT = 0.02


def contagio(X, cerca=(5, 11), lejos=250):
    """X: espigas por turno.  Producto medio entre momentos separados 100-200 ms (misma postura, otras espigas) y entre momentos lejanos."""
    X = X.astype(np.float32)
    N = X.sum(1) + 1e-9
    a = sum(float((X[:-d] * X[d:]).sum()) for d in range(*cerca))
    A = sum(float((N[:-d] * N[d:]).sum()) for d in range(*cerca))
    rng, b, B = np.random.default_rng(0), 0.0, 0.0
    for d in rng.integers(lejos, len(X) - 100, 60):
        b += float((X[:-d] * X[d:]).sum())
        B += float((N[:-d] * N[d:]).sum())
    return (b / B) / (a / A) if a > 0 and B > 0 else float('nan')


def pendiente(X, Z, trozo=250):
    """Por articulación: (parte de la actividad que la sigue)² / (parte constante)².  Los trozos pares y los impares de la sesión, por separado."""
    X = X.astype(np.float64)
    par = (np.arange(len(X)) // trozo) % 2 == 0
    m, u = [], []
    for s in (par, ~par):
        x, z = X[s], Z[s]
        z = np.column_stack([np.ones(len(z)), (z - Z.mean(0)) / (Z.std(0) + 1e-9)])
        b = np.linalg.lstsq(z, x, rcond=None)[0]                 # cada neurona, sobre todas las articulaciones a la vez
        m.append(b[0])
        u.append(b[1:])
    return np.array([float(u[0][j] @ u[1][j]) for j in range(Z.shape[1])]) / float(m[0] @ m[1])


def main():
    plantilla, lecciones, op = sys.argv[1], sys.argv[2].split(','), dict(a.split('=', 1) for a in sys.argv[3:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    seg, n, semilla = float(op.get('seg', 120)), int(op.get('n', 8000)), int(op.get('semilla', 1))
    p127.POBS = POBS
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    todo = {}
    for leccion in lecciones:
        S, meta, post, siente, juntas = p127.grabar(cu, leccion, seg, n, semilla)
        print(f'\n{leccion}: {len(meta) * DT:.0f} s.  Articulaciones: {", ".join(juntas)}', flush=True)
        print(f'   {"":<22} {"Hz":>6} {"contagio":>9} {"pendiente":>10}   por articulación', flush=True)
        for p, X in S.items():
            k, q = contagio(X), pendiente(X, post)
            print(f'   {p:<22} {X.mean() / DT:6.2f} {k:9.3f} {q.mean():10.4f}   ' + ' '.join(f'{x:7.4f}' for x in q), flush=True)
            todo.setdefault(leccion, {})[p] = dict(hz=round(float(X.mean() / DT), 3), contagio=round(k, 4), pendiente=[round(float(x), 5) for x in q])
        if op.get('guarda'):
            np.savez_compressed(op['guarda'] + f'_{leccion}.npz', post=post, meta=meta, juntas=np.array(juntas), **{p.replace('*', '_'): X for p, X in S.items()})
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p128_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(todo, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
