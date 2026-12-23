# -*- coding: utf-8 -*-
"""
La escuela: lecciones por etapas, con el registro de lo que el alumno sabe hacer solo y de cómo cambian sus pesos.

    python -m entrenamiento.escuela entrenar NOMBRE --plan pasos:2,comer:4,vivir:3,recoger:6 [--repaso 0.25]
    python -m entrenamiento.escuela evaluar NOMBRE
    python -m entrenamiento.escuela informe NOMBRE

Cada etapa del plan es LECCIÓN:MINUTOS (minutos del cerebro).  El maestro lleva el cuerpo (α = 1) y el cerebelo corrige lo que el
cerebro quería hacer hasta que coincide; en las lecciones de brazo, la segunda mitad la hacen a medias (α = 0,5).  `vivir:MINUTOS` es
tiempo sin maestro, con el cuerpo suelto y el aprendizaje en marcha: lo aprendido tiene que seguir ahí después.

Antes de empezar y después de cada etapa, el examen: todas las lecciones del plan con el cuerpo suelto (α = 0), sin premio, con el
aprendizaje parado y siempre en las mismas situaciones.  Se juzga por lo que hace el cuerpo (metros hacia delante, bocados, cosas
cambiadas de sitio), no por el parecido con el maestro, y al lado va lo que consigue el maestro en la misma lección.

En la carpeta del alumno, entrenamiento/alumnos/NOMBRE/, queda:
    cerebro/                 el estado del cerebro, que se puede cargar en cualquier mundo;
    escuela.json             las etapas: qué se practicó, el examen y las tasas de disparo;
    pesos.npz, pesos.jsonl   cómo han cambiado las sinapsis en cada etapa (cerebro/registro.py);
    episodios.csv            una fila por episodio de práctica;
    informe.md, informe.png  el resumen, que se rehace después de cada etapa.

Opciones de entrenar:
    --plan P           etapas, por orden
    --repaso F         por cada minuto de lección nueva, F minutos de las ya dadas, por turno (0.25)
    --plantilla C      carpeta del cerebro de partida (por omisión, resultados/estado_adulto_ESCALA de su semilla)
    --escala E --semilla S --dispositivo cpu|gpu --plasticidad F (2, como los bots de Minecraft)
    --eta E            velocidad a la que aprenden las microzonas del cerebelo (por omisión, la del genoma)
    --control          las fibras paralelas de las microzonas no aprenden: lo que mejore así no es aprendizaje de la lección
    --recarga          al acabar, carga el cerebro de lo guardado y repite el examen
    --examen NxS       N veces S segundos cada lección, en vez de lo propio de cada una (para pruebas: 1x5)

El genoma se elige como siempre (CEREBRO_GUIA).  Se apunta con el alumno, y al reanudarlo o examinarlo se usa el suyo.

Para el cuerpo del simulador de física hay otra: entrenamiento/fisica/escuela.py.
"""
import argparse
import json
import os
import sys
import time

import numpy as np

from .alumno import ALUMNOS, Alumno, escribir_json, num, tablas_de_pesos

EXAMEN = dict(pasos=(3, 12.0), andar=(2, 20.0), mirar=(2, 15.0), descansar=(1, 40.0), dormir=(1, 90.0))     # (veces, segundos); el resto:
EXAMEN_OTRAS = (2, 30.0)
ALFAS = dict(pasos=(1.0,), andar=(1.0,), mirar=(1.0,), descansar=(1.0,), dormir=(1.0,))                     # por tramos de la etapa; el resto:
ALFAS_OTRAS = (1.0, 0.5)
TROZO_S = 30.0                                        # cada episodio de práctica


def leer_plan(texto):
    from .lecciones import LECCIONES
    plan = []
    for x in filter(None, (y.strip() for y in texto.split(','))):
        nombre, _, mins = x.partition(':')
        if nombre != 'vivir' and nombre not in LECCIONES:
            raise ValueError(f'lección desconocida: {nombre} (hay: {", ".join(LECCIONES)}, vivir)')
        plan.append((nombre, float(mins or 2.0)))
    if not plan:
        raise ValueError('el plan está vacío')
    return plan


