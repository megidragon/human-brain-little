# -*- coding: utf-8 -*-
"""Grabadora general del estudio: la situación del operante con manipulaciones y fotos de los pesos.

    python grabar.py SALIDA MODO MINUTOS [clave=valor ...]

MODO: contingente | azar | nada.  Opciones:
  cerebro=CARPETA   estado de partida (la plantilla del 2 %)
  plast=2           plasticidad (la de los bots)
  compresion=72     reloj lento (72 en el entrenamiento, 18 en el servidor): marca el recambio de sinapsis
  estructural=1     crecimiento y poda (0: cableado congelado)
  homeo=1           homeostasis (0: congelada)
  aprende=1         plasticidad sináptica (0: congelada)
  manip=            techo | perturbar | sesgo_flexores | corriente_d1 | corriente_m1   (a los t_manip segundos)
  t_manip=60  dur_manip=120  I=3
  fotos=0,1,2,5     minutos en los que se guarda una foto de todos los pesos plásticos
  hilos=3
  memoria=0         1: el ensayo de P1 y P2 (Cerebro.activar_memoria), con
                    n_rafaga=3  banda_da=0.5  banda_na=0.5  tau_vuelta=600  tau_cons=60  (segundos de red)
  lento=1           con memoria=1 y manip=perturbar: la perturbación se pone también en el peso lento (una
                    memoria ya consolidada); 0: solo en el rápido (una memoria reciente)
"""
import collections
import math
import os
import sys
import time

import numpy as np

from comun import DATOS, PLANTILLA, REGLAS, cerebro, sinapsis, nk

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from entrenamiento.operante import (DT_MS, GOTA, TAU_GOTA_MS, REFRACTARIO_S, PERCENTIL, VENTANA_S, MINIMO,
                                    observacion, medida)


def foto(c, ruta):
    r = c.red
    qs, cl, ws = [], [], []
    for q in range(r.n_proy):
        if r.pr_regla[q] == nk.R_FIJA:
            continue
        clave, w, _ = sinapsis(c, q)
        qs.append(np.full(clave.size, q, np.int32))
        cl.append(clave)
        ws.append(w.astype(np.float32))
    extra = {}
    if c.memoria:
        extra['wl'] = np.concatenate([pesos_lentos(c, q) for q in range(r.n_proy) if r.pr_regla[q] != nk.R_FIJA])
    np.savez_compressed(ruta, q=np.concatenate(qs), clave=np.concatenate(cl), w=np.concatenate(ws), **extra)


