# -*- coding: utf-8 -*-
"""P146. La figura del apartado 27: lo que sacan solos dos alumnos recién nacidos según practican, examen a examen.

No simula nada: dibuja lo que hay en datos/p140_alumnos.json.

    python p146_figura_alumnos.py [SALIDA.png] [alumnos=fis_b1,fis_b2]
"""
import json
import os
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt                                     # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
from entrenamiento.figura_escuela import AZUL, TINTA, TINTA2, _limpio   # noqa: E402

NARANJA = '#f47230'
CUADROS = [('cabeza', 'Sostener la cabeza', 0.8), ('tronco', 'Sentarse erguido', 0.7),
           ('de_pie-fijo', 'De pie, en un andador sujeto', 0.8), ('de_pie', 'De pie, en un andador que rueda', 0.8)]


def notas(alumno, objetivo):
    """(minutos, nota, si acaba de practicarlo) de cada examen, sin los de situaciones nuevas."""
    return [(e['minutos'], e['examen'][objetivo]['nota'], bool(e['practica']) and e['practica']['objetivo'] == objetivo)
            for e in alumno['etapas'] if objetivo in e['examen'] and 'nuevas' not in e['etapa']]


def main():
    op = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
    salida = next((a for a in sys.argv[1:] if '=' not in a), os.path.join(RAIZ, 'docs', 'figuras', 'aprender_a_sostenerse.png'))
    with open(os.path.join(AQUI, 'datos', 'p140_alumnos.json'), encoding='utf-8') as f:
        todos = json.load(f)
    alumnos = [todos[n] for n in op.get('alumnos', 'fis_b1,fis_b2').split(',')]
    fin = max(a['minutos'] for a in alumnos)
    fig, cuadros = plt.subplots(2, 2, figsize=(9.6, 6.6), dpi=160, sharex=True, sharey=True)
    for ax, (objetivo, titulo, aprueba) in zip(cuadros.flat, CUADROS):
        ax.set_title(titulo, loc='left', fontsize=10.5, color=TINTA)
        ax.axhline(aprueba, color=TINTA2, lw=1.2, dashes=(5, 4), zorder=1)
        for alumno, color in zip(alumnos, (AZUL, NARANJA)):
            x = notas(alumno, objetivo)
            ax.plot([m for m, _, _ in x], [n for _, n, _ in x], color=color, lw=2, zorder=2, solid_joinstyle='round')
            for practicado in (True, False):
                y = [(m, n) for m, n, p in x if p == practicado]
                ax.scatter([m for m, _ in y], [n for _, n in y], s=44, zorder=3, linewidth=1.8, edgecolor=color, facecolor=color if practicado else 'white')
        ax.set_ylim(-0.04, 1.08)
        ax.set_xlim(-1.5, fin + 2)
        ax.set_yticks([0, 0.5, 1], ['0', '0,5', '1'])
        ax.set_xticks(range(0, int(fin) + 1, 10))
        _limpio(ax)
    cuadros[1, 1].text(-1.0, 0.82, 'aprobado', fontsize=8.5, color=TINTA2, va='bottom')
    for ax in cuadros[:, 0]:
        ax.set_ylabel('nota del examen, solo', fontsize=9, color=TINTA2)
    for ax in cuadros[1]:
        ax.set_xlabel('minutos de práctica desde que nace, de todo', fontsize=9, color=TINTA2)
    signos = [plt.Line2D([], [], color=c, lw=2, label=f'semilla {a["semilla"]}') for a, c in zip(alumnos, (AZUL, NARANJA))]
    signos += [plt.Line2D([], [], ls='', marker='o', ms=6.5, mew=1.8, mec=TINTA2, mfc=x, label=t) for x, t in
               ((TINTA2, 'acaba de practicarlo'), ('white', 'ha practicado otra cosa, o nada'))]
    fig.legend(handles=signos, loc='upper left', ncols=4, frameon=False, fontsize=9, labelcolor=TINTA, bbox_to_anchor=(0.055, 1.0), handletextpad=0.5, columnspacing=1.8)
    fig.tight_layout(rect=(0, 0, 1, 0.955), h_pad=2.0, w_pad=2.4)
    fig.savefig(salida, facecolor='white')
    print(salida)


if __name__ == '__main__':
    main()
