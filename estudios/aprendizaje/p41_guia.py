# -*- coding: utf-8 -*-
"""p41: ¿aprende el cerebro de la guía del maestro?

Entrena una lección con el maestro llevando el cuerpo (control compartido, con el α del entrenamiento) y mide
antes y después SIN maestro (α = 0) y sin aprender: el acierto de la intención y el error de cada articulación.
El control es el mismo cerebro con las fibras paralelas de las microzonas sin plasticidad (control=1): el
reflejo tendinoso cede igual durante la guía, pero nada puede quedar aprendido en el cerebelo.

    CEREBRO_GUIA="ib=0.3,zonas=1" PLANTILLA=datos/estado_p40_ib0.3_zonas1_e0.1 \
        python p41_guia.py SALIDA leccion=descansar minutos=10 [control=1] [alfa=auto|1] [evaluaciones=3] [pausa=mirar:5,dormir:5]

memoria=1 activa además el aprendizaje por premio del operante (Cerebro.activar_memoria con las opciones de p37).
"""
import json
import os
import sys
import time

import numpy as np

from p38_imitacion import DATOS, Grabadora, grupos, preparar

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
from cerebro.interfaz.efectores import SEGMENTOS                # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402
from entrenamiento.sesion import LADOS                          # noqa: E402

ALFA_MIN = 0.2


