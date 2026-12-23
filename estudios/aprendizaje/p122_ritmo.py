# -*- coding: utf-8 -*-
"""P122. ¿Quién pone el ritmo que sincroniza a las Purkinje?

El cuerpo suelto, sin aprender.  Se cuentan las espigas de cada población cada milisegundo y se saca su espectro, en veces el de un
grupo que disparase al azar con la misma tasa (1 = sin sincronía).  Con miles de neuronas basta una correlación diminuta para que el
total suba y baje: lo que importa es comparar poblaciones y ver en qué banda.  «con granulosas»: coherencia (0-1) con la suma de las
granulosas del lóbulo anterior en la banda de 5 a 20 Hz, y cuánto va por delante (ms).

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p122_ritmo.py [seg=24] [leccion=pasar] [cortes="sin Golgi=cbl.ant.*.golgi>:0/..."] [pobs=patrón,patrón]

cortes: nombre=origen>destino:factor (prefijos, como en p113), separados por «/»; se mide otra vez con cada uno y se devuelve a su sitio.
        «golgi:F» en vez de una vía: la ganancia del control de cada capa de granulosas (simulador._golgi_paso), por F

«capas»: lo que sube y baja la suma de cada población pasada por un filtro de 50 ms, y lo que daría el azar
"""
import sys

import numpy as np
from scipy.signal import coherence, csd, welch

from p38_imitacion import preparar
from p113_aprende import escala_vias

from cerebro.simulador import CICLO                             # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402

POBS = ('ctx.m1.I.L5_ET', 'ctx.m1.I.L5_IT', 'ctx.m1.I.L23', 'ctx.s1.I.L5_ET', 'ctx.v1.I.L23', 'tal.vl.I.TC', 'tal.trn.I.TRN', 'pon.np.I.motor', 'bul.lrn.D.glu',
        'ent.propio.D.cuerpo', 'ent.tacto.D.cuerpo', 'med.marcha.D.centro', 'cbl.ant.D.golgi', 'cbl.VIII.D.golgi', 'cbl.ant.D.granulo', 'cbl.VIII.D.granulo',
        'cbl.zonas.D.mli', 'cbl.zonas.D.purkinje', 'cbl.zonas.D.nucleo', 'mes.rojo.I.zonas', 'med.premotora.D.glu', 'med.premotora.D.brazo', 'sal.medular.D.motoneuronas', 'bul.oliva.I.zonas')
BANDAS = ((0.5, 2), (2, 5), (5, 8), (8, 13), (13, 20), (20, 40), (40, 100))


def main(op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    pobs = [p for p in (op['pobs'].split(',') if 'pobs' in op else POBS) if p in r.nombres]
    donde = np.full(int(r.pop_ini[-1] + r.pop_n[-1]), -1, np.int32)
    for i, p in enumerate(pobs):
        a, b = r.rango(p)
        donde[a:b] = i
    n = np.array([np.diff(r.rango(p))[0] for p in pobs], float)
    cuentas = []

    class Apunta:
        def muestra(self):
            t = c.t
            sls = [(t - CICLO + k) & (r.r_anillo - 1) for k in range(CICLO)]
            if c.gpu is not None:
                c.gpu.anillo_reciente(sls)
            for sl in sls:
                g = donde[r.anillo[sl, :r.anillo_off[sl, -1]]]
                cuentas.append(np.bincount(g[g >= 0], minlength=len(pobs)))
    c.al_dia('syn_w')
    peso = r.syn_w.copy()
    ref = pobs.index('cbl.ant.D.granulo')
    for corte in ['nada'] + [x for x in op.get('cortes', '').split('/') if x]:
        nombre, _, vias_ = corte.partition('=')
        de_golgi, golgi = [x for x in vias_.split(',') if x.startswith('golgi:')], np.copy(c._golgi)
        for x in de_golgi:
            c._golgi = golgi * float(x.split(':')[1])
            print(f'   ganancia del control de las granulosas: {np.unique(c._golgi)}')
        escala_vias(c, ','.join(x for x in vias_.split(',') if x not in de_golgi))
        ap = Apunta()
        cuentas.clear()
        lec = LECCIONES[op.get('leccion', 'pasar')](s.m, np.random.default_rng(700))
        lec.duracion_s = 2.0
        s.episodio(lec, 0.0, entrenar=False)                     # que se asiente
        c.registros.append(ap)
        lec = LECCIONES[op.get('leccion', 'pasar')](s.m, np.random.default_rng(701))
        lec.duracion_s = float(op.get('seg', 24))
        s.episodio(lec, 0.0, entrenar=False)
        c.registros.remove(ap)
        X = np.array(cuentas, float)
        print(f"== {nombre}: {len(X) / 1000:.0f} s\n  {'población':<28}{'neuronas':>9}{'Hz':>7}   " + ''.join(f'{f"{a:g}-{b:g}":>8}' for a, b in BANDAS) + '    pico    con granulosas')
        k50 = np.exp(-np.arange(400) / 50.0) / 50.0
        print('  capas: ' + '  '.join(f"{p.replace('cbl.', '').replace('.D.', ' ').replace('.I.', ' ')} ±{z.std() / z.mean():.1%} (azar ±{1 / np.sqrt(X[:, i].mean() * 100):.1%})" for i, p in enumerate(pobs)
                                     if p.startswith('cbl.') for z in [np.convolve(X[:, i], k50, 'valid')]))
        y = X[:, ref]
        for i, p in enumerate(pobs):
            x = X[:, i]
            if x.sum() < 50:
                continue
            f, P = welch(x, fs=1000, nperseg=2048)
            z = P / (2 * x.mean() / 1000)
            k = (f >= 3) & (f < 60)
            f2, C = coherence(x, y, fs=1000, nperseg=2048)
            b = (f2 >= 5) & (f2 < 20)
            _, S = csd(x, y, fs=1000, nperseg=2048)
            # el retraso: la pendiente de la fase con la frecuencia, pesada por la coherencia
            fase = np.unwrap(np.angle(S[b]))
            pend = np.polyfit(f2[b], fase, 1, w=C[b] + 1e-6)[0]
            print(f"  {p:<28}{n[i]:9.0f}{x.mean() * 1000 / n[i]:7.2f}   " + ''.join(f'{z[(f >= a) & (f < q)].mean():8.1f}' for a, q in BANDAS) +
                  f'  {f[k][np.argmax(z[k])]:5.1f} Hz   {C[b].mean():.2f} {-pend / (2 * np.pi) * 1000:+5.0f} ms', flush=True)
        c._golgi = golgi
        if vias_:
            c.al_dia('syn_w')
            r.syn_w[:] = peso
            c.a_la_tarjeta('syn_w')


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
