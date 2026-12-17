# -*- coding: utf-8 -*-
"""M1. La cadena del aprendizaje por premio, eslabón a eslabón, en la situación del operante.

Graba cada tic (50 ms): el movimiento de las dos manos, las gotas, la señal de dopamina que ve la regla de
tres factores, la traza de elegibilidad de las sinapsis corteza -> putamen, y la actividad de cada estación
de la vía motora (M1, putamen, pálido, tálamo, motoneuronas).  Se analiza con m1_analizar.py.

    python m1_cadena_operante.py SALIDA MODO MINUTOS [CARPETA_CEREBRO] [PLASTICIDAD]
"""
import math
import os
import sys
import time

import numpy as np

from comun import DATOS, PLANTILLA, cerebro, sinapsis, nk

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from entrenamiento.operante import (DT_MS, GOTA, TAU_GOTA_MS, REFRACTARIO_S, PERCENTIL, VENTANA_S, MINIMO,
                                    observacion, medida)


def main():
    salida, modo, minutos = sys.argv[1], sys.argv[2], float(sys.argv[3])
    carpeta = sys.argv[4] if len(sys.argv) > 4 else PLANTILLA
    plast = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
    ritmo = float(sys.argv[6]) if len(sys.argv) > 6 else 19.5
    from cerebro.interfaz import Cuerpo
    c = cerebro(carpeta, hilos=3)
    r = c.red
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = plast
    c.sueno.fija = 0.0
    for _ in range(400):
        cu.paso(observacion(0.0))
    # ---- lo que se graba
    grupos = {}

    def pob(clave, nombre, grupo=None, zona=None):
        a, b = r.rango(nombre, grupo)
        if zona is not None:
            i = r.idx[nombre]
            H = int(r.pop_alto[i])
            n = b - a
            W = (n + H - 1) // H
            px = (np.arange(n) // H + 0.5) / W
            idx = a + np.nonzero((px >= zona[0]) & (px < zona[1]))[0]
        else:
            idx = np.arange(a, b)
        grupos[clave] = idx

    def proyectan(origen, destino, grupos_d):
        """Neuronas de `origen` con alguna sinapsis sobre los grupos `grupos_d` de `destino`."""
        dst = np.concatenate([np.arange(*r.rango(destino, g)) for g in grupos_d])
        out = set()
        for q in range(r.n_proy):
            if r.nombres[int(r.pr_src[q])] != origen or r.nombres[int(r.pr_dst[q])] != destino:
                continue
            clave, _, _ = sinapsis(c, q)
            s, j = clave // r.N, clave % r.N
            out.update((r.pop_ini[int(r.pr_src[q])] + s[np.isin(j, dst)]).tolist())
        return np.array(sorted(out), np.int64)

    for h in 'ID':
        pob(f'm1_et_{h}', f'ctx.m1.{h}.L5_ET')
        otro = 'D' if h == 'I' else 'I'
        grupos[f'm1_et_brazo_{h}'] = proyectan(f'ctx.m1.{h}.L5_ET', f'sal.medular.{otro}.motoneuronas',
                                                ('hombro_flexor', 'codo_flexor'))
        pob(f'm1_it_{h}', f'ctx.m1.{h}.L5_IT')
        pob(f'put_d1_{h}', f'gb.putamen.{h}.dMSN')
        pob(f'put_d2_{h}', f'gb.putamen.{h}.iMSN')
        pob(f'gpi_{h}', f'gb.gpi.{h}.GABA')
        pob(f'vl_{h}', f'tal.vl.{h}.TC')
        pob(f'vta_{h}', f'gb.vta.{h}.DA')
        pob(f'snc_{h}', f'gb.snc.{h}.DA')
        for m in ('hombro_flexor', 'hombro_extensor', 'codo_flexor', 'codo_extensor'):
            pob(f'moto_{m}_{h}', f'sal.medular.{h}.motoneuronas', m)
    claves = sorted(grupos)
    tam = {k: int(grupos[k].size) for k in claves}
    print('neuronas por grupo:', tam, flush=True)
    comp = {f'{reg}_{h}': c.q.c_idx[(reg, h)] for reg in ('putamen', 'accumbens') for h in 'ID'
            if (reg, h) in c.q.c_idx}
    i_da = c.q.i_da
    # proyecciones corteza -> putamen por hemisferio del putamen y tipo
    proys = {}
    for q in c.q.q_da:
        d = r.nombres[int(r.pr_dst[q])]
        if '.putamen.' in d:
            h = d.split('.')[2]
            t = 'd1' if d.endswith('dMSN') else 'd2'
            proys.setdefault(f'{t}_{h}', []).append(int(q))
    n_tics = int(minutos * 60000 / DT_MS)
    cols = (['mano_D', 'mano_I', 'gota', 'gusto', 'umbral', 'vigilia']
            + [f'hz_{k}' for k in claves]
            + [f'd_{k}' for k in comp] + [f'DA_{k}' for k in comp] + [f'fda_{k}' for k in proys]
            + [f'e_{k}' for k in proys] + [f'eabs_{k}' for k in proys] + [f'w_{k}' for k in proys])
    X = np.zeros((n_tics, len(cols)), np.float32)
    col = {n: i for i, n in enumerate(cols)}
    import collections
    historia = collections.deque(maxlen=int(VENTANA_S * 1000 / DT_MS))
    rng = np.random.default_rng(1)
    k_gota = math.exp(-DT_MS / TAU_GOTA_MS)
    refr = int(REFRACTARIO_S * 1000 / DT_MS)
    p_azar = ritmo / 60.0 * DT_MS / 1000.0
    gusto, espera, previo, umbral = 0.0, 0, 0.0, MINIMO
    prev = {k: r.cuenta[grupos[k]].sum() for k in claves}
    t0 = time.time()
    for k in range(n_tics):
        accion = cu.paso(observacion(gusto, k * DT_MS / 1000.0))
        x, ctl = medida(accion, 'mano')
        gusto *= k_gota
        espera = max(0, espera - 1)
        if len(historia) > 200:
            umbral = max(MINIMO, float(np.percentile(historia, PERCENTIL)))
        historia.append(x)
        dar = False
        if modo == 'contingente':
            dar = espera == 0 and x > umbral and previo <= umbral
        elif modo == 'azar':
            dar = espera == 0 and rng.random() < p_azar
        if dar:
            gusto += GOTA
            espera = refr
        previo = x
        f = X[k]
        f[col['mano_D']], f[col['mano_I']], f[col['gota']], f[col['gusto']] = x, ctl, float(dar), gusto
        f[col['umbral']], f[col['vigilia']] = umbral, c.sueno.vigilia
        for g in claves:
            s = r.cuenta[grupos[g]].sum()
            f[col[f'hz_{g}']] = (s - prev[g]) / (max(1, tam[g]) * DT_MS * 1e-3)
            prev[g] = s
        for g, ci in comp.items():
            f[col[f'd_{g}']] = c.q.d_da[ci]
            f[col[f'DA_{g}']] = c.q.C[i_da, ci] / c.q.C0[i_da, ci]
        for g, qs in proys.items():
            es, ws = [], []
            for q in qs:
                _, w, e = sinapsis(c, q)
                es.append(e)
                ws.append(w)
            e, w = np.concatenate(es), np.concatenate(ws)
            f[col[f'e_{g}']], f[col[f'eabs_{g}']], f[col[f'w_{g}']] = e.mean(), np.abs(e).mean(), w.mean()
            f[col[f'fda_{g}']] = float(np.mean(r.pr_fda[qs]))
        if (k + 1) % 1200 == 0:
            print(f'  {(k + 1) * DT_MS / 60000:.0f} min  ({time.time() - t0:.0f} s)  mano D {X[k - 1199:k + 1, 0].mean():.4f} '
                  f'I {X[k - 1199:k + 1, 1].mean():.4f}  gotas {int(X[k - 1199:k + 1, 2].sum())}', flush=True)
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), X=X, cols=np.array(cols), tam=np.array([tam[k] for k in claves]),
                        claves=np.array(claves), dt_ms=DT_MS)
    print('guardado', salida, flush=True)


if __name__ == '__main__':
    main()
