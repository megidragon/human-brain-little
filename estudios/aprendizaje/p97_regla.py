# -*- coding: utf-8 -*-
"""
La regla del premio con exploración lenta, en el banco sin cerebro (p90): ¿aprende a andar y en cuánto tiempo?

Cada músculo de las piernas (12) lleva un ajuste fijo w y una exploración x, un ruido lento de duración `dura` y tamaño
`s`.  Cuando la media del avance de los últimos `media` segundos pasa del percentil de su historia cae una gota, y el
ajuste se mueve hacia lo que se estaba explorando: w += eta * x_reciente.  Como x tiene media cero, unas gotas a
destiempo no llevan a ninguna parte.  `rapida=1` es lo de ahora: la exploración es el ruido de cada zancada.

    python p97_regla.py [ritmo=4.8] [ruido=1] [minutos=30]
"""
import collections
import math
import sys

import numpy as np

import p90_marcha_cuerpo as p90

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
RITMO, RUIDO, MIN = float(op.get('ritmo', 4.8)), float(op.get('ruido', 1.0)), float(op.get('minutos', 30))
TIC = p90.TIC_S


def aprender(dura, s, eta, media, pct=70, refr=2.0, azar=False, comun=False, semilla=0, minutos=MIN, ruido=RUIDO, tope_w=8.0):
    """Devuelve el avance (m/min) de cada minuto."""
    rng = np.random.default_rng(semilla)
    e = p90.Esqueleto()
    M = p90.M
    M.colocar(20.0, 34.0, 0.0)
    M.libre = lambda x, z: True
    M._decidir_postura = lambda: None                 # en campo abierto no hay donde sentarse
    k = math.exp(-TIC / 0.08)
    kx = math.exp(-TIC / dura)
    w, x, z = np.zeros((2, 3, 2)), np.zeros((2, 3, 2)), np.zeros((2, 3, 2))
    filtro, rr = np.zeros((2, 3, 2)), np.zeros((2, 3, 2))
    ult, hist = collections.deque(maxlen=int(media / TIC)), collections.deque(maxlen=int(60 / TIC))
    esp, out, ac, gotas = 0, [], 0.0, 0
    n = int(minutos * 60 / TIC)
    ritmo = np.zeros((2, 3, 2))
    if True:
        for i in range(n):
            g = rng.standard_normal((2, 3, 2))
            if comun:
                g[1] = g[0]
            x = kx * x + math.sqrt(1 - kx * kx) * s * g
            z = z + (TIC / media) * (x - z)
            for l in range(2):
                q = math.sin(2 * math.pi * (i * TIC / p90.PERIODO + 0.5 * l))
                ritmo[l, :, 0], ritmo[l, :, 1] = RITMO * max(q, 0), RITMO * max(-q, 0)
            rr = k * rr + math.sqrt(1 - k * k) * ruido * rng.standard_normal((2, 3, 2))
            filtro = k * filtro + (1 - k) * np.clip(ritmo + w + x, 0, p90.TOPE)
            y = np.maximum(filtro + rr - ruido, 0) ** 2
            f = y / (y + 100)
            par, rig = {}, {}
            for l, lado in enumerate(p90.LADOS):
                p, r = np.zeros(10), np.zeros(10)
                p[p90.PIERNA] = f[l, :, 0] - f[l, :, 1]
                r[p90.PIERNA] = f[l].sum(1)
                par[lado], rig[lado] = p, r
            e.paso(par, TIC * 1000, rigidez=rig, postura='de_pie')
            M.paso(np.stack([e.q[l] for l in p90.LADOS]), np.zeros(3))
            ult.append(M.v * TIC)
            ac += M.v * TIC
            esp = max(0, esp - 1)
            if i % 4 == 0:
                g = sum(ult)
                if azar:
                    dar = esp == 0 and rng.random() < 0.02
                else:
                    dar = esp == 0 and len(hist) > 100 and g > np.percentile(np.fromiter(hist, float), pct)
                hist.append(g)
                if dar:
                    w = np.clip(w + eta * z, -tope_w, tope_w)
                    esp = int(refr / TIC)
                    gotas += 1
            if (i + 1) % int(60 / TIC) == 0:
                out.append(ac)
                ac = 0.0
    return np.array(out), gotas / minutos, w, sin_explorar(w, ruido)


def sin_explorar(w, ruido, seg=40.0):
    """El avance (m/min) con lo aprendido y sin la exploración."""
    def orden(t):
        o = np.empty((2, 3, 2))
        for l in range(2):
            q = math.sin(2 * math.pi * (t / p90.PERIODO + 0.5 * l))
            o[l, :, 0], o[l, :, 1] = RITMO * max(q, 0) + w[l, :, 0], RITMO * max(-q, 0) + w[l, :, 1]
        return o
    p90.RUIDO = ruido
    return p90.metros(orden, seg=seg, semilla=99) * 60 / seg


if __name__ == '__main__':
    from multiprocessing import Pool
    planes = [('como ahora: ruido rápido', dict(dura=0.2, s=2.0, eta=0.3, media=1.0)),
              ('lenta 5 s', dict(dura=5.0, s=2.0, eta=0.3, media=4.0)),
              ('lenta 5 s, paso corto', dict(dura=5.0, s=2.0, eta=0.1, media=4.0)),
              ('lenta 5 s, gotas al azar', dict(dura=5.0, s=2.0, eta=0.1, media=4.0, azar=True))]
    if 'planes' in op:                                    # dura:s:eta:media:pct[:azar],...
        planes = []
        for t in op['planes'].split(','):
            v = t.split(':')
            planes.append((t, dict(dura=float(v[0]), s=float(v[1]), eta=float(v[2]), media=float(v[3]), pct=float(v[4]), azar='azar' in v, comun="par" in v)))
    print(f'ritmo {RITMO:g} Hz, ruido {RUIDO:g} Hz; m/min, media de 4 semillas')
    with Pool(6) as P:
        R = {n: [P.apply_async(aprender, kwds=dict(d, semilla=s)) for s in range(4)] for n, d in planes}
        for n, rs in R.items():
            v = [r.get() for r in rs]
            m = np.mean([a[0] for a in v], 0)
            fin = [a[0][-5:].mean() for a in v]
            print(f'{n:28s} gotas/min {np.mean([a[1] for a in v]):4.1f}  minutos 1-3: {m[:3].mean():5.1f}   ' + ' '.join(f'{x:5.1f}' for x in m[4::5])
                  + '   final ' + ' '.join(f'{x:.0f}' for x in fin) + '   sin explorar ' + ' '.join(f'{a[3]:.0f}' for a in v), flush=True)
            if op.get('ver'):
                print(np.round(np.mean([a[2] for a in v], 0).reshape(2, 6), 1))
