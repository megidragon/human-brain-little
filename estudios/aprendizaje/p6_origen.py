# -*- coding: utf-8 -*-
"""De dónde sale el ruido común de las neuronas de dopamina: sus aferencias y cuánto sigue su tasa a la de cada una.

    [P6_N_DA=60] python p6_origen.py [segundos=120]
"""
import sys

import numpy as np

import comun
from comun import cerebro, guardar, nk

CANAL = {nk.C_EXC: 'exc', nk.C_INH: 'inh', nk.C_INH_LENTA: 'inh lenta', nk.C_NMDA: 'nmda'}


def main():
    seg = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    c = cerebro(hilos=6)
    r = c.red
    c.sueno.fija = 0.0
    dst = {n: i for i, n in enumerate(r.nombres) if n in ('gb.snc.I.DA', 'gb.vta.I.DA')}
    fuentes = {}
    print('Aferencias (lado izquierdo):')
    for q in range(r.n_proy):
        d = r.nombres[int(r.pr_dst[q])]
        if d not in dst:
            continue
        S = int(r.pr_src[q])
        nS, K, off, coff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
        cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
        n = int(cnt.sum())
        s = np.repeat(np.arange(nS, dtype=np.int64), cnt)
        kk = np.arange(n, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        w = r.syn_w[off + s * K + kk]
        nd = int(r.pop_n[dst[d]])
        nom = r.nombres[S]
        fuentes[nom] = S
        print(f"  {nom:28s} -> {d:12s} {CANAL.get(int(r.pr_canal[q]), 'trepadora'):9s} neuronas de origen {nS:4d}  "
              f"sinapsis {n:5d} ({n / nd:.1f} por neurona de dopamina; cada origen llega a {n / max(1, nS):.1f} de {nd})  "
              f"peso medio {float(w.mean()) if n else 0:.3f} × ganancia {float(r.pr_gan[q]):.2f}")
    pops = dict(fuentes)
    pops.update({n: i for n, i in dst.items()})
    pasos = int(seg * 100)
    X = np.zeros((pasos, len(pops)))
    prev = r.pop_cuenta.copy()
    idx = np.array(list(pops.values()))
    for k in range(pasos):
        c.avanzar(10)
        X[k] = (r.pop_cuenta[idx] - prev[idx]) / (r.pop_n[idx] * 0.01)
        prev = r.pop_cuenta.copy()
    X = X[500:]
    nombres = list(pops)

    def bl(v, n=5):
        return v[:v.size // n * n].reshape(-1, n).mean(1)
    out = {}
    for objetivo in dst:
        y = bl(X[:, nombres.index(objetivo)])
        print(f'\n{objetivo}: {y.mean():.2f} Hz, d. t. en 50 ms {y.std():.2f} Hz.  Correlación con cada origen (50 ms; desfase 0, 50 y 100 ms antes):')
        out[objetivo] = {}
        for nom in fuentes:
            x = bl(X[:, nombres.index(nom)])
            cs = [float(np.corrcoef(x[:x.size - d], y[d:])[0, 1]) if x.std() > 0 else 0.0 for d in (0, 1, 2)]
            out[objetivo][nom] = dict(hz=float(x.mean()), r=cs)
            print(f'  {nom:28s} {x.mean():6.2f} Hz   r = ' + ', '.join(f'{v:+.2f}' for v in cs))
    guardar(f'p6_origen_{comun.ETIQUETA if comun.N_DA else 6}', out)


if __name__ == '__main__':
    main()
