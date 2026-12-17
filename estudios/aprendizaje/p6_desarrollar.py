# -*- coding: utf-8 -*-
"""Desarrolla el cerebro adulto del 2 % con un mínimo de neuronas de dopamina (ensayo de P6).

    P6_N_DA=60 python p6_desarrollar.py

Mismo procedimiento que experimentos/desarrollo.py (30 s de desarrollo y la maduración).  Lo guarda en
datos/estado_p6_N y dice sus tasas de reposo junto a las de la plantilla del proyecto."""
import os

import numpy as np

import comun
from comun import Cerebro, genoma

GRUPOS = {'piramidales': 'ctx.*.L23_IT ctx.*.L5_IT', 'tálamo': 'tal.*.TC', 'vía directa': 'gb.*.dMSN',
          'vía indirecta': 'gb.*.iMSN', 'pálido interno': 'gb.gpi.*.GABA', 'sustancia negra DA': 'gb.snc.*.DA',
          'tegmental ventral DA': 'gb.vta.*.DA', 'Purkinje': 'cbl.*.purkinje', 'motoneuronas': 'sal.medular.*.motoneuronas'}


def tasas(c):
    m = c.medir(10000)
    return {k: float(m.tasa(v)) for k, v in GRUPOS.items()}


def main():
    assert comun.N_DA or comun.P7 or comun.P15, 'falta la variable de entorno P6_N_DA, P6_CADENA o P7'
    c = Cerebro(escala=comun.ESCALA, semilla=1, hilos=int(os.environ.get('HILOS', '6')), verbose=False, dispositivo=comun.DISPOSITIVO, genoma=genoma())
    r = c.red
    print('neuronas', r.N, {n: int(r.pop_n[i]) for i, n in enumerate(r.nombres) if n.endswith('.I.DA') or n in [x.format(h='I') for x in comun.AFERENTES + comun.GUSTO]}, flush=True)
    c.desarrollar(30.0, informe=10.0)
    c.madurar()
    c.guardar(comun.PLANTILLA)
    t = tasas(c)
    c.al_dia('syn_cnt')
    try:
        ref = Cerebro(escala=comun.ESCALA, semilla=1, hilos=int(os.environ.get('HILOS', '6')), verbose=False, dispositivo=comun.DISPOSITIVO)
        ref.cargar(comun.REFERENCIA)
        t0 = tasas(ref)
        ref.al_dia('syn_cnt')
        print('sinapsis', int(r.syn_cnt.sum()), 'plantilla', int(ref.red.syn_cnt.sum()))
        del ref
    except ValueError:                       # un tipo celular nuevo cambia la firma: se usa la última medida
        import json
        t0 = json.load(open(os.path.join(comun.DATOS, f'p6_desarrollo_via_base0.3_wd3{comun.SUFIJO}.json'), encoding='utf-8'))['plantilla']
        print('sinapsis', int(r.syn_cnt.sum()))
    for k in GRUPOS:
        print(f'  {k:22s} {t[k]:7.2f} Hz   (plantilla {t0[k]:7.2f})')
    comun.guardar(f'p6_desarrollo_{comun.ETIQUETA}{comun.SUFIJO}', dict(tasas=t, plantilla=t0, sinapsis=int(r.syn_cnt.sum())))


if __name__ == '__main__':
    import os
    main()
