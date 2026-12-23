# -*- coding: utf-8 -*-
"""P117. Cuánto oscila con el paso cada eslabón de la cadena que aprende, y en qué momento.

El maestro lleva las piernas (α = 1) y después las suelta; sin aprender mientras se mide.  De cada articulación de las piernas se
toma la diferencia entre el músculo flexor y el extensor en cada eslabón, y su primer armónico según la fase del generador de
pasos (Zancada.fase, en p113): amplitud en Hz (en recorridos, para los ángulos) y momento en grados.  Una cadena que aprende bien
tiene, llevada: tendón y oliva oscilando con el error, y, tras practicar, Purkinje, núcleo y motoneuronas oscilando para anularlo.

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p117_eslabones.py [practica=0,1] [seg=24] [eta=0.02]

onda=X       en vez del generador, manda el banco: una corriente de ±X en las Purkinje de las piernas (menos en el flexor cuando más
             en el extensor), a 1,25 Hz.  Dice cuánto de una orden limpia de la microzona llega a cada eslabón
practica     minutos de práctica (acumulados) tras los que se mide; 0: como nace
"""
import os
import sys

import numpy as np

from p38_imitacion import preparar
from p113_aprende import Zancada, Zonas, escala_vias

from cerebro.genoma.aprendizaje import ORDEN                    # noqa: E402
from cerebro.genoma.tronco import musculo                       # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402

SEG = ('cadera', 'rodilla', 'tobillo')
# eslabón: (población, sus músculos van en el orden de ORDEN o en el de las motoneuronas, lado del cuerpo contrario al suyo)
CADENA = [('husos', 'ent.propio.{h}.cuerpo', 'medula', False), ('tendón', 'ent.tendon.{h}.cuerpo', 'medula', False), ('oliva', 'bul.oliva.{c}.zonas', 'orden', True),
          ('Purkinje', 'cbl.zonas.{h}.purkinje', 'orden', False), ('núcleo', 'cbl.zonas.{h}.nucleo', 'orden', False), ('rojo', 'mes.rojo.{c}.zonas', 'orden', True),
          ('M1', 'ctx.m1.{c}.L5_ET', 'm1', True), ('premotora', 'med.premotora.{h}.glu', 'orden', False), ('motoneurona', 'sal.medular.{h}.motoneuronas', 'medula', False)]


