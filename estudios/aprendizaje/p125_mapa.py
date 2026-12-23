# -*- coding: utf-8 -*-
"""P125. Lo que quiere hacer el brazo en cada postura, y el error que le llega.

El maestro sujeta el brazo derecho en una rejilla de posturas (hombro y codo), con la mano vacía o con algo dentro.  Sin aprender nada, se
apunta en cada una lo que quiere el cerebro (el cuerpo gemelo que nadie sujeta) y las espigas de las trepadoras del flexor y del extensor de
cada articulación.  Es el mapa de lo que hará suelto: desde cada postura irá hacia lo que quiere en ella.

curso=1   con leccion=fija, además: lo que quiere cada articulación durante la práctica, cada 4 s, y al dejar de aprender (sin cambiar nada más).

Con practica=M practica antes M minutos.  Con leccion=fija practica sin moverse de una postura (fijo=H,C): el error más fácil de corregir.
Lo medido el 23 de diciembre está en datos/p125_mapa.txt, siempre con la mano vacía: con lleva=1 el guion fallaba y no se ha repetido.

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p125_mapa.py [practica=0] [leccion=pasar] [eta=0.03] [etapas=1,2]
        [hombros=-0.2,0.2,0.6] [codos=-0.8,-0.4,0] [lleva=0,1] [seg=4] [vias=...] [plazo=MS] [ayuda=U:E:L] [cerca=Q] [kguia=K]
"""
import sys

import numpy as np

from p38_imitacion import preparar
from p113_aprende import CLAVE, Zonas, cambia_plazo, escala_vias
from p120_ruido import Fija, agrupa

from cerebro.genoma.salidas import SEGMENTOS                    # noqa: E402
from cerebro.simulador import CICLO                             # noqa: E402
from entrenamiento import sesion                                # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402
from entrenamiento.maestro import DEDOS_ABIERTOS, DEDOS_CERRADOS  # noqa: E402
from entrenamiento.sesion import Ayuda                          # noqa: E402

SEGS = ('hombro', 'codo', 'dedos_mano')


class Sujeta(Fija):
    """La misma postura quieta, con algo en la mano si LLEVA."""
    LLEVA = False

    def guion(self):
        o = self.m.sueltos()[0] if self.LLEVA else None
        for g in Fija.guion(self):
            if o is not None:
                if self.m.mano[1] is None:                # como al cogerlo (Mundo._manos)
                    o.mano, o.pos, self.m.mano[1] = 1, None, o
                self.maestro.brazo(g, 1, *self.FIJO, 0.0, DEDOS_CERRADOS)
            else:
                self.maestro.brazo(g, 1, *self.FIJO, 0.0, DEDOS_ABIERTOS)
            yield g


