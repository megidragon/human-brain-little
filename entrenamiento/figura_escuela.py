# -*- coding: utf-8 -*-
"""La figura del informe de la escuela (entrenamiento/escuela.py): lo que hace el alumno en cada examen y cómo cambian sus pesos."""
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt                                     # noqa: E402
import numpy as np                                                  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

TINTA, TINTA2, REJILLA, EJE = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
AZUL = '#257de0'
SECUENCIAL = LinearSegmentedColormap.from_list('sec', ['#ffffff', '#cce3fd', '#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac', '#0e3d7e'])
DIVERGENTE = LinearSegmentedColormap.from_list('div', ['#b32527', '#ec4647', '#f5a3a3', '#efefef', '#9dc8f7', '#257de0', '#0f4a96'])
MEDIDA = dict(adelante_por_minuto='metros hacia delante por minuto', bocados_por_minuto='bocados por minuto', movidos_por_minuto='cosas movidas por minuto',
              sentado_s='parte del tiempo sentado', tumbado_s='parte del tiempo tumbado', mirando='parte del tiempo mirando', bocados='bocados',
              distancia_final='metros que faltan para llegar')


def _coma(x, d=1):
    return f'{x:.{d}f}'.replace('.', ',')


def _musculo(k):
    """«codo_flexor.d» -> «codo, flexor (dcho.)»."""
    nombre, lado = k.rsplit('.', 1)
    for s in ('flexor', 'extensor'):
        nombre = nombre.replace('.' + s, ', ' + s).replace('_' + s, ', ' + s)
    return nombre.replace('_', ' ') + dict(i=' (izq.)', d=' (dcho.)').get(lado, '')


def _limpio(ax, abajo=True):
    for lado in ('top', 'right', 'left'):
        ax.spines[lado].set_visible(False)
    ax.spines['bottom'].set_color(EJE)
    ax.spines['bottom'].set_visible(abajo)
    ax.tick_params(length=0, colors=TINTA2, labelsize=9)


def _leccion(ax, nombre, clave, etapas, maestro, control):
    x = np.array([e['minutos'] for e in etapas])
    ok = [i for i, e in enumerate(etapas) if nombre in e['examen']]
    y = np.array([etapas[i]['examen'][nombre]['media'] for i in ok])
    lo = np.array([min(etapas[i]['examen'][nombre]['episodios']) for i in ok])
    hi = np.array([max(etapas[i]['examen'][nombre]['episodios']) for i in ok])
    for i, e in enumerate(etapas):                                  # cuándo se practicó esta lección
        if i and e['practica'] and e['practica']['leccion'] == nombre:
            ax.axvspan(x[i - 1], x[i], color=AZUL, alpha=0.09, lw=0)
    if maestro is not None:
        ax.axhline(maestro, color=TINTA2, lw=1.5, dashes=(6, 4), zorder=1)
    ax.vlines(x[ok], lo, hi, color='#9dc8f7', lw=2, zorder=2)
    ax.plot(x[ok], y, color=AZUL, lw=2, solid_joinstyle='round', zorder=3)
    ax.scatter(x[ok], y, s=62, color=AZUL, edgecolor='white', linewidth=2, zorder=4)
    cima = max(list(hi) + [maestro or 0.0, 1e-3])
    suelo = min(list(lo) + [0.0])
    ax.set_ylim(suelo - 0.04 * (cima - suelo), cima + 0.2 * (cima - suelo))
    ax.set_xlim(x[0] - 0.02 * max(x[-1], 1), x[-1] + 0.13 * max(x[-1], 1))
    d = 1 if cima > 3 else 2
    if maestro is not None:                                         # en el lado donde los datos quedan más lejos de esa línea
        medio = (x[0] + x[-1]) / 2.0
        lejos = [min([abs(v - maestro) for a, v in zip(np.r_[x[ok], x[ok]], np.r_[lo, hi]) if (a > medio) == lado] or [np.inf]) for lado in (False, True)]
        der = lejos[1] > lejos[0]
        ax.annotate(f'maestro: {_coma(maestro, d)}', (1.0 if der else 0.0, maestro), xycoords=('axes fraction', 'data'), xytext=(-2 if der else 2, 4),
                    textcoords='offset points', fontsize=9, color=TINTA2, va='bottom', ha='right' if der else 'left')
    ax.annotate(_coma(y[-1], d), (x[ok[-1]], y[-1]), xytext=(9, 0), textcoords='offset points', fontsize=10, color=TINTA, va='center', fontweight='bold')
    ax.set_title(nombre.replace('_', ' ') + (' (control)' if control else ''), loc='left', fontsize=11.5, color=TINTA, fontweight='bold', pad=20)
    ax.text(0, 1.03, MEDIDA.get(clave, clave.replace('_', ' ')), transform=ax.transAxes, fontsize=9, color=TINTA2, va='bottom')
    ax.set_xlabel('minutos de práctica', fontsize=9, color=TINTA2)
    ax.yaxis.grid(True, color=REJILLA, lw=1)
    ax.set_axisbelow(True)
    ax.locator_params(axis='y', nbins=5)
    ax.locator_params(axis='x', nbins=7, integer=True)
    for eje in (ax.xaxis, ax.yaxis):
        eje.set_major_formatter(lambda v, _: f'{v:g}'.replace('.', ','))
    _limpio(ax)


