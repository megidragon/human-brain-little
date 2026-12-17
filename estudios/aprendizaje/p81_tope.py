# -*- coding: utf-8 -*-
"""
¿Qué frena al brazo cuando la corteza ya manda al máximo?

Con el cuerpo suelto y sin aprender, en la lección `comer`, se pone a mano la consigna de la salida de M1 del brazo
derecho (flexores 4, extensores 0,25) y se apunta, tic a tic, la cadena entera del hombro y del codo: salida de M1 de
cada mapa, premotoras, motoneuronas, umbral de reclutamiento, fuerza, capacidad (fatiga), par, rigidez y ángulo.

    ESCALA=0.1 DISPOSITIVO=gpu python p81_tope.py [cons=4] [ext=0.25]
"""
import sys
import time

import numpy as np

from p38_imitacion import grupos, preparar

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
CONS, EXT = float(op.get('cons', 4.0)), float(op.get('ext', 0.25))
SEGS = ('hombro', 'codo')


def main():
    from cerebro.genoma.salidas import SEGMENTOS
    from entrenamiento.lecciones import LECCIONES
    cu, s = preparar(op.get('alumno', ''))
    c, r = cu.c, cu.c.red
    G = grupos(r)
    claves = ([f'et_flex_{x}_I' for x in SEGS] + [f'et_ext_{x}_I' for x in SEGS]
              + [f'pm_{x}_{m}_D' for x in SEGS for m in ('flexor', 'extensor')]
              + [f'moto_{x}_{m}_D' for x in SEGS for m in ('flexor', 'extensor')])
    claves = [k for k in claves if k in G]
    todo = np.concatenate([G[k] for k in claves])
    cortes = np.concatenate([[0], np.cumsum([G[k].size for k in claves])[:-1]])
    tam = np.array([G[k].size for k in claves])
    c.vigilar(todo)
    mu = cu.musculos
    BRAZO = ('hombro', 'codo', 'muneca', 'dedos_mano')
    planes = [('sin tocar', {}),
              (f'flexores {CONS:g}, extensores {EXT:g}', {**{f'et_flex_{x}_I': CONS for x in BRAZO}, **{f'et_ext_{x}_I': EXT for x in BRAZO}}),
              (f'flexores {EXT:g}, extensores {CONS:g}', {**{f'et_flex_{x}_I': EXT for x in BRAZO}, **{f'et_ext_{x}_I': CONS for x in BRAZO}})]
    if op.get('solo'):
        planes = [planes[int(op['solo'])]]
    for etiqueta, patron in planes:
        cons = c.consigna
        for h in 'ID':
            a, b = r.rango(f'ctx.m1.{h}.L5_ET')
            cons[a:b] = 1.0
        for k, v in patron.items():
            cons[G[k]] = v
        if c.gpu is not None:
            c.gpu.subir_consigna(cons)
        filas, cuentas = [], []
        t0 = time.time()
        for ep in range(3):
            lec = LECCIONES['comer'](s.m, np.random.default_rng(1000 + ep % 2))
            orig = lec.tic

            def tic(accion, andado, orig=orig):
                orig(accion, andado)
                cap = cu.medio.capacidad() if getattr(cu, 'medio', None) is not None else None
                fila = []
                for x in SEGS:
                    kf, ke = mu.idx[f'{x}_flexor_D'], mu.idx[f'{x}_extensor_D']
                    si = SEGMENTOS.index(x)
                    art = accion['articulaciones'][f'{x}_D']
                    fila += [mu.hz[kf], mu.hz[ke], mu.umbral[kf], mu.umbral[ke], mu.fuerza[kf], mu.fuerza[ke],
                             1.0 if cap is None else cap['D'][2 * si], 1.0 if cap is None else cap['D'][2 * si + 1],
                             art['par'], art['rigidez'], s.qc[1, si], s._g_q[1, si]]
                filas.append(fila)
                cuentas.append(np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes))
            lec.tic = tic
            x = s.episodio(lec, 0.0, entrenar=False)
        F = np.array(filas)[-1200:]                 # el último episodio (60 s)
        C = np.array(cuentas)[-1200:]
        hz = (C[-1] - C[0]) / tam / ((len(C) - 1) * 0.05)        # las cuentas son acumuladas
        print(f"\n== {etiqueta}  (acierto {x['acierto']:.4f}; {time.time() - t0:.0f} s)", flush=True)
        print('   ' + '  '.join(f'{k} {v:.1f}' for k, v in zip(claves, hz)))
        c.al_dia('esc', 'ibias')
        cons2 = c.consigna
        for k in claves[:4]:
            print(f'   {k}: consigna leída {float(cons2[G[k]].mean()):.2f}  esc {float(r.esc[G[k]].mean()):.2f}  ibias {float(r.ibias[G[k]].mean()):.2f}')
        nombres = ('moto_flex Hz', 'moto_ext Hz', 'umbral_flex', 'umbral_ext', 'fuerza_flex', 'fuerza_ext', 'cap_flex', 'cap_ext',
                   'par', 'rigidez', 'ángulo', 'maestro')
        for j, seg in enumerate(SEGS):
            m = np.nanmean(F[:, 12 * j:12 * j + 12], axis=0)
            p90 = np.nanpercentile(F[:, 12 * j:12 * j + 12], 90, axis=0)
            print(f'   {seg}: ' + '  '.join(f'{n} {v:.3f}' for n, v in zip(nombres, m)))
            print(f'      p90: fuerza_flex {p90[4]:.3f}  fuerza_ext {p90[5]:.3f}  par {p90[8]:.3f}  ángulo {p90[10]:.3f}')


if __name__ == '__main__':
    main()
