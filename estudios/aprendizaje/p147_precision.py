# -*- coding: utf-8 -*-
"""P147. ¿Con cuánta precisión hay que mandar para tenerse de pie?

Sin cerebro.  Un cuerpo con órdenes constantes que sirven (las de P141), cada una multiplicada por un factor al azar que no cambia en toda la prueba:
exp(aparta x normal).  Con `freno=1` el andador no rueda.

    python p147_precision.py [aparta=0,0.15,0.3,0.5] [freno=0] [n=18] [seg=20] [c=0.2] [mas=0.3] [procesos=3]
"""
import copy
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)


def prueba(caso):
    from entrenamiento.fisica.examen import LECCIONES, cuerpo_de, vivir
    from p141_de_pie import Reflejos
    aparta, k, freno, seg, c, mas = caso
    rng, por = np.random.default_rng(1000 + k), {}

    class Impreciso(Reflejos):
        def paso(self, obs, m, le):
            accion = copy.deepcopy(super().paso(obs, m, le))
            for nombre, orden in accion['articulaciones'].items():
                if nombre.rsplit('_', 1)[0] in self.PIERNA + self.TRONCO:
                    for lado in ('flexor', 'extensor'):
                        if (nombre, lado) not in por:
                            por[nombre, lado] = float(np.exp(aparta * rng.standard_normal()))
                        orden[lado] = min(1.0, orden[lado] * por[nombre, lado])
            return accion
    alumno = Impreciso(cuerpo_de(LECCIONES['de_pie'].escena), K=0.0, c=c, mas=mas)
    return vivir('de_pie', alumno, 0.0, 101, dict(freno=freno), segundos=seg)['nota']


def main():
    op = dict(a.split('=', 1) for a in sys.argv[1:])
    n, freno, resto = int(op.get('n', 18)), float(op.get('freno', 0)), (float(op.get('seg', 20)), float(op.get('c', 0.2)), float(op.get('mas', 0.3)))
    with ProcessPoolExecutor(int(op.get('procesos', 3))) as ex:
        for aparta in map(float, op.get('aparta', '0,0.15,0.3,0.5').split(',')):
            r = np.array(list(ex.map(prueba, [(aparta, k, freno, *resto) for k in range(n)])))
            print(f'andador {"sujeto" if freno >= 1 else "con ruedas"}, órdenes que se apartan un {100 * aparta:.0f} %: nota media {r.mean():.2f}, aprueba {np.mean(r >= 0.8):.2f}', flush=True)


if __name__ == '__main__':
    main()
