# -*- coding: utf-8 -*-
"""
¿Puede el cuerpo llegar con sus músculos a las posturas que pide el maestro?

En cada lección, con el maestro llevando el cuerpo, se apunta en cada tic lo que pide a cada articulación y la postura
de reposo del esqueleto.  El esqueleto queda en q = q0 + G·par / (1 + C·rigidez): lo más lejos que llega un músculo
solo, con toda su fuerza F, es G·F / (1 + C·F) si la rigidez cuenta toda la fuerza, y G·F si cuenta solo la
cocontracción.  Se da, por articulación, lo máximo que pide el maestro y la fuerza que haría falta de cada modo.

    ESCALA=0.01 DISPOSITIVO=cpu python p86_alcance.py [lecciones=...]
"""
import sys

import numpy as np

from p38_imitacion import preparar

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)


def main():
    from cerebro.interfaz.cuerpo import SEGMENTOS
    from entrenamiento.lecciones import LECCIONES
    cu, s = preparar('')
    G, C = cu.esqueleto.GANANCIA, cu.esqueleto.C_RIGIDEZ
    nombres = op.get('lecciones', 'mirar,comer,andar,ir_a_comida,buscar,volver_a_casa,descansar,dormir').split(',')
    print(f'G = {G}, C = {C}.  Fuerza necesaria: «suma» con la rigidez de ahora, «cocon.» si solo contara la cocontracción')
    for nombre in nombres:
        pide = []
        lec = LECCIONES[nombre](s.m, np.random.default_rng(1000))
        orig = lec.tic

        def tic(accion, andado, orig=orig):
            orig(accion, andado)
            q0 = cu.esqueleto.reposo(cu.postura)
            pide.append(s._g_q - q0[None, :])
        lec.tic = tic
        s.episodio(lec, 1.0, entrenar=False)
        P = np.array(pide)                                   # tics x lados x segmentos
        if not np.isfinite(P).any():
            print(f'== {nombre}: el maestro no guía articulaciones'); continue
        d = np.nanmax(np.abs(np.where(np.isfinite(P), P, 0.0)), axis=(0, 1))
        m = np.nanmean(np.abs(np.where(np.isfinite(P), P, np.nan)), axis=(0, 1))
        print(f'== {nombre} ({len(P)} tics, postura al acabar: {cu.postura})')
        for k, seg in enumerate(SEGMENTOS):
            if d[k] < 0.02:
                continue
            fs = d[k] / (G - C * d[k]) if G - C * d[k] > 0 else float('inf')
            fc = d[k] / G
            print(f'   {seg:10s} pide hasta {d[k]:.2f} del reposo (media {m[k]:.2f})   fuerza: suma {fs:5.2f}   cocon. {fc:5.2f}'
                  + ('   << no llega' if fs > 0.8 else ''))


if __name__ == '__main__':
    main()
