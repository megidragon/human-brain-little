# -*- coding: utf-8 -*-
"""
¿Qué tipo de orden puede hacer andar a este cuerpo?  Sin cerebro: motoneuronas -> músculos -> esqueleto -> mundo.

Andar es la acción integral de prueba: cadera, rodilla y tobillo de los dos lados, cada uno en su momento.  Se busca la
mejor orden de cada clase (metros hacia delante en 20 s) con el mismo tope de tasa de las motoneuronas:
  fija      una tasa fija por músculo: lo que puede aprender la consigna de M1
  ritmo     un ritmo innato de dos tiempos (flexores y extensores alternos, las dos piernas en contrafase) y por
            músculo una fuerza del ritmo y una tasa fija, iguales en los dos lados
  sin_lado  el mismo ritmo, pero las dos piernas a la vez (sin alternancia entre lados)
  momento   por músculo, una orden que depende de la fase (dos armónicos), libre

    python p90_marcha_cuerpo.py [tope=12] [vueltas=40]
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from cerebro.interfaz.cuerpo import LADOS, SEGMENTOS, Esqueleto  # noqa: E402
from entrenamiento.mundo import TIC_S, Mundo                      # noqa: E402

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
TOPE = float(op.get('tope', 12.0))       # Hz por encima del umbral de reclutamiento
PERIODO = float(op.get('periodo', 1.0))  # s por zancada
PIERNA = [SEGMENTOS.index(x) for x in ('cadera', 'rodilla', 'tobillo')]
RUIDO = float(op.get('ruido', 1.0))      # Hz, el de unas 20 motoneuronas con filtro de 80 ms
M = Mundo(1)
CAMPO = None


def metros(orden, seg=20.0, semilla=0, detalle=False):
    """orden(t) -> Hz sobre el umbral [lado, articulación, flexor/extensor]."""
    rng = np.random.default_rng(semilla)
    e = Esqueleto()
    M.colocar(20.0, 34.0, 0.0)
    lib, M.libre = M.libre, (lambda x, z: True)       # campo abierto: aquí no se miden los obstáculos
    total, giro, ruido = 0.0, 0.0, np.zeros((2, 3, 2))
    k = math.exp(-TIC_S / 0.08)
    filtro = np.zeros((2, 3, 2))
    try:
        for i in range(int(seg / TIC_S)):
            ruido = k * ruido + math.sqrt(1 - k * k) * RUIDO * rng.standard_normal((2, 3, 2))
            filtro = k * filtro + (1 - k) * np.clip(orden(i * TIC_S), 0.0, TOPE)
            x = np.maximum(filtro + ruido - RUIDO, 0.0) ** 2
            f = x / (x + 100.0)
            par, rig = {}, {}
            for l, lado in enumerate(LADOS):
                p, r = np.zeros(10), np.zeros(10)
                p[PIERNA] = f[l, :, 0] - f[l, :, 1]
                r[PIERNA] = f[l].sum(1)
                par[lado], rig[lado] = p, r
            e.paso(par, TIC_S * 1000, rigidez=rig, postura='de_pie')
            y0 = M.yaw
            M.paso(np.stack([e.q[l] for l in LADOS]), np.zeros(3))
            total += M.v * TIC_S
            giro += abs((M.yaw - y0 + 180) % 360 - 180)
            if M.postura != 'de_pie' and M.asiento is not None:
                break                                  # se ha sentado: deja de andar
    finally:
        M.libre = lib
    return (total, giro) if detalle else total


def clase(nombre, p):
    if nombre == 'fija':
        a = p.reshape(2, 3, 2) * TOPE
        return lambda t: a
    if nombre in ('ritmo', 'sin_lado'):
        a, b = p[:6].reshape(3, 2) * TOPE, p[6:12].reshape(3, 2) * TOPE
        des = 0.5 if nombre == 'ritmo' else 0.0

        def f(t):
            out = np.empty((2, 3, 2))
            for l in range(2):
                s = math.sin(2 * math.pi * (t / PERIODO + des * l))
                out[l, :, 0] = b[:, 0] + a[:, 0] * max(s, 0.0)
                out[l, :, 1] = b[:, 1] + a[:, 1] * max(-s, 0.0)
            return out
        return f
    c = p.reshape(5, 3, 2) * TOPE

    def f(t):
        out = np.empty((2, 3, 2))
        for l in range(2):
            w = 2 * math.pi * (t / PERIODO + 0.5 * l)
            out[l] = 2 * (c[0] + c[1] * math.sin(w) + c[2] * math.cos(w) + c[3] * math.sin(2 * w) + c[4] * math.cos(2 * w))
        return out
    return f


DIM = dict(fija=12, ritmo=12, sin_lado=12, momento=30)
POSITIVA = ('fija', 'ritmo', 'sin_lado')


def buscar(nombre, vueltas, n=40, elite=8, semilla=0):
    """Búsqueda por entropía cruzada.  Devuelve la mejor orden y cuántas órdenes al azar ya andan."""
    rng = np.random.default_rng(semilla)
    d = DIM[nombre]
    mu, sd = np.full(d, 0.3 if nombre in POSITIVA else 0.0), np.full(d, 0.35)
    curva, azar = [], None
    for v in range(vueltas):
        P = mu + sd * rng.standard_normal((n, d))
        P = np.clip(P, 0.0 if nombre in POSITIVA else -1.0, 1.0)
        y = np.array([metros(clase(nombre, p), seg=12.0, semilla=v) for p in P])
        if v == 0:
            azar = y.copy()
        o = np.argsort(-y)[:elite]
        mu, sd = P[o].mean(0), P[o].std(0) + 0.03
        curva.append(float(np.median(y[o])) * 5)
    return mu, curva, azar * 5


def main():
    vueltas = int(op.get('vueltas', 40))
    print(f'tope {TOPE:g} Hz sobre el umbral; periodo {PERIODO:g} s; metros por minuto hacia delante')
    for nombre in op.get('clases', 'fija,sin_lado,ritmo,momento').split(','):
        mu, curva, azar = buscar(nombre, vueltas)
        r = [metros(clase(nombre, mu), seg=20.0, semilla=100 + s, detalle=True) for s in range(8)]
        m = np.array([x[0] for x in r]) * 3
        print(f'{nombre:9s} mejor: {m.mean():6.2f} ± {m.std():.2f} m/min   giro {np.mean([x[1] for x in r]) * 3:5.0f} °/min   '
              f'al azar: mediana {np.median(azar):+.2f}, máximo {azar.max():+.2f}   '
              f'curva {" ".join(f"{x:.1f}" for x in curva[::max(1, vueltas // 8)])}', flush=True)
        if nombre in ('ritmo', 'momento'):
            print('          ' + np.array2string(mu * TOPE, precision=1, suppress_small=True, max_line_width=180))
        np.save(f'datos/p90_{nombre}.npy', mu)


if __name__ == '__main__':
    main()
