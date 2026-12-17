# -*- coding: utf-8 -*-
"""Cuánto manda cada eslabón sobre la mano derecha (causas 4 y 6): se empuja durante 10 s, con una corriente,
un eslabón del lado izquierdo y se mira qué cambia aguas abajo y en la mano.

    [ESCALA=0.1 DISPOSITIVO=gpu P7=... P15=...] python p15_ganancia.py SALIDA"""
import os
import sys

import numpy as np

import comun
from comun import cerebro, guardar
from p15_precede import grupos_de

sys.path.insert(0, comun.RAIZ)
from entrenamiento.operante import DT_MS, medida, observacion

VER = ['put_d1_I', 'put_d2_I', 'gpi_I', 'vl_I', 'm1_l23_I', 'm1_et_I', 'm1_et_brazo_I', 'moto_hombro_flexor_D',
       'moto_codo_flexor_D', 'moto_hombro_extensor_D', 'moto_codo_extensor_D']
EMPUJES = [('M1, las que proyectan a los flexores', 'm1_et_brazo_I', 4.0), ('M1, toda la salida', 'm1_et_I', 3.0),
           ('tálamo motor', 'vl_I', 3.0), ('putamen, vía directa', 'put_d1_I', 4.0),
           ('motoneuronas de los flexores', 'flexores_D', 2.0)]


def main():
    salida = sys.argv[1]
    from cerebro.interfaz import Cuerpo
    comun.preparar_cuerpo()
    c = cerebro(hilos=int(os.environ.get('HILOS', '6')))
    r = c.red
    g = grupos_de(c)
    g['flexores_D'] = np.concatenate([g['moto_hombro_flexor_D'], g['moto_codo_flexor_D']])
    for clave, nombre in (('rojo_I', 'mes.rojo.I.magno'), ('interp_D', 'cbl.interpuesto.D.glu'), ('frp_D', 'pon.frp.D.glu')):
        a0, b0 = r.rango(nombre)
        g[clave] = np.arange(a0, b0)
    if 'pm_codo_flexor_D' in g:                # con la capa premotora del ensayo
        g['pm_flex_D'] = np.concatenate([g['pm_hombro_flexor_D'], g['pm_codo_flexor_D']])
        g['pm_ext_D'] = np.concatenate([g['pm_hombro_extensor_D'], g['pm_codo_extensor_D']])
        VER[:] = ['put_d1_I', 'gpi_I', 'vl_I', 'm1_et_brazo_I', 'm1_et_ext_I', 'pm_flex_D', 'pm_ext_D',
                  'moto_hombro_flexor_D', 'moto_codo_flexor_D', 'moto_hombro_extensor_D', 'moto_codo_extensor_D']
        EMPUJES[:] = [('M1, mapa de los flexores del brazo', 'm1_et_brazo_I', 4.0), ('M1, mapa de los extensores', 'm1_et_ext_I', 4.0),
                      ('premotoras de los flexores', 'pm_flex_D', 2.0), ('tálamo motor', 'vl_I', 3.0),
                      ('putamen, vía directa', 'put_d1_I', 4.0), ('núcleo rojo', 'rojo_I', 3.0)]
    extra = os.environ.get('EMPUJES', '')
    if extra:                                  # EMPUJES="rojo_I:3,interp_D:3": solo esos empujes
        EMPUJES[:] = [(f'{k} (+{float(v):g})', k, float(v)) for k, v in (x.split(':') for x in extra.split(','))]
    c.vigilar(np.concatenate([g[k] for k in VER]))
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = 2.0
    c.sueno.fija = 0.0
    paso = [0]

    def correr(seg):
        n = int(seg * 1000 / DT_MS)
        a = {k: c.cuentas(g[k]).sum() for k in VER}
        mano = []
        for _ in range(n):
            mano.append(medida(cu.paso(observacion(0.0, paso[0] * DT_MS / 1000.0)), 'mano'))
            paso[0] += 1
        hz = {k: float(c.cuentas(g[k]).sum() - a[k]) / (g[k].size * seg) for k in VER}
        m = np.array(mano)
        return hz, float(m[:, 0].mean()), float(m[:, 1].mean())

    def empujar(idx, I):
        c.al_dia('ibias')
        r.ibias[idx] += I
        c.a_la_tarjeta('ibias')

    correr(20)
    out = {}
    cab = ' '.join(f'{k[:13]:>13s}' for k in VER)
    print(salida, comun.ETIQUETA, comun.ESCALA)
    print(f"{'empuje':40s} {'':6s} {cab} {'mano D':>8s} {'mano I':>8s}")
    for nombre, clave, I in EMPUJES:
        correr(20)
        h0, m0, i0 = correr(10)
        empujar(g[clave], I)
        h1, m1, i1 = correr(10)
        empujar(g[clave], -I)
        out[nombre] = dict(antes=h0, con=h1, mano=(m0, m1), control=(i0, i1))
        print(f"{nombre:40s} {'antes':6s} " + ' '.join(f'{h0[k]:13.2f}' for k in VER) + f' {m0:+8.4f} {i0:+8.4f}')
        print(f"{'':40s} {'con':6s} " + ' '.join(f'{h1[k]:13.2f}' for k in VER) + f' {m1:+8.4f} {i1:+8.4f}')
    guardar(salida, out)


if __name__ == '__main__':
    main()
