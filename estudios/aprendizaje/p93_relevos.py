# -*- coding: utf-8 -*-
"""
¿Por qué la corteza no se entera de en qué momento del paso está el cuerpo?

Se pone a mano lo que sienten los husos de las piernas (cadera, rodilla y tobillo, las dos piernas en contrafase) y se
lee la fase en cada relevo, con todas sus neuronas (hasta 800):
  natural    el huso del flexor y el del extensor, en sentidos opuestos, como en el cuerpo
  solo_flex  solo se mueve la señal de los flexores; la de los extensores, quieta
  juntos     los dos a la vez y en el mismo sentido (imposible en el cuerpo: es la prueba de que se anulan)
  lento      natural, con un ciclo de 8 s
Una prueba puede llevar ganancias por tramo, natural:a:b:c:d, que multiplican en vivo lo que transmite cada relevo:
a = husos -> bulbo, b = bulbo -> tálamo, c = tálamo -> S1, d = S1 -> M1.
Si «juntos» o «solo_flex» llegan mucho más lejos que «natural», los antagonistas se anulan por el camino.

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo python p93_relevos.py [seg=80] [conds=...]
"""
import math
import os
import sys

import numpy as np

from p38_imitacion import preparar
from p91_marcha_cerebro import vivir
from p92_momento import leer

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
SEG = float(op.get('seg', 80))
POBS = [('husos', 'ent.propio.*.cuerpo'), ('grácil y cuneiforme', 'bul.gracil.*.glu bul.cuneiforme.*.glu'), ('tálamo VPL', 'tal.vpl.*.TC'),
        ('S1 L4', 'ctx.s1.*.L4'), ('S1 L2/3', 'ctx.s1.*.L23_IT'), ('S1 L5 IT', 'ctx.s1.*.L5_IT'), ('M1 L2/3', 'ctx.m1.*.L23_IT'),
        ('M1 L5 IT', 'ctx.m1.*.L5_IT'), ('M1 salida', 'ctx.m1.*.L5_ET'), ('premotora L2/3', 'ctx.premotor.*.L23_IT'), ('putamen D1', 'gb.putamen.*.dMSN'),
        ('tálamo VL', 'tal.vl.*.TC'), ('Purkinje de microzona', 'cbl.zonas.*.purkinje')]


def senales(cu, cond, reloj):
    """Sustituye lo que sienten los husos por la señal de la prueba."""
    from cerebro.interfaz.sentidos import tasa
    P = next(v for v in vars(cu).values() if type(v).__name__ == 'Propiocepcion')
    ns = len(P.segmentos)
    js = [P.segmentos.index(x) for x in ('cadera', 'rodilla', 'tobillo')]
    amp = float(op.get('amp', 0.7))
    orig = type(P).sentir

    def sentir(*a, **k):
        r = orig(P, *a, **k)
        for l, lado in enumerate('ID'):
            x = amp * math.sin(2 * math.pi * (reloj[0] + 0.5 * l))
            huso = np.zeros(2 * ns)
            for j in js:
                huso[2 * j] = x
                huso[2 * j + 1] = {'natural': -x, 'lento': -x, 'juntos': x, 'solo_flex': 0.0}[cond]
            h, m = P.haz[lado], P.musculo[lado]
            P.N.fijar(h.nombre, tasa(h, np.where(P.tendon[lado], 0.0, huso[m])))
        return r
    P.sentir = sentir


TRAMOS = [(('ent.propio.',), ('bul.gracil.', 'bul.cuneiforme.')), (('bul.gracil.', 'bul.cuneiforme.'), ('tal.vpl.',)),
          (('tal.vpl.',), ('ctx.s1.',)), (('ctx.s1.',), ('ctx.m1.',))]


def ganancias(r, base, f):
    r.pr_gan[:] = base
    for (o, d), g in zip(TRAMOS, f):
        for q in range(len(r.pr_gan)):
            if r.nombres[r.pr_src[q]].startswith(o) and r.nombres[r.pr_dst[q]].startswith(d):
                r.pr_gan[q] = base[q] * g


def main():
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = False
    c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
    c.sueno.fija = PRESION_TONICA
    m.libre = lambda x, z: True
    rng = np.random.default_rng(3)
    sel = {}
    for nom, pat in POBS:
        ids = [r.nombres[i] for i in c.ids(pat)]
        sel[nom] = np.sort(np.concatenate([rng.permutation(np.arange(*r.rango(x)))[:800 // len(ids)] for x in ids]))
    todo = np.concatenate(list(sel.values()))
    c.vigilar(todo)
    tabla = {}
    conds = op.get('conds', 'natural,solo_flex,juntos,lento').split(',')
    base = r.pr_gan.copy()
    for cond in conds:
        cond0, (cond, *gs) = cond, cond.split(':')
        ganancias(r, base, [float(x) for x in gs])
        T = 8.0 if cond == 'lento' else 1.0
        reloj = [0.0]
        senales(cu, cond, reloj)
        m.colocar(20.0, 34.0, 0.0)
        C, F = [], []
        vivir(cu, m, SEG, lambda t: reloj.__setitem__(0, t / T), lambda t, a, v: (C.append(c.cuentas(todo).astype(np.int64)), F.append((t / T) % 1.0)))
        C, f = np.array(C), np.array(F)
        X = np.diff(C, axis=0, prepend=C[:1]).astype(np.float32)
        k = math.exp(-0.05 / (0.1 if T == 1.0 else 0.5))
        S = np.zeros_like(X)
        for i in range(1, len(X)):
            S[i] = k * S[i - 1] + X[i]
        X, S, f = X[40:], S[40:], f[40:]
        Y = np.stack([np.sin(2 * np.pi * f), np.cos(2 * np.pi * f)], 1)
        i0 = 0
        for nom, ids in sel.items():
            x, y = S[:, i0:i0 + ids.size], X[:, i0:i0 + ids.size]
            i0 += ids.size
            vivos = y.sum(0) > 3
            z = np.abs(np.exp(2j * np.pi * f) @ y[:, vivos]) / y[:, vivos].sum(0)
            z0 = np.abs(np.exp(2j * np.pi * rng.permutation(f)) @ y[:, vivos]) / y[:, vivos].sum(0)
            tabla.setdefault(nom, {})[cond0] = (leer(x[:, vivos], Y, int(vivos.sum()), rng), 2 * math.sqrt(max(0.0, float((z ** 2).mean() - (z0 ** 2).mean()))), int(vivos.sum()), y.mean() / 0.05)
        print('hecha', cond0, flush=True)
    print(f'\nplantilla {os.environ.get("PLANTILLA", "oficial")}\n{"lee el momento (modulación)":26s} {"n":>4s} {"Hz":>6s}  ' + '  '.join(f'{x:>15s}' for x in conds))
    for nom, d in tabla.items():
        v = d[conds[0]]
        print(f'{nom:26s} {v[2]:4d} {v[3]:6.2f}  ' + '  '.join(f'{d[x][0]:7.2f} ({100 * d[x][1]:3.0f} %)' for x in conds))


if __name__ == '__main__':
    main()