def _mapa(fig, ax, Z, filas, columnas, cmap, norm, titulo, sub, barra, marcas=None):
    im = ax.pcolormesh(np.arange(Z.shape[1] + 1), np.arange(Z.shape[0] + 1), Z, cmap=cmap, norm=norm, edgecolor='white', linewidth=2)
    ax.set_yticks(np.arange(len(filas)) + 0.5, filas)
    ax.set_xticks(np.arange(len(columnas)) + 0.5, columnas, rotation=28, ha='right', rotation_mode='anchor')
    ax.invert_yaxis()
    _limpio(ax, abajo=False)
    ax.tick_params(axis='y', labelsize=8.5)
    ax.set_title(titulo, loc='left', fontsize=11.5, color=TINTA, fontweight='bold', pad=20)
    ax.text(0, 1.012, sub, transform=ax.transAxes, fontsize=9, color=TINTA2, va='bottom')
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.outline.set_visible(False)
    cb.ax.tick_params(length=0, colors=TINTA2, labelsize=8.5)
    cb.set_label(barra, fontsize=9, color=TINTA2)
    if marcas:
        cb.set_ticks(marcas)
    cb.ax.yaxis.set_major_formatter(lambda v, _: f'{v:.2f}'.replace('.', ','))


def dibujar_pesos(fig, pesos):
    """Los dos mapas de cómo cambian los pesos, mirada a mirada: por músculos y por vías."""
    from cerebro.registro import que_aprenden
    columnas, ult = [p['etapa'] for p in pesos], pesos[-1]
    m = fig.subplots(1, 2 if ult.get('musculos') else 1, squeeze=False)[0]
    if ult.get('musculos'):
        filas = sorted(ult['musculos'], key=lambda k: -max(p['musculos'][k]['cambio'] for p in pesos))[:18]
        filas = sorted(filas, key=lambda k: (k.rsplit('.', 1)[1], list(ult['musculos']).index(k)))
        Z = np.array([[p['musculos'][k]['peso'] - pesos[0]['musculos'][k]['peso'] for p in pesos] for k in filas])
        lejos = max(0.05, float(np.abs(Z).max()))
        _mapa(fig, m[0], Z, [_musculo(k) for k in filas], columnas, DIVERGENTE, TwoSlopeNorm(0.0, -lejos, lejos),
              'Los músculos que más han aprendido', 'peso medio de las fibras paralelas de su microzona del cerebelo, menos el que tenía al empezar',
              'rojo: tira más que al empezar; azul: tira menos')
    filas = sorted(que_aprenden(ult), key=lambda k: -max(p['vias'].get(k, {}).get('cambio', 0.0) for p in pesos))[:18]
    Z = np.array([[p['vias'].get(k, {}).get('cambio', 0.0) for p in pesos] for k in filas])
    _mapa(fig, m[-1], Z, [k.replace('>', ' → ') for k in filas], columnas, SECUENCIAL, plt.Normalize(0, max(0.05, float(Z.max()))),
          'Las vías que más han aprendido', 'cuánto se ha apartado cada sinapsis de su peso de partida; sin las inhibidoras',
          'en proporción al peso máximo')


def dibujar(reg, pesos, ruta):
    from .lecciones import LECCIONES
    plt.rcParams['font.family'] = ['Segoe UI', 'DejaVu Sans']
    lecs, et = reg['lecciones'], reg['etapas']
    ncol = min(max(len(lecs), 1), 4)
    nfil = int(np.ceil(len(lecs) / ncol))
    fig = plt.figure(figsize=(max(4.0 * ncol, 13.0), 3.3 * nfil + 6.6), facecolor='white', layout='constrained')
    fig.get_layout_engine().set(w_pad=0.12, h_pad=0.12, hspace=0.04, wspace=0.03)
    arriba, abajo = fig.subfigures(2, 1, height_ratios=[3.3 * nfil, 6.3])
    ejes = arriba.subplots(nfil, ncol, squeeze=False).ravel()
    for ax, n in zip(ejes, lecs):
        _leccion(ax, n, LECCIONES[n].clave, et, reg['maestro'].get(n), reg['control'])
    for ax in ejes[len(lecs):]:
        ax.axis('off')
    arriba.suptitle(f'{reg["alumno"]}: lo que hace solo en cada examen, con el cuerpo suelto y sin aprender. En azul claro, cuándo se practica cada lección',
                    x=0.01, ha='left', fontsize=12, color=TINTA)
    dibujar_pesos(abajo, pesos)
    fig.savefig(ruta, dpi=110, facecolor='white')
    plt.close(fig)
