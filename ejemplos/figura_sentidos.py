# -*- coding: utf-8 -*-
"""
Figura: cómo le llega el mundo a la red por cada sentido.

    python ejemplos/figura_sentidos.py [escala] [salida.png]

No simula nada.  Construye la red de esa escala (sin sinapsis: solo hacen falta sus
neuronas receptoras), presenta estímulos físicos a los órganos de los sentidos de la
interfaz y dibuja la tasa de disparo que estos fijan en cada neurona receptora, y la
curva con la que una motoneurona mueve su músculo.  Por omisión, escala 1 (la red
de 8 millones) y `resultados/interfaz_sentidos_<escala>.png`.
"""
import os
import sys

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.collections import EllipseCollection  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, Normalize  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

from arena import ALTO, ANCHO, CAMPO, Arena  # noqa: E402
from cerebro import Cerebro  # noqa: E402
from cerebro.interfaz import Cuerpo  # noqa: E402

TINTA, TINTA2, REJILLA = '#191919', '#666666', '#e6e6e6'
AZUL, NARANJA = '#257de0', '#f47230'
SEC = LinearSegmentedColormap.from_list('azul', ['#cce3fd', '#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac', '#0e3d7e'])
DT = 20


def estilo(ax, titulo, rejilla=True):
    ax.set_title(titulo, loc='left', fontsize=9.5, color=TINTA, pad=6)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color('#bdbdbd')
    ax.tick_params(colors=TINTA2, labelsize=8, length=3)
    if rejilla:
        ax.grid(True, color=REJILLA, lw=0.8)
        ax.set_axisbelow(True)


def barra(fig, ax, mapa, etiqueta='Hz'):
    cb = fig.colorbar(mapa, ax=ax, fraction=0.046, pad=0.02)
    cb.set_label(etiqueta, fontsize=8, color=TINTA2)
    cb.ax.tick_params(labelsize=7, colors=TINTA2, length=2)
    cb.outline.set_visible(False)


