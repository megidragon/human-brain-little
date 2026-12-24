# -*- coding: utf-8 -*-
"""P145. ¿Pone el alumno la fuerza que hace falta, y la pone cuando hace falta?

La nota de un examen no distingue a quien todavía no hace nada de quien hace fuerza a destiempo.  Aquí el maestro lleva el cuerpo todo el rato por
donde debe, dos veces: con un cuerpo inerte y con el alumno dentro.  Lo que tira en la primera es la fuerza que hace falta en cada momento, y lo que
se ahorra en la segunda, la que pone el alumno.  El cerebro no aprende mientras se mide.

Por articulación, sin contar lo que va más deprisa que `alisa` segundos:

  media    N·m que hacen falta y que pone, de media
  a_tiempo correlación entre las dos: 1, sube y baja cuando debe; 0, lo que pone no depende del momento
  falta    lo que queda por poner (media cuadrática), en partes de la fuerza que hace falta: 0, nada; 1, como si no hiciera nada; más de 1, estorba
  tiembla  lo que sí va más deprisa, en las mismas partes
  sube     N·m que suben y bajan las dos, alrededor de su media

Y con `veces` mayor que 1, repitiendo la misma escena (lo demás sale de la primera vez):

  se_repite  correlación entre lo que pone una vez y otra: 1, siempre hace lo mismo en cada momento, bien o mal; 0, lo que sube y baja es ruido
  ruido      lo que cambia de una vez a otra, en N·m
  techo      lo más que saldría en `a_tiempo` con ese ruido, aunque pusiera justo lo que hace falta: si es bajo, `a_tiempo` no dice nada

    CEREBRO_GUIA=... python p145_cuando.py CEREBRO [CEREBRO…] leccion=boca [dif='{"camino": 0.4}'] [seg=40] [semillas=101,102] [veces=1] [alisa=0.2]
                                         [nombres='antes;después'] [salida=NOMBRE]

En `boca` solo cuentan los momentos en que el brazo es suyo, y no cuando se lo ponen en su sitio (`fases`)."""
import itertools
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
SUYAS = dict(boca='tiene,subir,comer,bajar')


