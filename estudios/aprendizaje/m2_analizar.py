# -*- coding: utf-8 -*-
"""Respuesta a un escalón (grabar.py con manip=...): qué hace cada estación y cuánto dura el efecto.

    python m2_analizar.py NOMBRE [NOMBRE ...]   # tramos de 30 s
"""
import os
import sys

import numpy as np

from comun import DATOS, guardar

VER = ['mano_D', 'mano_I', 'hz_moto_hombro_flexor_D', 'hz_moto_codo_flexor_D', 'hz_moto_hombro_flexor_I',
       'hz_m1_et_I', 'hz_m1_et_D', 'hz_vl_I', 'hz_gpi_I', 'hz_gpi_D', 'hz_put_d1_I', 'hz_put_d2_I', 'hz_put_d1_D',
       'esc_moto_hombro_flexor_D', 'esc_m1_et_I', 'esc_put_d1_I', 'esc_vl_I', 'ibias_gpi_I']


def main():
    out = {}
    for nombre in sys.argv[1:]:
        z = np.load(os.path.join(DATOS, nombre + '.npz'))
        X, cols = z['X'], [str(c) for c in z['cols']]
        col = {n: i for i, n in enumerate(cols)}
        s = 1000.0 / float(z['dt_ms'])
        b = int(30 * s)
        n = X.shape[0] // b
        print(f'\n== {nombre}: tramos de 30 s')
        print('   ' + ' '.join(f'{i * 30:5d}' for i in range(n)))
        filas = {}
        for v in VER:
            if v not in col:
                continue
            m = [float(X[i * b:(i + 1) * b, col[v]].mean()) for i in range(n)]
            filas[v] = m
            dec = 4 if v.startswith(('mano', 'esc')) else 2
            print(f'  {v:26s}' + ' '.join(f'{x:6.{dec}f}' for x in m))
        out[nombre] = filas
    guardar('m2_' + '_'.join(sys.argv[1:])[:60], out)


if __name__ == '__main__':
    main()
