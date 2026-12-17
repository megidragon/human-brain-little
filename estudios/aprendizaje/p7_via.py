# -*- coding: utf-8 -*-
"""La vía del premio eslabón a eslabón: reposo y respuesta a una gota dulce, del ganglio del gusto a la dopamina.

    [P7=... | P6_...] python p7_via.py [gotas=40] [reposo_s=120]

Mismo cuerpo y misma gota que el operante (0,8 con caída de 400 ms).  Primero el reposo y después una gota
cada 4 s.  Para cada eslabón: tasa de reposo, su variación en tramos de 50 ms y de 0,5 s, y la tasa máxima de la
respuesta media a la gota.  Para la señal de dopamina: ruido de reposo, subida máxima, y en qué fracción de las
gotas el máximo de 1 s supera al de un segundo cualquiera de reposo."""
import math
import os
import sys

import numpy as np

import comun
from comun import cerebro, guardar

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from entrenamiento.operante import DT_MS, GOTA, TAU_GOTA_MS, observacion


def main():
    n_gotas = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    reposo = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
    from cerebro.interfaz import Cuerpo
    c = cerebro(hilos=int(os.environ.get('HILOS', '6')))
    r = c.red
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = 2.0
    c.sueno.fija = 0.0
    esl = {}
    for h in 'ID':
        esl[f'ganglio dulce {h}'] = np.arange(*r.rango(f'ent.gusto.{h}.ganglios', 'dulce'))
        a, b = r.rango(f'bul.nts.{h}.gustativo')
        esl[f'tracto solitario (dulce) {h}'] = np.arange(a, a + max(1, int(round(0.2 * (b - a)))))
        for nom, pob in (('pedunculopontino', 'mes.ppn.{h}.glu'), ('hipotálamo lateral', 'hpt.lh.{h}.glu'),
                         ('tegmental ventral DA', 'gb.vta.{h}.DA'), ('sustancia negra DA', 'gb.snc.{h}.DA'),
                         ('freno rostromedial', 'mes.rmtg.{h}.GABA')):
            esl[f'{nom} {h}'] = np.arange(*r.rango(pob.format(h=h)))
    comp = {f'{reg} {h}': c.q.c_idx[(reg, h)] for reg in ('putamen', 'accumbens') for h in 'ID'}
    claves = list(esl)
    k_rep = int(reposo * 1000 / DT_MS)
    cada = int(4000 / DT_MS)
    n_tics = int(20000 / DT_MS) + k_rep + n_gotas * cada
    k_ini = int(20000 / DT_MS)
    R = np.zeros((n_tics, len(claves)), np.float32)
    D = np.zeros((n_tics, len(comp)), np.float32)
    c.vigilar(np.concatenate([esl[k] for k in claves]))
    prev = [c.cuentas(esl[k]).sum() for k in claves]
    gusto, k_gota = 0.0, math.exp(-DT_MS / TAU_GOTA_MS)
    gotas = []
    for k in range(n_tics):
        if k >= k_ini + k_rep and (k - k_ini - k_rep) % cada == 0:
            gusto += GOTA
            gotas.append(k)
        cu.paso(observacion(gusto, k * DT_MS / 1000.0))
        gusto *= k_gota
        for i, n in enumerate(claves):
            s = c.cuentas(esl[n]).sum()
            R[k, i] = (s - prev[i]) / (esl[n].size * DT_MS * 1e-3)
            prev[i] = s
        D[k] = [c.q.d_da[ci] for ci in comp.values()]
    rep = slice(k_ini, k_ini + k_rep)
    n05, n1, npost = int(500 / DT_MS), int(1000 / DT_MS), int(1500 / DT_MS)
    out = dict(eslabones={}, senal={}, neuronas={k: int(v.size) for k, v in esl.items()})
    print(f'{comun.ETIQUETA if (comun.N_DA or comun.P7) else "el de siempre"}: {len(gotas)} gotas, {reposo:.0f} s de reposo')
    print(f"{'eslabón':32s} {'n':>4s} {'reposo':>8s} {'d.t. 50 ms':>11s} {'d.t. 0,5 s':>11s} {'máx. tras la gota':>18s} {'máx./reposo':>12s}")
    for i, n in enumerate(claves):
        x = R[rep, i]
        v = x[:x.size // n05 * n05].reshape(-1, n05).mean(1)
        curva = np.mean([R[g:g + npost, i] for g in gotas], axis=0)
        e = dict(reposo=float(x.mean()), sd_50ms=float(x.std()), sd_05s=float(v.std()), pico=float(curva.max()),
                 pico_05s=float(np.mean([R[g:g + n05, i].mean() for g in gotas])))
        out['eslabones'][n] = e
        print(f"{n:32s} {esl[n].size:4d} {e['reposo']:8.2f} {e['sd_50ms']:11.2f} {e['sd_05s']:11.2f} {e['pico']:18.2f} {e['pico'] / max(e['reposo'], 1e-9):12.1f}")
    rng = np.random.default_rng(1)
    for j, n in enumerate(comp):
        ds = D[rep, j]
        curva = np.mean([D[g:g + npost, j] for g in gotas], axis=0)
        mg = np.array([D[g:g + n1, j].max() for g in gotas])
        ma = np.array([ds[a:a + n1].max() for a in rng.integers(0, ds.size - n1, 2000)])
        e = dict(sd=float(ds.std()), pico=float(curva.max()), ratio=float(curva.max() / ds.std()),
                 separa=float((mg[:, None] > ma[None, :]).mean()), pico_mediano=float(np.median(mg)), azar_p95=float(np.percentile(ma, 95)),
                 gotas_sobre_p95=float((mg > np.percentile(ma, 95)).mean()))
        out['senal'][n] = e
        print(f"señal de dopamina, {n:12s} ruido {e['sd']:.3f}  subida {e['pico']:+.3f}  = {e['ratio']:.1f} veces;  gota > azar {e['separa']:.2f};  "
              f"gotas por encima del 95 % del reposo: {100 * e['gotas_sobre_p95']:.0f} %")
    guardar(f"p7_via_{comun.ETIQUETA if (comun.N_DA or comun.P7) else 'base'}{comun.SUFIJO}", out)


if __name__ == '__main__':
    main()
