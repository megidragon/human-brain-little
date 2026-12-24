# -*- coding: utf-8 -*-
"""P135. ¿De dónde sale el temblor de la orden del cuello?

En P130, con las fibras paralelas de las dos microzonas del cuello puestas a mano, ningún par de pesos sostiene la cabeza, aunque de media tense los
dos músculos en la proporción que P129 da por buena: la orden sube y baja demasiado.  Aquí se graba, con los mismos pesos, en dos situaciones:

    suelto      la cabeza cae y se mueve, y lo que siente cambia lo que manda
    sujeto      el maestro la tiene quieta: si el temblor viene de sentir la cabeza moverse, desaparece

De cada una sale cuánto tiembla la orden de cada músculo, a qué ritmo, y si sube y baja con la cabeza.

    CEREBRO_GUIA=... python p135_temblor.py PLANTILLA [seg=20] [pares=0.3:0.33] [leccion=cabeza] [semilla=101] [salida=NOMBRE] [cambia=via*:0.5] [fresco=1]
"""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
DT = 0.02


def ritmo(x):
    """Desviación, tiempo en que la autocorrelación baja a la mitad (s) y reparto del temblor por frecuencias."""
    x = x - x.mean()
    if x.std() < 1e-6:
        return dict(de=0.0)
    ac = np.correlate(x, x, 'full')[x.size - 1:] / (x.var() * x.size)
    p = np.abs(np.fft.rfft(x * np.hanning(x.size))) ** 2
    f, tot = np.fft.rfftfreq(x.size, DT), p[1:].sum()
    return dict(de=round(float(x.std()), 3), mitad_s=round(float(np.argmax(ac < 0.5) * DT), 2),
                **{n: round(float(p[(f > a) & (f <= b)].sum() / tot), 2) for n, a, b in (('<0,5Hz', 0, 0.5), ('0,5-2Hz', 0.5, 2), ('2-5Hz', 2, 5), ('>5Hz', 5, 99))})


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    from p130_tensar import cambiar, fibras, refrescar
    seg, semilla, leccion = float(op.get('seg', 20)), int(op.get('semilla', 101)), op.get('leccion', 'cabeza')
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    al = Cerebro(Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo'))
    r, zonas, filas = c.red, [fibras(c, 'cuello_flexor'), fibras(c, 'cuello_extensor')], []
    if op.get('cambia'):
        cambiar(c, op['cambia'])
    for par in op.get('pares', '0.3:0.33').split(','):
        c.al_dia('syn_w')
        for f, z in zip(par.split(':'), zonas):
            for k, tope in z:
                r.syn_w[k] = np.float32(float(f) * tope)
        c.a_la_tarjeta('syn_w')
        for como in op.get('como', 'suelto,sujeto').split(','):
            x = []

            def apunta(m, le, accion, alfa):
                if op.get('fresco'):
                    refrescar(al.cu)
                if m.t > 3.0:
                    x.append([accion['articulaciones'][f'cuello_{h}'][k] for k in ('flexor', 'extensor') for h in 'ID'] + [m.medidas['cabeza']['adelante']])
            al.empezar()
            with al.sin_aprender():
                res = vivir(leccion, al, 1.0 if como == 'sujeto' else 0.0, semilla, None, segundos=seg, apuntes=apunta)
            x = np.array(x)
            fl, ex, cab = x[:, :2].mean(1), x[:, 2:4].mean(1), x[:, 4]
            fila = dict(pesos=par, como=como, nota=res['nota'], flexor=round(float(fl.mean()), 2), extensor=round(float(ex.mean()), 2), cabeza=round(float(cab.mean()), 1),
                        cabeza_de=round(float(cab.std()), 1), tiembla_flexor=ritmo(fl), tiembla_extensor=ritmo(ex),
                        entre_lados=round(float(np.corrcoef(x[:, 2], x[:, 3])[0, 1]), 2), entre_musculos=round(float(np.corrcoef(fl, ex)[0, 1]), 2),
                        con_la_cabeza={f'{k * DT:.2f}': round(float(np.corrcoef(cab[:cab.size - k], (fl - ex)[k:])[0, 1]), 2) for k in (0, 5, 10, 15, 25)} if cab.std() > 0.5 else None)
            filas.append(fila)
            for k, v in fila.items():
                print(f'   {k:18} {v}', flush=True)
            print(flush=True)
            if op.get('crudo'):
                np.save(os.path.join(op['crudo'], f'p135_{par.replace(":", "_")}_{como}.npy'), x)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p135_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