class Escuela(Alumno):
    ARCHIVO = 'escuela.json'

    def __init__(self, nombre, examen=None, **opciones):
        super().__init__(nombre, dict(lecciones=[], maestro={}), **opciones)
        from .mundo import Mundo
        from .sesion import Sesion
        self.como = examen
        self.s = Sesion(self.cu, Mundo(1), np.random.default_rng(38 + 7919 * self.reg['episodios']), premio='ninguno')

    # ---------------------------------------------------------------- examen
    def _episodio(self, nombre, rng, alfa, segundos, entrenar):
        from .lecciones import LECCIONES
        lec = LECCIONES[nombre](self.s.m, rng)
        lec.duracion_s = segundos
        return self.s.episodio(lec, alfa, entrenar=entrenar, premiar=False)

    def _nota(self, nombre, alfa, veces=None):
        """Lo que hace el cuerpo en esa lección, sin aprender: la cifra que la juzga, en cada episodio."""
        from .lecciones import LECCIONES
        n, seg = self.como or EXAMEN.get(nombre, EXAMEN_OTRAS)
        rs = [self._episodio(nombre, np.random.default_rng(1000 + k), alfa, seg, False) for k in range(veces or n)]
        clave = LECCIONES[nombre].clave
        # las cifras que son segundos dentro de la lección, en proporción a lo que dura
        xs = [r[clave] / r['segundos'] if clave.endswith('_s') else r[clave] for r in rs]
        ac = [r['acierto'] for r in rs if r['acierto'] is not None]
        return dict(media=round(float(np.mean(xs)), 3), episodios=[round(float(x), 3) for x in xs],
                    acierto=round(float(np.mean(ac)), 4) if ac else None)

    def examen(self, etapa, practica=None):
        """Examina de todas las lecciones, apunta los pesos y lo guarda todo."""
        t0 = time.time()
        for n in self.reg['lecciones']:
            if n not in self.reg['maestro']:          # lo que consigue el maestro llevando el cuerpo de este alumno
                self.reg['maestro'][n] = self._nota(n, 1.0, 1)['media']
        with self.tasas() as tasas:
            notas = {n: self._nota(n, 0.0) for n in self.reg['lecciones']}
        fila = dict(etapa=etapa, minutos=round(self.reg['minutos'], 2), fecha=time.strftime('%Y-%m-%d %H:%M:%S'),
                    practica=practica, examen=notas, tasas=tasas)
        cambio = self.mirar_pesos(etapa)
        if cambio is not None:
            fila['cambio_microzonas'] = cambio
        fila['reloj_s'] = round(time.time() - t0, 1)
        self.reg['etapas'].append(fila)
        self.guardar()
        print(f"{etapa:<28} {fila['minutos']:6.1f} min | " + '  '.join(
            f"{n} {x['media']:.2f} de {self.reg['maestro'][n]:.2f}" for n, x in notas.items())
            + (f" | microzonas {fila['cambio_microzonas']:.3f}" if 'cambio_microzonas' in fila else '') + f"  ({fila['reloj_s']:.0f} s)", flush=True)
        return fila

    def guardar(self):
        super().guardar()
        # con esto, `python -m entrenamiento` también sabe seguir con él
        escribir_json(os.path.join(self.carpeta, 'progreso.json'),
                      dict(plantilla=self.reg['plantilla'], escala=self.reg['escala'], semilla=self.reg['semilla'], alfa={},
                           episodios=self.reg['episodios'], minutos=round(self.reg['minutos'], 3), creado=self.reg['creado']))

    # ---------------------------------------------------------------- práctica
    def practicar(self, nombre, minutos, repaso=0.0):
        """Una etapa: `minutos` de la lección nueva y, repartidos entre medias, repasos de las que ya se dieron."""
        from .__main__ import _fila
        dadas = [n for n in dict.fromkeys(x['practica']['leccion'] for x in self.reg['etapas'] if x['practica']) if n not in ('vivir', nombre)]
        total, hecho, repasado, turno, aciertos = minutos * 60.0, 0.0, 0.0, 0, []
        alfas = ALFAS.get(nombre, ALFAS_OTRAS)

        def una(n, alfa, seg):
            r = self._episodio('mirar' if n == 'vivir' else n, self.s.rng, 0.0 if n == 'vivir' else alfa, seg, True)
            r['leccion'] = n
            _fila(self.carpeta, r, self.nombre)
            self.reg['episodios'] += 1
            self.reg['minutos'] += r['segundos'] / 60.0
            return r

        while hecho < total - 1e-6:
            if dadas and nombre != 'vivir' and repasado < repaso * hecho:
                r = una(dadas[turno % len(dadas)], 1.0, TROZO_S)
                repasado, turno = repasado + r['segundos'], turno + 1
                continue
            alfa = alfas[min(int(hecho / total * len(alfas)), len(alfas) - 1)]
            r = una(nombre, alfa, min(TROZO_S if nombre != 'dormir' else 90.0, total - hecho))
            hecho += r['segundos']
            aciertos.append(r['acierto'])
        return dict(leccion=nombre, minutos=round(hecho / 60.0, 2), repaso_min=round(repasado / 60.0, 2), repasadas=dadas if repasado else [],
                    acierto=[aciertos[0], aciertos[-1]])

    def cursar(self, plan, repaso=0.25):
        for n, _ in plan:
            if n != 'vivir' and n not in self.reg['lecciones']:
                self.reg['lecciones'].append(n)
        if self.nueva or set(self.reg['lecciones']) - set(self.reg['etapas'][-1]['examen']):
            self.examen('al empezar' if self.nueva else 'antes de seguir')
        for n, mins in plan:
            hecho = self.practicar(n, mins, repaso)
            self.examen(f'{mins:g} min de {"vida libre" if n == "vivir" else n}'.replace('.', ','), hecho)
            informe(self.nombre)


