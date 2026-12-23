# -*- coding: utf-8 -*-
"""P129. ¿Qué hace falta para sostener la cabeza?  Sin cerebro: solo el cuerpo, sus músculos y el examen de «cabeza».

Tras cinco minutos de práctica la cabeza queda derecha de media y aun así se cae hacia un lado y hacia el otro: el cerebro ha aprendido cuánta fuerza
hace falta, pero no a corregir.  Una cabeza es un péndulo boca abajo.  Hay dos maneras de que no se caiga:

  tensar      los músculos contrarios a la vez.  Un músculo tenso se resiste a que lo estiren, y lo hace sin esperar a ningún nervio
  corregir    según cuánto se inclina, y para eso cuenta lo que tarda la orden en llegar

Aquí se prueban las dos.  El alumno es una fórmula: a los dos músculos les manda la misma tensión `c`, más un reparto fijo `u0`, más una corrección que
sigue a la inclinación de la cabeza con `retraso` ms de tardanza:

    extensor = c + u0 + K·inclinación + D·velocidad        flexor = c·r - (u0 + K·inclinación + D·velocidad)

`r` compensa que el flexor es más débil.  La inclinación es la de la cabeza en el espacio (el oído interno) o la del cuello (los husos).

    python p129_sostener.py tensar | corregir | mapa [leccion=cabeza] [salida=NOMBRE]
"""
import itertools
import json
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
SITUACIONES = (101, 102)


class Formula:
    """Mueve solo el cuello.  Lo demás, flojo."""
    nombre = 'formula'

    def __init__(self, c=0.0, u0=0.0, K=0.0, D=0.0, retraso=0, de='cabeza', r=1.39, tau=30.0):
        self.c, self.u0, self.K, self.D, self.n, self.de, self.r = c, u0, K, D, max(0, round(retraso / 20)), de, r
        self.a = 1.0 - math.exp(-20.0 / tau) if tau else 1.0        # lo que tarda en tensarse un músculo
        self.cola, self.x, self.ordenes = [], np.zeros(2), []

    def paso(self, obs, m, leccion):
        from entrenamiento.fisica.escena import RELAJADO
        import copy
        if m.empieza:
            self.cola, self.x = [], np.zeros(2)
        th = math.radians(m.medidas['cabeza']['adelante']) if self.de == 'cabeza' else m.q['cuello']
        self.cola.append(th)
        k = len(self.cola) - 1 - self.n
        th = self.cola[k] if k >= 0 else 0.0
        v = (th - self.cola[k - 1]) / m.dt if k >= 1 else 0.0
        u = self.u0 + self.K * th + self.D * v
        quiere = np.clip([self.c * self.r - u, self.c + u], 0.0, 1.0)      # flexor, extensor
        self.x += (quiere - self.x) * self.a
        self.ordenes.append(self.x.copy())
        a = copy.deepcopy(RELAJADO)
        for lado in 'ID':
            a['articulaciones'][f'cuello_{lado}'] = dict(flexor=float(self.x[0]), extensor=float(self.x[1]))
        return a


def prueba(kw, leccion='cabeza', dificultad=None):
    from entrenamiento.fisica.examen import vivir
    notas, grados, orden = [], [], []
    for s in SITUACIONES:
        al = Formula(**kw)
        r = vivir(leccion, al, 0.0, s, dificultad)
        notas.append(r['nota'])
        grados.append(r.get('adelante_grados', float('nan')))
        orden.append(np.mean(al.ordenes, 0))
    return dict(kw, nota=round(float(np.mean(notas)), 3), grados=round(float(np.mean(grados)), 1), orden=[round(float(x), 3) for x in np.mean(orden, 0)])


def main():
    que, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    leccion = op.get('leccion', 'cabeza')
    if que == 'tensar':
        casos = [dict(c=c, u0=u0) for c in (0.0, 0.1, 0.2, 0.3, 0.45, 0.6, 0.7) for u0 in (-0.02, 0.0, 0.02, 0.04, 0.07)]
    elif que == 'corregir':
        casos = [dict(c=c, K=K, D=0.1 * K, retraso=d) for c in (0.05, 0.3) for K in (0.5, 1.0, 2.0) for d in (20, 60, 100, 200, 300)]
    else:
        casos = [dict(zip(('c', 'K', 'retraso', 'de'), x)) for x in itertools.product((0.1, 0.3, 0.6), (1.0,), (40, 200), ('cabeza', 'cuello'))]
    with ProcessPoolExecutor(int(op.get('procesos', 5))) as ex:
        filas = []
        for r in ex.map(prueba, casos, itertools.repeat(leccion)):
            filas.append(r)
            print('  '.join(f'{k}={v}' for k, v in r.items()), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p129_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
