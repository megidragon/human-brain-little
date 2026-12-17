# -*- coding: utf-8 -*-
"""Quién excita a las motoneuronas del brazo derecho: sinapsis y peso sumado por origen, y cuántas neuronas de
M1 dan a un flexor, a su extensor o a los dos.

    [ESCALA=... P7=... P15=...] python p15_entradas.py"""
import numpy as np

import comun
from comun import cerebro, sinapsis


def main():
    c = cerebro(hilos=2)
    c.al_dia()
    r = c.red
    T = r.idx['sal.medular.D.motoneuronas']
    mus = ('hombro_flexor', 'hombro_extensor', 'codo_flexor', 'codo_extensor')
    g = {m: np.arange(*r.rango('sal.medular.D.motoneuronas', m)) for m in mus}
    print(comun.ETIQUETA, comun.ESCALA, 'escala homeostática:', {m: round(float(r.esc[g[m]].mean()), 2) for m in mus})
    tot = {m: {} for m in mus}
    m1 = {}
    for q in range(r.n_proy):
        if int(r.pr_dst[q]) != T:
            continue
        cl, w, _ = sinapsis(c, q)
        s, j = cl // r.N, cl % r.N
        o = r.nombres[int(r.pr_src[q])]
        for m in mus:
            k = np.isin(j, g[m])
            if k.any():
                a = tot[m].setdefault(o, [0, 0.0])
                a[0] += int(k.sum())
                a[1] += float((w[k] * r.pr_wmax[q]).sum())
                if o == 'ctx.m1.I.L5_ET':
                    m1[m] = set(s[k].tolist())
    out = {}
    for m in mus:
        orden = sorted(tot[m].items(), key=lambda x: -x[1][1])[:5]
        print(f'{m} ({g[m].size} motoneuronas): ' + '; '.join(f'{o} {n} sin. (peso {p:.2f})' for o, (n, p) in orden))
        out[m] = {o: v for o, v in tot[m].items()}
    for seg in ('hombro', 'codo'):
        f, e = m1.get(f'{seg}_flexor', set()), m1.get(f'{seg}_extensor', set())
        print(f'M1 izquierda sobre el {seg}: {len(f)} neuronas dan al flexor, {len(e)} al extensor, {len(f & e)} a los dos')
    comun.guardar(f'p15_entradas_{comun.ETIQUETA}{comun.SUFIJO}', out)


if __name__ == '__main__':
    main()
