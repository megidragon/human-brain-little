# -*- coding: utf-8 -*-
"""M0. Cuánto queda de los pesos entre dos cerebros guardados (sin simular nada).

Compara, sinapsis a sinapsis, la plantilla del 2 % con los alumnos entrenados, y los alumnos entre sí:
qué fracción de los contactos sobrevive y cuánto se parecen los pesos de los que sobreviven."""
import os
import sys

import numpy as np

from comun import RAIZ, PLANTILLA, REGLAS, cerebro, sinapsis, guardar, nk

AL = os.path.join(RAIZ, 'entrenamiento', 'alumnos')
CEREBROS = {'plantilla': PLANTILLA, 'Claudio': os.path.join(AL, 'Claudio', 'cerebro'),
            'Claudio_p6': os.path.join(AL, 'Claudio_p6', 'cerebro'),
            'Claudio_op': os.path.join(AL, 'Claudio_op', 'cerebro'),
            'Claudio_op6': os.path.join(AL, 'Claudio_op6', 'cerebro'),
            'Claudio_ctl': os.path.join(AL, 'Claudio_ctl', 'cerebro')}
PARES = [('plantilla', 'Claudio'), ('plantilla', 'Claudio_p6'), ('Claudio', 'Claudio_op'),
         ('Claudio', 'Claudio_ctl'), ('Claudio_op', 'Claudio_ctl'), ('Claudio', 'Claudio_op6')]


def familia(r, q):
    regla = REGLAS[int(r.pr_regla[q])]
    d = r.nombres[int(r.pr_dst[q])]
    if regla == 'stdp':
        if d.startswith('ctx.'):
            return 'stdp · corteza'
        if d.startswith('hip.'):
            return 'stdp · hipocampo'
        return 'stdp · resto'
    return regla


def main():
    c = cerebro()
    r = c.red
    plast = [q for q in range(r.n_proy) if r.pr_regla[q] != nk.R_FIJA]
    fam = {q: familia(r, q) for q in plast}
    tablas, t_ms = {}, {}
    for nombre, carpeta in CEREBROS.items():
        if not os.path.exists(os.path.join(carpeta, 'cerebro.json')):
            print('falta', nombre)
            continue
        c.cargar(carpeta)
        t_ms[nombre] = c.t
        tablas[nombre] = {q: sinapsis(c, q)[:2] for q in plast}
        print(nombre, 't =', c.t / 60000.0, 'min', flush=True)
    out = {'t_min': {k: v / 60000.0 for k, v in t_ms.items()}, 'pares': {}}
    for a, b in PARES:
        if a not in tablas or b not in tablas:
            continue
        acc = {}
        for q in plast:
            ka, wa = tablas[a][q]
            kb, wb = tablas[b][q]
            ka, ia = np.unique(ka, return_index=True)
            kb, ib = np.unique(kb, return_index=True)
            com, ja, jb = np.intersect1d(ka, kb, assume_unique=True, return_indices=True)
            d = acc.setdefault(fam[q], dict(na=0, nb=0, com=0, wa=[], wb=[], todo_a=[], todo_b=[]))
            d['na'] += ka.size
            d['nb'] += kb.size
            d['com'] += com.size
            d['wa'].append(wa[ia][ja])
            d['wb'].append(wb[ib][jb])
            d['todo_a'].append(wa)
            d['todo_b'].append(wb)
        fila = {}
        for f, d in sorted(acc.items()):
            wa, wb = np.concatenate(d['wa']), np.concatenate(d['wb'])
            ta, tb = np.concatenate(d['todo_a']), np.concatenate(d['todo_b'])
            fila[f] = dict(sinapsis_a=d['na'], sinapsis_b=d['nb'], sobreviven=d['com'],
                           frac_sobrevive=d['com'] / max(1, d['na']),
                           corr_w=float(np.corrcoef(wa, wb)[0, 1]) if wa.size > 2 else None,
                           cambio_abs_medio=float(np.abs(wb - wa).mean()) if wa.size else None,
                           w_medio_a=float(ta.mean()), w_medio_b=float(tb.mean()),
                           w_desv_a=float(ta.std()), w_desv_b=float(tb.std()))
        out['pares'][f'{a} -> {b}'] = fila
        print(f'\n== {a} -> {b}  ({(t_ms[b] - t_ms[a]) / 60000.0:.0f} min simulados)')
        for f, x in fila.items():
            print(f"  {f:18s} n {x['sinapsis_a']:8d}  sobrevive {100 * x['frac_sobrevive']:5.1f} %  "
                  f"corr {x['corr_w'] if x['corr_w'] is None else round(x['corr_w'], 3)}  |dw| {x['cambio_abs_medio']:.3f}  "
                  f"w {x['w_medio_a']:.3f}±{x['w_desv_a']:.3f} -> {x['w_medio_b']:.3f}±{x['w_desv_b']:.3f}")
    guardar('m0_pesos_guardados', out)


if __name__ == '__main__':
    main()
