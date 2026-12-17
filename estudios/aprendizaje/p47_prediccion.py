# -*- coding: utf-8 -*-
"""Causa 7: ¿aprende el cerebro a predecir el premio?  Condicionamiento clásico con el cuerpo.

Cada 10 s un ensayo.  Emparejado: un olor de 2,5 s y, en su último medio segundo, una gota dulce (demora).  Uno de cada cinco ensayos
es una gota sin olor (premio inesperado) y, en el último tercio, uno de cada cinco es olor sin gota (omisión).
Con «control=1» el olor y la gota van desparejados (la gota cae 5 s después del olor: mismo número de olores y gotas).

Si el premio se predice (Schultz, Dayan y Montague 1997): la dopamina deja de responder a la gota anunciada, sigue
respondiendo a la inesperada, responde al olor y baja en la omisión.

    PLANTILLA=carpeta [CEREBRO_ENSAYO=k=v,...] python p47_prediccion.py SALIDA [ensayos=60] [control=1]
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p42_general as B                                                                    # noqa: E402

POBS = {'DA': 'gb.vta.*.DA', 'DA_snc': 'gb.snc.*.DA', 'GABA': 'gb.vta.*.GABA', 'dMSN': 'gb.accumbens.*.dMSN', 'iMSN': 'gb.accumbens.*.iMSN',
        'rmtg': 'mes.rmtg.*.GABA', 'hab': 'epi.habenula.*.lateral', 'lh': 'hpt.lh.*.glu', 'ppn': 'mes.ppn.*.glu', 'vp': 'gb.vp.*.GABA'}


def main(salida, op):
    import fnmatch
    from cerebro.interfaz.__main__ import cerebro_adulto
    from cerebro.sueno import PRESION_TONICA
    from entrenamiento.__main__ import _cuerpo
    plantilla = os.environ.get('PLANTILLA') or os.path.join(B.RAIZ, 'resultados', f'estado_adulto_{B.ESCALA:g}')
    c = cerebro_adulto(carpeta=plantilla, dispositivo=B.DISPOSITIVO, hilos=int(os.environ.get('HILOS', '6')))
    cu = _cuerpo(c)
    c.q.plast = float(op.get('plasticidad', 2.0))
    c.sueno.fija = PRESION_TONICA
    r = c.red
    ids = {k: np.array([i for i, n in enumerate(r.nombres) if fnmatch.fnmatch(n, p)]) for k, p in POBS.items()}
    nn = {k: float(np.asarray(r.pop_n)[v].sum()) for k, v in ids.items()}
    n_ens, control = int(op.get('ensayos', 60)), bool(int(op.get('control', 0)))
    rng = np.random.default_rng(int(op.get('semilla', 1)))
    solape = int(op.get('solape', 10))            # tics que el olor sigue mientras cae la gota (condicionamiento de demora)
    filas = []                                   # por tic: ensayo, tipo, j, tasas

    def cuenta():
        c.al_dia('pop_cuenta')
        return np.asarray(r.pop_cuenta, np.float64).copy()

    for _ in range(200):
        cu.paso({'vista': B.vista(B.GRIS)})
    prev = cuenta()
    for e in range(n_ens):
        tipo = 0                                 # 0 emparejado, 1 gota sola, 2 olor solo
        if e % 5 == 4:
            tipo = 1
        elif e >= 2 * n_ens // 3 and e % 5 == 2:
            tipo = 2
        gota0 = 140 if control else 80           # tic de la gota (4 s tras el inicio del olor, o 5 s tras su final)
        for j in range(200):
            o = {'vista': B.vista(B.GRIS)}
            if tipo != 1 and 40 <= j < (80 if control else 80 + solape):
                o['olfato'] = {'vainilla': 0.8}
            if tipo != 2 and gota0 <= j < gota0 + 10:
                o['gusto'] = {'dulce': 0.8}
            cu.paso(o)
            x = cuenta()
            d = x - prev
            prev = x
            filas.append([e, tipo, j] + [d[ids[k]].sum() / nn[k] / B.TIC for k in POBS])
        if e % 10 == 9:
            print(f'ensayo {e + 1}', flush=True)
    X = np.array(filas)
    np.savez_compressed(os.path.join(B.DATOS, salida + '.npz'), X=X, pobs=list(POBS), control=control)
    resumen(salida)


def resumen(salida):
    D = np.load(os.path.join(B.DATOS, salida + '.npz'), allow_pickle=True)
    X, pobs, control = D['X'], list(D['pobs']), bool(D['control'])
    gota0 = 140 if control else 80
    n_ens = int(X[:, 0].max()) + 1
    T = X[:, 3:].reshape(n_ens, 200, -1)
    tipo = X[:, 1].reshape(n_ens, 200)[:, 0].astype(int)
    print(f"{salida}{' (control: olor y gota desparejados)' if control else ''}: {n_ens} ensayos")

    def v(k, ens, a, b):
        return float(T[ens][:, a:b, pobs.index(k)].mean()) if len(ens) else float('nan')
    tercios = np.array_split(np.arange(n_ens), 3)
    for k in ('DA', 'DA_snc', 'GABA', 'dMSN', 'rmtg', 'hab'):
        print(f'  {k:<7} (Hz)        ' + ' | '.join(f'tercio {i + 1}' for i in range(3)))
        for nom, tp, a, b in (('base (2 s antes del olor)', 0, 0, 40), ('olor (primer segundo)', 0, 40, 60), ('olor (segundo segundo)', 0, 60, 80),
                              ('gota anunciada (1 s)', 0, gota0, gota0 + 20), ('gota inesperada (1 s)', 1, gota0, gota0 + 20),
                              ('omisión (1 s)', 2, gota0, gota0 + 20)):
            print(f'     {nom:<26}' + ' | '.join(f'{v(k, [e for e in t if tipo[e] == tp], a, b):8.2f}' for t in tercios))
    out = {k: [[v(k, [e for e in t if tipo[e] == tp], a, b) for t in tercios] for tp, a, b in ((0, 0, 40), (0, 40, 60), (0, gota0, gota0 + 20), (1, gota0, gota0 + 20), (2, gota0, gota0 + 20))]
           for k in pobs}
    with open(os.path.join(B.DATOS, salida + '.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f)


if __name__ == '__main__':
    if sys.argv[1] == 'resumen':
        resumen(sys.argv[2])
    else:
        main(sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:] if '=' in a))
