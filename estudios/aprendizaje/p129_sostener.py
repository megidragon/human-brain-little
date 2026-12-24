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

`reflejo`: lo mismo con lo que tarda el reflejo de estiramiento en este cuerpo: una vuelta del simulador (20 ms) y el filtro de los músculos del
cerebro (80 ms), con la inclinación que sienten los husos del cuello.
`tronco`: ese mismo reflejo en los músculos del tronco, con la lección «tronco» (leccion=tronco), y `r` lo que les falta a los de delante.

    python p129_sostener.py tensar | corregir | reflejo | tronco | mapa [leccion=cabeza] [salida=NOMBRE]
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


class Tronco(Formula):
    """Lo mismo con el tronco: cada costado siente cuánto se estira y manda en sus dos músculos."""
    FLANCO = 0.72                                      # cuánto se estira un costado por cada grado de lado (cuerpo-humano/cuerpo.py).
                                                       # p129_tronco.json es de cuando era 0,35: la mitad de fuerza hacia los lados

    def paso(self, obs, m, leccion):
        from entrenamiento.fisica.escena import RELAJADO
        import copy
        if m.empieza:
            self.cola, self.x = [], np.zeros(4)
        ang = np.array([m.q['tronco'] + s * self.FLANCO * m.q['tronco_lado'] for s in (1, -1)])
        self.cola.append(ang)
        k = len(self.cola) - 1 - self.n
        ang = self.cola[k] if k >= 0 else np.zeros(2)
        v = (ang - self.cola[k - 1]) / m.dt if k >= 1 else np.zeros(2)
        u = self.u0 + self.K * ang + self.D * v
        quiere = np.clip(np.stack([self.c * self.r - u, self.c + u], 1).ravel(), 0.0, 1.0)      # flexor y extensor, el izquierdo y el derecho
        self.x += (quiere - self.x) * self.a
        self.ordenes.append(self.x.copy())
        a = copy.deepcopy(RELAJADO)
        for i, lado in enumerate('ID'):
            a['articulaciones'][f'tronco_{lado}'] = dict(flexor=float(self.x[2 * i]), extensor=float(self.x[2 * i + 1]))
        return a


def prueba(kw, leccion='cabeza', dificultad=None):
    from entrenamiento.fisica.examen import vivir
    notas, grados, orden = [], [], []
    for s in SITUACIONES:
        al = (Tronco if leccion == 'tronco' else Formula)(**kw)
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
    elif que == 'tronco':
        r = float(op.get('r', 1.73))
        casos = [dict(c=c, K=K, D=0.15 * K, retraso=20, tau=80.0, de='cuello', r=r) for c in (0.05, 0.2, 0.4, 0.57) for K in (0.0, 0.25, 0.5, 1.0)]
    elif que == 'reflejo':
        casos = [dict(c=c, K=K, D=d * K, retraso=20, tau=80.0, de='cuello') for c in (0.1, 0.3, 0.5) for K in (0.2, 0.5, 1.0) for d in (0.0, 0.1, 0.2, 0.3)]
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
