# -*- coding: utf-8 -*-
"""Barrido en vivo del generador de pasos: ganancia de la recurrencia, de los frenos y del impulso.  Solo mira el ritmo.
    ... python p99b_barrido.py planes=rec:freno:cruz:impulso,..."""
import sys

import numpy as np

from p38_imitacion import preparar
from p91_marcha_cerebro import vivir
from p98_medios_centros import medir

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
cu, s = preparar('')
c, r, m = cu.c, cu.c.red, s.m
from entrenamiento.sesion import PRESION_TONICA  # noqa: E402
c.aprendizaje = c.estructural = False
c.sueno.fija = PRESION_TONICA
m.libre, m._decidir_postura = (lambda x, z: True), (lambda: None)
g = []
for h in 'ID':
    a, b = r.rango(f'med.marcha.{h}.centro')
    g += [np.arange(a, (a + b) // 2), np.arange((a + b) // 2, b)]
todo = np.concatenate(g)
n = g[0].size
c.vigilar(todo)
base, ib = r.pr_gan.copy(), r.ibias.copy()
nom = [(r.nombres[a], r.nombres[b]) for a, b in zip(r.pr_src, r.pr_dst)]
print('    rec freno cruz impulso |  Hz   alterna  ritmo  pureza  r(F,E)  r(izq,der) r(F izq,E der)   andar')
for plan in op['planes'].split(','):
    rec, fr, cr, imp = (float(x) for x in plan.split(':'))
    r.pr_gan[:] = base
    for q, (o, d) in enumerate(nom):
        if d.startswith('med.marcha') and d.endswith('centro'):
            if o == d:
                r.pr_gan[q] *= rec
            elif o.endswith('freno'):
                r.pr_gan[q] *= fr if o[11] == d[11] else cr
    r.ibias[:] = ib
    r.ibias[todo] += imp
    c.gpu.subir_tramos('ibias', [(int(x[0]), int(x[-1]) + 1) for x in g])
    m.colocar(20.0, 34.0, 0.0)
    C, av = [], [0.0]
    vivir(cu, m, float(op.get('seg', 25)), None, lambda t, a, v: (C.append([c.cuentas(x).sum() for x in g]), av.__setitem__(0, av[0] + v)))
    X = np.diff(np.array(C, float), axis=0)
    out = np.repeat(X / 50.0, 50, 0)
    v = medir(out, n)
    print(f'{plan:>22s} | {v[0]:5.1f}  {v[1]:5.2f}   {v[2]:5.2f}   {v[3]:5.2f}   {v[4]:+5.2f}   {v[5]:+5.2f}      {v[6]:+5.2f}      {av[0] * 60 / float(op.get("seg", 25)):+5.1f}', flush=True)