def alisado(x, n):
    k, borde = np.ones(n) / n, (n // 2, n - 1 - n // 2)
    return np.stack([np.convolve(np.pad(x[:, j], borde, 'edge'), k, 'valid') for j in range(x.shape[1])], 1)


def tirones(alumno, leccion, dificultad, semilla, seg):
    """Los pares del maestro en cada paso, llevando él todo el cuerpo, y en qué fase iba la lección."""
    from entrenamiento.fisica.examen import vivir
    pares, fases, juntas = [], [], []

    def apunta(m, le, accion, alfa):
        juntas[:] = le.aprende
        pares.append([m.par.get(j, 0.0) for j in juntas])
        fases.append(le.fase)
    vivir(leccion, alumno, 1.0, semilla, dificultad, segundos=seg, apuntes=apunta)
    return np.array(pares), fases, juntas


def repetida(h, veces):
    """Lo que se sabe de más si la misma escena se ha hecho varias veces."""
    pares = list(itertools.combinations(veces, 2))
    if not pares:
        return {}
    ruido = float(np.mean([(a - b).std() for a, b in pares])) / 2 ** 0.5
    return dict(se_repite=round(float(np.mean([np.corrcoef(a, b)[0, 1] for a, b in pares])), 3), ruido=round(ruido, 2),
                techo=round(float(h.std() / max(1e-9, np.hypot(h.std(), ruido))), 3))


def medir(carpeta, leccion, dificultad, seg, semillas, alisa, suyas, veces=1):
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro, Relajado
    c = cerebro_adulto(carpeta=carpeta, dispositivo=os.environ.get('CEREBRO_DISPOSITIVO', 'gpu'), verbose=False)
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    cu.medio.K = 1.0
    alumno, n = Cerebro(cu, correa_callada=True), max(1, round(alisa / 0.02))
    alumno.empezar()
    hace_falta, pone, tiembla, fase, otras = [], [], [], [], []
    with alumno.sin_aprender():
        for s in semillas:
            con = [tirones(alumno, leccion, dificultad, s, seg) for _ in range(veces)]
            sin, fn, juntas = tirones(Relajado(), leccion, dificultad, s, seg)
            # el guion puede separarse si uno acierta y el otro no: vale hasta ahí, y sin el primer medio segundo
            hasta = min(next((i for i, (a, b) in enumerate(zip(fa, fn)) if a != b), min(len(fa), len(fn))) for _, fa, _ in con)
            puesta = sin[25:hasta] - con[0][0][25:hasta]
            otras.append([alisado(sin[25:hasta] - x[25:hasta], n) for x, _, _ in con])
            hace_falta.append(alisado(sin[25:hasta], n))
            pone.append(alisado(puesta, n))
            tiembla.append(puesta - pone[-1])
            fase += fn[25:hasta]
    hace_falta, pone, tiembla = (np.concatenate(x) for x in (hace_falta, pone, tiembla))
    otras = [np.concatenate(x) for x in zip(*otras)]
    if suyas:
        si = np.isin(fase, suyas)
        hace_falta, pone, tiembla, fase = hace_falta[si], pone[si], tiembla[si], [f for f, x in zip(fase, si) if x]
        otras = [x[si] for x in otras]
    fase, sale = np.array(fase), {}
    for j, nombre in enumerate(juntas):
        h, p = hace_falta[:, j], pone[:, j]
        cuanta = max(float(np.sqrt((h ** 2).mean())), 1e-9)
        sale[nombre] = dict(
            media=[round(float(h.mean()), 2), round(float(p.mean()), 2)], a_tiempo=round(float(np.corrcoef(h, p)[0, 1]), 3),
            falta=round(float(np.sqrt(((h - p) ** 2).mean())) / cuanta, 3), tiembla=round(float(tiembla[:, j].std()) / cuanta, 3),
            sube=[round(float(h.std()), 2), round(float(p.std()), 2)], **repetida(h, [x[:, j] for x in otras]),
            fases={str(f): [round(float(h[fase == f].mean()), 2), round(float(p[fase == f].mean()), 2)] for f in dict.fromkeys(fase.tolist())})
    return dict(segundos=round(len(fase) * 0.02, 1), articulaciones=sale)


def main():
    cerebros = [a for a in sys.argv[1:] if '=' not in a]
    op = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
    leccion, dificultad = op.get('leccion', 'boca'), json.loads(op.get('dif', '{}'))
    suyas = [f for f in op.get('fases', SUYAS.get(leccion, '')).split(',') if f]
    ruta, todo = os.path.join(AQUI, 'datos', f'p145_{op.get("salida", "cuando")}.json'), {}
    if os.path.exists(ruta):
        with open(ruta, encoding='utf-8') as f:
            todo = json.load(f)
    nombres = op['nombres'].split(';') if 'nombres' in op else [os.path.basename(os.path.normpath(x)) for x in cerebros]
    for carpeta, nombre in zip(cerebros, nombres, strict=True):
        r = medir(os.path.abspath(carpeta), leccion, dificultad, float(op.get('seg', 40)), [int(s) for s in op.get('semillas', '101,102').split(',')],
                  float(op.get('alisa', 0.2)), suyas, int(op.get('veces', 1)))
        todo.setdefault(leccion, {})[nombre] = r
        print(f'{nombre}, {leccion}: {r["segundos"]:.0f} s')
        for j, x in r['articulaciones'].items():
            print(f'  {j:<16} hacen falta {x["media"][0]:+6.2f} N·m y pone {x["media"][1]:+6.2f}   a tiempo {x["a_tiempo"]:+.2f}   falta {x["falta"]:.2f}   tiembla {x["tiembla"]:.2f}   '
                  + (f'se repite {x["se_repite"]:+.2f}   ruido ±{x["ruido"]:.2f}   techo {x["techo"]:.2f}   ' if 'ruido' in x else '')
                  + '  '.join(f'{f} {a:+.1f}/{b:+.1f}' for f, (a, b) in x['fases'].items()))
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(todo, f, ensure_ascii=False, indent=1)
    print(ruta)


if __name__ == '__main__':
    main()
