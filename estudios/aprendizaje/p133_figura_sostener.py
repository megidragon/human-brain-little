# -*- coding: utf-8 -*-
"""P133. La figura del apartado 26: qué hace falta para sostener la cabeza, y por qué el cerebro no lo aprende.

No simula nada: dibuja lo que hay en datos/p129_*.json, datos/p132_oliva.json y las notas de los dos alumnos (datos/p133_alumnos.json).

    python p133_figura_sostener.py [SALIDA.png]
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

NARANJA, APROBADO = '#f47230', 0.8


def lee(nombre):
    with open(os.path.join(AQUI, 'datos', nombre + '.json'), encoding='utf-8') as f:
        return json.load(f)


def mejor(filas, por):
    """La mejor nota de cada valor de `por`, con cualquiera de las demás opciones."""
    nota = {}
    for f in filas:
        nota[f[por]] = max(nota.get(f[por], 0.0), f['nota'])
    return zip(*sorted(nota.items()))


def examen(ax, titulo, eje):
    ax.set_title(titulo, loc='left', fontsize=10.5, color=TINTA)
    ax.set_ylim(-0.03, 1.08)
    ax.set_yticks([0, 0.5, 1], ['0', '0,5', '1'])
    ax.set_ylabel('nota del examen', fontsize=9, color=TINTA2)
    ax.set_xlabel(eje, fontsize=9, color=TINTA2)
    ax.axhline(APROBADO, color=TINTA2, lw=1.2, dashes=(5, 4), zorder=1)
    _limpio(ax)


def main():
    fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(9.6, 6.6), dpi=160)

    x, y = mejor(lee('p129_tensar'), 'c')
    examen(a, 'Tensando los dos lados del cuello, se sostiene', 'tensión de los dos músculos, en partes de su máximo')
    a.plot(x, y, color=AZUL, lw=2, marker='o', ms=6)
    a.set_xticks([0, 0.2, 0.4, 0.6], ['0', '0,2', '0,4', '0,6'])
    a.text(0.0, APROBADO + 0.02, 'aprobado', fontsize=8.5, color=TINTA2, va='bottom')

    x, y = mejor(lee('p129_corregir'), 'retraso')
    examen(b, 'Corrigiendo con retraso, no', 'lo que tarda en llegar la corrección (ms)')
    b.axvspan(200, 300, color=NARANJA, alpha=0.13, lw=0)
    b.text(250, 0.52, 'lo que tarda\nel cerebelo', fontsize=8.5, color=TINTA2, ha='center', va='center')
    b.plot(x, y, color=AZUL, lw=2, marker='o', ms=6)
    b.set_xlim(0, 310)

    alumnos = lee('p133_alumnos')
    examen(c, 'Diez minutos de práctica apenas se notan', 'minutos de práctica')
    for (nombre, notas), color in zip(alumnos['notas'].items(), (AZUL, NARANJA)):
        c.plot(alumnos['minutos'], notas, color=color, lw=2, marker='o', ms=6)
        c.annotate(nombre, (alumnos['minutos'][-1], notas[-1]), (8, 0), textcoords='offset points', fontsize=9, color=TINTA, va='center')
    c.set_xlim(-0.4, 13.2)
    c.set_xticks([0, 5, 10])

    o = lee('p132_oliva')
    d.set_title('La oliva se acostumbra al error, y luego calla', loc='left', fontsize=10.5, color=TINTA)
    t = [(i + 0.5) * o['ventana_s'] - o['error_desde_s'] for i in range(len(o['con homeostasis']['propia']))]
    dura = o['error_hasta_s'] - o['error_desde_s']
    d.axvspan(0, dura, color=AZUL, alpha=0.09, lw=0)
    d.text(dura / 2, 6.75, 'con el error presente', fontsize=8.5, color=TINTA2, ha='center', va='center')
    d.plot(t, o['con homeostasis']['propia'], color=AZUL, lw=2)
    d.plot(t, o['sin homeostasis']['propia'], color=NARANJA, lw=2)
    d.text(66, 2.65, 'como es hoy', fontsize=9, color=TINTA, va='bottom')
    d.text(30, 5.55, 'sin acostumbrarse', fontsize=9, color=TINTA, va='top')
    d.set_ylim(-0.15, 7.2)
    d.set_yticks([0, 2, 4, 6])
    d.set_ylabel('avisos por segundo', fontsize=9, color=TINTA2)
    d.set_xlabel('segundos', fontsize=9, color=TINTA2)
    _limpio(d)

    fig.tight_layout(h_pad=2.2, w_pad=2.4)
    salida = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAIZ, 'docs', 'figuras', 'sostener_la_cabeza.png')
    fig.savefig(salida, facecolor='white')
    print(salida)


if __name__ == '__main__':
    main()
