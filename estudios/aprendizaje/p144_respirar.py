# -*- coding: utf-8 -*-
"""P144. ¿Respira este cerebro lo que gasta?

Sin simulador, con el cuerpo propio de la interfaz y sin aprender.  Tres ratos seguidos: en reposo; haciendo fuerza con las piernas y el tronco, con
las fibras paralelas de sus microzonas a mano en `peso` (0: todo lo que pueden); y en reposo otra vez.  Se apunta cada diez segundos:

    gasto      lo que consume el cuerpo (1 = en reposo, sin moverse)
    ventila    lo que respira (1 = la descarga de reposo del nervio frénico).  Para no ahogarse tiene que ir con el gasto
    co2, o2    lo que queda en la sangre (1 y 0,98 = normal).  Con el oxígeno por debajo de 0,9, todos los músculos pierden fuerza
    fuerza     la que queda a un músculo descansado, por el aire: 1 es toda

    CEREBRO_GUIA=... python p144_respirar.py PLANTILLA [reposo=30] [esfuerzo=60] [peso=0] [musculos=cadera_extensor,rodilla_extensor,…] [salida=NOMBRE]
"""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from p130_tensar import fibras
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'), verbose=False)
    c.aprendizaje = c.estructural = False
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, detalle='minimo')
    me, r = cu.medio, c.red
    me.K = 1.0
    me.reanimar()
    vig = [np.arange(*r.rango(f'{p}.{h}.{q}')) for p, q in (('bul.prebotzinger', 'ritmo'), ('sal.respiracion', 'frenico')) for h in 'ID']
    c.al_dia('syn_w')
    base, filas = r.syn_w.copy(), []
    musculos = op.get('musculos', 'cadera_extensor,rodilla_extensor,tobillo_extensor,tronco_flexor,tronco_extensor').split(',')
    for fase, seg in (('reposo', float(op.get('reposo', 30))), ('esfuerzo', float(op.get('esfuerzo', 60))), ('descanso', float(op.get('reposo', 30)))):
        r.syn_w[:] = base
        if fase == 'esfuerzo':
            for m in musculos:
                for k, tope in fibras(c, m):
                    r.syn_w[k] = np.float32(float(op.get('peso', 0)) * tope)
        c.a_la_tarjeta('syn_w')
        for trozo in range(int(round(seg / 10.0))):
            x = []
            c.al_dia('cuenta')
            antes = [r.cuenta[i].sum() for i in vig]
            for _ in range(500):
                cu.paso({'postura': {'tipo': 'sentado', 'respaldo': True}}, 20)
                x.append((me.metabolismo, me.ventilacion, me.co2, me.o2))
            c.al_dia('cuenta')
            hz = [float(r.cuenta[i].sum() - a) / i.size / 10.0 for i, a in zip(vig, antes)]
            g, v, co2, o2 = np.mean(x, 0)
            filas.append(dict(fase=fase, gasto=round(float(g), 2), ventila=round(float(v), 2), co2=round(float(co2), 2), o2=round(float(o2), 3),
                              fuerza=round(min(1.0, max(0.2, (o2 - 0.5) / 0.4)), 2), centro_hz=round((hz[0] + hz[1]) / 2, 1), frenico_hz=round((hz[2] + hz[3]) / 2, 1)))
    for f in ('reposo', 'esfuerzo', 'descanso'):
        y = [x for x in filas if x['fase'] == f]
        print(f'{f:<9} ' + ' | '.join(f'{k} ' + ' '.join(f'{x[k]:g}' for x in y) for k in ('gasto', 'ventila', 'co2', 'o2', 'fuerza', 'centro_hz')), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p144_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