def main(op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    s.rng = np.random.default_rng(int(op.get('semilla', 1)) * 101)
    escala_vias(c, op.get('vias'))
    z = Zonas(c)
    if op.get('eta'):
        c.red.pr_eta0[z.proy] = float(op['eta'])
    ids = {}
    for nombre, plantilla, orden, _ in CADENA:
        for l, h in enumerate('ID'):
            p = plantilla.format(h=h, c='DI'[l])
            if p not in r.nombres:
                continue
            a, b = r.rango(p)
            x = (np.arange(b - a) + 0.5) / (b - a)
            for j, seg in enumerate(SEG):
                for t, ext in enumerate((False, True)):
                    i = ORDEN.index(f"{seg}_{'extensor' if ext else 'flexor'}")
                    lo, hi = musculo(seg, ext) if orden == 'medula' else (i / 20.0, (i + 1) / 20.0) if orden == 'orden' else \
                        ((0.35 if ext else 0.0) + (i % 10) * 0.035, (0.35 if ext else 0.0) + (i % 10 + 1) * 0.035)
                    ids[nombre, l, j, t] = a + np.nonzero((x >= lo) & (x < hi))[0]
    claves = list(ids)
    zan = Zancada(s)
    tras0, cuentas, ultima = s._intencion, [], [None]

    def tras(accion):
        tras0(accion)
        cu_ = r.cuenta                                          # Zancada acaba de traerla
        n = np.array([cu_[ids[k]].sum() for k in claves], float)
        cuentas.append((n - ultima[0]) / tam / 0.05 if ultima[0] is not None else np.zeros(len(claves)))
        ultima[0] = n
        fase_onda.append(reloj[0])
    s._intencion = tras
    tam = np.array([ids[k].size for k in claves], float)
    onda = float(op.get('onda', 0))
    fase_onda, reloj = [], [0.0]
    if onda:
        c.al_dia('ibias')
        pc = [(ids['Purkinje', l, j, t], (0.5 if l else 0.0), -1.0 if t == 0 else 1.0) for l in (0, 1) for j in range(3) for t in (0, 1)]
        b0 = [r.ibias[i].copy() for i, _, _ in pc]
        paso0 = cu.paso

        def paso(obs):
            c.al_dia('ibias')
            reloj[0] = (reloj[0] + 0.05 * 1.25) % 1.0
            for (i, f, sg), b in zip(pc, b0):
                r.ibias[i] = b + sg * onda * np.cos(2 * np.pi * (reloj[0] + f))
            c.a_la_tarjeta('ibias')
            return paso0(obs)
        cu.paso = paso

    def episodio(alfa, seg):
        zan.filas, ultima[0] = [], None
        cuentas.clear()
        F, C, O = [], [], []
        for ep in range(max(1, int(round(seg / 12.0)))):
            zan.filas, ultima[0] = [], None
            cuentas.clear()
            fase_onda.clear()
            lec = LECCIONES['pasos'](s.m, np.random.default_rng(700 + ep))
            lec.duracion_s = 12.0
            res = s.episodio(lec, alfa, entrenar=False)
            F.append(np.array(zan.filas)[10:])
            C.append(np.array(cuentas)[10:])
            O.append(np.array(fase_onda)[10:])
        fase = np.concatenate(O) if onda else np.concatenate([zan.fase(f[:, -4:]) for f in F])
        F, C = np.concatenate(F), np.concatenate(C)
        ok = np.isfinite(fase)
        e = np.exp(-2j * np.pi * fase[ok])[:, None]
        print(f"  {'llevado' if alfa else 'suelto'}: {res['adelante_por_minuto']:+.1f} m/min, acierto {res['acierto']:.3f}, {ok.mean():.0%} de los tics con fase")
        col = {k: i for i, k in enumerate(claves)}
        from entrenamiento.cinematica import CADERA, RODILLA, TOBILLO
        jj = [CADERA, RODILLA, TOBILLO]
        T = F[:, 20:40].reshape(-1, 2, 10)[:, :, jj].reshape(-1, 6)
        Q = F[:, :20].reshape(-1, 2, 10)[:, :, jj].reshape(-1, 6)
        filas = [('maestro', T, 2), ('intención', Q, 2)]
        for nombre, *_ in CADENA:
            if (nombre, 0, 0, 0) in col:
                D = np.stack([C[:, col[nombre, l, j, 0]] - C[:, col[nombre, l, j, 1]] for l in (0, 1) for j in range(3)], 1)
                filas.append((nombre, D, 1))
        print(f"    {'':<12} " + ''.join(f'{x + " " + l:>16}' for l in ('izq', 'der') for x in SEG) + '    media (flexor - extensor)       tasa')
        for nombre, X, dec in filas:
            buenos = ok & np.isfinite(X).all(1)
            h = 2.0 * (X[buenos] * np.exp(-2j * np.pi * fase[buenos])[:, None]).mean(0)
            azar = 2.0 * X[buenos].std(0).mean() / np.sqrt(buenos.sum())
            tasa = '' if dec == 2 else f"{np.mean([C[:, col[nombre, l, j, t]].mean() for l in (0, 1) for j in range(3) for t in (0, 1)]):6.1f}"
            print(f'    {nombre:<12} ' + ''.join(f'{abs(x):9.{dec}f}{np.degrees(np.angle(x)):+6.0f}°' for x in h) +
                  '    ' + ' '.join(f'{x:+6.{dec}f}' for x in X[buenos].mean(0)) + f'  {tasa}   (al azar {azar:.{dec}f})')

    hecho = 0.0
    print(os.environ.get('PLANTILLA', ''))
    for m in [float(x) for x in op.get('practica', '0').split(',')]:
        while hecho < m * 60.0 - 1e-6:
            lec = LECCIONES['pasos'](s.m, s.rng)
            lec.duracion_s = min(30.0, m * 60.0 - hecho)
            zan.lec, zan.sigue = lec, float(op.get('sigue', 0))
            hecho += s.episodio(lec, float(op.get('alfa', 1)), entrenar=True, premiar=False)['segundos']
            zan.lec = None
        print(f'== tras {m:g} min de práctica')
        for alfa in (1.0, 0.0):
            episodio(alfa, float(op.get('seg', 24)))


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
