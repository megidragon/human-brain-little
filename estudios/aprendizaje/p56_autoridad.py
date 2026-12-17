# -*- coding: utf-8 -*-
"""p56: ¿cuánto manda la corteza motora sobre la médula?

En el puesto del operante se estimula la salida de la corteza motora izquierda (corriente a ctx.m1.I.L5_ET) en
bloques de 20 s y se mide cuánto suben la capa premotora y las motoneuronas del lado derecho por cada Hz que
sube la corteza.

    GENOMA=nuevo PLANTILLA=carpeta [CEREBRO_GUIA=...] python p56_autoridad.py [I=1.5] [bloques=4]
"""
import os
import sys

import numpy as np

import comun
from comun import cerebro
sys.path.insert(0, comun.RAIZ)
from entrenamiento.operante import DT_MS, observacion                                      # noqa: E402

POBS = ['ctx.m1.I.L5_ET', 'med.premotora.D.glu', 'med.ia.D.GABA', 'sal.medular.D.motoneuronas', 'mes.rojo.I.zonas',
        'med.premotora.I.glu', 'sal.medular.I.motoneuronas']


def main(op):
    from cerebro.interfaz import Cuerpo
    comun.preparar_cuerpo()
    c = cerebro(hilos=6)
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.sueno.fija = 0.0
    r = c.red
    idx = {}
    for n in POBS:
        ids = c.ids(n)
        if len(ids):
            i = int(ids[0])
            idx[n] = (int(r.pop_ini[i]), int(r.pop_ini[i] + r.pop_n[i]))
    I, nb = float(op.get('I', 1.5)), int(op.get('bloques', 4))
    tics = int(20000 / DT_MS)
    k = 0
    for _ in range(600):
        cu.paso(observacion(0.0, k * DT_MS / 1000.0)); k += 1

    def bloque():
        nonlocal k
        c.al_dia('cuenta'); a = np.asarray(r.cuenta, np.float64).copy()
        for _ in range(tics):
            cu.paso(observacion(0.0, k * DT_MS / 1000.0)); k += 1
        c.al_dia('cuenta'); b = np.asarray(r.cuenta, np.float64)
        return {n: (b[i0:i1] - a[i0:i1]).mean() / 20.0 for n, (i0, i1) in idx.items()}

    off, on = [], []
    for _ in range(nb):
        off.append(bloque())
        c.corriente('ctx.m1.I.L5_ET', I)
        for _ in range(40):
            cu.paso(observacion(0.0, k * DT_MS / 1000.0)); k += 1
        on.append(bloque())
        c.corriente('ctx.m1.I.L5_ET', 0.0)
        for _ in range(40):
            cu.paso(observacion(0.0, k * DT_MS / 1000.0)); k += 1
    m0 = {n: np.mean([x[n] for x in off]) for n in idx}
    m1 = {n: np.mean([x[n] for x in on]) for n in idx}
    dm = m1['ctx.m1.I.L5_ET'] - m0['ctx.m1.I.L5_ET']
    print(f'corriente {I:g} a la salida de M1 izquierda: {m0["ctx.m1.I.L5_ET"]:.2f} -> {m1["ctx.m1.I.L5_ET"]:.2f} Hz')
    for n in idx:
        if n != 'ctx.m1.I.L5_ET':
            print(f'    {n:<28} {m0[n]:6.2f} -> {m1[n]:6.2f} Hz   ({(m1[n] - m0[n]) / dm:+.3f} Hz por Hz de M1;  {100 * (m1[n] / max(m0[n], 1e-9) - 1) / (100 * dm / m0["ctx.m1.I.L5_ET"]):+.2f} % por % de M1)')


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a))
