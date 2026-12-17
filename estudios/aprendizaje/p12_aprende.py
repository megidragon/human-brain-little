# -*- coding: utf-8 -*-
"""¿Se sigue aprendiendo con el ensayo de P1 y P2?  El emparejamiento de experimentos/aprendizaje.py (parte A),
sin congelar nada, y lo que queda en los pesos al acabar y tras unos minutos de reposo.

    python p12_aprende.py SALIDA MEMORIA [clave=valor ...]

MEMORIA: 0 (la red de siempre) o 1 (Cerebro.activar_memoria).  Opciones: ensayos=30  reposo=10 (minutos)
consecuencia=dulce|nada  plast=2  y las de activar_memoria: n_rafaga banda_da banda_na tau_vuelta tau_cons.

Cada ensayo (1,8 s): corriente a M1 izquierda 300 ms; 200 ms después, corriente a M1 derecha 300 ms y, a los
100 ms, el sabor dulce durante 500 ms.  Se leen el peso medio rápido y el lento de:
  premio inmediata   M1 derecha -> putamen derecho (vías directa e indirecta)
  premio retrasada   M1 izquierda -> putamen izquierdo
  premio lejana      prefrontal dorsolateral -> caudado (sin estimular)
  hebb estimulada    M1 (capa 5) -> M1, sinapsis hebbianas
  hebb lejana        prefrontal dorsolateral (capa 5) -> prefrontal dorsolateral
"""
import sys
import time

import numpy as np

from comun import cerebro, guardar, nk

I_EST = 4.0
M1 = {'I': 'ctx.m1.I.L5_IT ctx.m1.I.L5_ET', 'D': 'ctx.m1.D.L5_IT ctx.m1.D.L5_ET'}
DL = 'ctx.dlpfc.*.L5_IT ctx.dlpfc.*.L5_ET'
VIAS = [
    ('premio inmediata · directa', M1['D'], 'gb.putamen.D.dMSN', None),
    ('premio inmediata · indirecta', M1['D'], 'gb.putamen.D.iMSN', None),
    ('premio retrasada · directa', M1['I'], 'gb.putamen.I.dMSN', None),
    ('premio retrasada · indirecta', M1['I'], 'gb.putamen.I.iMSN', None),
    ('premio lejana · directa', DL, 'gb.caudate.*.dMSN', None),
    ('hebb estimulada', M1['I'] + ' ' + M1['D'], 'ctx.m1.*', nk.R_STDP),
    ('hebb lejana', DL, 'ctx.dlpfc.*', nk.R_STDP),
]


def medias(c, origen, destino, regla):
    """Peso medio rápido y lento (relativos al máximo) y número de sinapsis."""
    r = c.red
    m = np.isin(r.pr_src, c.ids(origen)) & np.isin(r.pr_dst, c.ids(destino)) & (r.pr_regla != nk.R_FIJA)
    if regla is not None:
        m &= r.pr_regla == regla
    sw = sl = 0.0
    n = 0
    c.al_dia('syn_w', 'syn_cnt')
    L = c.peso_lento
    for q in np.nonzero(m)[0]:
        S = int(r.pr_src[q])
        nS, K, off, coff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
        cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
        k = int(cnt.sum())
        if k == 0:
            continue
        s = np.repeat(np.arange(nS, dtype=np.int64), cnt)
        kk = np.arange(k, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        idx = off + s * K + kk
        sw += float(r.syn_w[idx].sum() / r.pr_wmax[q])
        if L is not None:
            sl += float(L[idx].sum() / r.pr_wmax[q])
        n += k
    return sw / max(1, n), (sl / max(1, n) if L is not None else None), n


def lectura(c):
    return {nom: medias(c, o, d, regla) for nom, o, d, regla in VIAS}


def main():
    salida, mem = sys.argv[1], sys.argv[2] == '1'
    op = dict(ensayos='30', reposo='10', consecuencia='dulce', plast='2', n_rafaga='3', banda_da='0.5', banda_na='0.5',
              tau_vuelta='600', tau_cons='60', tau_permiso='0', k_permiso='1', banda_global='0')
    for a in sys.argv[3:]:
        k, v = a.split('=', 1)
        op[k] = v
    c = cerebro(hilos=3)
    c.q.plast = float(op['plast'])
    c.sueno.fija = 0.0
    c.avanzar(3000)
    if mem:
        c.activar_memoria(n_rafaga=int(op['n_rafaga']), banda_da=float(op['banda_da']), banda_na=float(op['banda_na']),
                          tau_vuelta_s=float(op['tau_vuelta']), tau_cons_s=float(op['tau_cons']),
                          tau_permiso_s=float(op['tau_permiso']), k_permiso=float(op['k_permiso']), banda_global=float(op['banda_global']))
    put = [c.q.c_idx[('putamen', h)] for h in 'ID']
    ctx = sorted({int(c.q.comp_de_pob[i]) for i in c.ids('ctx.m1.*')})
    print(salida, 'memoria', mem, op, flush=True)
    lect = {'antes': lectura(c)}
    t0 = time.time()
    dmax, per_put, per_ctx, hz = [], [], [], []
    ids_m1 = np.concatenate([np.arange(*c.red.rango(c.red.nombres[i])) for i in c.ids(M1['D'])])
    for e in range(int(op['ensayos'])):
        c.corriente(M1['I'], I_EST)
        c.avanzar(300)
        c.corriente(M1['I'], 0.0)
        c.avanzar(200)
        c.corriente(M1['D'], I_EST)
        c.al_dia('cuenta')
        n0 = c.red.cuenta[ids_m1].sum()
        c.avanzar(100)
        if op['consecuencia'] == 'dulce':
            c.estimular('ent.gusto.*.ganglios', grupo='dulce')
        d = []
        for k in range(6):
            if k == 2:
                c.corriente(M1['D'], 0.0)
                c.al_dia('cuenta')
                hz.append(float(c.red.cuenta[ids_m1].sum() - n0) / (ids_m1.size * 0.3))
            if k == 5:
                c.reposo()
            c.avanzar(100)
            d.append(float(c.q.d_da[put].mean()))
        c.avanzar(600)
        dmax.append(max(d))
        if mem:
            per_put.append(float(c.permiso[put].mean()))
            per_ctx.append(float(c.permiso[ctx].mean()))
    lect['al acabar'] = lectura(c)
    print(f'  ensayos hechos ({time.time() - t0:.0f} s); d máx. medio {np.mean(dmax):.2f}; M1 estimulada {np.mean(hz):.1f} Hz', flush=True)
    hecho = 0.0
    for m in (1, 2, 5, 10, 20, 30):
        if m > float(op['reposo']):
            break
        c.avanzar(int((m - hecho) * 60000))
        hecho = m
        lect[f'+{m} min'] = lectura(c)
        print(f'  +{m} min', flush=True)
    print()
    cab = list(lect)
    print(f"{'vía':32s} {'n':>7s} " + ' '.join(f'{k:>16s}' for k in cab))
    for nom, *_ in VIAS:
        fila = f"{nom:32s} {lect['antes'][nom][2]:7d} "
        for k in cab:
            w, wl, _ = lect[k][nom]
            fila += f' {w:.4f}' + (f'/{wl:.4f}' if wl is not None else '       ') + '  '
        print(fila)
    print('(rápido/lento)')
    guardar(salida, dict(opciones=op, memoria=mem, d_max=dmax, hz_m1=hz, permiso_putamen=per_put, permiso_corteza=per_ctx,
                         lecturas={k: {n: list(v) for n, v in x.items()} for k, x in lect.items()}))


if __name__ == '__main__':
    main()
