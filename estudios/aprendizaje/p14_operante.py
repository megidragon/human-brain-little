# -*- coding: utf-8 -*-
"""El operante de la mano con todo junto: la vía del premio nueva, las reglas que callan, el peso lento y el
permiso global.  Mismo cuerpo, misma gota y mismo criterio que entrenamiento/operante.py.

    [ESCALA=0.1 DISPOSITIVO=gpu P7=...] python p14_operante.py SALIDA MODO MINUTOS [clave=valor ...]

MODO: contingente (gota cuando la mano derecha sube por encima de su percentil 90 del último minuto) | azar
(las mismas gotas, sin relación con la mano) | nada.  Opciones: memoria=1, las de Cerebro.activar_memoria
(n_rafaga, banda_da, banda_global, tau_permiso, k_permiso, tau_cons, tau_vuelta), ritmo (gotas por minuto al
azar), plast, linea (minutos sin gotas antes y después, para medir la mano).

Cada minuto: la altura media de la mano derecha (la premiada) y de la izquierda (el control), las gotas, el
permiso, y cada 5 minutos el peso medio, rápido y lento, de M1 sobre el putamen de cada lado y cada vía."""
import collections
import math
import os
import sys
import time

import numpy as np

import comun
from comun import DATOS, cerebro, guardar, nk

sys.path.insert(0, comun.RAIZ)
from entrenamiento.operante import (DT_MS, GOTA, HECHO, MINIMO, PERCENTIL, REFRACTARIO_S, TAU_GOTA_MS, VENTANA_S,
                                    medida, observacion)


BRAZO = {}
EXT = {}