def main(salida, op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    control = op.get('control', '0') == '1'
    zonas = [i for i, pr in enumerate(r.proys) if pr.destino.startswith('cbl.zonas.') and pr.regla == 'cerebelo']
    if control:
        r.pr_eta0[zonas] = 0.0
    print(f"{'CONTROL (las microzonas no aprenden)' if control else 'las microzonas aprenden'}: {len(zonas)} proyecciones",
          flush=True)
    if op.get('memoria') == '1':
        # el aprendizaje por premio con el que aprende el operante (p37): memoria de dos velocidades, permiso
        # global y consigna de la capa de salida de la corteza motora.  El entrenamiento no lo activaba.
        c.activar_memoria(n_rafaga=3, banda_da=0.5, banda_na=0.5, tau_vuelta_s=600.0, tau_cons_s=40.0, tau_permiso_s=10.0,
                          k_permiso=1.0, banda_global=0.46, media_da_s=60.0, consigna=float(op.get('consigna', 0.003)),
                          consigna_pobs=op.get('consigna_pobs', 'ctx.m1.*.L5_ET').replace('+', ' '))
        print('aprendizaje por premio activado (memoria, permiso y consigna)', flush=True)
    gr = Grabadora(s, grupos(r))
    if op.get('premio'):                       # premio=azar: las mismas gotas en número, sin relación con lo que hace; ninguno
        s.premio.modo = op['premio']
        print(f"premio: {op['premio']}", flush=True)
    # foco=D.hombro+D.codo: solo esas articulaciones cuentan para el premio y para la medida (como en el operante)
    foco = None
    if op.get('foco'):
        from entrenamiento.lecciones import Relevantes
        foco = Relevantes(articulaciones=[(LADOS.index(x.split('.')[0]), SEGMENTOS.index(x.split('.')[1])) for x in op['foco'].split('+')])
        print(f"foco: {op['foco']}", flush=True)

    def leccion(nombre, rng):
        lec = LECCIONES[nombre](s.m, rng)
        if foco is not None:
            lec.relevantes = foco
        return lec
    nombres = op.get('leccion', 'descansar').split(',')
    minutos, neval = float(op.get('minutos', 10)), int(op.get('evaluaciones', 3))
    res = []

    def evalua(fase, cond):
        gr.cond = cond
        for li, nombre in enumerate(nombres):
            for ep in range(neval):
                lec = leccion(nombre, np.random.default_rng(1000 + ep))
                gr.enganchar(lec, li, ep)
                x = s.episodio(lec, 0.0, entrenar=False)
                res.append(dict(x, fase=fase))
                print(f"{fase:<8} {nombre:<13} acierto {x['acierto']:.4f}  parte {x['parte']:+.4f}", flush=True)

    evalua('antes', 0)
    gr.cond = 1
    t0 = time.time()
    for li, nombre in enumerate(nombres):
        hecho, k, ema = 0.0, 0, None
        alfa = 1.0 if op.get('alfa', 'auto') == 'auto' else float(op['alfa'])
        while hecho < minutos * 60.0:
            lec = leccion(nombre, s.rng)
            gr.enganchar(lec, li, k)
            x = s.episodio(lec, alfa, entrenar=True)
            res.append(dict(x, fase='entrena'))
            hecho += x['segundos']
            k += 1
            print(f"entrena  {nombre:<13} α {alfa:.2f}  acierto {x['acierto']:.4f}  parte {x['parte']:+.4f}  premios {x['premios']:>2}"
                  f"  ({time.time() - t0:.0f} s)", flush=True)
            if op.get('alfa', 'auto') == 'auto' and x['parte'] is not None:
                ema = x['parte'] if ema is None else 0.7 * ema + 0.3 * x['parte']
                alfa = min(1.0, max(ALFA_MIN, 1.0 - ema))
    evalua('después', 2)
    # retención: pausa="mirar:5,dormir:5" -> minutos de otra vida sin maestro ni premio, con el aprendizaje en
    # marcha como en la vida diaria, y volver a medir tras cada tramo
    if op.get('pausa'):
        paso0 = s.premio.paso
        s.premio.paso = lambda ganancia: False
        gr.cond = 3
        for trozo in op['pausa'].split(','):
            otra, mins = trozo.split(':')
            hecho = 0.0
            while hecho < float(mins) * 60.0:
                hecho += s.episodio(LECCIONES[otra](s.m, s.rng), 0.0, entrenar=True)['segundos']
            evalua(f'tras {mins} min de {otra}', 4)
            gr.cond = 3
        s.premio.paso = paso0
    gr.guardar(salida, modo='guia', lecciones=nombres, control=control, resultados=res)
    resumen(salida)


def resumen(salida):
    z = np.load(os.path.join(DATOS, salida + '.npz'), allow_pickle=False)
    meta = json.loads(str(z['meta']))
    F, C, claves, tam = z['filas'], z['cuentas'], [str(x) for x in z['claves']], z['tam']
    nombres_q = [f'{seg}_{l}' for l in LADOS for seg in SEGMENTOS]
    qc, g = F[:, 7:27], F[:, 27:47]
    print(f"\n{salida}: {'CONTROL' if meta.get('control') else 'aprende'}")
    for li, nombre in enumerate(meta['lecciones']):
        fila = {}
        for cond, fase in ((0, 'antes'), (2, 'después')):
            m = (F[:, 0] == li) & (F[:, 2] == cond)
            ok = ~np.isnan(g[m])
            err = np.where(ok, np.abs(qc[m] - g[m]), np.nan)
            sig = np.where(ok, qc[m] - g[m], np.nan)
            with np.errstate(all='ignore'):
                fila[fase] = (np.nanmean(err, 0), np.nanmean(sig, 0), ok.mean(0))
        ac = {f: np.mean([x['acierto'] for x in meta['resultados'] if x['fase'] == f and x['leccion'] == nombre]) for f in ('antes', 'después')}
        print(f"{nombre}: acierto sin maestro {ac['antes']:.4f} -> {ac['después']:.4f}  ({ac['después'] - ac['antes']:+.4f})")
        pa = {f: np.mean([x['parte'] for x in meta['resultados'] if x['fase'] == f and x['leccion'] == nombre and x['parte'] is not None]) for f in ('antes', 'después')}
        print(f"   parte del movimiento que hace solo: {pa['antes']:+.4f} -> {pa['después']:+.4f}")
        for f in dict.fromkeys(x['fase'] for x in meta['resultados'] if x['fase'].startswith('tras ')):
            v = np.mean([x['acierto'] for x in meta['resultados'] if x['fase'] == f and x['leccion'] == nombre])
            print(f"   retención, {f}: {v:.4f}  (queda {100 * (v - ac['antes']) / (ac['después'] - ac['antes']):.0f} % de lo ganado)")
        e0, s0, n0 = fila['antes']
        e1, s1, _ = fila['después']
        orden = np.argsort(-np.nan_to_num(e0 * (n0 > 0.2)))[:8]
        print('   articulación     falta antes  falta después   cambio   (intención - maestro: antes / después)')
        for j in orden:
            if n0[j] > 0.2:
                print(f'   {nombres_q[j]:<14}  {e0[j]:10.3f}  {e1[j]:12.3f}  {e1[j] - e0[j]:+7.3f}   {s0[j]:+.3f} / {s1[j]:+.3f}')
    cadena(salida, F, C, claves, tam, nombres_q)


def cadena(salida, F, C, claves, tam, nombres_q, n=6):
    """Cada eslabón de la microzona, por músculo: órgano tendinoso del antagonista -> oliva -> Purkinje -> núcleo ->
    premotoras.  Tasas (Hz) sin maestro antes, durante la guía y sin maestro después, y cuánto sigue cada eslabón
    a la falta de ese músculo durante la guía (correlación en tramos de 1 s)."""
    hz = np.vstack([np.zeros((1, C.shape[1])), np.diff(C.astype(np.float64), axis=0)]) / (tam[None, :] * 0.05)
    col = {k: i for i, k in enumerate(claves)}
    qc, g = F[:, 7:27], F[:, 27:47]
    cond = F[:, 2]
    guia = cond == 1
    with np.errstate(all='ignore'):
        falta = np.nanmean(np.abs(qc[guia] - g[guia]), 0)
    orden = [j for j in np.argsort(-np.nan_to_num(falta)) if not np.isnan(falta[j])][:n]

    def tramos(x, m):
        x = x[m]
        k = (x.shape[0] // 20) * 20
        return np.nanmean(x[:k].reshape(-1, 20), 1)

    print('\n   músculo (falta = lo que le falta por contraerse)      tendón antag.      oliva          Purkinje         núcleo        núcleo rojo       premotoras')
    print('                                                        antes/guía/desp · r   (igual en cada columna)')
    for j in orden:
        art = nombres_q[j]
        seg, lado = art.rsplit('_', 1)
        otro = 'D' if lado == 'I' else 'I'
        err = qc[:, j] - g[:, j]                      # > 0: la intención está más flexionada que el maestro
        for tipo, signo in (('flexor', -1.0), ('extensor', 1.0)):
            anta = 'extensor' if tipo == 'flexor' else 'flexor'
            f = np.maximum(signo * err, 0.0)          # lo que a este músculo le falta por contraerse
            celdas = []
            for clave in (f'ib_{seg}_{anta}_{lado}', f'oz_{seg}_{tipo}_{otro}', f'pz_{seg}_{tipo}_{lado}', f'nz_{seg}_{tipo}_{lado}',
                          f'rz_{seg}_{tipo}_{otro}', f'pm_{seg}_{tipo}_{lado}'):
                if clave not in col:
                    celdas.append('      -      ')
                    continue
                h = hz[:, col[clave]]
                t = [h[cond == c].mean() for c in (0, 1, 2)]
                celdas.append(f'{t[0]:5.1f}/{t[1]:5.1f}/{t[2]:5.1f}')
            print(f'   {art + " " + tipo:<24} falta {np.nanmean(f[guia]):.3f}   ' + '   '.join(celdas))


if __name__ == '__main__':
    if sys.argv[1] == 'resumen':
        resumen(sys.argv[2])
    else:
        main(sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:]))
