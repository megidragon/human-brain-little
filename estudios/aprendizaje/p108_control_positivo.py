"""Estimación fuera del motor del control positivo propuesto en 0006, §4.2.

Solo calcula pesos a partir de exploración exógena y una respuesta promedio.
No ejecuta el cerebro ni estima la conducta que producirían esos pesos.
"""
import argparse
import math
from pathlib import Path

import numpy as np

from p106_analisis import leer, tabla
from p106_pares import TIC, TAU, PRE, ENTRENA, DESFASE
from p106_senal import corregir, HEMI, TOPES, rehacer
from exploracion_semilla import exploracion, CLAVE_MAPA

# Primer par marcado como pierna en orden_mapa_w1.json, tobillo flexor I y D.
DIANA = (2, 3)


def patron(controles):
    """Un segundo de referencia y dos segundos de respuesta por gota completa."""
    segmentos = []
    for d in controles:
        if d['meta']['modo'] != 'acoplado' or d['meta']['mensaje'] != 'original':
            raise ValueError('Calibrar solo con los controles originales')
        g = d['gotas'] + 1 - PRE
        indices = g[(g >= 20) & (g + 40 <= ENTRENA)]
        segmentos.append(d['traza'][indices[:, None] + np.arange(-20, 40), 1])
    todos = np.concatenate(segmentos)
    if not len(todos):
        raise ValueError('Sin gotas completas')
    return todos[:, :20].mean(axis=(0, 1)), todos[:, 20:].mean(axis=0), len(todos)


def calendario(ex):
    """Fechas precomputadas, no dependen de la conducta ni de la dopamina."""
    marca = ex[:, DIANA].mean(axis=1)
    candidatos = np.flatnonzero(marca > np.percentile(marca, 90))
    elegidos = []
    for i in candidatos:
        if not elegidos or i - elegidos[-1] >= 60:
            elegidos.append(i)
    return np.array(elegidos, int)


def mensajes(g, fondo, respuesta):
    m = np.tile(fondo, (ENTRENA, 1))
    for k in g:
        # La decisión posterior al tic k da gusto por primera vez en k + 1.
        n = min(len(respuesta), ENTRENA - k - 1)
        m[k+1:k+1+n] = respuesta[:n]
    previa = np.zeros_like(m)
    alfa = -math.expm1(-TIC / TAU)
    for i in range(1, len(m)):
        previa[i] = previa[i-1] + alfa * (m[i-1] - previa[i-1])
    return {'original': m, 'corregido': corregir(m, previa)}


def estimar(semilla, fondo, respuesta):
    ex = exploracion(semilla, 42000 + round(PRE * TIC * 1000), ENTRENA, CLAVE_MAPA, s=0.7)
    g = calendario(ex)
    for modo, fechas in [('diana', g), ('acoplado', np.sort((g + DESFASE) % ENTRENA))]:
        for regla, m in mensajes(fechas, fondo, respuesta).items():
            w = rehacer(m, ex, HEMI['mapa'], *TOPES['mapa'])[-1]
            rangos = [1 + np.count_nonzero(w[i % 2::2] > w[i]) for i in DIANA]
            acierto = all(r == 1 and w[i] > 0 for r, i in zip(rangos, DIANA))
            yield modo, regla, acierto, [semilla, modo, regla, len(g), *(f'{w[i]:+.3f}' for i in DIANA), *rangos]


def main(carpeta):
    controles = [leer(carpeta / f'original_aco{i}.npz') for i in (1, 2)]
    fondo, respuesta, n = patron(controles)
    print('# P108 · Control positivo estimado fuera del motor')
    print(f'\nSe usaron {n} gotas completas de los controles originales para estimar la '
          'respuesta media de dos segundos por hemisferio. Fondo constante según el segundo anterior. '
          'A partir del tic siguiente a la decisión se sustituye el fondo por la respuesta, '
          'recortada al final del entrenamiento. Los instantes se fijan en el decil superior de la '
          'marca media bilateral del primer par de pierna, tobillo flexor (2 y 3), con espera de 3 s. '
          'El control mueve las fechas 30 s en círculo. Rango 1 indica el peso más alto del hemisferio.')
    filas = [fila for i in (1, 2) for *_, fila in estimar(i, fondo, respuesta)]
    tabla('Semillas del piloto', ['Ruido', 'Calendario', 'Mensaje', 'Gotas', 'Peso I', 'Peso D',
          'Rango I', 'Rango D'], filas)
    recuento = {}
    for i in range(101, 121):
        for modo, regla, acierto, _ in estimar(i, fondo, respuesta):
            recuento.setdefault((modo, regla), []).append(int(acierto))
    tabla('Peso diana positivo y primero en ambos hemisferios en otras 20 exploraciones (101–120)',
          ['Calendario', 'Mensaje', 'Aciertos'], [[*k, f'{sum(v)}/{len(v)}'] for k, v in recuento.items()])
    print('\nSon cálculos con una respuesta fija. No incluyen variación de respuesta, '
          'cambios de vigilia, adaptación, realimentación del cuerpo ni dopamina espontánea. '
          'Para validar la cadena completa hace falta ejecutar el par en el circuito real.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('carpeta', type=Path)
    main(p.parse_args().carpeta)
