# -*- coding: utf-8 -*-
"""Los reflejos de retirada y de deglución en un cerebro guardado: tasas de la cadena en reposo y con el estímulo.

    python p35_reflejos.py CARPETA_DEL_ESTADO [gpu|cpu]"""
import os
import sys

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, RAIZ)
from cerebro.interfaz import Cuerpo                           # noqa: E402
from cerebro.interfaz.__main__ import cerebro_adulto          # noqa: E402

DT = 50.0


def main():
    c = cerebro_adulto(carpeta=sys.argv[1], dispositivo=sys.argv[2] if len(sys.argv) > 2 else 'gpu', verbose=False, hilos=4)
    r = c.red
    cu = Cuerpo(c, dt_ms=DT, fisiologia=False, deglucion='voluntaria')
    pobs = ['ent.dolor.D.cuerpo', 'med.asta.D.flexora', 'med.asta.D.inhibidora', 'sal.medular.D.motoneuronas',
            'ent.gusto.D.ganglios', 'bul.nts.D.gustativo', 'bul.deglucion.D.glu', 'bul.deglucion.D.inh',
            'pon.trigemino.D.principal', 'sal.faringe.D.ambiguo']
    pobs += [p for p in ('med.premotora.D.glu', 'med.ia.D.GABA') if p in r.idx]
    G = {}
    for p in pobs:
        a, b = r.rango(p)
        G[p] = np.arange(a, b)
    for seg in ('hombro', 'codo', 'muneca'):
        for m in ('flexor', 'extensor'):
            a, b = r.rango('sal.medular.D.motoneuronas', f'{seg}_{m}')
            G[f'moto {seg}_{m}'] = np.arange(a, b)
    todo = np.concatenate(list(G.values()))
    c.vigilar(np.unique(todo))

    def tramo(seg, obs=None, boca=None):
        c0 = {k: c.cuentas(v).sum() for k, v in G.items()}
        mus = []
        for _ in range(int(seg * 1000 / DT)):
            if boca is not None and cu.boca.contenido is None:
                cu.boca.contenido, cu.boca._en_boca = dict(sabores=boca, nutrientes=1.0, agua=0.0, volumen=0.1), 0.0
            a = cu.paso(obs)
            mus.append(np.mean([a['musculos'][f'{s}_flexor_D'] for s in ('hombro', 'codo', 'muneca')]))
        cu.boca.contenido = None
        return {k: float(c.cuentas(v).sum() - c0[k]) / (v.size * seg) for k, v in G.items()}, float(np.mean(mus))

    tramo(2.0)
    rep, m0 = tramo(3.0)
    dol, m1 = tramo(3.0, {'dolor': [{'parte': 'mano', 'lado': 'D', 'intensidad': 1.0, 'radio': 1.0}]})
    tramo(2.0)
    dul, _ = tramo(3.0, boca={'dulce': 0.9})
    tramo(2.0)
    ama, _ = tramo(3.0, boca={'amargo': 0.9})
    print(f'flexores del brazo derecho: reposo {m0:.3f}, con dolor {m1:.3f}')
    print(f"{'':28s} {'n':>5s} {'reposo':>8s} {'dolor':>8s} {'dulce':>8s} {'amargo':>8s}   (Hz)")
    for k, v in G.items():
        print(f'{k:28s} {v.size:5d} {rep[k]:8.2f} {dol[k]:8.2f} {dul[k]:8.2f} {ama[k]:8.2f}')
    c.al_dia('esc')
    for p in ('med.asta.D.flexora', 'bul.deglucion.D.glu', 'sal.medular.D.motoneuronas', 'bul.nts.D.gustativo'):
        print(f'  escalado de {p}: {float(np.mean(r.esc[G[p]])):.2f}')


if __name__ == '__main__':
    main()
