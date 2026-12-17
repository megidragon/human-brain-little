# -*- coding: utf-8 -*-
"""
¿Qué hace la corteza motora alrededor de cada gota, y cuándo llega la dopamina que escribe?

Lección con el cuerpo suelto y premio; en cada tic (50 ms) se apuntan el premio, la señal de dopamina de M1
(desviación, en fase o no, lo que escribe), la noradrenalina y las espigas de la salida de M1 por mapa.  Después,
la media alrededor de las gotas.

    ESCALA=0.1 DISPOSITIVO=gpu python p82_gota.py [leccion=descansar] [minutos=5] [premio=dulce]
"""
import sys

import numpy as np

from p38_imitacion import grupos, preparar

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)


def main():
    from entrenamiento.lecciones import LECCIONES
    cu, s = preparar('')
    c, r, q = cu.c, cu.c.red, cu.c.q
    s.premio.modo = op.get('premio', 'dulce')
    G = grupos(r)
    sel = {'cara': np.concatenate([G['et_cara_I'], G['et_cara_D']]),
           'cuerpo': np.concatenate([v for k, v in G.items() if k.startswith(('et_flex', 'et_ext'))])}
    todo = np.concatenate(list(sel.values()))
    cortes = np.concatenate([[0], np.cumsum([v.size for v in sel.values()])[:-1]])
    tam = np.array([v.size for v in sel.values()])
    c.vigilar(todo)
    comp = int(q.comp_de_pob[r.idx['ctx.m1.I.L5_ET']])
    filas, cuentas = [], []
    estado = dict(premio=False)
    orig = s.premio.paso

    def paso(gan):
        dado = orig(gan)
        estado['premio'] = dado
        return dado
    s.premio.paso = paso
    L = LECCIONES[op.get('leccion', 'descansar')]
    hecho = 0.0
    rng = np.random.default_rng(5)
    while hecho < float(op.get('minutos', 5)) * 60.0:
        lec = L(s.m, rng)
        orig_tic = lec.tic

        def tic(accion, andado, orig_tic=orig_tic):
            orig_tic(accion, andado)
            na = float(q.C[q.i_na][comp] / max(q.C0[q.i_na][comp], 1e-9)) if q.C0[q.i_na][comp] > 0 else np.nan
            filas.append([float(estado['premio']), float(q.d_da[comp]), float(q.fase_da[comp]) if q.fase_da is not None else np.nan,
                          float(q.d_escribe[comp]) if q.d_escribe is not None else np.nan, na])
            cuentas.append(np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes))
            estado['premio'] = False
        lec.tic = tic
        x = s.episodio(lec, 0.0, entrenar=True)
        hecho += x['segundos']
    F, C = np.array(filas), np.array(cuentas)
    np.savez_compressed(f"datos/p82_{op.get('nombre', 'gota')}.npz", filas=F, cuentas=C, tam=tam)
    dC = np.diff(C, axis=0, prepend=C[:1]) / tam / 0.05
    ev = np.nonzero(F[:, 0] > 0.5)[0]
    ev = ev[(ev > 30) & (ev < len(F) - 40)]
    print(f'{len(F)} tics, {len(ev)} gotas; media cara {dC[:, 0].mean():.2f} Hz, cuerpo {dC[:, 1].mean():.2f} Hz')
    print('  t (s)   cara  cuerpo   DA desv.  en fase  escribe     NA')
    for k in range(-20, 31, 2):
        w = slice(k, k + 2)
        m = lambda v: float(np.mean([v[e + w.start:e + w.stop].mean() for e in ev]))
        print(f'  {k * 0.05:+5.2f}  {m(dC[:, 0]) / dC[:, 0].mean():5.2f}  {m(dC[:, 1]) / dC[:, 1].mean():5.2f}   '
              f'{m(F[:, 1]):+7.3f}   {m(F[:, 2]):5.2f}  {m(F[:, 3]):+7.3f}  {m(F[:, 4]):6.3f}')


if __name__ == '__main__':
    main()
