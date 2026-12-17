# -*- coding: utf-8 -*-
"""El crédito del premio: qué hacían las neuronas de salida de M1 justo antes de cada gota, y cuándo llega la
dopamina a M1.

Una sesión contingente corta (la gota por subir la mano derecha) grabando cada 50 ms las espigas de tres grupos
de la capa de salida de la M1 izquierda (el mapa de los flexores del brazo derecho, el de sus extensores y el
resto), la mano, las gotas y la señal de dopamina de M1 y del putamen.  Después, la media alrededor de cada
gota: el exceso de disparo de cada grupo antes de la gota es lo que la regla de premio puede apuntarle.

    python p22_credito.py SALIDA MINUTOS [clave=valor ...]      (las opciones de p14_operante.py)"""
import collections
import math
import os
import sys

import numpy as np

import comun
from comun import DATOS, cerebro, guardar

sys.path.insert(0, comun.RAIZ)
from entrenamiento.operante import (DT_MS, GOTA, MINIMO, PERCENTIL, REFRACTARIO_S, TAU_GOTA_MS, VENTANA_S, medida,
                                    observacion)
from p15_precede import grupos_de


def main():
    salida, minutos = sys.argv[1], float(sys.argv[2])
    op = dict(n_rafaga='3', banda_da='0.5', banda_na='0.5', banda_global='0.46', tau_permiso='10', tau_cons='40',
              media_da='60', aclimatar='2', memoria='1', marca='0', coincidencia='0', trazas='0', eta_m1='1')
    op.update(x.split('=') for x in sys.argv[3:])
    from cerebro.interfaz import Cuerpo
    comun.preparar_cuerpo()
    c = cerebro(hilos=int(os.environ.get('HILOS', '6')))
    r = c.red
    g = grupos_de(c)
    a, b = r.rango('ctx.m1.I.L5_ET')
    G = {'brazo': g['m1_et_brazo_I'], 'ext': g.get('m1_et_ext_I', np.zeros(0, np.int64))}
    G['resto'] = np.setdiff1d(np.arange(a, b), np.concatenate(list(G.values())))
    for k in ('pm_codo_flexor_D', 'pm_codo_extensor_D', 'moto_codo_flexor_D', 'moto_codo_extensor_D'):
        if k in g:
            G[k] = g[k]
    G = {k: v for k, v in G.items() if v.size}
    c.vigilar(np.concatenate(list(G.values())))
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = 2.0
    c.sueno.fija = 0.0
    if op['memoria'] == '1':
        c.activar_memoria(n_rafaga=int(op['n_rafaga']), banda_da=float(op['banda_da']), banda_na=float(op['banda_na']),
                          tau_cons_s=float(op['tau_cons']), tau_permiso_s=float(op['tau_permiso']),
                          banda_global=float(op['banda_global']), media_da_s=float(op['media_da']),
                          marca_s=float(op['marca']), coincidencia=op['coincidencia'] == '1')
    if float(op['eta_m1']) != 1.0:
        from cerebro import nucleo as nk
        T = r.idx['ctx.m1.I.L5_ET']
        for h in 'ID':
            T = r.idx[f'ctx.m1.{h}.L5_ET']
            q = np.nonzero((r.pr_dst == T) & ((r.pr_regla == nk.R_DA_D1) | (r.pr_regla == nk.R_DA_D2)))[0]
            r.pr_eta0[q] *= float(op['eta_m1'])
    hf = r.pp_hf.copy()
    r.pp_hf[:] = np.where((hf > 0.0) & (hf < 1.0), 1.0, hf)
    for k in range(int(float(op['aclimatar']) * 60000 / DT_MS)):
        cu.paso(observacion(0.0, k * DT_MS / 1000.0))
    r.pp_hf[:] = hf
    comp = {k: c.q.c_idx[k] for k in c.q.c_idx if k[1] == 'I' and k[0] in ('m1', 'putamen')}
    print(salida, comun.ETIQUETA, 'compartimentos', comp, {k: int(v.size) for k, v in G.items()}, flush=True)
    n = int(minutos * 60000 / DT_MS)
    hist = collections.deque(maxlen=int(VENTANA_S * 1000 / DT_MS))
    k_gota = math.exp(-DT_MS / TAU_GOTA_MS)
    refr = int(REFRACTARIO_S * 1000 / DT_MS)
    gusto, espera, previo, umbral = 0.0, 0, 0.0, MINIMO
    claves = list(G)
    # las sinapsis con regla de premio sobre la capa de salida de la M1 izquierda, por grupo de la neurona de
    # destino: su marca (e1), su traza (e2) y su peso, cada paso
    tz = []
    if op['trazas'] == '1':
        from cerebro import nucleo as nk
        c.al_dia('syn_tgt', 'syn_cnt')
        pr_K, pr_off, pr_coff, pr_eoff = r.PRO[2], r.PRO[3], r.PRO[4], r.PRO[5]
        grupo = np.full(r.n_din, -1, np.int64)
        for gi, nom in enumerate(('brazo', 'ext', 'resto')):
            grupo[G[nom]] = gi
        T = r.idx['ctx.m1.I.L5_ET']
        for p in np.nonzero((r.pr_dst == T) & ((r.pr_regla == nk.R_DA_D1) | (r.pr_regla == nk.R_DA_D2)))[0]:
            nS, K = int(r.pop_n[r.pr_src[p]]), int(pr_K[p])
            off, eoff = int(pr_off[p]), int(pr_eoff[p])
            cnt = r.syn_cnt[int(pr_coff[p]):int(pr_coff[p]) + nS]
            val = (np.arange(K)[None, :] < cnt[:, None]).ravel()
            gr = np.where(val, grupo[r.syn_tgt[off:off + nS * K]], -1)
            tz.append((off, eoff, nS * K, [np.nonzero(gr == gi)[0] for gi in range(3)]))
        print('  sinapsis seguidas:', [sum(int(t[3][gi].size) for t in tz) for gi in range(3)], 'en', len(tz), 'proyecciones',
              'umbral', [float(r.PRO[13][p]) for p in np.nonzero((r.pr_dst == T) & (r.pr_regla == nk.R_DA_D1))[0][:3]], flush=True)
    ntz = 9 if tz else 0
    X = np.zeros((n, 3 + len(claves) + len(comp) + ntz), np.float32)
    cta = {k: c.cuentas(v).sum() for k, v in G.items()}
    for k in range(n):
        accion = cu.paso(observacion(gusto, k * DT_MS / 1000.0))
        x, ctl = medida(accion, 'mano')
        gusto *= k_gota
        espera = max(0, espera - 1)
        if len(hist) > 200:
            umbral = max(MINIMO, float(np.percentile(hist, PERCENTIL)))
        hist.append(x)
        dar = k > 1200 and espera == 0 and x > umbral and previo <= umbral
        if dar:
            gusto += GOTA
            espera = refr
        previo = x
        fila = [x, ctl, float(dar)]
        for kk in claves:
            n1 = c.cuentas(G[kk]).sum()
            fila.append(float(n1 - cta[kk]) / (G[kk].size * DT_MS * 1e-3))
            cta[kk] = n1
        fila += [float(c.q.d_da[i]) for i in comp.values()]
        if tz:
            sm = np.zeros((3, 3))
            nn = np.zeros(3)
            for off, eoff, m, ids in tz:
                if c.gpu is not None:
                    c.gpu.flujo.synchronize()
                    e1 = c.gpu.d_SE[eoff:eoff + m].copy_to_host()
                    e2 = c.gpu.d_SE2[eoff:eoff + m].copy_to_host() if c._dec1 > 0 else e1
                    w = c.gpu.d_SW[off:off + m].copy_to_host()
                else:
                    e1, w = r.syn_e[eoff:eoff + m], r.syn_w[off:off + m]
                    e2 = c._syn_e2[eoff:eoff + m] if c._dec1 > 0 else e1
                for gi in range(3):
                    sm[0, gi] += e1[ids[gi]].sum(dtype=np.float64)
                    sm[1, gi] += e2[ids[gi]].sum(dtype=np.float64)
                    sm[2, gi] += w[ids[gi]].sum(dtype=np.float64)
                    nn[gi] += ids[gi].size
            fila += list((sm / np.maximum(nn, 1)).ravel())
        X[k] = fila
    nombres = claves + [f'da_{k[0]}' for k in comp]
    if tz:
        nombres += [f'{a}_{b}' for a in ('e1', 'e2', 'w') for b in ('brazo', 'ext', 'resto')]
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), X=X, claves=np.array(nombres))
    analizar(X, nombres)


