"""Compara los minutos completos de dos sesiones P14 con gotas acopladas.

    python estudios/aprendizaje/comparar_mano.py mano1_con mano1_aco

Solo lee datos. Los JSON históricos permiten describir el cambio. Para un
par nuevo, --exigir-trazas comprueba también los instantes en los dos NPZ.
"""
import argparse
import json
import math
from pathlib import Path
from statistics import mean

DATOS = Path(__file__).resolve().parent / 'datos'


def duracion(valor):
    n = float(valor)
    if not n.is_integer() or n <= 0:
        raise ValueError('se necesitan tramos de minutos enteros y positivos')
    return int(n)


def resumen(sesion):
    op, filas = sesion['op'], sesion['filas']
    inicio = duracion(op['linea'])
    fin = inicio + duracion(sesion['minutos'])
    n = fin + duracion(op.get('cola', inicio))
    if [f['minuto'] for f in filas] != list(range(1, n + 1)):
        raise ValueError('faltan minutos o están desordenados')
    if any(not math.isfinite(f[k]) for f in filas for k in ('mano', 'control')):
        raise ValueError('medida de la mano no finita')
    if any(type(f['gotas']) is not int or f['gotas'] < 0 for f in filas):
        raise ValueError('recuento de gotas inválido')
    if any(f['gotas'] for f in filas[:inicio] + filas[fin:]):
        raise ValueError('gotas fuera del entrenamiento')
    if not sesion['gotas'] or sum(f['gotas'] for f in filas) != sesion['gotas']:
        raise ValueError('el total de gotas es cero o no coincide')

    def diferencia(tramo):
        return mean(f['mano'] - f['control'] for f in tramo)

    return diferencia(filas[:inicio]), diferencia(filas[fin:])


def comprobar_trazas(rutas, par):
    import numpy as np

    eventos = []
    for ruta, sesion in zip(rutas, par, strict=True):
        with np.load(ruta, allow_pickle=False) as z:
            dt, x, gotas = float(z['dt']), z['X'], z['gotas']
        filas = sesion['filas']
        if dt != 50 or x.shape != (len(filas) * 1200, 5):
            raise ValueError(f'{ruta.name} no tiene el formato de P14 a 50 ms')
        if not np.isin(x[:, 2], [0, 1]).all() or not np.array_equal(gotas, np.flatnonzero(x[:, 2])):
            raise ValueError(f'{ruta.name} tiene instantes de gotas inconsistentes')
        bloques = x.reshape(len(filas), 1200, 5)
        if not np.array_equal(bloques[:, :, 2].sum(axis=1), [f['gotas'] for f in filas]):
            raise ValueError(f'{ruta.name} y el JSON difieren en las gotas')
        for i, mano in enumerate(('mano', 'control')):
            if not np.allclose(bloques[:, :, i].mean(axis=1), [f[mano] for f in filas], atol=1e-6):
                raise ValueError(f'{ruta.name} y el JSON difieren en {mano}')
        eventos.append(gotas)
    inicio = duracion(par[0]['op']['linea']) * 1200
    largo = duracion(par[0]['minutos']) * 1200
    desfase = int(float(par[1]['op']['desfase']) * 1000 / dt)
    esperadas = np.sort(inicio + (eventos[0] - inicio + desfase) % largo)
    if np.array_equal(eventos[0], eventos[1]) or not np.array_equal(esperadas, eventos[1]):
        raise ValueError('el control no reproduce las gotas con el desfase circular')


def comparar(contingente, acoplado, datos=DATOS, exigir_trazas=False):
    nombres = (contingente, acoplado)
    par = [json.loads((datos / f'{n}.json').read_text(encoding='utf-8')) for n in nombres]
    c, a = par
    if (c['modo'], a['modo']) != ('contingente', 'azar') or c['op']['gotas'] or a['op']['gotas'] != contingente:
        raise ValueError('no es un par contingente y acoplado de P14')
    if any(c[k] != a[k] for k in ('minutos', 'escala', 'etiqueta', 'gotas')) or c['op'] != dict(a['op'], gotas=''):
        raise ValueError('difieren los parámetros o la cantidad de gotas')
    antes_c, despues_c = resumen(c)
    antes_a, despues_a = resumen(a)
    rutas = [datos / f'{n}.npz' for n in nombres]
    trazas = any(p.exists() for p in rutas)
    if exigir_trazas or trazas:
        comprobar_trazas(rutas, par)
    return dict(contingente=(antes_c, despues_c), acoplado=(antes_a, despues_a),
                contraste=(despues_c - antes_c) - (despues_a - antes_a), gotas=c['gotas'], trazas=trazas)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('contingente')
    p.add_argument('acoplado')
    p.add_argument('--datos', type=Path, default=DATOS)
    p.add_argument('--exigir-trazas', action='store_true')
    try:
        r = comparar(**vars(p.parse_args()))
    except (OSError, KeyError, ValueError, TypeError) as error:
        p.error(str(error))
    print(f"{r['gotas']} gotas por sesión. " + ('Desfase verificado.' if r['trazas'] else
                                                'Solo JSON. Desfase sin verificar.'))
    print('Mano derecha menos izquierda, media inicial y final sin gotas')
    for modo in ('contingente', 'acoplado'):
        antes, despues = r[modo]
        print(f'{modo:12} {antes:+.5f} → {despues:+.5f}')
    print(f"Contraste de cambios {r['contraste']:+.5f}")


if __name__ == '__main__':
    main()
