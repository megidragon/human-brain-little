# -*- coding: utf-8 -*-
"""
¿Premia la gota algo que haya hecho la corteza?  Cuánto del avance explican las variaciones espontáneas de M1.

El cuerpo suelto con el ritmo innato provisional, sin aprender ni gotas.  En ventanas de 1 s (una zancada) se predice el
avance, con validación cruzada, desde lo que ha disparado cada grupo de músculo de las piernas (los 12): en la salida de
M1, en la capa premotora y en las motoneuronas.  explora=S añade a la corteza una exploración propia: un empujón fijo a
cada grupo, distinto cada `dura` segundos, con desviación S (corriente).  Es la prueba de si el tamaño y la duración de
la exploración son lo que falta.

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo python p96_credito.py [ritmo=5] [minutos=6] [explora=0,4] [dura=4]
"""
import sys

import numpy as np

from p38_imitacion import grupos, preparar
from p91_marcha_cerebro import JUNTAS, Corriente, vivir
from p92_momento import cresta
from p94_palanca import TIPOS, paso_innato

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
RITMO, MIN, DURA = float(op.get('ritmo', 5)), float(op.get('minutos', 6)), float(op.get('dura', 4))


def r2(X, y, trozos=8):
    X = (X - X.mean(0)) / (X.std(0) + 1e-9)
    p = np.zeros(len(y))
    for idx in np.array_split(np.arange(len(y)), trozos):
        tr = np.setdiff1d(np.arange(len(y)), np.arange(idx[0] - 2, idx[-1] + 3))
        p[idx] = y[tr].mean() + X[idx] @ cresta(X[tr], (y[tr] - y[tr].mean())[:, None])(0.1 * len(tr))[:, 0]
    return 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()


def main():
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = False
    c.sueno.fija = PRESION_TONICA
    m.libre = lambda x, z: True
    m._decidir_postura = lambda: None
    G = grupos(r)
    pm = {(j, t, h): G[f'pm_{j}_{t}_{h}'] for j in JUNTAS for t in TIPOS for h in 'ID'}
    et = {(j, t, h): G[f"et_{'flex' if t == 'flexor' else 'ext'}_{j}_{h}"] for j in JUNTAS for t in TIPOS for h in 'ID'}
    mo = {k: G[f'moto_{k[0]}_{k[1]}_{k[2]}'] for k in pm}
    vig = list(et.values()) + list(pm.values()) + list(mo.values())
    todo, tam = np.concatenate(vig), np.array([v.size for v in vig])
    cortes = np.concatenate([[0], np.cumsum(tam)[:-1]])
    c.vigilar(todo)
    cor = Corriente(c)
    rng = np.random.default_rng(11)
    for S in [float(x) for x in op.get('explora', '0,4').split(',')]:
        m.colocar(20.0, 34.0, 0.0)
        C, av, emp = [], [], [np.zeros(12)]
        E = []

        def antes(t):
            k = int(round(t / 0.05))
            if k % int(DURA / 0.05) == 0:
                emp[0] = S * rng.standard_normal(12)
                if op.get('espejo'):                          # las claves van por pares I, D
                    emp[0] = np.repeat(S * rng.standard_normal(6), 2)
            cor.poner(paso_innato(t, pm, RITMO) + ([(v, e) for v, e in zip(et.values(), emp[0])] if S else []))

        def despues(t, accion, andado):
            C.append(np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes))
            av.append(andado)
            E.append(emp[0])
        vivir(cu, m, MIN * 60, antes, despues)
        C, av, E = np.diff(np.array(C), axis=0, prepend=np.array(C[:1])), np.array(av), np.array(E)
        n = len(av) // 20 * 20
        hz = C[:n].reshape(-1, 20, C.shape[1]).sum(1)[5:] / tam
        y = av[:n].reshape(-1, 20).sum(1)[5:]
        print(f'\n== exploración {S:g} (cada {DURA:g} s), ritmo {RITMO:g}: avance {60 * y.mean():.1f} m/min; de una zancada a otra varía ±{60 * y.std():.1f}')
        print('   M1: media %.1f Hz, varía ±%.2f Hz por grupo de %d neuronas' % (hz[:, :12].mean(), hz[:, :12].std(0).mean(), tam[0]))
        for nom, a in (('salida de M1', 0), ('premotoras', 12), ('motoneuronas', 24)):
            X = hz[:, a:a + 12]
            X1 = np.concatenate([X[1:], X[:-1]], 1)              # esta zancada y la anterior
            print(f'   {nom:14s} explica {100 * r2(X1, y[1:]):5.1f} % del avance      (al azar {100 * r2(np.roll(X1, len(y) // 2, 0), y[1:]):5.1f} %)')
        if S:
            b = int(DURA)
            Y = av[:len(av) // int(DURA * 20) * int(DURA * 20)].reshape(-1, int(DURA * 20))[:, 20:].mean(1) * 1200
            Z = E[::int(DURA * 20)][:len(Y)]
            if op.get('espejo'):
                Z = Z[:, ::2]
            print(f'   el empujón, en bloques de {b} s, explica {100 * r2(Z, Y):5.1f} % del avance; los bloques varían ±{Y.std():.1f} m/min')
        sys.stdout.flush()


if __name__ == '__main__':
    main()
