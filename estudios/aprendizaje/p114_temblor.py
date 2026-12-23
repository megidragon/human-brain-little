# -*- coding: utf-8 -*-
"""P114. ¿De dónde sale el temblor del cuerpo en reposo?

El cuerpo suelto y de pie, con la homeostasis y el aprendizaje parados.  Se calla un eslabón cada vez (una corriente de -40 a
sus neuronas, o sus sinapsis a 0), se dejan 2 s para asentarse y se miden `seg` segundos:
  temblor     cuánto se mueve cada articulación (desviación típica, en recorridos; media de las 20)
  adelante    los metros por minuto que hace un cuerpo que solo tiembla: en total, y restando los que retrocede
  motoneuronas  su tasa, y la desviación de la diferencia entre cada músculo y su contrario (suavizada 200 ms)

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p114_temblor.py [seg=8] [solo=nada/m1/sin sentirse]
"""
import sys
import time

import numpy as np

from p38_imitacion import Grabadora, grupos, preparar

from cerebro.genoma.aprendizaje import ORDEN                    # noqa: E402
from cerebro.genoma.salidas import SEGMENTOS                    # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402

# lo que se calla en cada prueba: poblaciones (corriente) y proyecciones (origen, destino)
PRUEBAS = [
    ('nada', [], []),
    ('m1', ['ctx.m1.*.L5_ET'], []),
    ('rojo', ['mes.rojo.*.zonas'], []),
    ('m1+rojo', ['ctx.m1.*.L5_ET', 'mes.rojo.*.zonas'], []),
    ('recurrencia', [], [('med.premotora.', 'med.premotora.')]),
    ('husos', [], [('ent.propio.', 'med.'), ('ent.propio.', 'sal.')]),
    ('tendones', ['ent.tendon.*.cuerpo'], []),
    ('ia', ['med.ia.*.GABA'], []),
    ('premotoras', ['med.premotora.*.glu'], []),
    # sin cortar nada, pero sin que el cerebro sienta que se mueve: ¿es un bucle o ruido de dentro?
    ('sin sentirse', [], []),
    ('sin sentirse ni ver', [], []),
    ('sin sentirse, m1', ['ctx.m1.*.L5_ET'], []),
    ('sin sentirse, rojo', ['mes.rojo.*.zonas'], []),
]
QUIETO = {f'{x}_{l}': dict(angulo=0.0, velocidad=0.0, carga=0.0) for x in SEGMENTOS for l in 'ID'}


def main(op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    G = grupos(r)
    gr = Grabadora(s, G)
    c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
    c.al_dia('ibias', 'syn_w')
    base, seg = r.ibias.copy(), float(op.get('seg', 8))
    col = {k: i for i, k in enumerate(gr.claves)}
    w = np.exp(-np.arange(20) / 4.0)
    w /= w.sum()
    solo = op.get('solo', '').split('/') if op.get('solo') else None
    paso0, ciego = cu.paso, dict(sentir=True, ver=True, vista=None)

    def paso(obs):
        if not ciego['sentir']:
            obs = {k: v for k, v in obs.items() if k not in ('tacto', 'cabeza')}
            obs['articulaciones'] = QUIETO
        if not ciego['ver']:
            ciego['vista'] = ciego['vista'] or obs['vista']
            obs = dict(obs, vista=ciego['vista'])
        return paso0(obs)
    cu.paso = paso
    for nombre, pobs, proys in PRUEBAS:
        if solo and nombre not in solo:
            continue
        t0 = time.time()
        ciego.update(sentir='sin sentirse' not in nombre, ver='ni ver' not in nombre)
        r.ibias[:] = base
        for p in pobs:
            for i in c.ids(p):
                a, b = r.rango(r.nombres[i])
                r.ibias[a:b] -= 40.0
        c.a_la_tarjeta('ibias')
        guardado = []
        for q, pr in enumerate(r.proys):
            if any(pr.origen.startswith(o) and pr.destino.startswith(d) for o, d in proys):
                a, b = int(r.pr_off[q]), int(r.pr_off[q]) + int(r.pr_K[q]) * int(r.pop_n[r.pr_src[q]])
                guardado.append((a, b, r.syn_w[a:b].copy()))
                r.syn_w[a:b] = 0.0
        if guardado:
            c.a_la_tarjeta('syn_w')
        lec = LECCIONES['andar'](s.m, np.random.default_rng(1000))
        lec.duracion_s = seg + 2.0
        gr.filas, gr.cuentas = [], []
        gr.enganchar(lec, 0, 0)
        res = s.episodio(lec, 0.0, entrenar=False)
        for a, b, x in guardado:
            r.syn_w[a:b] = x
        if guardado:
            c.a_la_tarjeta('syn_w')
        Q = np.array(gr.filas)[40:, 7:27]
        hz = np.diff(np.array(gr.cuentas, np.float64)[39:], axis=0) / gr.tam / 0.05      # las cuentas son acumuladas
        moto = np.stack([hz[:, col[f'moto_{m}_{h}']] for h in 'ID' for m in ORDEN], 1)
        dif = np.concatenate([moto[:, 20 * l:20 * l + 10] - moto[:, 20 * l + 10:20 * l + 20] for l in (0, 1)], 1)
        dif = np.stack([np.convolve(dif[:, j], w)[:len(dif)] for j in range(20)], 1)
        pm = np.mean([hz[:, col[f'pm_{m}_{h}']].mean() for h in 'ID' for m in ORDEN])
        print(f"{nombre:<19} temblor {Q.std(0).mean():.3f}  postura {np.abs(Q.mean(0)).mean():.3f}  metros/min {res['metros_por_minuto']:5.1f}, adelante {res['adelante_por_minuto']:+5.1f}"
              f"  premotoras {pm:5.2f} Hz  motoneuronas {moto.mean():5.2f} Hz, desviación {dif.std(0).mean():5.2f} Hz   ({time.time() - t0:.0f} s)", flush=True)


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
