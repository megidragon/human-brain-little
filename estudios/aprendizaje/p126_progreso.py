# -*- coding: utf-8 -*-
"""P126. La figura del apartado 25: lo que hace solo cada cerebro según practica, y cómo cambian sus pesos.

Arriba, los exámenes con el cuerpo suelto y sin aprender (p113_aprende.py) sobre el tiempo que ha vivido el cerebro: en azul claro, los
minutos de práctica; en blanco, el reposo y los minutos a su aire, también con el aprendizaje en marcha.  Abajo, músculo a músculo, lo que
se ha movido el peso medio de las fibras paralelas de su microzona.  No simula nada: dibuja lo que hay en datos/ap*.json.

    python p126_progreso.py [SALIDA.png]
"""
import glob
import json
import os
import re
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt                                     # noqa: E402
import numpy as np                                                  # noqa: E402
from matplotlib.colors import TwoSlopeNorm                          # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
from entrenamiento.figura_escuela import AZUL, DIVERGENTE, REJILLA, TINTA, TINTA2, _limpio, _mapa, _musculo   # noqa: E402

SEMILLAS = (AZUL, '#f47230', '#00b894')
GRIS = '#8a8a8a'
ANDAR = ('ap15_gy1_m2', 'ap16_gy1s2', 'ap16_gy1s3'), 'ap13_gy1_control', 32.0
COMER = ('ap16_gy1_comer', 'ap16_gy1s2_comer', 'ap16_gy1s3_comer'), 'ap16_gy1s2_comer_control', 12.0
MOVER = tuple(sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(AQUI, 'datos', 'ap*.json'))
                     if json.load(open(f, encoding='utf-8'))['opciones'].get('leccion') == 'pasar'))


def lee(nombre):
    with open(os.path.join(AQUI, 'datos', nombre + '.json'), encoding='utf-8') as f:
        d = json.load(f)
    t, antes, T, Y, tramos, nombres, P = 0.0, 0.0, [], [], [], [], []
    for e in d['etapas']:
        m = re.search(r'(pausa: ([\d.]+) min)|(([\d.]+) s de reposo)|(guardado)', e['etapa'])
        if m and m.group(5):
            continue
        dt = float(m.group(2)) if m and m.group(1) else float(m.group(4)) / 60.0 if m else e['minutos'] - antes
        if not m and dt > 0:
            tramos.append((t, t + dt))
        antes = e['minutos']
        t += dt
        T.append(t)
        Y.append([x['hecho'] for x in e['episodios']])
        nombres.append('al empezar' if t == 0 else 'reposo' if m and m.group(3) else f'{dt:g} min a su aire' if m else f'{e["minutos"]:g} min')
        P.append(e['microzonas']['peso'])
    return dict(t=np.array(T), y=np.array([np.mean(y) for y in Y]), tramos=tramos, nombres=nombres, zonas=d['zonas'], peso=np.array(P))


def progreso(ax, titulo, medida, datos, control, maestro, nota=None):
    for a, b in max((d['tramos'] for d in datos), key=len):
        ax.axvspan(a, b, color=AZUL, alpha=0.09, lw=0)
    ax.axhline(maestro, color=TINTA2, lw=1.5, dashes=(6, 4), zorder=1)
    if control:
        ax.plot(control['t'], control['y'], color=GRIS, lw=2, zorder=2)
        ax.scatter(control['t'], control['y'], s=48, color=GRIS, marker='s', edgecolor='white', linewidth=1.5, zorder=3)
    for d, c in zip(datos, SEMILLAS if len(datos) == 3 else [GRIS] * len(datos)):
        ax.plot(d['t'], d['y'], color=c, lw=2 if len(datos) == 3 else 1.3, solid_joinstyle='round', zorder=3)
        ax.scatter(d['t'], d['y'], s=52 if len(datos) == 3 else 16, color=c, edgecolor='white', linewidth=1.5 if len(datos) == 3 else 0, zorder=4)
    fin = max(d['t'][-1] for d in datos)
    ax.set_xlim(-0.02 * fin, 1.03 * fin)
    ax.annotate(f'maestro: {maestro:g}', (1.0, maestro), xycoords=('axes fraction', 'data'), xytext=(-2, 4), textcoords='offset points',
                fontsize=9, color=TINTA2, va='bottom', ha='right')
    if nota:
        ax.text(0.5, 0.52, nota, transform=ax.transAxes, fontsize=9.5, color=TINTA, ha='center', va='center')
    ax.set_title(titulo, loc='left', fontsize=11.5, color=TINTA, fontweight='bold', pad=20)
    ax.text(0, 1.03, medida, transform=ax.transAxes, fontsize=9, color=TINTA2, va='bottom')
    ax.set_xlabel('minutos vividos', fontsize=9, color=TINTA2)
    ax.yaxis.grid(True, color=REJILLA, lw=1)
    ax.set_axisbelow(True)
    ax.locator_params(axis='x', nbins=8, integer=True)
    _limpio(ax)


