# -*- coding: utf-8 -*-
"""P138. ¿Hasta dónde puede llegar un cerebro en una lección, si su cerebelo lo aprendiera del todo?

Antes de practicar horas conviene saber si el circuito da de sí.  Como en P130, se ponen a mano los pesos de las fibras paralelas, pero de los músculos que
haga falta y en cualquier lección, y se mira qué nota saca y cuánta fuerza hace cada músculo.  Con las fibras a 0, la microzona manda todo lo que puede.
Solo vale para lo que se consigue con una orden constante: tenerse de pie o apretar la mano, sí; andar o alcanzar algo, no.

    CEREBRO_GUIA=... python p138_techo.py PLANTILLA leccion=de_pie [casos=nada,rodilla_extensor:0+cadera_extensor:0] [seg=14] [semilla=101] [fresco=1]
                                          [cambia=origen*>destino*:2] [dificultad=le_abren:1] [lado=D] [salida=NOMBRE]

`casos`: separados por comas; en cada uno, músculo:peso, en veces su tope, separados por «+».  Vale poner solo el lado de la articulación:
rodilla:0 es el flexor y el extensor.  «nada» es dejarlo como está.  La fuerza que se apunta es la media de los dos lados, o la de `lado`.
"""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    from p130_tensar import cambiar, fibras, refrescar
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    cu.medio.K = 1.0
    r, al, filas = c.red, Cerebro(cu), []
    if op.get('cambia'):
        cambiar(c, op['cambia'])
    c.al_dia('syn_w')
    base = r.syn_w.copy()
    for caso in op.get('casos', 'nada').split(','):
        r.syn_w[:] = base
        for x in ([] if caso == 'nada' else caso.split('+')):
            musculo, f = x.split(':')
            for m in ([musculo] if musculo.endswith('or') else [f'{musculo}_flexor', f'{musculo}_extensor']):
                for k, tope in fibras(c, m):
                    r.syn_w[k] = np.float32(float(f) * tope)
        c.a_la_tarjeta('syn_w')
        fuerza = []

        def apunta(m, le, accion, alfa):
            if op.get('fresco'):
                refrescar(cu)
            if m.t > 2.0:
                art = accion['articulaciones']
                fuerza.append([[float(np.mean([art[f'{s}_{h}'][k] for h in op.get('lado', 'ID')])) for k in ('flexor', 'extensor')] for s in partes])
        partes = op.get('partes', 'cadera,rodilla,tobillo,tronco,cuello').split(',')
        dificultad = {k: float(v) for k, v in (x.split(':') for x in op['dificultad'].split('+'))} if op.get('dificultad') else None
        al.empezar()
        with al.sin_aprender():
            res = vivir(op['leccion'], al, 0.0, int(op.get('semilla', 101)), dificultad, segundos=float(op.get('seg', 14)), apuntes=apunta)
        x = np.array(fuerza)
        filas.append(dict(caso=caso, **res, fuerza={s: [round(float(v), 2) for v in x[:, i].mean(0)] for i, s in enumerate(partes)}))
        print(f'{caso}\n   ' + '  '.join(f'{k}={v}' for k, v in res.items()) + '\n   flexor/extensor  ' +
              '  '.join(f'{s} {a:.2f}/{b:.2f}' for s, (a, b) in filas[-1]['fuerza'].items()), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p138_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
