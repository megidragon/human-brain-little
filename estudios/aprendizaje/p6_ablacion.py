# -*- coding: utf-8 -*-
"""Qué entrada hay que quitar para que la señal de dopamina deje de fluctuar en reposo (red del 2 % de siempre).

    python p6_ablacion.py [segundos=90]

Condiciones: tal cual; el ganglio del gusto callado en reposo; sin las sinapsis del pedunculopontino y del
hipotálamo lateral sobre las neuronas de dopamina; sin ninguna sinapsis excitadora sobre ellas."""
import sys

import numpy as np

from comun import cerebro, guardar, nk


def quitar(c, origenes):
    r = c.red
    n = 0
    for q in range(r.n_proy):
        d, o = r.nombres[int(r.pr_dst[q])], r.nombres[int(r.pr_src[q])]
        if not d.endswith('.DA') or not (d.startswith('gb.snc') or d.startswith('gb.vta')):
            continue
        if int(r.pr_canal[q]) not in (nk.C_EXC, nk.C_NMDA):
            continue
        if origenes is None or any(o.startswith(x) for x in origenes):
            S = int(r.pr_src[q])
            r.syn_w[int(r.pr_off[q]):int(r.pr_off[q]) + int(r.pop_n[S]) * int(r.pr_K[q])] = 0.0
            n += 1
    return n


def medir(c, seg):
    r = c.red
    put = [c.q.c_idx[('putamen', h)] for h in 'ID']
    acc = [c.q.c_idx[('accumbens', h)] for h in 'ID']
    ids = np.concatenate([np.arange(*r.rango(n)) for n in ('gb.vta.I.DA', 'gb.snc.I.DA')])
    c.avanzar(15000)
    d, hz = [], []
    prev = r.cuenta[ids].sum()
    for _ in range(int(seg * 20)):
        c.avanzar(50)
        d.append([c.q.d_da[put].mean(), c.q.d_da[acc].mean(), c.q.d_da[put[0]], c.q.d_da[acc[0]]])
        s = r.cuenta[ids].sum()
        hz.append((s - prev) / (ids.size * 0.05))
        prev = s
    d, hz = np.array(d), np.array(hz)
    v = hz[:hz.size // 10 * 10].reshape(-1, 10).mean(1)
    return dict(sd_putamen_I=float(d[:, 2].std()), sd_accumbens_I=float(d[:, 3].std()), hz_da=float(hz.mean()),
                sd_hz_05s=float(v.std()), fuera_03=float((np.abs(d[:, 2]) > 0.3).mean()))


def main():
    seg = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    out = {}
    for nombre in ('tal cual', 'gusto callado en reposo', 'sin pedunculopontino ni hipotálamo lateral', 'sin ninguna excitación'):
        c = cerebro(hilos=6)
        c.sueno.fija = 0.0
        c.estructural = False
        r = c.red
        if nombre.startswith('gusto'):
            for h in 'ID':
                a, b = r.rango(f'ent.gusto.{h}.ganglios')
                r.tasa_base[a:b] = 0.0
                r.tasa_ent[a:b] = 0.0
        elif nombre.startswith('sin pedunculo'):
            quitar(c, ('mes.ppn.', 'hpt.lh.'))
        elif nombre.startswith('sin ninguna'):
            quitar(c, None)
        out[nombre] = x = medir(c, seg)
        print(f"{nombre:44s} ruido de d: putamen {x['sd_putamen_I']:.3f}, accumbens {x['sd_accumbens_I']:.3f};  |d| > 0,3 el {100 * x['fuera_03']:.0f} % del tiempo;  "
              f"dopamina {x['hz_da']:.2f} Hz, d. t. en 0,5 s {x['sd_hz_05s']:.2f} Hz", flush=True)
    guardar('p6_ablacion', out)


if __name__ == '__main__':
    main()
