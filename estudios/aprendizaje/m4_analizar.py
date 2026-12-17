# -*- coding: utf-8 -*-
"""Cuánto dura una memoria puesta a mano en los pesos (grabar.py manip=perturbar con fotos).

Para cada familia de sinapsis: de las perturbadas, cuántas siguen existiendo y qué fracción del cambio
impuesto conservan (pendiente de la regresión de w(t) - w_antes sobre w_impuesto - w_antes).

Dos neuronas pueden tener más de una sinapsis entre sí, y la clave (proyección, origen, destino) no las
distingue.  Lo que queda del cambio se mide solo en los pares con una única sinapsis; la supervivencia, en todos."""
import glob
import os
import re
import sys

import numpy as np

from comun import DATOS, PLANTILLA, REGLAS, cerebro, guardar, nk


def familia(r, q):
    regla = REGLAS[int(r.pr_regla[q])]
    d = r.nombres[int(r.pr_dst[q])]
    if regla == 'stdp':
        if d.startswith('ctx.'):
            return 'stdp · corteza'
        if d.startswith('sal.'):
            return 'stdp · corteza -> motoneuronas'
        if d.startswith('hip.'):
            return 'stdp · hipocampo'
        return 'stdp · resto'
    return regla


def main():
    salida, t_manip_min = sys.argv[1], float(sys.argv[2])
    c = cerebro(hilos=1)
    r = c.red
    fam_q = np.array([familia(r, q) if r.pr_regla[q] != nk.R_FIJA else '' for q in range(r.n_proy)])
    P = np.load(os.path.join(DATOS, f'{salida}_perturbacion.npz'))
    pq, pc, pa, pd = P['q'], P['clave'], P['antes'], P['despues']
    pk = pq.astype(np.int64) * (1 << 40) + pc            # clave (proyección, origen, destino)
    orden = np.argsort(pk)
    pk, pq, pa, pd = pk[orden], pq[orden], pa[orden], pd[orden]
    _, inv, veces = np.unique(pk, return_inverse=True, return_counts=True)
    p_unica = veces[inv] == 1
    fotos = sorted(glob.glob(os.path.join(DATOS, f'{salida}_foto_*.npz')),
                   key=lambda f: float(re.search(r'_foto_([\d.]+)\.npz', f).group(1)))
    out = {}
    for f in fotos:
        tm = float(re.search(r'_foto_([\d.]+)\.npz', f).group(1))
        if tm <= t_manip_min:
            continue
        F = np.load(f)
        fk = F['q'].astype(np.int64) * (1 << 40) + F['clave']
        fk, iu, fn = np.unique(fk, return_index=True, return_counts=True)
        fw = F['w'][iu]
        fl = F['wl'][iu] if 'wl' in F else None
        pos = np.searchsorted(fk, pk)
        pos[pos >= fk.size] = fk.size - 1
        vive = fk[pos] == pk
        unica = vive & p_unica & (fn[pos] == 1)
        fila = {}
        for fam in sorted(set(fam_q[pq])):
            m = fam_q[pq] == fam
            v = m & vive
            u = m & unica
            imp = pd[u] - pa[u]
            cam = fw[pos[u]] - pa[u]
            sube, baja = imp > 0, imp < 0
            def queda(sel, cam=cam):
                return float((cam[sel] * imp[sel]).sum() / (imp[sel] ** 2).sum()) if sel.any() else None
            fila[fam] = dict(perturbadas=int(m.sum()), medidas=int(u.sum()), sobreviven=round(float(v.sum() / max(1, m.sum())), 3),
                             queda=queda(np.ones(imp.size, bool)), queda_subidas=queda(sube), queda_bajadas=queda(baja),
                             sobreviven_subidas=round(float((v & (pd > pa)).sum() / max(1, (m & (pd > pa)).sum())), 3),
                             sobreviven_bajadas=round(float((v & (pd < pa)).sum() / max(1, (m & (pd < pa)).sum())), 3))
            if fl is not None:
                fila[fam]['queda_lento'] = queda(np.ones(imp.size, bool), fl[pos[u]] - pa[u])
        out[f'{tm - t_manip_min:g}'] = fila
        print(f'\n+{tm - t_manip_min:g} min')
        for fam, x in fila.items():
            print(f"  {fam:32s} n {x['perturbadas']:7d}  sobreviven {100 * x['sobreviven']:5.1f} % (↑ {100 * x['sobreviven_subidas']:5.1f}, ↓ {100 * x['sobreviven_bajadas']:5.1f})  "
                  f"queda del cambio {x['queda']:.2f} (↑ {x['queda_subidas']:.2f}, ↓ {x['queda_bajadas']:.2f})"
                  + (f"  en el lento {x['queda_lento']:.2f}" if 'queda_lento' in x else ''))
    # las sinapsis que nadie tocó: cuánto se parece su peso al de la primera foto
    print('\nSinapsis sin tocar: correlación del peso con el de la primera foto (y cuántas siguen)')
    F0 = np.load(fotos[0])
    t0 = float(re.search(r'_foto_([\d.]+)\.npz', fotos[0]).group(1))
    k0 = F0['q'].astype(np.int64) * (1 << 40) + F0['clave']
    k0, iu, n0 = np.unique(k0, return_index=True, return_counts=True)
    w0, q0 = F0['w'][iu], F0['q'][iu]
    libre = ~np.isin(k0, pk) & (n0 == 1)
    k0, w0, q0 = k0[libre], w0[libre], q0[libre]
    out['sin_tocar'] = {}
    for f in fotos[1:]:
        tm = float(re.search(r'_foto_([\d.]+)\.npz', f).group(1))
        F = np.load(f)
        fk = F['q'].astype(np.int64) * (1 << 40) + F['clave']
        fk, iu, fn = np.unique(fk, return_index=True, return_counts=True)
        fw = F['w'][iu]
        pos = np.searchsorted(fk, k0)
        pos[pos >= fk.size] = fk.size - 1
        vive = (fk[pos] == k0) & (fn[pos] == 1)
        fila = {}
        for fam in sorted(set(fam_q[q0])):
            m = fam_q[q0] == fam
            v = m & vive
            if v.sum() < 30:
                continue
            fila[fam] = dict(siguen=round(float(v.sum() / m.sum()), 3),
                             correlacion=round(float(np.corrcoef(w0[v], fw[pos[v]])[0, 1]), 3),
                             cambio_medio=round(float(np.abs(fw[pos[v]] - w0[v]).mean()), 4),
                             desviacion=round(float(w0[m].std()), 4))
        out['sin_tocar'][f'{tm - t0:g}'] = fila
        print(f'  +{tm - t0:g} min: ' + '; '.join(f"{k} r {x['correlacion']:.2f} ({100 * x['siguen']:.0f} %, |Δw| {x['cambio_medio']:.3f})" for k, x in fila.items()))
    guardar(f'{salida}_memoria', out)


if __name__ == '__main__':
    main()