def main(op):
    LECCIONES['fija'], CLAVE['fija'] = Sujeta, 'movidos_por_minuto'
    LECCIONES['recoger'].CERCA_Q = float(op.get('cerca', 0.25))
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    s.rng = np.random.default_rng(101)
    escala_vias(c, op.get('vias'))
    cambia_plazo(c, op.get('plazo'))
    c._golgi = c._golgi * float(op.get('golgi', 1))
    if op.get('kguia'):
        sesion.K_GUIA = float(op['kguia'])
    z = Zonas(c)
    if op.get('eta'):
        r.pr_eta0[z.proy] = float(op['eta'])
    donde, grupo, tam = agrupa(r, SEGS)
    n_g = len(tam)
    cuentas, Q = [], []
    ii = [SEGMENTOS.index(x) for x in SEGS]

    class Apunta:
        def muestra(self):
            t = c.t
            sls = [(t - CICLO + k) & (r.r_anillo - 1) for k in range(CICLO)]
            if c.gpu is not None:
                c.gpu.anillo_reciente(sls)
            x = np.zeros(n_g)
            for sl in sls:
                g = donde[r.anillo[sl, :r.anillo_off[sl, -1]]]
                x += np.bincount(g[g >= 0], minlength=n_g)
            cuentas.append(x)
            Q.append(s.qc[1, ii].copy())
    seg = float(op.get('seg', 4))
    hombros, codos = ([float(x) for x in op.get(k, v).split(',')] for k, v in (('hombros', '-0.2,0.2,0.6'), ('codos', '-0.8,-0.4,0')))
    llevas = [int(x) for x in op.get('lleva', '0').split(',')]

    def mapa(titulo):
        antes = Sujeta.FIJO, Sujeta.LLEVA
        print(f'== {titulo}')
        print('  sujeto en        quiere (hombro, codo, dedos)                  trepadoras flexor-extensor (Hz)      Purkinje fl/ext de hombro y codo')
        total = []
        for lleva in llevas:
            for h in hombros:
                for co in codos:
                    Sujeta.FIJO, Sujeta.LLEVA = (h, co), bool(lleva)
                    ap = Apunta()
                    cuentas.clear()
                    Q.clear()
                    c.registros.append(ap)
                    lec = LECCIONES['fija'](s.m, np.random.default_rng(700))
                    lec.duracion_s = seg + 1.5
                    s.episodio(lec, 1.0, entrenar=False)
                    c.registros.remove(ap)
                    n0 = int(1500 / CICLO)
                    hz = np.array(cuentas)[n0:].sum(0) / tam / (seg)
                    q = np.array(Q)[n0:]
                    io = [hz[grupo['oliva', 1, j, 0]] - hz[grupo['oliva', 1, j, 1]] for j in range(3)]
                    ped = np.array([h, co, DEDOS_CERRADOS if lleva else DEDOS_ABIERTOS])
                    total.append((q.mean(0) - ped, io))
                    print(f"  {h:+.1f} {co:+.1f} {'lleva' if lleva else 'vacía'}  " + '  '.join(f'{q[:, j].mean():+.2f}±{q[:, j].std():.2f}' for j in range(3)) + '     '
                          + '  '.join(f'{io[j]:+5.1f}' for j in range(3)) + '         '
                          + '  '.join(f"{hz[grupo['Purkinje', 1, j, 0]]:4.0f}/{hz[grupo['Purkinje', 1, j, 1]]:<4.0f}" for j in range(2)), flush=True)
        e, io = np.array([x[0] for x in total]), np.array([x[1] for x in total])
        print('  error medio ' + ' '.join(f'{x} {np.abs(e[:, j]).mean():.2f}' for j, x in enumerate(SEGS)) + '; correlación del error con las trepadoras '
              + ' '.join(f'{x} {np.corrcoef(e[:, j], io[:, j])[0, 1]:+.2f}' for j, x in enumerate(SEGS)))
        Sujeta.FIJO, Sujeta.LLEVA = antes
    Sujeta.FIJO = tuple(float(x) for x in op.get('fijo', '0.2,-0.4').split(','))
    if op.get('antes', '1') == '1':
        mapa('antes')
    ayuda, hecho, leccion = Ayuda(*(float(x) for x in op['ayuda'].split(':'))) if op.get('ayuda') else None, 0.0, op.get('leccion', 'pasar')
    if op.get('curso') == '1':
        for nombre, aprende, dur in (('practicando', True, 60.0 * float(op.get('etapas', '1').split(',')[0])), ('sin aprender', False, 16.0)):
            ap = Apunta()
            cuentas.clear()
            Q.clear()
            c.registros.append(ap)
            lec = LECCIONES['fija'](s.m, np.random.default_rng(700))
            lec.duracion_s = dur
            s.episodio(lec, 1.0, entrenar=aprende, premiar=False)
            c.registros.remove(ap)
            n = 4000 // CICLO
            q, hz = np.array(Q), np.array(cuentas) / tam / (CICLO * 1e-3)
            for k in range(0, len(q) - n + 1, n):
                x = hz[k:k + n].mean(0)
                print(f'  {nombre} {k * CICLO // 1000:3d}-{(k + n) * CICLO // 1000:<3d} s   ' + '  '.join(f'{q[k:k + n, j].mean():+.2f}±{q[k:k + n, j].std():.2f}' for j in range(3)) + '    trepadoras '
                      + ' '.join(f"{x[grupo['oliva', 1, j, 0]] - x[grupo['oliva', 1, j, 1]]:+5.1f}" for j in range(3)) + '    Purkinje '
                      + ' '.join(f"{x[grupo['Purkinje', 1, j, 0]]:.0f}/{x[grupo['Purkinje', 1, j, 1]]:.0f}" for j in range(3)) + '    núcleo '
                      + ' '.join(f"{x[grupo['núcleo', 1, j, 0]]:.0f}/{x[grupo['núcleo', 1, j, 1]]:.0f}" for j in range(3)), flush=True)
        return
    for et in [float(x) for x in op.get('etapas', op.get('practica', '0')).split(',')]:
        while hecho < et * 60.0 - 1e-6:
            lec = LECCIONES[leccion](s.m, s.rng)
            lec.duracion_s = min(30.0, et * 60.0 - hecho)
            r_ = s.episodio(lec, 1.0, entrenar=True, premiar=False, ayuda=ayuda if hecho >= 60.0 * float(op.get('empieza', 1)) - 1e-6 else None)
            hecho += r_['segundos']
        if et > 0:
            z.mira() if hasattr(z, 'mira') else None
            mapa(f'tras {et:g} min de «{leccion}» (acierto llevado {r_["acierto"]:.3f})')


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
