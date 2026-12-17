# -*- coding: utf-8 -*-
"""
Con un ritmo innato flojo en la médula, ¿puede la corteza convertirlo en marcha solo con un ajuste fijo por músculo?

Es lo único que el premio le puede enseñar (la consigna de las neuronas de salida de M1).  El ritmo es provisional: una
corriente de dos tiempos en la capa premotora, igual para los seis músculos de la pierna y con las piernas en
contrafase.  El ajuste de la corteza es una corriente constante en las neuronas de cada músculo, la que el cuerpo solo
(p90, misma fuerza de ritmo para todos) dice que hace andar.

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo python p94_palanca.py [seg=40] [ritmos=0,3,5] [cortezas=0,3,6]
"""
import math
import sys

import numpy as np

import p90_marcha_cuerpo as p90
from p38_imitacion import grupos, preparar
from p91_marcha_cerebro import JUNTAS, PERIODO, Corriente, vivir

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
SEG = float(op.get('seg', 40))
TIPOS = ('flexor', 'extensor')


def paso_innato(t, pm, amp):
    """Corriente del ritmo innato: flexores en media fase, extensores en la otra, piernas en contrafase."""
    pares = []
    for l, lado in enumerate('ID'):
        x = math.sin(2 * math.pi * (t / PERIODO + 0.5 * l))
        for j in JUNTAS:
            pares.append((pm[j, 'flexor', lado], amp * max(x, 0.0)))
            pares.append((pm[j, 'extensor', lado], amp * max(-x, 0.0)))
    return pares


def ajuste_del_cuerpo(a=0.4, vueltas=14):
    """El mejor ajuste fijo por músculo cuando el ritmo tiene la misma fuerza en todos (cuerpo solo)."""
    rng = np.random.default_rng(0)
    mu, sd = np.full(6, 0.2), np.full(6, 0.3)
    f = lambda b: p90.clase('ritmo', np.r_[np.full(6, a), b])
    for v in range(vueltas):
        P = np.clip(mu + sd * rng.standard_normal((30, 6)), 0, 1)
        y = np.array([p90.metros(f(p), seg=12.0, semilla=v) for p in P])
        o = np.argsort(-y)[:7]
        mu, sd = P[o].mean(0), P[o].std(0) + 0.03
    r = [3 * p90.metros(f(mu), seg=20.0, semilla=100 + s) for s in range(6)]
    r0 = [3 * p90.metros(f(np.zeros(6)), seg=20.0, semilla=100 + s) for s in range(6)]
    print(f'cuerpo solo, ritmo igual para todos ({a * p90.TOPE:.1f} Hz): sin ajuste {np.mean(r0):.1f} m/min; con el mejor ajuste fijo {np.mean(r):.1f}')
    print('ajuste (Hz) cadera/rodilla/tobillo, flexor y extensor:', np.round(mu * p90.TOPE, 1))
    return mu.reshape(3, 2)


def main():
    b = ajuste_del_cuerpo()
    np.save('datos/p94_ajuste.npy', b)
    b = b / b.max()
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = False
    c.sueno.fija = PRESION_TONICA
    m.libre = lambda x, z: True
    G = grupos(r)
    pm = {(j, t, h): G[f'pm_{j}_{t}_{h}'] for j in JUNTAS for t in TIPOS for h in 'ID'}
    et = {(j, t, h): G[f"et_{'flex' if t == 'flexor' else 'ext'}_{j}_{h}"] for j in JUNTAS for t in TIPOS for h in 'ID'}
    mo = np.concatenate([G[f'moto_{j}_{t}_{h}'] for j in JUNTAS for t in TIPOS for h in 'ID'])
    c.vigilar(mo)
    cor = Corriente(c)
    print(f'{"ritmo":>6s} {"corteza":>8s}  m/min (dos mitades)   motoneuronas Hz   desviación cadera/rodilla/tobillo')
    js = [p90.SEGMENTOS.index(j) for j in JUNTAS]
    for R in [float(x) for x in op.get('ritmos', '0,3,5').split(',')]:
        for A in [float(x) for x in op.get('cortezas', '0,3,6').split(',')]:
            m.colocar(20.0, 34.0, 0.0)
            av, Q = [], []
            fijo = [(et[j, t, 'DI'['ID'.index(h)]], A * b[k, e]) for k, j in enumerate(JUNTAS) for e, t in enumerate(TIPOS) for h in 'ID']
            n0 = c.cuentas(mo).sum()

            def antes(t):
                cor.poner(fijo + (paso_innato(t, pm, R) if R else []))

            def despues(t, accion, andado):
                av.append(andado)
                Q.append(np.stack([cu.esqueleto.q[l] for l in 'ID'])[:, js].copy())
            vivir(cu, m, SEG, antes, despues)
            h = len(av) // 2
            hz = (c.cuentas(mo).sum() - n0) / mo.size / SEG
            q = np.array(Q).std(0).mean(0)
            print(f'{R:6.1f} {A:8.1f}  {sum(av[:h]) * 120 / SEG:+6.1f} {sum(av[h:]) * 120 / SEG:+6.1f}        {hz:5.1f}      ' + ' '.join(f'{x:.2f}' for x in q), flush=True)


if __name__ == '__main__':
    main()
