# -*- coding: utf-8 -*-
"""P141. ¿Se puede estar de pie solo con reflejos?

P138: con órdenes constantes en las piernas, ningún reparto se tiene de pie.  Aquí no hay cerebro: cada músculo de la cadera, la rodilla y el tobillo
lleva una tensión fija y un reflejo de estiramiento como el que ya tienen el cuello y el tronco (genoma/aprendizaje.py, «mio»):

    orden = tensión + K · lo que está estirado + D · lo deprisa que se estira        con `retraso` ms de tardanza y un filtro de `tau` ms

Lo estirado se mide como en el cerebro: de -1 (todo extendido) a +1 (todo doblado), y 0 es la postura media, que en las piernas es algo agachada.

    python p141_de_pie.py [K=0,0.5,1,2] [c=0.1,0.3] [mas=0,0.2] [leccion=de_pie] [procesos=3] [salida=NOMBRE]

`c`: la tensión de los dos músculos de cada articulación.  `mas`: lo que se le suma al extensor, que es el que carga con el peso.
"""
import copy
import itertools
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
SITUACIONES = (101, 102)


class Reflejos:
    """Las piernas y el tronco, con tensión fija y reflejo."""
    nombre = 'reflejos'
    PIERNA, TRONCO = ('cadera', 'rodilla', 'tobillo'), ('tronco',)

    def __init__(self, cuerpo, K=1.0, c=0.1, mas=0.0, D=0.15, retraso=20, tau=80.0, Kt=1.5, ct=0.4):
        self.c, self.K, self.t, self.mas, self.D, self.Kt, self.ct = cuerpo, K, c, mas, D, Kt, ct
        self.n, self.tau, self.ordenes = max(0, round(retraso / 20)), tau, []

    def paso(self, obs, m, leccion):
        from entrenamiento.fisica.escena import RELAJADO
        if m.empieza:
            self.cola, self.x = [], {}
        self.cola.append({k: (v['angulo'], v['velocidad']) for k, v in obs['articulaciones'].items()})
        self.cola = self.cola[-(self.n + 1):]
        siente, a = self.cola[0], copy.deepcopy(RELAJADO)
        for nombre, orden in a['articulaciones'].items():
            s = nombre.rsplit('_', 1)[0]
            if s not in self.PIERNA + self.TRONCO:
                continue
            K, c, mas = (self.Kt, self.ct, 0.0) if s in self.TRONCO else (self.K, self.t, self.mas)
            q, w = siente[nombre]
            for k, signo, base in (('flexor', -1.0, c), ('extensor', 1.0, c + mas)):
                quiere = min(1.0, max(0.0, base + K * signo * (q + self.D * w)))
                x = self.x.get((nombre, k), 0.0)
                x += (quiere - x) * (1.0 - np.exp(-1000.0 * m.dt / self.tau))
                self.x[nombre, k] = orden[k] = float(x)
        self.ordenes.append([np.mean([self.x[f'{s}_{h}', k] for h in 'ID']) for s in self.PIERNA for k in ('flexor', 'extensor')])
        return a


def prueba(caso):
    from entrenamiento.fisica.examen import LECCIONES, cuerpo_de, vivir
    leccion, kw = caso
    notas, ordenes = [], []
    for s in SITUACIONES:
        al = Reflejos(cuerpo_de(LECCIONES[leccion].escena), **kw)
        notas.append(vivir(leccion, al, 0.0, s)['nota'])
        ordenes.append(np.mean(al.ordenes, 0))
    return dict(kw, leccion=leccion, nota=round(float(np.mean(notas)), 3), notas=notas, orden=[round(float(x), 2) for x in np.mean(ordenes, 0)])


def main():
    op = dict(a.split('=', 1) for a in sys.argv[1:])
    v = {k: [float(x) for x in op.get(k, d).split(',')] for k, d in (('K', '0,0.5,1,2'), ('c', '0.1,0.3'), ('mas', '0,0.2'), ('D', '0.15'))}
    casos = [(op.get('leccion', 'de_pie'), dict(zip(v, x))) for x in itertools.product(*v.values())]
    filas = []
    with ProcessPoolExecutor(int(op.get('procesos', 3))) as ex:
        for r in ex.map(prueba, casos):
            filas.append(r)
            print('  '.join(f'{k}={x}' for k, x in r.items()), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p141_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
