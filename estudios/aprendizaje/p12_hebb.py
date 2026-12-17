# -*- coding: utf-8 -*-
"""¿Aprende la regla hebbiana con el filtro de ráfaga?  Tonos repetidos (como la parte C de
experimentos/aprendizaje.py) y el peso de las sinapsis hebbianas tálamo auditivo -> corteza auditiva y
corteza -> corteza, separando las neuronas de origen que responden al tono de las que no (se clasifican antes,
con 6 tonos y la plasticidad parada: el 15 % que más sube su tasa frente al 50 % que menos).

    python p12_hebb.py SALIDA MEMORIA [tonos=40 reposo=5 plast=2 n_rafaga=3 banda_da=0.5 ...]
"""
import sys

import numpy as np

from comun import cerebro, guardar, nk

TONO = ['f05', 'f06', 'f07', 'f08']
PRE = ['tal.mgn.I.TC', 'tal.mgn.D.TC', 'ctx.a1.I.L4', 'ctx.a1.D.L4']
POST = 'ctx.a1.*.L4 ctx.a1.*.L23_IT ctx.a1.*.L5_IT ctx.a1.*.L5_ET'


def medias(c, mascara_de):
    """Peso medio rápido y lento de las sinapsis hebbianas PRE -> POST cuyo origen está en la máscara dada."""
    r = c.red
    dst = c.ids(POST)
    L = c.peso_lento
    sw = sl = 0.0
    n = 0
    for q in range(r.n_proy):
        nom = r.nombres[int(r.pr_src[q])]
        if r.pr_regla[q] != nk.R_STDP or nom not in mascara_de or int(r.pr_dst[q]) not in dst:
            continue
        K, off, coff = int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
        cnt = r.syn_cnt[coff:coff + mascara_de[nom].size].astype(np.int64) * mascara_de[nom]
        k = int(cnt.sum())
        if k == 0:
            continue
        s = np.repeat(np.arange(cnt.size, dtype=np.int64), cnt)
        kk = np.arange(k, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        idx = off + s * K + kk
        sw += float(r.syn_w[idx].sum() / r.pr_wmax[q])
        if L is not None:
            sl += float(L[idx].sum() / r.pr_wmax[q])
        n += k
    return sw / max(1, n), (sl / max(1, n) if L is not None else None), n


def main():
    salida, mem = sys.argv[1], sys.argv[2] == '1'
    op = dict(tonos='40', reposo='5', plast='2', n_rafaga='3', banda_da='0.5', banda_na='0.5', tau_vuelta='600',
              tau_cons='60', tau_permiso='0', k_permiso='1')
    for a in sys.argv[3:]:
        k, v = a.split('=', 1)
        op[k] = v
    c = cerebro(hilos=3)
    r = c.red
    c.q.plast = float(op['plast'])
    c.sueno.fija = 0.0
    c.avanzar(3000)
    if mem:
        c.activar_memoria(n_rafaga=int(op['n_rafaga']), banda_da=float(op['banda_da']), banda_na=float(op['banda_na']),
                          tau_vuelta_s=float(op['tau_vuelta']), tau_cons_s=float(op['tau_cons']),
                          tau_permiso_s=float(op['tau_permiso']), k_permiso=float(op['k_permiso']))
    # qué neuronas de origen responden al tono: 6 tonos con la plasticidad parada
    c.aprendizaje = False
    con = {nom: 0 for nom in PRE}
    sin = {nom: 0 for nom in PRE}
    for _ in range(6):
        for g in TONO:
            c.estimular('ent.coclea.*.ganglio_espiral', grupo=g)
        n0 = {nom: r.cuenta[slice(*r.rango(nom))].copy() for nom in PRE}
        c.avanzar(300)
        n1 = {nom: r.cuenta[slice(*r.rango(nom))].copy() for nom in PRE}
        c.reposo()
        c.avanzar(300)
        for nom in PRE:
            con[nom] = con[nom] + (n1[nom] - n0[nom])
            sin[nom] = sin[nom] + (r.cuenta[slice(*r.rango(nom))] - n1[nom])
    c.aprendizaje = True
    c.avanzar(2000)
    tr = {'tono': {}, 'lejos': {}}
    for nom in PRE:
        dif = (con[nom] - sin[nom]).astype(np.float64)
        tr['tono'][nom] = dif >= max(2.0, np.percentile(dif, 85))
        tr['lejos'][nom] = dif <= np.percentile(dif, 50)
    print(salida, 'memoria', mem, op, 'responden', {n: int(m.sum()) for n, m in tr['tono'].items()}, flush=True)
    ids_post = np.concatenate([np.arange(*r.rango(r.nombres[i])) for i in c.ids('ctx.a1.*.L4 ctx.a1.*.L23_IT')])
    lect = {'antes': {k: medias(c, v) for k, v in tr.items()}}
    hz = []
    for _ in range(int(op['tonos'])):
        for g in TONO:
            c.estimular('ent.coclea.*.ganglio_espiral', grupo=g)
        n0 = r.cuenta[ids_post].sum()
        c.avanzar(300)
        hz.append(float(r.cuenta[ids_post].sum() - n0) / (ids_post.size * 0.3))
        c.reposo()
        c.avanzar(300)
    lect['al acabar'] = {k: medias(c, v) for k, v in tr.items()}
    hecho = 0.0
    for m in (1, 2, 5, 10):
        if m > float(op['reposo']):
            break
        c.avanzar(int((m - hecho) * 60000))
        hecho = m
        lect[f'+{m} min'] = {k: medias(c, v) for k, v in tr.items()}
    print(f'corteza auditiva durante el tono: {np.mean(hz):.1f} Hz (media de toda la capa)')
    cab = list(lect)
    print(f"{'origen':8s} {'n':>7s} " + ' '.join(f'{k:>16s}' for k in cab))
    for k in tr:
        fila = f"{k:8s} {lect['antes'][k][2]:7d} "
        for t in cab:
            w, wl, _ = lect[t][k]
            fila += f' {w:.4f}' + (f'/{wl:.4f}' if wl is not None else '       ') + '  '
        print(fila)
    print('(rápido/lento)')
    guardar(salida, dict(opciones=op, memoria=mem, hz_a1=hz, lecturas={t: {k: list(v) for k, v in x.items()} for t, x in lect.items()}))


if __name__ == '__main__':
    main()
