# -*- coding: utf-8 -*-
"""P132. ¿Se acostumbra la oliva al error?  Y si se acostumbra, ¿qué queda escrito de una corrección constante?

La oliva de cada microzona avisa de lo que le falta a su músculo, y la regla con signo escribe en las fibras paralelas la diferencia entre
esa descarga y la de la oliva del músculo contrario.  En el adulto las Purkinje, el núcleo y el núcleo rojo de las microzonas no tienen
homeostasis («sin ella, lo aprendido se queda»: genoma/aprendizaje.py), pero la oliva sí: lleva su umbral hacia 1 Hz de media.

Aquí no hay cerebro: solo las neuronas de las dos olivas de un músculo y su contrario, con la ecuación, el ruido y la homeostasis del motor.
A una le llegan tirones del maestro como los de la práctica (`tira` s de cada `cada` s) durante tres minutos, y luego ninguno en otros tres.

    escrito    la suma de (propia - contraria) desde que empezó el error: lo que la regla deja en una fibra que está siempre activa, que
               es lo que hace falta para sostener un peso constante

    python p132_oliva.py [tira=0.5] [cada=2.0] [ib=40]        unos segundos, con un hilo
"""
import json
import os
import sys

import numpy as np
from numba import njit

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..'))
from cerebro.genoma.base import TIPOS                               # noqa: E402
from cerebro.nucleo import DEC_A, DEC_N, TAU_N                      # noqa: E402
from cerebro.red import AJUSTE, RUIDO_P, RUIDO_W                    # noqa: E402

N, REPOSO, ERROR, DESPUES, VENTANA = 256, 180, 180, 180, 10         # neuronas; segundos de cada parte; segundos por ventana
ERR, SINAPSIS, RUIDO_F = 0.15, 4, 0.5                               # peso y número de las fibras del tendón; ruido de fondo del adulto


@njit(cache=False)
def vivir(segundos, tira, cada, ib_hz, homeo, ibias, estado, a, b, c, d, kn, pr, wr, w, dec_a, dec_n, objetivo, eta, semilla):
    """Deja en `cuenta` las espigas de cada neurona en cada ventana de un segundo."""
    np.random.seed(semilla)
    n = ibias.shape[0]
    cuenta = np.zeros((segundos, n))
    v, u, ga, gn, tasa = estado
    previa = np.zeros(n)
    acum = np.zeros(n)
    for t in range(segundos * 1000):
        llega = SINAPSIS * ib_hz * 0.001 if tira > 0 and (t * 0.001) % cada < tira else 0.0
        for i in range(n):
            g = ga[i]
            if np.random.random() < pr:
                g += wr
            if llega > 0.0 and np.random.random() < llega:
                g += w
            gn[i] = gn[i] * dec_n + kn * g
            x = max((v[i] + 80.0) / 60.0, 0.0)
            gt = 0.5 * (g + gn[i] * x * x / (1.0 + x * x))
            vv = v[i]
            for _ in range(2):
                if vv < 30.0:
                    vv = (vv + 0.5 * (0.04 * vv * vv + 5.0 * vv + 140.0 - u[i] + ibias[i])) / (1.0 + gt)
            vv = max(vv, -100.0)
            u[i] += a * (b * vv - u[i])
            if vv >= 30.0:
                vv = c
                u[i] += d
                acum[i] += 1.0
                cuenta[t // 1000, i] += 1.0
            v[i] = vv
            ga[i] = g * dec_a
        if homeo > 0.0 and (t + 1) % 250 == 0:
            for i in range(n):
                tasa[i] += 0.3 * ((acum[i] - previa[i]) * 4.0 - tasa[i])
                previa[i] = acum[i]
                ibias[i] += homeo * eta * max((objetivo - tasa[i]) / objetivo, -1.5)
    return cuenta


def main():
    op = dict(tira=0.5, cada=2.0, ib=40.0)
    op.update((k, float(x)) for k, x in (a.split('=') for a in sys.argv[1:]))
    T = TIPOS['IO']
    a, b, c, d = T.abcd
    comun = dict(a=a, b=b, c=c, d=d, kn=T.nmda / TAU_N, pr=RUIDO_P, wr=RUIDO_W * T.ruido * RUIDO_F, w=ERR * AJUSTE['g_exc'], dec_a=DEC_A, dec_n=DEC_N,
                 objetivo=T.tasa, eta=0.02)

    def nueva():
        return np.full(N, T.sesgo), (np.full(N, -65.0), np.full(N, b * -65.0), np.zeros(N), np.zeros(N), np.full(N, T.tasa))
    res = {}
    for nombre, homeo in (('con homeostasis', 1.0), ('sin homeostasis', 0.0)):
        olivas = []
        for k, tira in enumerate((op['tira'], 0.0)):                # la propia, con el error, y la del músculo contrario
            ibias, estado = nueva()
            vivir(REPOSO, 0.0, 1.0, 0.0, 5.0, ibias, estado, semilla=1 + k, **comun)          # el desarrollo la deja en su tasa
            antes = ibias.mean()
            h = [vivir(REPOSO // 3, 0.0, 1.0, 0.0, homeo, ibias, estado, semilla=11 + k, **comun),
                 vivir(ERROR, tira, op['cada'], op['ib'], homeo, ibias, estado, semilla=21 + k, **comun)]
            en_error = ibias.mean()
            h.append(vivir(DESPUES, 0.0, 1.0, 0.0, homeo, ibias, estado, semilla=31 + k, **comun))
            olivas.append(np.concatenate(h).mean(1))
            if not k:
                print(f'{nombre}: umbral de la oliva (corriente propia) {antes:.2f} antes, {en_error:.2f} al acabar los errores, {ibias.mean():.2f} al final')
        propia, contra = (o.reshape(-1, VENTANA).mean(1) for o in olivas)
        ini = REPOSO // 3 // VENTANA
        fondo = (propia - contra)[:ini].mean()
        escrito = np.cumsum(propia - contra - fondo) * VENTANA
        escrito -= escrito[ini - 1]
        fin = ini + ERROR // VENTANA
        print('   segundos desde que empieza el error      ' + ' '.join(f'{(i - ini) * VENTANA:6d}' for i in range(ini - 2, len(propia), 3)))
        for q, x in (('oliva propia (Hz)', propia), ('oliva contraria (Hz)', contra), ('escrito (espigas)', escrito)):
            print(f'   {q:<40s} ' + ' '.join(f'{v:6.2f}' if 'Hz' in q else f'{v:6.0f}' for v in x[ini - 2::3]))
        print(f'   al acabar los errores hay escritas {escrito[fin - 1]:.0f} espigas de más; tres minutos después, {escrito[-1]:.0f}\n')
        res[nombre] = dict(propia=[round(float(v), 3) for v in propia], contraria=[round(float(v), 3) for v in contra], escrito=[round(float(v), 1) for v in escrito])
    with open(os.path.join(AQUI, 'datos', 'p132_oliva.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(opciones=op, ventana_s=VENTANA, error_desde_s=REPOSO // 3, error_hasta_s=REPOSO // 3 + ERROR, **res), f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