def pesos_lentos(c, q):
    """El peso lento, relativo al máximo, de las sinapsis de la proyección q, en el orden de comun.sinapsis."""
    r = c.red
    S = int(r.pr_src[q])
    nS, K, off, coff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
    cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
    n = int(cnt.sum())
    s = np.repeat(np.arange(nS, dtype=np.int64), cnt)
    k = np.arange(n, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    return (c.peso_lento[off + s * K + k] / r.pr_wmax[q]).astype(np.float32)


def main():
    salida, modo, minutos = sys.argv[1], sys.argv[2], float(sys.argv[3])
    op = dict(cerebro=PLANTILLA, plast='2', compresion='72', estructural='1', homeo='1', aprende='1', manip='',
              t_manip='60', dur_manip='120', I='3', fotos='', hilos='3', ritmo='19.5',
              memoria='0', n_rafaga='3', banda_da='0.5', banda_na='0.5', tau_vuelta='600', tau_cons='60', tau_permiso='0', k_permiso='1', banda_global='0', lento='1')
    for a in sys.argv[4:]:
        k, v = a.split('=', 1)
        op[k] = v
    from cerebro.interfaz import Cuerpo
    c = cerebro(op['cerebro'], hilos=int(op['hilos']))
    r = c.red
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=float(op['compresion']), deglucion='refleja', detalle='minimo')
    c.q.plast = float(op['plast'])
    c.sueno.fija = 0.0
    for _ in range(400):
        cu.paso(observacion(0.0))
    if op['estructural'] == '0':
        c.estructural = False
    if op['homeo'] == '0':
        c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
    if op['aprende'] == '0':
        c.aprendizaje = False
    if op['memoria'] == '1':
        c.activar_memoria(n_rafaga=int(op['n_rafaga']), banda_da=float(op['banda_da']), banda_na=float(op['banda_na']),
                          tau_vuelta_s=float(op['tau_vuelta']), tau_cons_s=float(op['tau_cons']),
                          tau_permiso_s=float(op['tau_permiso']), k_permiso=float(op['k_permiso']), banda_global=float(op['banda_global']))
    grupos = {}

    def pob(clave, nombre, grupo=None):
        a, b = r.rango(nombre, grupo)
        grupos[clave] = np.arange(a, b)

    def proyectan(origen, destino, grupos_d):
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
        otro = 'D' if h == 'I' else 'I'
        pob(f'm1_et_{h}', f'ctx.m1.{h}.L5_ET')
        grupos[f'm1_et_brazo_{h}'] = proyectan(f'ctx.m1.{h}.L5_ET', f'sal.medular.{otro}.motoneuronas',
                                                ('hombro_flexor', 'codo_flexor'))
        pob(f'm1_it_{h}', f'ctx.m1.{h}.L5_IT')
        pob(f'm1_l23_{h}', f'ctx.m1.{h}.L23_IT')
        pob(f'put_d1_{h}', f'gb.putamen.{h}.dMSN')
        pob(f'put_d2_{h}', f'gb.putamen.{h}.iMSN')
        pob(f'gpe_{h}', f'gb.gpe.{h}.GABA')
        pob(f'gpi_{h}', f'gb.gpi.{h}.GABA')
        pob(f'vl_{h}', f'tal.vl.{h}.TC')
        pob(f'vta_{h}', f'gb.vta.{h}.DA')
        pob(f'snc_{h}', f'gb.snc.{h}.DA')
        for m in ('hombro_flexor', 'hombro_extensor', 'codo_flexor', 'codo_extensor'):
            pob(f'moto_{m}_{h}', f'sal.medular.{h}.motoneuronas', m)
    claves = sorted(grupos)
    tam = {k: int(grupos[k].size) for k in claves}
    comp = {f'{reg}_{h}': c.q.c_idx[(reg, h)] for reg in ('putamen', 'accumbens') for h in 'ID'
            if (reg, h) in c.q.c_idx}
    i_da = c.q.i_da
    proys = {}
    for q in c.q.q_da:
        d = r.nombres[int(r.pr_dst[q])]
        if '.putamen.' in d:
            proys.setdefault(('d1' if d.endswith('dMSN') else 'd2') + '_' + d.split('.')[2], []).append(int(q))
    n_tics = int(minutos * 60000 / DT_MS)
    cols = (['mano_D', 'mano_I', 'gota', 'gusto', 'umbral', 'vigilia', 'permiso', 'permiso_max']
            + [f'hz_{k}' for k in claves] + [f'esc_{k}' for k in claves] + [f'ibias_{k}' for k in claves]
            + [f'd_{k}' for k in comp] + [f'DA_{k}' for k in comp] + [f'fda_{k}' for k in proys]
            + [f'e_{k}' for k in proys] + [f'eabs_{k}' for k in proys] + [f'w_{k}' for k in proys])
    X = np.zeros((n_tics, len(cols)), np.float32)
    col = {n: i for i, n in enumerate(cols)}
    fotos = sorted(float(x) for x in op['fotos'].split(',') if x)
    historia = collections.deque(maxlen=int(VENTANA_S * 1000 / DT_MS))
    rng = np.random.default_rng(1)
    k_gota = math.exp(-DT_MS / TAU_GOTA_MS)
    refr = int(REFRACTARIO_S * 1000 / DT_MS)
    p_azar = float(op['ritmo']) / 60.0 * DT_MS / 1000.0
    gusto, espera, previo, umbral = 0.0, 0, 0.0, MINIMO
    prev = {k: r.cuenta[grupos[k]].sum() for k in claves}
    k_manip = int(float(op['t_manip']) * 1000 / DT_MS)
    k_fin = k_manip + int(float(op['dur_manip']) * 1000 / DT_MS)
    I = float(op['I'])
    donde = {'corriente_d1': 'gb.putamen.I.dMSN', 'corriente_m1': 'ctx.m1.I.L5_ET',
             'corriente_moto': 'sal.medular.D.motoneuronas'}
    print(salida, modo, minutos, {k: v for k, v in op.items() if k != 'cerebro'}, flush=True)
    t0 = time.time()
    for k in range(n_tics):
        if fotos and k * DT_MS / 60000.0 >= fotos[0]:
            foto(c, os.path.join(DATOS, f'{salida}_foto_{fotos[0]:g}.npz'))
            fotos.pop(0)
        if op['manip'] and k == k_manip:
            if op['manip'] == 'perturbar':
                # una «memoria» puesta a mano: al 5 % de las sinapsis plásticas se les sube el peso a 0,9 y a otro
                # 5 % se les baja a 0,15.  Las fotos siguientes dicen cuánto queda de ese cambio.
                rp = np.random.default_rng(7)
                qs_, cl_, an_, de_ = [], [], [], []
                for q in range(r.n_proy):
                    if r.pr_regla[q] == nk.R_FIJA:
                        continue
                    S = int(r.pr_src[q])
                    nS, K, off, coff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
                    cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
                    n = int(cnt.sum())
                    if n == 0:
                        continue
                    ss = np.repeat(np.arange(nS, dtype=np.int64), cnt)
                    kk = np.arange(n, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
                    idx = off + ss * K + kk
                    u = rp.random(n)
                    antes = r.syn_w[idx] / r.pr_wmax[q]
                    r.syn_w[idx[u < 0.05]] = 0.9 * r.pr_wmax[q]
                    r.syn_w[idx[(u >= 0.05) & (u < 0.10)]] = 0.15 * r.pr_wmax[q]
                    if c.memoria and op['lento'] == '1':
                        c.peso_lento[idx[u < 0.05]] = 0.9 * r.pr_wmax[q]
                        c.peso_lento[idx[(u >= 0.05) & (u < 0.10)]] = 0.15 * r.pr_wmax[q]
                    m = u < 0.10
                    qs_.append(np.full(int(m.sum()), q, np.int32))
                    cl_.append((ss * np.int64(r.N) + r.syn_tgt[idx].astype(np.int64))[m])
                    an_.append(antes[m].astype(np.float32))
                    de_.append((r.syn_w[idx] / r.pr_wmax[q])[m].astype(np.float32))
                np.savez_compressed(os.path.join(DATOS, f'{salida}_perturbacion.npz'), q=np.concatenate(qs_),
                                    clave=np.concatenate(cl_), antes=np.concatenate(an_), despues=np.concatenate(de_))
            elif op['manip'] == 'sesgo_flexores':
                # una orden sostenida a los flexores del hombro y del codo derechos (corriente a sus motoneuronas)
                flex = np.concatenate([grupos['moto_hombro_flexor_D'], grupos['moto_codo_flexor_D']])
                r.ibias[flex] += I
            elif op['manip'] == 'techo':
                # lo máximo que la regla de tres factores podría dejar: corteza -> vía directa del putamen izquierdo
                # al tope, corteza -> vía indirecta al 10 %.  Esas sinapsis ya no cambian.
                for q in c.q.q_da:
                    d = r.nombres[int(r.pr_dst[q])]
                    if d in ('gb.putamen.I.dMSN', 'gb.putamen.I.iMSN'):
                        S = int(r.pr_src[q])
                        nS, K, off = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q])
                        r.syn_w[off:off + nS * K] = r.pr_wmax[q] * (1.0 if d.endswith('dMSN') else 0.1)
                        r.pr_eta0[q] = 0.0
            else:
                c.corriente(donde[op['manip']], I)
            print(f'  manipulación {op["manip"]} a los {k * DT_MS / 1000:.0f} s', flush=True)
        if op['manip'].startswith('corriente') and k == k_fin:
            c.corriente(donde[op['manip']], 0.0)
        if op['manip'] == 'sesgo_flexores' and k == k_fin:
            r.ibias[np.concatenate([grupos['moto_hombro_flexor_D'], grupos['moto_codo_flexor_D']])] -= I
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
        if c.memoria and hasattr(c, 'permiso'):
            f[col['permiso']], f[col['permiso_max']] = c.permiso.mean(), c.permiso.max()
        for g in claves:
            idx = grupos[g]
            s = r.cuenta[idx].sum()
            f[col[f'hz_{g}']] = (s - prev[g]) / (max(1, tam[g]) * DT_MS * 1e-3)
            prev[g] = s
            if k % 20 == 0 and idx.size:
                f[col[f'esc_{g}']], f[col[f'ibias_{g}']] = r.esc[idx].mean(), r.ibias[idx].mean()
            elif k:
                f[col[f'esc_{g}']], f[col[f'ibias_{g}']] = X[k - 1, col[f'esc_{g}']], X[k - 1, col[f'ibias_{g}']]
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
    if fotos:
        foto(c, os.path.join(DATOS, f'{salida}_foto_{minutos:g}.npz'))
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), X=X, cols=np.array(cols), tam=np.array([tam[k] for k in claves]),
                        claves=np.array(claves), dt_ms=DT_MS)
    print('guardado', salida, flush=True)


if __name__ == '__main__':
    main()
