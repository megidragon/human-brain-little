# -*- coding: utf-8 -*-
"""
¿Puede el premio enseñar a andar cambiando cómo responde M1 a cada músculo?  El cerebro entero, pero con la regla puesta
desde fuera y un premio perfecto (sin gota ni dopamina): es el techo de esta vía antes de meter la regla en el motor.

Las ganancias tálamo muscular -> M1 de la pierna (6 x 6, iguales en los dos lados) y el tono de cada músculo exploran
despacio (5 s); cuando la media de 4 s pasa del percentil 85, se mueven hacia lo que se estaba explorando.

    ... python p102_mapa.py NOMBRE premio|azar [minutos=24] [s=0.7] [tono=3] [eta=0.15] [mapa=1]
"""
import collections
import math
import sys

import numpy as np

from p38_imitacion import grupos, preparar
from p91_marcha_cerebro import JUNTAS, vivir

NOMBRE, MODO = sys.argv[1], sys.argv[2]
op = dict(x.split('=') for x in sys.argv[3:] if '=' in x)
MIN, S, TONO, ETA = float(op.get('minutos', 24)), float(op.get('s', 0.7)), float(op.get('tono', 3)), float(op.get('eta', 0.15))
MAPA = float(op.get('mapa', 1))


def main():
    from cerebro.genoma.aprendizaje import MAPA_M
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = bool(op.get('plast'))       # plast=1: con el resto del aprendizaje encendido
    c.sueno.fija = PRESION_TONICA
    m.libre, m._decidir_postura = (lambda x, z: True), (lambda: None)
    m.colocar(20.0, 34.0, 0.0)
    G = grupos(r)
    musc = [(j, t) for j in JUNTAS for t in ('flexor', 'extensor')]
    nom = [f'{j}_{t}' for j, t in musc]
    tono = [[G[f"et_{'flex' if t == 'flexor' else 'ext'}_{j}_{h}"] for h in 'ID'] for j, t in musc]
    tramos = [(int(g.min()), int(g.max()) + 1) for par in tono for g in par]
    proy = np.full((6, 6, 2), -1)
    for q, pr in enumerate(r.proys):
        if pr.via and pr.via.startswith(MAPA_M):
            a, b = pr.via[len(MAPA_M):].split('>')
            if a in nom and b in nom:
                proy[nom.index(b), nom.index(a), 'ID'.index(pr.destino.split('.')[2])] = q
    assert (proy >= 0).all()
    base = r.pr_gan[proy].copy()
    rng = np.random.default_rng(int(op.get('semilla', 0)))
    W, X, Z = np.zeros((6, 7)), np.zeros((6, 7)), np.zeros((6, 7))
    amp = np.full((6, 7), S * MAPA)
    amp[:, 0] = 1.0
    puesto = np.zeros(6)
    kx = math.exp(-0.25 / 5.0)
    ult, hist = collections.deque(maxlen=80), collections.deque(maxlen=240)
    e = dict(esp=0, modo='línea', gotas=0)

    def poner(V):
        r.pr_gan[proy] = base * np.exp(np.clip(V[:, 1:], -3, 2))[:, :, None]
        I = TONO * np.clip(V[:, 0], -3, 3)
        for k in range(6):
            for g in tono[k]:
                r.ibias[g] += np.float32(I[k] - puesto[k])
        puesto[:] = I
        c.gpu.subir_tramos('ibias', tramos)

    def antes(t):
        i = int(round(t / 0.05))
        if i % 5 or e['modo'] != 'premio':
            return
        nonlocal X, Z
        X = kx * X + math.sqrt(1 - kx * kx) * amp * rng.standard_normal(X.shape)
        Z += 0.25 / 4.0 * (X - Z)
        poner(W + X)

    def despues(t, accion, andado):
        ult.append(andado)
        i = int(round(t / 0.05))
        e['esp'] = max(0, e['esp'] - 1)
        if i % 5 or e['modo'] != 'premio':
            return
        g = sum(ult)
        dar = e['esp'] == 0 and (rng.random() < 0.05 if MODO == 'azar' else len(hist) > 60 and g > np.percentile(np.fromiter(hist, float), 85))
        hist.append(g)
        if dar:
            W[:] += ETA * Z
            e['esp'] = 40
            e['gotas'] += 1

    def minuto():
        m.colocar(20.0, 34.0, 0.0)
        av = [0.0]
        e['gotas'] = 0

        def d(t, accion, andado):
            av[0] += andado
            despues(t, accion, andado)
        vivir(cu, m, 60, antes, d)
        return av[0]
    if MODO == 'partes':                                  # ¿qué parte de lo aprendido hace andar?  (de=lo guardado por otra sesión)
        L = np.load(f'datos/p102_{op["de"]}.npy')
        T, K = L.copy(), L.copy()
        T[:, 1:], K[:, 0] = 0, 0
        e['modo'] = 'partes'
        for vuelta in range(2):
            for que, V in (('todo', L), ('solo el mapa', K), ('solo el tono', T), ('nada', 0 * L)):
                poner(V)
                minuto()                                  # que la homeostasis se asiente
                print(f'{op["de"]}  {que:14s} {np.mean([minuto() for _ in range(2)]):+6.1f} m/min', flush=True)
        return
    R = {}
    for modo, n in (('línea', 3), ('premio', int(MIN)), ('cola', 3), ('borrado', 3)):
        e['modo'] = modo
        if modo != 'premio':
            poner(W * (modo == 'cola'))
        R[modo] = []
        for k in range(n):
            R[modo].append(minuto())
            print(f'{modo:8s} {k + 1:2d}  {R[modo][-1]:+6.1f} m   gotas {e["gotas"]:2d}   |mapa| {np.abs(W[:, 1:]).mean():.2f}  tono {np.round(W[:, 0], 1)}', flush=True)
        if modo == 'premio':
            np.save(f'datos/p102_{NOMBRE}.npy', W)
    print(f'{NOMBRE} {MODO}: antes {np.mean(R["línea"]):+.1f}   últimos 5 con premio {np.mean(R["premio"][-5:]):+.1f}   '
          f'aprendido, sin explorar {np.mean(R["cola"]):+.1f}   borrado {np.mean(R["borrado"]):+.1f} m/min')


if __name__ == '__main__':
    main()