def analizar(X, claves):
    s = 1000.0 / DT_MS
    ev = np.nonzero(X[:, 2] > 0)[0]
    ev = ev[(ev > 3 * s) & (ev < len(X) - 3 * s)]
    print(f'{len(ev)} gotas')
    lags = [(-2.0, -1.0), (-1.0, -0.6), (-0.6, -0.4), (-0.4, -0.2), (-0.2, 0.0), (0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 1.0), (1.0, 2.0)]
    print(f"{'':22s} {'media':>7s} " + ' '.join(f'{a:+.1f}..{b:+.1f}' for a, b in lags))
    for j, nom in enumerate(['mano'] + claves):
        col = 0 if j == 0 else 2 + j
        x = X[:, col]
        m, sd = float(x.mean()), float(x.std())
        fila = []
        for a, b in lags:
            v = np.mean([x[e + int(a * s):e + int(b * s)].mean() for e in ev])
            fila.append(v - m if nom[:3] in ('da_', 'e1_', 'e2_', 'w_b', 'w_e', 'w_r') or nom == 'mano' else (v / m - 1.0) * 100.0)
        if nom[:3] in ('da_', 'e1_', 'e2_', 'w_b', 'w_e', 'w_r') or nom == 'mano':
            print(f'{nom:22s} {m:7.3f} ' + ' '.join(f'{v:+10.4f}' for v in fila))
        else:
            print(f'{nom:22s} {m:7.2f} ' + ' '.join(f'{v:+9.0f}%' for v in fila))


if __name__ == '__main__':
    if len(sys.argv) == 2:
        z = np.load(os.path.join(DATOS, sys.argv[1] + '.npz'))
        analizar(z['X'], [str(x) for x in z['claves']])
    else:
        main()
