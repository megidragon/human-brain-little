# -*- coding: utf-8 -*-
"""P139. ¿Qué hace un cerebro en cada objetivo de la escalera, antes de practicarlo?

Un examen corto de cada uno, sin que aprenda y sin nadie que lo lleve, y al lado lo que saca un cuerpo que no hace nada.  Sirve para dos cosas: ver
que un recién nacido no sabe de más, y elegir por dónde seguir: donde ya hace algo hay de dónde aprender.

    CEREBRO_GUIA=... python p139_recien_nacido.py PLANTILLA_O_ALUMNO [objetivos=agarrar,pasos,…] [seg=30] [semilla=101] [salida=NOMBRE]
"""
import json
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))


def main():
    carpeta, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro, Relajado
    from entrenamiento.fisica.escalera import Escalera
    from entrenamiento.fisica.examen import vivir
    e, semilla, filas = Escalera({}), int(op.get('semilla', 101)), []
    nombres = op['objetivos'].split(',') if op.get('objetivos') else [o.nombre for o in e.todos]
    c = cerebro_adulto(carpeta=carpeta, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    cu.medio.K = 1.0
    al = Cerebro(cu)
    for n in nombres:
        o, t0 = e[n], time.time()
        al.empezar()
        with al.sin_aprender():
            r = vivir(o.leccion, al, 0.0, semilla, o.dificultad, segundos=float(op.get('seg', 30)))
        nadie = vivir(o.leccion, Relajado(), 0.0, semilla, o.dificultad, segundos=float(op.get('seg', 30)))
        filas.append(dict(objetivo=n, aprobado=o.aprobado, nadie=nadie['nota'], **r))
        print(f'{n:<14} saca {r["nota"]:.2f}, sin hacer nada {nadie["nota"]:.2f}, se aprueba con {o.aprobado:.2f}   ' +
              '  '.join(f'{k}={v}' for k, v in r.items() if k != 'nota') + f'   ({time.time() - t0:.0f} s)', flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p139_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
