# -*- coding: utf-8 -*-
"""P137. ¿Cuánta fuerza pierden los músculos mientras el alumno se esfuerza, y por qué?

El cuerpo simulado resta fuerza a los músculos por tres motivos: el cansancio de cada uno, la falta de oxígeno y la falta de azúcar.  En P135, con
los pesos del cuello puestos a mano y quietos, la orden que llega a la física cae de 0,86 a 0,23 en veinte segundos.  Aquí se apunta, en una lección:

    orden        la fuerza que manda el cerebro, antes de lo que resta el cuerpo
    llega        lo que queda de ella
    oxigeno, co2, ventilacion, gasto     lo que respira y lo que consume (1 = en reposo)

    CEREBRO_GUIA=... python p137_aliento.py PLANTILLA [lecciones=cabeza,agarrar] [seg=30] [alfa=0|1] [pares=0.2:0.35] [cambia=via*:0.5] [salida=NOMBRE]

`alfa`: 1, el maestro ayuda del todo.  `pares`: las fibras paralelas de las microzonas del cuello, flexor:extensor, puestas a mano.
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
    from p130_tensar import cambiar, fibras
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    al, r, filas = Cerebro(cu), c.red, []
    if op.get('cambia'):
        cambiar(c, op['cambia'])
    if op.get('pares'):
        c.al_dia('syn_w')
        for f, m in zip(op['pares'].split(':'), ('cuello_flexor', 'cuello_extensor')):
            for k, tope in fibras(c, m):
                r.syn_w[k] = np.float32(float(f) * tope)
        c.a_la_tarjeta('syn_w')
    for leccion in op.get('lecciones', 'cabeza').split(','):
        x = []

        def apunta(m, le, accion, alfa):
            me = cu.medio
            orden = np.concatenate([cu.musculos.fuerza[cu.musculos.cuerpo[h]] for h in 'ID'])
            cap = me.capacidad()
            cap = np.concatenate([cap[h] for h in 'ID'])
            cansa = np.concatenate([1.0 - 0.6 * me.fatiga[h] for h in 'ID'])
            fuerte = orden > 0.1
            x.append([orden.mean(), orden[fuerte].mean() if fuerte.any() else 0.0, cap.mean(), cansa[fuerte].mean() if fuerte.any() else 1.0,
                      me.o2, me.co2, me.ventilacion, me.metabolismo, me.glucosa])
        al.empezar()
        with al.sin_aprender():
            res = vivir(leccion, al, float(op.get('alfa', 0)), 101, None, segundos=float(op.get('seg', 30)), apuntes=apunta)
        x = np.array(x)
        print(f'\n{leccion} (nota {res["nota"]:.2f})\n   segundo   orden   músculos en uso   fuerza que queda   por cansancio   oxígeno   co2   ventilación   gasto   azúcar', flush=True)
        for i in range(0, len(x) - 49, 150):
            v = x[i:i + 50].mean(0)
            filas.append(dict(leccion=leccion, segundo=i // 50, **{k: round(float(q), 3) for k, q in zip(
                ('orden', 'en_uso', 'queda', 'queda_por_cansancio', 'oxigeno', 'co2', 'ventilacion', 'gasto', 'azucar'), v)}))
            print(f'   {i // 50:7d} {v[0]:7.3f} {v[1]:17.2f} {v[2]:18.2f} {v[3]:15.2f} {v[4]:9.2f} {v[5]:5.2f} {v[6]:13.2f} {v[7]:7.1f} {v[8]:8.2f}', flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p137_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