def main(salida):
    plt.rcParams['font.family'] = ['Segoe UI', 'DejaVu Sans']
    fig = plt.figure(figsize=(15.0, 9.6), facecolor='white', layout='constrained')
    fig.get_layout_engine().set(w_pad=0.12, h_pad=0.12, hspace=0.05, wspace=0.04)
    arriba, abajo = fig.subfigures(2, 1, height_ratios=[1.0, 1.25])
    ax = arriba.subplots(1, 3)
    progreso(ax[0], 'Andar', 'metros hacia delante por minuto', [lee(n) for n in ANDAR[0]], lee(ANDAR[1]), ANDAR[2])
    progreso(ax[1], 'Comer', 'bocados por minuto', [lee(n) for n in COMER[0]], lee(COMER[1]), COMER[2])
    mover = [lee(n) for n in MOVER]
    mejor = max(d['y'].max() for d in mover)
    progreso(ax[2], 'Coger cosas y dejarlas en otro sitio', 'cosas por minuto', mover, None, 70.0,
             f'{len(mover)} ensayos con distintos ajustes:\nninguno pasa de {mejor:g}')
    ax[2].set_ylim(-2, 78)
    marcas = [plt.Line2D([], [], color=c, lw=2, marker='o', ms=7, mec='white', label=f'semilla {i + 1}') for i, c in enumerate(SEMILLAS)]
    marcas += [plt.Line2D([], [], color=GRIS, lw=2, marker='s', ms=7, mec='white', label='control: practica igual, sin que aprenda el cerebelo'),
               plt.Rectangle((0, 0), 1, 1, color=AZUL, alpha=0.15, lw=0, label='minutos de práctica con el maestro')]
    arriba.legend(handles=marcas, loc='upper left', bbox_to_anchor=(0.0, 0.925), ncol=5, frameon=False, fontsize=9.5, labelcolor=TINTA)
    arriba.suptitle('Lo que hace solo cada cerebro, con el cuerpo suelto\n\n', x=0.008, ha='left', fontsize=13, color=TINTA)

    m = abajo.subplots(1, 3)
    norma = TwoSlopeNorm(0.0, -0.12, 0.12)
    for a, n, t in ((m[0], ANDAR[0][2], 'Andar, semilla 3'), (m[1], COMER[0][2], 'Comer, semilla 3'), (m[2], 'ap18_gz2_n', 'Mover cosas, uno de los ensayos')):
        d = lee(n)
        Z = (d['peso'] - d['peso'][0]).T
        filas = sorted(np.argsort(-np.abs(Z).max(1))[:12], key=lambda i: (d['zonas'][i][0] == 'D', i))
        _mapa(abajo, a, Z[filas], [_musculo(d['zonas'][i][2:] + '.' + d['zonas'][i][0].lower()) for i in filas], d['nombres'], DIVERGENTE, norma,
              t, 'los doce músculos que más han cambiado', 'rojo: tira más que al empezar; azul: tira menos', marcas=[-0.1, -0.05, 0, 0.05, 0.1])
    abajo.suptitle('Cómo cambia el peso medio de las fibras paralelas de cada músculo, en proporción al máximo', x=0.008, ha='left', fontsize=13, color=TINTA)
    fig.savefig(salida, dpi=100, facecolor='white')
    print(salida, len(mover), 'ensayos de «pasar»:', ' '.join(MOVER))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(AQUI)), 'docs', 'figuras', 'progreso_23_diciembre.png'))
