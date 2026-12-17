# -*- coding: utf-8 -*-
"""Ganancia de las vías sensoriales hasta la corteza, con estímulos dados al CUERPO (no a la red).

Cada estímulo se da 1 s sí y 1 s no, varias veces.  Por población de la vía: tasa sin y con el estímulo y qué fracción
de sus neuronas responde (z > 3 o z < -3 entre los tramos con y sin estímulo).  Dice en qué relevo se pierde la señal.

    PLANTILLA=carpeta [CEREBRO_GUIA=...] python p43_vias.py [ciclos=10] [plasticidad=0]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p42_general as B                                                                    # noqa: E402

ESTIMULOS = {
    'tono de 440 Hz a 75 dB': (lambda k: {'oido': B.tono(440, 75)},
                               ['ent.coclea', 'pon.coclear', 'pon.oliva_sup', 'mes.ci', 'tal.mgn', 'ctx.a1', 'ctx.stg', 'amg.bla']),
    'rejilla de contraste alto': (lambda k: {'vista': B.vista(B.rejilla(0.8 * (k // 20 % 4), fase=0.3 * k))},
                                  ['ent.retina', 'tal.lgn', 'mes.cs', 'ctx.v1', 'ctx.v2v3', 'ctx.v4', 'ctx.v5mt', 'tal.pulvinar']),
    'presión y vibración en la mano derecha': (lambda k: {'tacto': [{'parte': 'mano', 'lado': 'D', 'u': 0.5, 'v': 0.5, 'radio': 0.4,
                                                                    'presion': 0.6, 'vibracion': 0.5 * (k % 2)}]},
                                               ['ent.tacto', 'bul.cuneiforme', 'tal.vpl', 'ctx.s1', 'ctx.spl', 'ctx.m1']),
    'soplo en la córnea (los dos ojos)': (lambda k: {'dolor': [{'parte': 'V1_oftalmica', 'lado': l, 'intensidad': 0.6, 'u': 0.5, 'v': 0.25,
                                                                'radio': 0.25} for l in 'ID']} if k % 20 < 4 else {},
                                          ['ent.dolor', 'bul.trigemino', 'bul.oliva', 'cbl.VI', 'cbl.interpuesto', 'mes.rojo', 'sal.facial',
                                           'amg.cel']),
    'olor a vainilla': (lambda k: {'olfato': {'vainilla': 0.8}},
                        ['ent.olfato', 'olf.bulbo', 'olf.piriforme', 'amg.come', 'ctx.entorhinal', 'ctx.ofc', 'hip.dg', 'hip.ca3', 'hip.ca1']),
    'sabor dulce': (lambda k: {'gusto': {'dulce': 0.8}},
                    ['ent.gusto', 'bul.nts', 'pon.pb', 'tal.vpmpc', 'ctx.insula_ant', 'ctx.operculum', 'gb.vta', 'gb.accumbens']),
}


def main(op):
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.__main__ import _cuerpo
    plantilla = os.environ.get('PLANTILLA') or os.path.join(B.RAIZ, 'resultados', f'estado_adulto_{B.ESCALA:g}')
    c = cerebro_adulto(carpeta=plantilla, dispositivo=B.DISPOSITIVO, hilos=int(os.environ.get('HILOS', '6')))
    cu = _cuerpo(c)
    c.q.plast = float(op.get('plasticidad', 0.0))
    from cerebro.sueno import PRESION_TONICA
    c.sueno.fija = PRESION_TONICA                      # despierto toda la prueba
    r = c.red
    M = B.Monitor(c)
    N = M.N
    pop_de = np.asarray(r.pop_de[:N])
    ciclos = int(op.get('ciclos', 10))

    def cuenta():
        c.al_dia('cuenta')
        return np.asarray(r.cuenta, np.float64).copy()

    for _ in range(40):
        cu.paso({'vista': B.vista(B.GRIS)})
    solo = op.get('solo')
    for titulo, (fn, regs) in ESTIMULOS.items():
        if solo and solo not in titulo:
            continue
        on, off = np.zeros(N), np.zeros(N)
        pu = {True: [], False: []}
        k = 0
        for _ in range(ciclos):
            a = cuenta()
            for _ in range(20):
                o = {'vista': B.vista(B.GRIS)}
                o.update(fn(k))
                cu.paso(o)
                pu[True].append(np.asarray(c.q.puerta, float).copy())
                k += 1
            b = cuenta()
            for _ in range(20):
                cu.paso({'vista': B.vista(B.GRIS)})
                pu[False].append(np.asarray(c.q.puerta, float).copy())
            d = cuenta()
            on += b - a
            off += d - b
        T = float(ciclos)
        z = (on - off) / np.sqrt(on + off + 1.0)
        sube = on / np.maximum(off, 1.0)
        print(f'\n## {titulo}\n')
        a_, b_ = np.mean(pu[False], 0), np.mean(pu[True], 0)
        print(f'puerta de la STDP (acetilcolina y noradrenalina): sin estímulo media {a_.mean():.2f} (máx {a_.max():.2f}); '
              f'con estímulo media {b_.mean():.2f} (máx {b_.max():.2f}); máximo instantáneo {np.max(pu[True]):.2f}\n')
        print('| Población | Neuronas | Sin (Hz) | Con (Hz) | × | Suben (z>2,5) | Bajan (z<-2,5) | × del 10 % que más sube |')
        print('|---|---:|---:|---:|---:|---:|---:|---:|')
        for g in regs:
            j = M.regiones.index(g)
            pops = np.flatnonzero(M.reg_pob == j)
            # por población de la región, juntando hemisferios
            fam = {}
            for p in pops:
                q = r.nombres[p].split('.')
                fam.setdefault('.'.join(x for x in q if x not in ('I', 'D')), []).append(p)
            for f, ps in fam.items():
                m = np.isin(pop_de, ps)
                n = int(m.sum())
                if n < 20 or f.split('.')[-1] in ('PV', 'SST', 'VIP', 'LAMP5', 'L5_IT', 'L6_CT'):
                    continue
                a_, b_ = off[m].sum() / n / T, on[m].sum() / n / T
                print(f'| {f} | {n} | {a_:.2f} | {b_:.2f} | {b_ / max(a_, 1e-3):.2f} | {100 * np.mean(z[m] > 2.5):.1f} % | {100 * np.mean(z[m] < -2.5):.1f} % | {np.sort(on[m])[-max(n // 10, 1):].sum() / max(np.sort(off[m])[-max(n // 10, 1):].sum(), 1):.2f} |')
        sys.stdout.flush()


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a))
