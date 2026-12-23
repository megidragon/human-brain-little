# -*- coding: utf-8 -*-
"""P115. ¿Disparan las neuronas cada una a su aire, o a la vez?

En una corteza despierta las neuronas vecinas disparan casi sin ponerse de acuerdo (correlaciones por pares de 0,01 a 0,1:
Cohen y Kohn 2011).  Si un área entera sube y baja a la vez, lo que cada neurona aporta se pierde: promediar mil neuronas no
quita ruido, y lo que baja a los músculos es una sacudida, no una orden.

El cuerpo suelto y de pie, sin aprendizaje.  Cuenta las espigas de cada población cada 10 ms y da, para cada una:
  Hz        tasa media
  golpes    lo mismo que el vaivén, en ventanas de 10 ms, en proporción a lo que daría el azar (1: sin golpes)
  vaivén    desviación típica de la tasa del grupo en ventanas de 100 ms, en proporción a su media
  Fano      varianza / media de las espigas del grupo en 100 ms (1: cada una a su aire)
  ρ         correlación media por pares que da ese Fano: (Fano - 1) / (n - 1)
  pico      la frecuencia que más pesa en el vaivén, y la parte de la varianza que cae cerca de ella

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p115_sincronia.py [seg=20] [pobs=ctx.m1,ctx.v1]
                                                                                        [callar=pob,...] [cortar=origen>destino,...]
                                                                                        [golgi=0.05] [golgi_tau=ms]
"""
import json
import os
import sys
import time

import numpy as np

from p38_imitacion import DATOS, preparar

from entrenamiento.lecciones import LECCIONES                   # noqa: E402

GRUPOS = ('ctx.m1.I.', 'ctx.s1.I.', 'ctx.v1.I.', 'ctx.a1.I.', 'ctx.premotor.I.', 'ctx.sma.I.', 'ctx.dlpfc.I.', 'ctx.a5.I.', 'tal.vl.I.', 'tal.vpl.I.', 'tal.lgn.I.', 'tal.trn.I.',
          'gb.putamen.I.', 'gb.gpi.I.', 'gb.snr.I.', 'pon.np.I.', 'cbl.ant.I.', 'cbl.VI.I.', 'cbl.zonas.I.', 'mes.rojo.I.', 'bul.oliva.I.', 'med.premotora.I.',
          'sal.medular.I.', 'pon.lc', 'mes.vta', 'ent.propio.I', 'ent.tendon.I')


def main(op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    pref = tuple(op['pobs'].split(',')) if op.get('pobs') else GRUPOS
    pobs = [p for p in range(r.n_pop) if r.nombres[p].startswith(pref) and r.pop_n[p] > 1]
    lec = LECCIONES['andar'](s.m, np.random.default_rng(1000))
    lec.duracion_s = float(op.get('seg', 20))
    # callar=pob,...  poblaciones a las que se les quita la voz;  cortar=origen>destino,...  sinapsis a cero (por prefijos)
    if op.get('callar') or op.get('cortar'):
        c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
        c.al_dia('ibias', 'syn_w')
        for p in filter(None, op.get('callar', '').split(',')):
            for i in c.ids(p):
                a, b = r.rango(r.nombres[i])
                r.ibias[a:b] -= 40.0
        for x in filter(None, op.get('cortar', '').split(',')):
            o, d = x.split('>')
            for q, pr in enumerate(r.proys):
                if pr.origen.startswith(o) and pr.destino.startswith(d):
                    a = int(r.pr_off[q])
                    r.syn_w[a:a + int(r.pr_K[q]) * int(r.pop_n[r.pr_src[q]])] = 0.0
                    print('cortada', pr.origen, '>', pr.destino, pr.via)
        c.a_la_tarjeta('ibias')
        c.a_la_tarjeta('syn_w')
    if op.get('golgi'):                                       # otra fuerza y otra memoria del freno de Golgi
        c._golgi[c._golgi > 0] = float(op['golgi'])
    if op.get('golgi_tau'):
        c.golgi_tau_ms = float(op['golgi_tau'])
    C = []
    ciclo0 = c.avanzar

    def avanzar(ms, *a, **k):
        # la cuenta de espigas por población sale del anillo de los últimos 128 ms: se lee cada 10 ms
        hecho = 0
        while hecho < ms:
            x = ciclo0(min(10, ms - hecho), *a, **k)
            hecho += 10
            ran = [(c.t - 1 - j) & (r.r_anillo - 1) for j in range(10)]
            if c.gpu is not None:
                c.gpu.anillo_reciente(ran)
            C.append([sum(int(r.anillo_off[q, p + 1] - r.anillo_off[q, p]) for q in ran) for p in pobs])
        return x
    c.avanzar = avanzar
    t0 = time.time()
    s.episodio(lec, 0.0, entrenar=False)
    C = np.array(C, float)[100:]
    n10 = len(C) // 10 * 10
    W = C[:n10].reshape(-1, 10, len(pobs)).sum(1)
    print(f'{len(C) / 100:.0f} s ({time.time() - t0:.0f} s de reloj)')
    f = np.fft.rfftfreq(len(C), 0.01)
    filas = {}
    for i, p in enumerate(pobs):
        n, x = int(r.pop_n[p]), W[:, i]
        if x.sum() < 20:
            continue
        P = np.abs(np.fft.rfft(C[:, i] - C[:, i].mean())) ** 2
        P[f < 0.3] = 0
        Ps = np.convolve(P, np.ones(7) / 7, 'same')
        k = int(np.argmax(Ps))
        cerca = P[(f > f[k] * 0.75) & (f < f[k] * 1.33)].sum() / max(P.sum(), 1e-9)
        fano = x.var() / x.mean()
        golpes = C[:, i].std() / max(np.sqrt(C[:, i].mean()), 1e-9)
        filas[r.nombres[p]] = dict(golpes=golpes, n=n, hz=x.mean() / n / 0.1, vaiven=x.std() / x.mean(), fano=fano, rho=(fano - 1) / (n - 1), pico=float(f[k]), cerca=float(cerca))
        v = filas[r.nombres[p]]
        print(f"{r.nombres[p]:<30} {n:7d}  {v['hz']:7.2f} Hz  golpes {golpes:5.1f}  vaivén {v['vaiven']:5.2f}  Fano {fano:8.1f}  ρ {v['rho']:+.4f}  pico {v['pico']:5.1f} Hz ({cerca:.2f})", flush=True)
    if op.get('salida'):
        np.savez_compressed(os.path.join(DATOS, op['salida'] + '.npz'), C=C.astype(np.int32), nombres=np.array([r.nombres[p] for p in pobs]),
                            n=np.array([int(r.pop_n[p]) for p in pobs]), filas=json.dumps(filas))


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
