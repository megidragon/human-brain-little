# -*- coding: utf-8 -*-
"""Graba, cada 50 ms, la señal de dopamina y la noradrenalina fásica de todos los compartimentos: primero en
reposo y después con gotas dulces sueltas (una cada 8 a 12 s).  Sirve para elegir, fuera de línea, la señal
que da permiso para consolidar (p13_detectores.py).

    [P6_CADENA=1 P7=...] python p13_grabar.py SALIDA [reposo_min=8] [gotas_min=8]"""
import math
import os
import sys

import numpy as np

from comun import DATOS, cerebro

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from entrenamiento.operante import DT_MS, GOTA, TAU_GOTA_MS, observacion


def main():
    salida = sys.argv[1]
    reposo = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    con = float(sys.argv[3]) if len(sys.argv) > 3 else 8.0
    from cerebro.interfaz import Cuerpo
    c = cerebro(hilos=int(os.environ.get('HILOS', '3')))
    q = c.q
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    q.plast = 2.0
    c.sueno.fija = 0.0
    k0 = int(20000 / DT_MS)
    k1 = k0 + int(reposo * 60000 / DT_MS)
    n = k1 + int(con * 60000 / DT_MS)
    D = np.zeros((n, q.NC), np.float32)
    NA = np.zeros((n, q.NC), np.float32)
    G = np.zeros(n, bool)
    rng = np.random.default_rng(3)
    gusto, k_gota = 0.0, math.exp(-DT_MS / TAU_GOTA_MS)
    sig = k1 + int(5000 / DT_MS)
    cna = q.C0[q.i_na]
    for k in range(n):
        if k == sig:
            gusto += GOTA
            G[k] = True
            sig = k + int(rng.uniform(8000, 12000) / DT_MS)
        cu.paso(observacion(gusto, k * DT_MS / 1000.0))
        gusto *= k_gota
        D[k] = q.d_da
        NA[k] = np.where(cna > 0, q.C[q.i_na] / np.where(cna > 0, cna, 1.0) - 1.0, 0.0)
        if k % int(60000 / DT_MS) == 0:
            print(f'  {k * DT_MS / 60000:.0f} min', flush=True)
    nombres = [f'{a}.{b}' for (a, b), i in sorted(q.c_idx.items(), key=lambda x: x[1])]
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), D=D, NA=NA, G=G, k0=k0, k1=k1, dt=DT_MS,
                        comp=np.array(nombres), comp_dst=q.comp_dst)
    print('guardado', salida, D.shape, int(G.sum()), 'gotas')


if __name__ == '__main__':
    main()
