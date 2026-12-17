# -*- coding: utf-8 -*-
"""p50: ¿distingue la guía la fuerza propia de la carga ajena?

La oliva de las microzonas debe responder a la carga que pone el maestro, no a la fuerza que hace el propio
cerebro (Gellman, Gibson y Houk 1985).  Fase 1, sin carga: tasa de la oliva de un músculo según la fuerza
propia de su antagonista.  Fase 2: pulsos de carga externa de 1 s sobre una articulación al azar.

    PLANTILLA=carpeta [CEREBRO_GUIA=...] python p50_propia.py [segundos=40]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p42_general as B                                                                    # noqa: E402
from cerebro.genoma.salidas import SEGMENTOS                                               # noqa: E402

LADOS = ('I', 'D')


def main(op):
    from cerebro.interfaz.__main__ import cerebro_adulto
    from cerebro.sueno import PRESION_TONICA
    from entrenamiento.__main__ import _cuerpo
    c = cerebro_adulto(carpeta=os.environ['PLANTILLA'], dispositivo=B.DISPOSITIVO, hilos=6)
    cu = _cuerpo(c)
    c.sueno.fija = PRESION_TONICA
    r = c.red
    seg = int(op.get('segundos', 40))
    gris = {'vista': B.vista(B.GRIS)}
    rng = np.random.default_rng(3)
    tramos = {}
    for lado in LADOS:
        nom = f'bul.oliva.{lado}.zonas'
        i = int(c.ids(nom)[0])
        tramos[lado] = [(int(r.pop_ini[i]) + a, int(r.pop_ini[i]) + b) for _, a, b in r.grupos[nom]]
    otras = {n: c.ids(n) for n in ('med.ia.*.GABA', 'med.premotora.*.glu', 'bul.oliva.*.zonas', 'sal.medular.*.motoneuronas')}

    def cuenta():
        c.al_dia('cuenta')
        return np.asarray(r.cuenta, np.float64).copy()

    def tasas(d, dt):
        return np.array([[d[a:b].mean() / dt if b > a else 0.0 for a, b in tramos[lado]] for lado in LADOS])

    for _ in range(100):
        cu.paso(gris)
    X, Y, C = [], [], []
    ini = cuenta()
    k0 = ini
    f = np.zeros((2, 20))
    for t in range(2 * seg * 20):
        obs = dict(gris)
        carga = np.zeros((2, 20))
        if t >= seg * 20 and t % 40 < 20:
            if t % 40 == 0:
                pulso = (int(rng.integers(2)), int(rng.integers(len(SEGMENTOS))), 1 if rng.random() < 0.5 else -1)
            l, s_, sg = pulso
            obs['articulaciones'] = {f'{SEGMENTOS[s_]}_{LADOS[l]}': {'carga': 0.8 * sg}}
            carga[l, 2 * s_ + (0 if sg > 0 else 1)] = 0.8 / 0.6
        cu.paso(obs)
        f += np.array([cu.musculos.fuerza[cu.musculos.cuerpo[lado]] for lado in LADOS]) / 0.6 / 5
        if t % 5 == 4:
            k1 = cuenta()
            X.append(f.copy()); Y.append(tasas(k1 - k0, 0.25)); C.append(carga)
            k0, f = k1, np.zeros((2, 20))
    fin = cuenta()
    X, Y, C = np.array(X), np.array(Y), np.array(C)
    # la oliva {c} del grupo j (ORDEN: flexores, luego extensores) recibe el tendón {h} del antagonista de j
    m = np.arange(20)
    jB = (m // 2) + 10 * (1 - m % 2)                 # grupo de la oliva que oye al músculo m
    Yb = Y[:, ::-1, :][:, :, jB]                     # [t, lado del tendón, músculo]: su oliva
    n1 = seg * 4
    x1, y1 = X[:n1].ravel(), Yb[:n1].ravel()
    print(f'tasas medias (Hz): ' + '  '.join(f'{n.split(".")[1]} {((fin - ini)[np.concatenate([np.arange(r.pop_ini[i], r.pop_ini[i] + r.pop_n[i]) for i in ids])]).mean() / (2 * seg):.2f}' for n, ids in otras.items()))
    print(f'FASE 1, sin carga: oliva del músculo según su fuerza propia')
    for a, b in ((0, 0.05), (0.05, 0.3), (0.3, 0.6), (0.6, 9)):
        q = (x1 >= a) & (x1 < b)
        print(f'    fuerza {a:.2f}-{b:.2f}: {y1[q].mean() if q.any() else float("nan"):6.2f} Hz   ({100 * q.mean():.1f} % del tiempo)')
    pend = np.polyfit(x1, y1, 1)[0]
    x2, y2, c2 = X[n1:].ravel(), Yb[n1:].ravel(), C[n1:].ravel()
    con, sin = c2 > 0, c2 == 0
    print(f'FASE 2, pulsos de carga externa de 1 s (carga 1,33 en unidades del tendón):')
    print(f'    oliva del músculo cargado {y2[con].mean():6.2f} Hz   sin carga {y2[sin].mean():6.2f} Hz   fuerza propia del cargado {x2[con].mean():.3f} (sin carga {x2[sin].mean():.3f})')
    g_carga = (y2[con].mean() - y2[sin].mean()) / 1.333
    print(f'RESUMEN: Hz de la oliva por unidad de fuerza propia {pend:+.2f};  por unidad de carga ajena {g_carga:+.2f};  cociente ajena/propia {g_carga / pend if abs(pend) > 1e-6 else float("inf"):.2f}')


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a))
