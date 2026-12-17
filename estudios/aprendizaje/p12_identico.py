# -*- coding: utf-8 -*-
"""Huella de 40 s de red adulta con cuerpo (crecimiento, poda y plasticidad en marcha).

Sirve para comprobar que, con el interruptor de la memoria apagado, el núcleo hace lo mismo que antes
de tocarlo: la huella ha de ser idéntica.

    python p12_identico.py [segundos]
"""
import hashlib
import sys

import numpy as np

from comun import cerebro
from grabar import observacion, DT_MS


def main():
    seg = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0
    from cerebro.interfaz import Cuerpo
    c = cerebro(hilos=3)
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = 2.0
    c.sueno.fija = 0.0
    for k in range(int(seg * 1000 / DT_MS)):
        cu.paso(observacion(0.4 if k % 100 == 0 else 0.0, k * DT_MS / 1000.0))
    c.al_dia()
    r = c.red
    h = hashlib.sha1()
    for nom in ('syn_cnt', 'syn_tgt', 'syn_w', 'syn_e', 'v', 'esc', 'ibias', 'cuenta'):
        h.update(np.ascontiguousarray(getattr(r, nom)).tobytes())
    print('huella', h.hexdigest(), 'sinapsis', int(r.syn_cnt.sum()), 'espigas', int(r.cuenta.sum()))


if __name__ == '__main__':
    main()