def main():
    escala = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    salida = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RAIZ, 'resultados', f'interfaz_sentidos_{escala:g}.png')
    c = Cerebro(escala=escala, semilla=1, verbose=False)
    cu = Cuerpo(c, dt_ms=DT)
    N, red = cu.N, c.red

    def tasas(h):
        return red.tasa_ent[h.ini:h.fin].copy()

    plt.rcParams.update({'font.size': 9, 'text.color': TINTA, 'axes.labelcolor': TINTA2, 'font.family': 'DejaVu Sans'})
    fig = plt.figure(figsize=(15.5, 11.2), facecolor='white')
    gs = fig.add_gridspec(3, 4, hspace=0.46, wspace=0.36, left=0.045, right=0.985, top=0.915, bottom=0.055)
    miles = lambda n: f'{int(n):,}'.replace(',', '.')          # noqa: E731
    fig.suptitle(f'Cómo le llega el mundo a la red por cada sentido  ·  red de {miles(red.N)} neuronas: '
                 f'{miles(N.n_receptoras)} receptoras y {miles(N.n_efectoras)} efectoras',
                 x=0.045, ha='left', fontsize=12.5, color=TINTA)

    # ------------------------------------------------------------------ vista
    mundo = Arena()
    mundo.x, mundo.y, mundo.rumbo = 4.0, 4.0, 0.0
    mundo.cosas = [dict(tipo='fruta', p=np.array([5.3, 4.75])), dict(tipo='seta', p=np.array([5.1, 3.25])),
                   dict(tipo='fruta', p=np.array([7.0, 3.6]))]
    img = mundo._imagen(4.25, 4.03)
    for _ in range(40):
        cu.vista.ver('I', img, DT, campo=CAMPO, proyeccion='angular')
    o = cu.vista.ojos['I']
    r_ret = np.concatenate([tasas(h) for h in o['haces']])
    ax = fig.add_subplot(gs[0, 0:2])
    ax.imshow(img, cmap='gray', vmin=0, vmax=1, extent=(-CAMPO[0] / 2, CAMPO[0] / 2, -CAMPO[1] / 2, CAMPO[1] / 2), aspect='auto')
    ax.add_patch(Rectangle((-cu.vista.alfa_max, -cu.vista.eps_max), 2 * cu.vista.alfa_max, 2 * cu.vista.eps_max,
                           fill=False, ec=NARANJA, lw=1.5, ls='--'))
    ax.text(-cu.vista.alfa_max + 2, cu.vista.eps_max - 3, 'lo que abarca la retina con el ojo al frente', color=TINTA,
            fontsize=8, va='top', bbox=dict(fc='white', ec='none', alpha=0.85, pad=1.5))
    estilo(ax, f'VISTA · el mundo da una imagen de luminancia por ojo ({ANCHO} × {ALTO} px, sin color)', rejilla=False)
    ax.set_xlabel('azimut (grados; + a la derecha)')
    ax.set_ylabel('elevación (grados)')
    norma = Normalize(0, float(np.mean(o['haces'][0].activa)))
    for k, (nombre, sel) in enumerate((('ON\n(más luz en el centro que alrededor)', o['on']),
                                       ('OFF\n(menos luz en el centro que alrededor)', ~o['on']))):
        ax = fig.add_subplot(gs[0, 2 + k])
        ec = EllipseCollection(2 * o['rho'][sel], 2 * o['rho'][sel], np.zeros(int(sel.sum())), units='xy',
                               offsets=np.c_[o['az'][sel], o['el'][sel]], offset_transform=ax.transData,
                               array=r_ret[sel], cmap=SEC, norm=norma, linewidths=0)
        ax.add_collection(ec)
        ax.axvline(0, color=TINTA2, lw=0.8, ls=':')
        ax.set_xlim(-cu.vista.alfa_max - 3, cu.vista.alfa_max + 3)
        ax.set_ylim(-cu.vista.eps_max - 3, cu.vista.eps_max + 3)
        estilo(ax, f'Ojo izquierdo · {int(sel.sum())} células {nombre}', rejilla=False)
        ax.set_xlabel('retina nasal  ←  campo visual (grados)  →  retina temporal', fontsize=8)
        barra(fig, ax, ec)

    # ------------------------------------------------------------------ oído
    fuentes = [dict(hz=1000, db=60, azimut=70, distancia=1.0), dict(hz=4000, db=55, azimut=70, distancia=1.0)]
    niveles = cu.oido.desde_fuentes(fuentes)
    for _ in range(15):
        for lado in 'ID':
            cu.oido.oir(lado, DT, bandas_db=niveles[lado])
    for k, (lado, nombre) in enumerate((('I', 'izquierdo'), ('D', 'derecho, el del lado de la fuente'))):
        h = cu.oido.haz[lado]
        fila = np.minimum((h.y * h.alto).astype(int), h.alto - 1)
        M = np.zeros((h.alto, len(h.orden)))
        M[fila, h.g] = tasas(h)
        ax = fig.add_subplot(gs[1, k])
        im = ax.imshow(M, origin='lower', aspect='auto', cmap=SEC, norm=Normalize(0, float(np.mean(h.activa))),
                       extent=(-0.5, len(h.orden) - 0.5, 10, 50))
        ax.set_xticks(range(0, 12, 2))
        ax.set_xticklabels([f'{cu.oido.centros[i] / 1000:.2g}' for i in range(0, 12, 2)])
        ax.set_xlabel('banda de frecuencia (kHz)')
        ax.set_ylabel('umbral de la fibra (dB SPL)')
        estilo(ax, f'OÍDO {nombre}\n(tonos de 1 y 4 kHz que llegan desde la derecha)', rejilla=False)
        barra(fig, ax, im)

    # ------------------------------------------------------------------ olfato y gusto
    sub = gs[1, 2].subgridspec(2, 1, hspace=0.55)
    h = cu.olfato.haz['I']
    for k, olor in enumerate(('fruta', 'moho')):
        cu.olfato.adapta['I'].media[:] = 0.0
        cu.olfato.oler('I', DT, {olor: 0.6})
        r = tasas(h)
        por_clase = [r[h.g == i].mean() for i in range(len(h.orden))]
        ax = fig.add_subplot(sub[k])
        ax.bar(range(1, len(por_clase) + 1), por_clase, width=0.72, color=AZUL)
        ax.set_xticks(range(1, len(por_clase) + 1, 3))
        ax.set_ylim(0, 27)
        estilo(ax, ('OLFATO · ' if k == 0 else '') + f'olor «{olor}»')
        ax.grid(axis='x', visible=False)
        ax.set_ylabel('Hz', fontsize=8)
        if k == 1:
            ax.set_xlabel('clase de receptor (de 16)')
    sub = gs[1, 3].subgridspec(3, 1, hspace=0.75)
    h = cu.gusto.haz['I']
    comidas = (('fruta', {'dulce': 0.8}), ('seta', {'amargo': 0.9}), ('caldo', {'umami': 0.6, 'salado': 0.4}))
    for k, (nombre, sabores) in enumerate(comidas):
        cu.gusto.adapta['I'].media[:] = 0.0
        cu.gusto.saborear('I', DT, sabores)
        r = tasas(h)
        ax = fig.add_subplot(sub[k])
        ax.bar(range(len(h.orden)), [r[h.g == i].mean() for i in range(len(h.orden))], width=0.6, color=AZUL)
        ax.set_xticks(range(len(h.orden)))
        ax.set_xticklabels(['dulce', 'salado', 'ácido', 'amargo', 'umami'] if k == 2 else [''] * len(h.orden))
        ax.set_ylim(0, 27)
        estilo(ax, ('GUSTO · ' if k == 0 else '') + f'{nombre}: ' + ' + '.join(f'{q} {v:g}'.replace('.', ',') for q, v in sabores.items()))
        ax.grid(axis='x', visible=False)
        ax.set_ylabel('Hz', fontsize=8)

    # ------------------------------------------------------------------ piel
    cu.piel.sentir(DT, contactos=[dict(parte='mano', lado='D', u=0.35, v=0.55, radio=0.22, presion=2.5),
                                  dict(parte='tronco', lado='D', u=0.6, v=0.4, radio=0.3, presion=0.5)])
    sub = gs[2, 0].subgridspec(2, 1, hspace=0.6)
    for k, (haz, nombre) in enumerate(((N.ent['ent.tacto.D.cuerpo'], 'TACTO · piel del lado derecho'),
                                       (N.ent['ent.dolor.D.cuerpo'], 'DOLOR · la presión en la mano pasa del umbral'))):
        r = tasas(haz)
        M = np.concatenate([r[slice(*haz.local(g))].reshape(haz.ancho, haz.alto).T for g in haz.orden], axis=1)
        ax = fig.add_subplot(sub[k])
        im = ax.imshow(M, origin='lower', aspect='auto', cmap=SEC, norm=Normalize(0, float(np.mean(haz.activa))),
                       extent=(0, len(haz.orden), 0, 1))
        for i in range(1, len(haz.orden)):
            ax.axvline(i, color='white', lw=2)
        ax.set_xticks(np.arange(len(haz.orden)) + 0.5)
        ax.set_xticklabels(haz.orden)
        ax.set_yticks([])
        estilo(ax, nombre, rejilla=False)
        ax.tick_params(length=0)
        barra(fig, ax, im)

    # ------------------------------------------------------------------ propiocepción
    P = cu.propio
    hp = P.haz['D']
    huso = ~P.tendon['D']
    qs = np.linspace(-1, 1, 41)
    fle, ext = [], []
    cero, f0 = {lado: np.zeros(10) for lado in 'ID'}, {lado: np.full(20, 0.08) for lado in 'ID'}
    for q in qs:
        ang = {lado: np.zeros(10) for lado in 'ID'}
        ang['D'][7] = q
        P.sentir(ang, cero, f0)
        r = tasas(hp)
        fle.append(r[(P.musculo['D'] == 14) & huso].mean())
        ext.append(r[(P.musculo['D'] == 15) & huso].mean())
    ax = fig.add_subplot(gs[2, 1])
    ax.plot(qs, fle, color=AZUL, lw=2, label='huso del flexor')
    ax.plot(qs, ext, color=NARANJA, lw=2, label='huso del extensor')
    ax.text(-0.98, fle[0] + 1.3, 'flexor', color=TINTA, fontsize=8, va='bottom')
    ax.text(0.98, ext[-1] + 1.3, 'extensor', color=TINTA, fontsize=8, va='bottom', ha='right')
    ax.axhline(float(np.mean(hp.base)), color=TINTA2, lw=0.8, ls=':')
    ax.set_ylim(0, 48)
    ax.set_xlabel('ángulo del codo  (−1 extendido … +1 flexionado)')
    ax.set_ylabel('Hz')
    estilo(ax, 'PROPIOCEPCIÓN · husos del codo')
    ax.legend(frameon=False, fontsize=8, loc='upper center', ncol=1)

    # ------------------------------------------------------------------ vestíbulo
    hv = cu.vestibulo.haz
    ws = np.linspace(-4, 4, 41)
    izq, der = [], []
    for w in ws:
        cu.vestibulo.sentir(giro=(w, 0.0, 0.0))
        izq.append(tasas(hv['I'])[slice(*hv['I'].local('canal_horizontal'))].mean())
        der.append(tasas(hv['D'])[slice(*hv['D'].local('canal_horizontal'))].mean())
    ax = fig.add_subplot(gs[2, 2])
    ax.plot(ws, izq, color=AZUL, lw=2, label='canal izquierdo')
    ax.plot(ws, der, color=NARANJA, lw=2, label='canal derecho')
    ax.text(3.95, izq[-1] + 2.5, 'izquierdo', color=TINTA, fontsize=8, ha='right', va='bottom')
    ax.text(-3.95, der[0] + 2.5, 'derecho', color=TINTA, fontsize=8, va='bottom')
    ax.axhline(float(np.mean(hv['I'].base)), color=TINTA2, lw=0.8, ls=':')
    ax.set_ylim(0, 96)
    ax.set_xlabel('giro de la cabeza (rad/s; + hacia la izquierda)')
    ax.set_ylabel('Hz')
    estilo(ax, 'VESTÍBULO · canales horizontales')
    ax.legend(frameon=False, fontsize=8, loc='upper center', ncol=1)

    # ------------------------------------------------------------------ salida motora
    hz = np.linspace(0, 50, 200)
    ax = fig.add_subplot(gs[2, 3])
    ax.plot(hz, cu.musculos._curva(hz), color=AZUL, lw=2)
    for x, texto, dx, dy in ((3.0, 'reposo: 3 Hz, tono 0,08', 3.5, -0.02), (5.5, 'orden de la corteza motora\n(medida: ≈ 5,5 Hz)', 4.0, -0.01),
                             (45.0, 'máximo medido: 45 Hz', -1.5, -0.24)):
        y = float(cu.musculos._curva(np.array([x]))[0])
        ax.plot([x], [y], 'o', ms=7, color=AZUL, mec='white', mew=1.5)
        ax.text(x + dx, y + dy, texto, fontsize=8, color=TINTA, va='top', ha='left' if dx > 0 else 'right')
    ax.set_ylim(0, 1.02)
    ax.set_xlabel('tasa media de las motoneuronas del músculo (Hz)')
    ax.set_ylabel('activación del músculo (0-1)')
    estilo(ax, 'SALIDA · de la motoneurona al músculo')

    cu.N.reposo()
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    fig.savefig(salida, dpi=120, facecolor='white')
    print('figura guardada en', salida)


if __name__ == '__main__':
    main()
