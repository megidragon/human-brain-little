# -*- coding: utf-8 -*-
"""
Con la corteza sintiendo los músculos, ¿qué conviene que explore el premio?  Banco sin cerebro, como p97.

El ritmo innato es flojo.  La corteza añade a cada músculo (6, iguales en las dos piernas) un tono y, además, una
respuesta a lo estirado que está cada músculo (cadera, rodilla y tobillo de su pierna y de la otra).  Se explora despacio
(5 s) y la gota cae cuando la media de 4 s pasa del percentil 85:
  tono      solo el tono (6 ajustes): lo que hay ahora
  propio    tono y respuesta a la articulación propia (12)
  pierna    tono y respuesta a las tres de su pierna (24)
  todo      tono y respuesta a las seis (42)
`azar`: las mismas gotas por minuto a destiempo.  Al final se mide sin exploración.

    python p101_sentido.py [ritmo=3] [ruidos=1,2] [minutos=60] [s=1] [eta=0.1]
"""
import collections
import math
import sys

import numpy as np

import p90_marcha_cuerpo as p90

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
RITMO, MIN = float(op.get('ritmo', 3)), float(op.get('minutos', 60))
S, ETA = float(op.get('s', 1)), float(op.get('eta', 0.1))
TIC = p90.TIC_S


def mascara(clase):
    m = np.zeros((6, 7))                       # salidas: cadera f e, rodilla f e, tobillo f e; entradas: tono, 3 propias, 3 de la otra
    m[:, 0] = 1
    if clase == 'propio':
        for j in range(3):
            m[2 * j:2 * j + 2, 1 + j] = 1
    elif clase == 'pierna':
        m[:, 1:4] = 1
    elif clase == 'todo':
        m[:, 1:] = 1
    return m


def vida(W, ruido, minutos, semilla, aprende=None, azar=False, s=S, eta=ETA, ruido_sentido=0.5):
    rng = np.random.default_rng(semilla)
    e, M = p90.Esqueleto(), p90.M
    M.colocar(20.0, 34.0, 0.0)
    M.libre, M._decidir_postura = (lambda x, z: True), (lambda: None)
    k, kx, kr = math.exp(-TIC / 0.08), math.exp(-TIC / 5.0), math.exp(-TIC / 3.0)
    W = W.copy()
    X, Z = np.zeros_like(W), np.zeros_like(W)
    filtro, rr = np.zeros((2, 3, 2)), np.zeros((2, 3, 2))
    med, des = np.zeros((2, 3)), np.full((2, 3), 0.2)
    ult, hist = collections.deque(maxlen=int(4 / TIC)), collections.deque(maxlen=int(60 / TIC))
    esp, ac, out, gotas = 0, 0.0, [], 0
    for i in range(int(minutos * 60 / TIC)):
        q = np.stack([e.q[l] for l in p90.LADOS])[:, p90.PIERNA]
        med += (q - med) * TIC / 20
        des += (np.abs(q - med) - des) * TIC / 20
        u = np.clip((q - med) / (des + 0.05), -2, 2) + ruido_sentido * rng.standard_normal((2, 3))
        if aprende is not None:
            X = (kx * X + math.sqrt(1 - kx * kx) * s * rng.standard_normal(W.shape)) * aprende
            Z += (TIC / 4.0) * (X - Z)
        V = W + X
        orden = np.empty((2, 3, 2))
        for l in range(2):
            f = math.sin(2 * math.pi * (i * TIC / p90.PERIODO + 0.5 * l))
            orden[l, :, 0], orden[l, :, 1] = RITMO * max(f, 0), RITMO * max(-f, 0)
            orden[l] += (V @ np.concatenate([[1.0], u[l], u[1 - l]])).reshape(3, 2)
        rr = k * rr + math.sqrt(1 - k * k) * ruido * rng.standard_normal((2, 3, 2))
        filtro = k * filtro + (1 - k) * np.clip(orden, 0, p90.TOPE)
        y = np.maximum(filtro + rr - ruido, 0) ** 2
        f = y / (y + 100)
        par, rig = {}, {}
        for l, lado in enumerate(p90.LADOS):
            p, r = np.zeros(10), np.zeros(10)
            p[p90.PIERNA], r[p90.PIERNA] = f[l, :, 0] - f[l, :, 1], f[l].sum(1)
            par[lado], rig[lado] = p, r
        e.paso(par, TIC * 1000, rigidez=rig, postura='de_pie')
        M.paso(np.stack([e.q[l] for l in p90.LADOS]), np.zeros(3))
        ult.append(M.v * TIC)
        ac += M.v * TIC
        esp = max(0, esp - 1)
        if aprende is not None and i % 4 == 0:
            g = sum(ult)
            dar = esp == 0 and (rng.random() < 0.03 if azar else len(hist) > 100 and g > np.percentile(np.fromiter(hist, float), 85))
            hist.append(g)
            if dar:
                W = np.clip(W + eta * Z, -8, 8)
                esp = int(2 / TIC)
                gotas += 1
        if (i + 1) % int(60 / TIC) == 0:
            out.append(ac)
            ac = 0.0
    return np.array(out), W, gotas / minutos


def una(clase, ruido, azar, semilla):
    o, W, g = vida(np.zeros((6, 7)), ruido, MIN, semilla, mascara(clase), azar)
    return o, W, g, vida(W, ruido, 2, 99)[0].mean()


if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(5) as P:
        for ruido in [float(x) for x in op.get('ruidos', '1,2').split(',')]:
            print(f'\nruido {ruido:g} Hz, ritmo innato {RITMO:g}: sin corteza {vida(np.zeros((6, 7)), ruido, 4, 5)[0].mean():.1f} m/min')
            R = {(c, a): [P.apply_async(una, (c, ruido, a, s)) for s in range(4)] for c in op.get('clases', 'tono,propio,pierna,todo').split(',') for a in (False, True)}
            for (c, a), rs in R.items():
                v = [r.get() for r in rs]
                m = np.mean([x[0] for x in v], 0)
                q = len(m) // 6
                print(f'{c:7s} {"azar  " if a else "premio"} gotas/min {np.mean([x[2] for x in v]):4.1f}   ' + ' '.join(f'{m[i * q:(i + 1) * q].mean():5.1f}' for i in range(6))
                      + f'   sin explorar {np.mean([x[3] for x in v]):5.1f}  (' + ' '.join(f'{x[3]:.0f}' for x in v) + ')', flush=True)