def pesos(c):
    """Peso medio (relativo al máximo), rápido y lento, de M1 sobre el putamen, por lado y vía; y aparte el de
    las neuronas de salida de M1 que dan a los flexores del brazo contrario («brazo») y el de las demás."""
    r = c.red
    c.al_dia('syn_w', 'syn_cnt', 'syn_tgt')
    if not BRAZO:
        from p15_precede import grupos_de
        g = grupos_de(c)
        BRAZO.update({h: g[f'm1_et_brazo_{h}'] for h in 'ID'})
        EXT.update({h: g.get(f'm1_et_ext_{h}', np.zeros(0, np.int64)) for h in 'ID'})
    L = c.peso_lento
    out = {}
    for h in 'ID':
        for via, tipo in (('directa', 'dMSN'), ('indirecta', 'iMSN')):
            src = c.ids(f'ctx.m1.{h}.L5_IT ctx.m1.{h}.L5_ET')
            dst = c.ids(f'gb.putamen.{h}.{tipo}')
            ac = {'': [0.0, 0.0, 0], ' brazo': [0.0, 0.0, 0], ' resto': [0.0, 0.0, 0]}
            for q in np.nonzero(np.isin(r.pr_src, src) & np.isin(r.pr_dst, dst) & (r.pr_regla != nk.R_FIJA))[0]:
                S = int(r.pr_src[q])
                nS, K, off, coff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
                cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
                k = int(cnt.sum())
                if k == 0:
                    continue
                s = np.repeat(np.arange(nS, dtype=np.int64), cnt)
                idx = off + s * K + np.arange(k, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
                w = r.syn_w[idx] / r.pr_wmax[q]
                wl = L[idx] / r.pr_wmax[q] if L is not None else w
                es = np.isin(r.pop_ini[S] + s, BRAZO[h])
                sel = [('', np.ones(k, bool))]
                if r.nombres[S].endswith('.L5_ET'):
                    sel += [(' brazo', es), (' resto', ~es)]
                for nom, m in sel:
                    ac[nom][0] += float(w[m].sum())
                    ac[nom][1] += float(wl[m].sum())
                    ac[nom][2] += int(m.sum())
            for nom, (sw, sl, n) in ac.items():
                out[f'{via} {h}{nom}'] = (sw / max(1, n), sl / max(1, n) if L is not None else None, n)
        # las sinapsis que aprenden por premio sobre la capa de salida de M1 (si el genoma las tiene), según
        # la neurona que las recibe: las del brazo o las demás
        T = r.idx[f'ctx.m1.{h}.L5_ET']
        ac = {'brazo': [0.0, 0.0, 0], 'ext': [0.0, 0.0, 0], 'resto': [0.0, 0.0, 0]}
        for q in np.nonzero((r.pr_dst == T) & ((r.pr_regla == nk.R_DA_D1) | (r.pr_regla == nk.R_DA_D2)))[0]:
            S = int(r.pr_src[q])
            nS, K, off, coff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q])
            cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
            k = int(cnt.sum())
            if k == 0:
                continue
            sx = np.repeat(np.arange(nS, dtype=np.int64), cnt)
            idx = off + sx * K + np.arange(k, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
            w = r.syn_w[idx] / r.pr_wmax[q]
            wl = L[idx] / r.pr_wmax[q] if L is not None else w
            es = np.isin(r.syn_tgt[idx], BRAZO[h])
            ex = np.isin(r.syn_tgt[idx], EXT[h])
            for nom, m in (('brazo', es), ('ext', ex), ('resto', ~es & ~ex)):
                ac[nom][0] += float(w[m].sum())
                ac[nom][1] += float(wl[m].sum())
                ac[nom][2] += int(m.sum())
        for nom, (sw, sl, n) in ac.items():
            if n:
                out[f'sobre M1 {h} {nom}'] = (sw / n, sl / n if L is not None else None, n)
    return out


def main():
    salida, modo, minutos = sys.argv[1], sys.argv[2], float(sys.argv[3])
    op = dict(memoria='1', plast='2', n_rafaga='3', banda_da='0.35', banda_na='0.5', banda_global='0.28', tau_permiso='10',
              k_permiso='1', tau_cons='40', tau_vuelta='600', ritmo='10', linea='3', gotas='', media_da='0', aclimatar='0', marca='0', desfase='7.3', eta_m1='1', coincidencia='0', intrinseca='0', marca_i='0.15', traza_i='0.6', tope_i='6', sin_h='', consigna='0', consigna_pobs='ctx.m1.*.L5_ET')
    for a in sys.argv[4:]:
        k, v = a.split('=', 1)
        op[k] = v
    from cerebro.interfaz import Cuerpo
    comun.preparar_cuerpo()
    c = cerebro(hilos=int(os.environ.get('HILOS', '6')))
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = float(op['plast'])
    c.sueno.fija = 0.0
    if op.get('zonas') == '0':                    # las microzonas del cerebelo no aprenden (como el control de p41)
        z = [i for i, pr in enumerate(c.red.proys) if pr.destino.startswith('cbl.zonas.') and pr.regla == 'cerebelo']
        c.red.pr_eta0[z] = 0.0
        print(f'microzonas sin plasticidad: {len(z)} proyecciones', flush=True)
    for _ in range(400):
        cu.paso(observacion(0.0))
    if op['memoria'] == '1':
        c.activar_memoria(n_rafaga=int(op['n_rafaga']), banda_da=float(op['banda_da']), banda_na=float(op['banda_na']),
                          tau_vuelta_s=float(op['tau_vuelta']), tau_cons_s=float(op['tau_cons']),
                          tau_permiso_s=float(op['tau_permiso']), k_permiso=float(op['k_permiso']),
                          banda_global=float(op['banda_global']), media_da_s=float(op['media_da']),
                          marca_s=float(op['marca']), coincidencia=op['coincidencia'] == '1',
                          consigna=float(op['consigna']), consigna_pobs=op['consigna_pobs'],
                          sube_da=float(op.get('sube_da', 0.0)), explora=float(op.get('explora', 0)), explora_mapa=float(op.get('explora_mapa', 0)))
    # las gotas de otra sesión (control acoplado): los mismos instantes, sin relación con la mano
    if float(op['eta_m1']) != 1.0:
        # la tasa de aprendizaje de la regla de premio sobre la capa de salida de M1, sin rehacer el cerebro
        r = c.red
        for h in 'ID':
            T = r.idx[f'ctx.m1.{h}.L5_ET']
            q = np.nonzero((r.pr_dst == T) & ((r.pr_regla == nk.R_DA_D1) | (r.pr_regla == nk.R_DA_D2)))[0]
            r.pr_eta0[q] *= float(op['eta_m1'])
    linea = int(float(op['linea']) * 60000 / DT_MS)
    total = int(minutos * 60000 / DT_MS)
    ajenas = None
    if op['gotas']:
        # el motor es determinista: con las gotas en los mismos instantes la sesión se repetiría idéntica y
        # seguirían cayendo tras cada subida de la mano.  Se desplazan unos segundos (en círculo, dentro del
        # tramo con gotas): mismos intervalos, sin relación con lo que hace la mano
        gg = np.load(os.path.join(DATOS, op['gotas'] + '.npz'))['gotas'].astype(np.int64)
        des = int(float(op['desfase']) * 1000 / DT_MS)
        ajenas = set((linea + (gg - linea + des) % total).tolist())
    # cola=M: minutos sin gotas tras el tramo premiado (por omisión, los de la línea base): la retención
    n_tics = total + linea + (int(float(op['cola']) * 60000 / DT_MS) if op.get('cola') else linea)
    por_min = int(60000 / DT_MS)
    historia = collections.deque(maxlen=int(VENTANA_S * 1000 / DT_MS))
    rng = np.random.default_rng(5)
    p_azar = float(op['ritmo']) / 60.0 * DT_MS / 1000.0
    k_gota = math.exp(-DT_MS / TAU_GOTA_MS)
    refr = int(REFRACTARIO_S * 1000 / DT_MS)
    gusto, espera, previo, umbral = 0.0, 0, 0.0, MINIMO
    X = np.zeros((n_tics, 5), np.float32)                  # mano D, mano I, gota, permiso, umbral
    filas, fotos, dadas = [], {}, []
    put = [c.q.c_idx[('putamen', h)] for h in 'ID']
    fotos['0'] = pesos(c)
    m1 = {h: BRAZO[h] for h in 'ID'}
    a, b = c.red.rango('ctx.m1.I.L5_ET')
    m1['resto I'] = np.setdiff1d(np.arange(a, b), np.concatenate([BRAZO['I'], EXT['I']]))
    if EXT['I'].size:
        m1['ext I'] = EXT['I']
    # ensayo: excitabilidad propia de las neuronas de salida de M1, escrita por la dopamina (en el anfitrión)
    eta_i = float(op['intrinseca'])
    ET = {h: np.arange(*c.red.rango(f'ctx.m1.{h}.L5_ET')) for h in 'ID'}
    et = np.concatenate([ET['I'], ET['D']])
    lado = np.concatenate([np.zeros(ET['I'].size, np.int64), np.ones(ET['D'].size, np.int64)])
    c.vigilar(et)
    ci = [c.q.c_idx[('m1', h)] for h in 'ID']
    z1, z2, rb, dacc = (np.zeros(et.size) for _ in range(4))
    d_med = np.zeros(2)
    c.al_dia('ibias')
    b0 = c.red.ibias[et].copy()
    d1i, d2i = math.exp(-DT_MS / (1000 * float(op['marca_i']))), math.exp(-DT_MS / (1000 * float(op['traza_i'])))
    pos = {k: np.searchsorted(et, v) for k, v in (('brazo I', BRAZO['I']), ('ext I', EXT['I']), ('brazo D', BRAZO['D']), ('ext D', EXT['D']))}
    pos['resto I'] = np.setdiff1d(np.arange(ET['I'].size), np.concatenate([pos['brazo I'], pos['ext I']]))
    pos['resto D'] = np.setdiff1d(np.arange(ET['I'].size, et.size), np.concatenate([pos['brazo D'], pos['ext D']]))
    cta = {k: c.cuentas(v).sum() for k, v in m1.items()}
    print(salida, modo, minutos, op, comun.ETIQUETA, comun.ESCALA, comun.DISPOSITIVO, flush=True)
    t0 = time.time()
    if float(op['aclimatar']) > 0:
        # antes de medir, unos minutos en la misma situación con la homeostasis de las poblaciones lentas a la
        # velocidad normal: con la suya tardarían la sesión entera en asentarse
        hf = c.red.pp_hf.copy()
        c.red.pp_hf[:] = np.where((hf > 0.0) & (hf < 1.0), 1.0, hf)   # solo las lentas; las que no tienen (sueño, temperatura) siguen sin ella
        for k in range(int(float(op['aclimatar']) * 60000 / DT_MS)):
            cu.paso(observacion(0.0, k * DT_MS / 1000.0))
        c.red.pp_hf[:] = hf
        fotos['0'] = pesos(c)
        cta = {k: c.cuentas(v).sum() for k, v in m1.items()}
        print(f"  aclimatado {op['aclimatar']} min ({time.time() - t0:.0f} s)", flush=True)
    if op['sin_h']:
        # poblaciones sin homeostasis durante la sesión (la cadena que lleva la orden de M1 al músculo): con
        # ella, cada neurona vuelve a su tasa en un minuto y borra cualquier cambio sostenido de la orden
        n_sin = 0
        for nom, i in c.red.idx.items():
            if any(nom.startswith(x) for x in op['sin_h'].split(',')):
                c.red.pp_hf[i] = 0.0
                n_sin += 1
        print(f'  sin homeostasis: {n_sin} poblaciones', flush=True)
    ce = c.cuentas(et).astype(np.float64)
    rb[:] = 0.0
    for k in range(n_tics):
        accion = cu.paso(observacion(gusto, k * DT_MS / 1000.0))
        x, ctl = medida(accion, 'mano')
        gusto *= k_gota
        espera = max(0, espera - 1)
        if len(historia) > 200:
            umbral = max(MINIMO, float(np.percentile(historia, PERCENTIL)))
        historia.append(x)
        dar = False
        if linea <= k < linea + total:
            if ajenas is not None:
                dar = k in ajenas
            elif modo == 'contingente':
                dar = espera == 0 and x > umbral and previo <= umbral
            elif modo == 'azar':
                dar = espera == 0 and rng.random() < p_azar
        if dar:
            gusto += GOTA
            espera = refr
            dadas.append(k)
        previo = x
        if eta_i > 0.0:
            n1 = c.cuentas(et).astype(np.float64)
            xs = n1 - ce
            ce = n1
            if k < 600:                                   # medio minuto para conocer la tasa de cada una
                rb += (xs - rb) / (k + 1.0)
            else:
                rb += (xs - rb) * (DT_MS / 30000.0)
                dd = np.array([float(c.q.d_da[i]) for i in ci])
                fas = np.abs(dd) > float(op['banda_da'])
                dd = np.sign(dd) * np.maximum(np.abs(dd) - float(op['banda_da']), 0.0)
                d_med += (dd - d_med) * (DT_MS / 60000.0)
                dd = dd - d_med
                z1 += xs - rb
                tr = z1 * (1.0 - d1i)
                z1 -= tr
                z2 += np.where(fas[lado], 0.0, tr)
                dacc += eta_i * dd[lado] * z2
                z2 *= d2i
                if (k + 1) % 20 == 0:
                    c.al_dia('ibias')
                    tope = float(op['tope_i'])
                    c.red.ibias[et] = np.clip(c.red.ibias[et] + dacc, b0 - tope, b0 + tope)
                    c.a_la_tarjeta('ibias')
                    dacc[:] = 0.0
        X[k] = (x, ctl, float(dar), float(c.permiso.mean()) if c.memoria and hasattr(c, 'permiso') else 0.0, umbral)
        if (k + 1) % por_min == 0:
            m = (k + 1) // por_min
            b = X[k + 1 - por_min:k + 1]
            fila = dict(minuto=m, mano=float(b[:, 0].mean()), control=float(b[:, 1].mean()),
                        hecho=float((b[:, 0] > HECHO).mean()), hecho_control=float((b[:, 1] > HECHO).mean()),
                        gotas=int(b[:, 2].sum()), permiso=float(b[:, 3].mean()), umbral=float(umbral),
                        vigilia=float(c.sueno.vigilia))
            for kk, v in m1.items():
                n1 = c.cuentas(v).sum()
                fila[f'm1_{kk}'] = float(n1 - cta[kk]) / (v.size * 60.0)
                cta[kk] = n1
            if c._k_cons > 0.0:
                cs = c.consigna[et]
                for kk, v in pos.items():
                    fila[f'cons_{kk}'] = float(np.exp(np.log(cs[v]).mean())) if v.size else 1.0
                print('      consigna: ' + '  '.join(f"{kk} {fila[f'cons_{kk}']:.3f}" for kk in pos), flush=True)
            if eta_i > 0.0:
                c.al_dia('ibias')
                db = c.red.ibias[et] - b0
                for kk, v in pos.items():
                    fila[f'exc_{kk}'] = float(db[v].mean()) if v.size else 0.0
                print('      excitabilidad: ' + '  '.join(f"{kk} {fila[f'exc_{kk}']:+.3f}" for kk in pos), flush=True)
            filas.append(fila)
            print(f"  min {m:3d}  mano {fila['mano']:+.4f}  control {fila['control']:+.4f}  hecho {fila['hecho']:.3f} / "
                  f"{fila['hecho_control']:.3f}  gotas {fila['gotas']:2d}  permiso {fila['permiso']:.2f}  umbral {umbral:.4f}  "
                  f"M1 brazo I {fila['m1_I']:.2f} resto {fila['m1_resto I']:.2f} D {fila['m1_D']:.2f}  ({time.time() - t0:.0f} s)", flush=True)
            if m % 5 == 0 or k + 1 == n_tics:
                fotos[str(m)] = pesos(c)
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), X=X, gotas=np.array(dadas, np.int64), dt=DT_MS)
    print()
    print(f"{'M1 -> putamen':16s}" + ''.join(f'{m + " min":>17s}' for m in fotos))
    for nom in fotos['0']:
        print(f'{nom:16s}' + ''.join(
            f"{fotos[m][nom][0]:9.4f}/" + (f"{fotos[m][nom][1]:.4f} " if fotos[m][nom][1] is not None else '   -   ')
            for m in fotos))
    print('(rápido/lento)')
    guardar(salida, dict(modo=modo, minutos=minutos, op=op, etiqueta=comun.ETIQUETA, escala=comun.ESCALA,
                         filas=filas, pesos=fotos, gotas=len(dadas)))


if __name__ == '__main__':
    main()