# ====================================================================== informe
def leer(nombre):
    from cerebro.registro import leer as leer_pesos
    carpeta = os.path.join(ALUMNOS, nombre)
    with open(os.path.join(carpeta, 'escuela.json'), encoding='utf-8') as f:
        reg = json.load(f)
    return carpeta, reg, leer_pesos(os.path.join(carpeta, 'pesos'))


def informe(nombre, salida=None):
    """informe.md e informe.png, en la carpeta del alumno o con el nombre que diga `salida` (sin extensión)."""
    from .lecciones import LECCIONES
    carpeta, reg, pesos = leer(nombre)
    salida = salida or os.path.join(carpeta, 'informe')
    lecs, et = reg['lecciones'], reg['etapas']
    L = [f'# {nombre}: lo que sabe hacer solo, etapa a etapa', '',
         f'Cerebro de partida: `{reg["plantilla"]}` (escala {reg["escala"]:g}, semilla {reg["semilla"]}). Creado el {reg["creado"]}. '
         f'{num(reg["minutos"], 1)} minutos de práctica.' + (' **Control: las microzonas no aprenden.**' if reg['control'] else ''), '',
         f'![Progreso y pesos]({os.path.basename(salida)}.png)', '',
         'Examen con el cuerpo suelto, sin premio y con el aprendizaje parado. Entre paréntesis, cada episodio.', '',
         '| Después de | Minutos | ' + ' | '.join(f'{n} ({LECCIONES[n].clave.replace("_", " ")})' for n in lecs) + ' | Cambio de las microzonas |',
         '|' + '---|' * (len(lecs) + 3)]
    for e in et:
        L.append(f'| {e["etapa"]} | {num(e["minutos"], 1)} | ' + ' | '.join(
            f'{num(e["examen"][n]["media"])} ({" ".join(num(x, 1) for x in e["examen"][n]["episodios"])})' if n in e['examen'] else '—' for n in lecs)
            + f' | {num(e.get("cambio_microzonas"), 3)} |')
    L.append('| *el maestro, llevando el cuerpo* | | ' + ' | '.join(num(reg['maestro'].get(n)) for n in lecs) + ' | |')
    L += tablas_de_pesos(pesos)
    with open(salida + '.md', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L) + '\n')
    try:
        from .figura_escuela import dibujar
    except ImportError as e:                          # sin matplotlib: queda el texto
        print(f'(sin figura: {e})', flush=True)
        return salida + '.md'
    dibujar(reg, pesos, salida + '.png')
    return salida + '.md'


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(prog='python -m entrenamiento.escuela', description='Lecciones por etapas, con registro de progreso y pesos.')
    sub = p.add_subparsers(dest='orden', required=True)
    e = sub.add_parser('entrenar')
    e.add_argument('nombre')
    e.add_argument('--plan', required=True)
    e.add_argument('--repaso', type=float, default=0.25)
    e.add_argument('--plantilla')
    e.add_argument('--escala', type=float, default=0.1)
    e.add_argument('--semilla', type=int, default=1)
    e.add_argument('--plasticidad', type=float, default=2.0)
    e.add_argument('--eta', type=float)
    e.add_argument('--control', action='store_true')
    e.add_argument('--recarga', action='store_true')
    v = sub.add_parser('evaluar')
    v.add_argument('nombre')
    for x in (e, v):
        x.add_argument('--dispositivo', type=str.lower, choices=('cpu', 'gpu'))
        x.add_argument('--hilos', type=int)
        x.add_argument('--examen', type=lambda t: (int(t.split('x')[0]), float(t.split('x')[1])))
    i = sub.add_parser('informe')
    i.add_argument('nombre')
    i.add_argument('--salida')
    a = p.parse_args(argv)
    if a.orden == 'informe':
        print(informe(a.nombre, a.salida))
        return
    if a.orden == 'evaluar':
        s = Escuela(a.nombre, dispositivo=a.dispositivo, hilos=a.hilos, examen=a.examen)
        if s.nueva:
            p.error(f'no hay ningún alumno {a.nombre}')
        s.examen('examen')
        print(informe(a.nombre))
        return
    try:
        plan = leer_plan(a.plan)
    except ValueError as x:
        p.error(str(x))
    s = Escuela(a.nombre, a.examen, plantilla=a.plantilla, escala=a.escala, semilla=a.semilla, dispositivo=a.dispositivo, plasticidad=a.plasticidad,
                control=a.control, hilos=a.hilos, eta=a.eta)
    s.cursar(plan, a.repaso)
    if a.recarga:
        otra = Escuela(a.nombre, dispositivo=a.dispositivo, plasticidad=a.plasticidad, hilos=a.hilos, examen=a.examen)
        otra.examen('guardado y vuelto a cargar')
    print(informe(a.nombre))


if __name__ == '__main__':
    main()
