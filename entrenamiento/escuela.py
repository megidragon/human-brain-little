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
"""
import argparse
import json
import os
import sys
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALUMNOS = os.path.join(RAIZ, 'entrenamiento', 'alumnos')
EXAMEN = dict(pasos=(3, 12.0), andar=(2, 20.0), mirar=(2, 15.0), descansar=(1, 40.0), dormir=(1, 90.0))     # (veces, segundos); el resto:
EXAMEN_OTRAS = (2, 30.0)
ALFAS = dict(pasos=(1.0,), andar=(1.0,), mirar=(1.0,), descansar=(1.0,), dormir=(1.0,))                     # por tramos de la etapa; el resto:
ALFAS_OTRAS = (1.0, 0.5)
TROZO_S = 30.0                                        # cada episodio de práctica
TASAS = {'M1': 'ctx.m1.*.L5_ET', 'oliva': 'bul.oliva.*.zonas', 'Purkinje': 'cbl.zonas.*.purkinje', 'núcleo': 'cbl.zonas.*.nucleo',
         'rojo': 'mes.rojo.*.zonas', 'motoneuronas': 'sal.medular.*.motoneuronas'}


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


class Escuela:
    def __init__(self, nombre, plantilla=None, escala=0.1, semilla=1, dispositivo=None, plasticidad=2.0, control=False, hilos=None, examen=None, eta=None):
        self.nombre, self.carpeta, self.como = nombre, os.path.join(ALUMNOS, nombre), examen
        self.ruta = os.path.join(self.carpeta, 'escuela.json')
        self.reg = None
        if os.path.exists(self.ruta):
            with open(self.ruta, encoding='utf-8') as f:
                self.reg = json.load(f)
            suya, mia = self.reg.get('guia', ''), os.environ.get('CEREBRO_GUIA', '')
            if mia and mia != suya:
                raise SystemExit(f'{nombre} se crió con otro genoma (CEREBRO_GUIA distinta de la de {self.ruta})')
            if suya:                                  # antes de importar el cerebro, que lee el genoma al cargarse
                os.environ['CEREBRO_GUIA'] = suya
        from cerebro.interfaz.__main__ import carpeta_adulto, cerebro_adulto
        from cerebro.registro import RegistroPesos

        from .__main__ import _cuerpo
        from .mundo import Mundo
        from .sesion import Sesion
        estado = os.path.join(self.carpeta, 'cerebro')
        sigue = self.reg is not None and os.path.exists(os.path.join(estado, 'cerebro.json'))
        if not sigue and os.path.exists(estado):
            raise SystemExit(f'{estado} ya tiene un cerebro que no es de la escuela: usa otro nombre')
        origen = estado if sigue else (plantilla or carpeta_adulto(escala, semilla))
        c = cerebro_adulto(carpeta=origen, hilos=hilos, dispositivo=dispositivo)
        self.cu = _cuerpo(c)
        if sigue:
            self.cu.cargar(estado, cerebro=False)
        else:
            self.reg = dict(alumno=nombre, plantilla=os.path.relpath(origen, RAIZ).replace('\\', '/'), guia=os.environ.get('CEREBRO_GUIA', ''),
                            escala=c.red.escala, semilla=c.red.semilla, control=bool(control), eta=eta, creado=time.strftime('%Y-%m-%d %H:%M'),
                            lecciones=[], maestro={}, etapas=[], minutos=0.0, episodios=0)
        c.q.plast = float(plasticidad)
        self.c = c
        if self.reg['control'] or self.reg.get('eta'):
            for q, pr in enumerate(c.red.proys):
                if pr.regla.startswith('cerebelo') and ('.zonas.' in pr.destino or '.cabeza.' in pr.destino):
                    c.red.pr_eta0[q] = 0.0 if self.reg['control'] else float(self.reg['eta'])
                    if self.reg['control']:
                        c.red.pr_eta[q] = 0.0
        self.s = Sesion(self.cu, Mundo(1), np.random.default_rng(38 + 7919 * self.reg['episodios']), premio='ninguno')
        self.pesos = RegistroPesos(c, os.path.join(self.carpeta, 'pesos'))
        self.nueva = not sigue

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
        c, r, t0 = self.c, self.c.red, time.time()
        for n in self.reg['lecciones']:
            if n not in self.reg['maestro']:          # lo que consigue el maestro llevando el cuerpo de este alumno
                self.reg['maestro'][n] = self._nota(n, 1.0, 1)['media']
        c.al_dia('cuenta')
        antes, t = r.cuenta.copy(), c.t
        notas = {n: self._nota(n, 0.0) for n in self.reg['lecciones']}
        c.al_dia('cuenta')
        tasas = {}
        for k, patron in TASAS.items():
            quienes = c.ids(patron)
            if len(quienes):
                ids = np.concatenate([np.arange(*r.rango(r.nombres[i])) for i in quienes])
                tasas[k] = round(float((r.cuenta[ids] - antes[ids]).mean() / ((c.t - t) * 1e-3)), 2)
        fila = dict(etapa=etapa, minutos=round(self.reg['minutos'], 2), fecha=time.strftime('%Y-%m-%d %H:%M:%S'),
                    practica=practica, examen=notas, tasas=tasas)
        w = self.pesos.mirar(etapa=etapa, minutos=fila['minutos'])
        if w.get('musculos'):
            fila['cambio_microzonas'] = round(float(np.mean([x['cambio'] for x in w['musculos'].values()])), 4)
            if self.reg['control'] and fila['cambio_microzonas'] > 0:
                raise SystemExit('esto no es un control: las fibras paralelas de las microzonas han cambiado')
        fila['reloj_s'] = round(time.time() - t0, 1)
        self.reg['etapas'].append(fila)
        self.guardar()
        print(f"{etapa:<28} {fila['minutos']:6.1f} min | " + '  '.join(
            f"{n} {x['media']:.2f} de {self.reg['maestro'][n]:.2f}" for n, x in notas.items())
            + (f" | microzonas {fila['cambio_microzonas']:.3f}" if 'cambio_microzonas' in fila else '') + f"  ({fila['reloj_s']:.0f} s)", flush=True)
        return fila

    def guardar(self):
        from .__main__ import guardar
        guardar(self.cu, self.carpeta, dict(plantilla=self.reg['plantilla'], escala=self.reg['escala'], semilla=self.reg['semilla'], alfa={},
                                            episodios=self.reg['episodios'], minutos=round(self.reg['minutos'], 3), creado=self.reg['creado']))
        tmp = self.ruta + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(self.reg, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.ruta)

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


def _num(x, d=2):
    return '—' if x is None else f'{x:.{d}f}'.replace('.', ',')


def informe(nombre, salida=None):
    """informe.md e informe.png, en la carpeta del alumno o con el nombre que diga `salida` (sin extensión)."""
    from cerebro.registro import que_aprenden

    from .lecciones import LECCIONES
    carpeta, reg, pesos = leer(nombre)
    salida = salida or os.path.join(carpeta, 'informe')
    lecs, et = reg['lecciones'], reg['etapas']
    L = [f'# {nombre}: lo que sabe hacer solo, etapa a etapa', '',
         f'Cerebro de partida: `{reg["plantilla"]}` (escala {reg["escala"]:g}, semilla {reg["semilla"]}). Creado el {reg["creado"]}. '
         f'{_num(reg["minutos"], 1)} minutos de práctica.' + (' **Control: las microzonas no aprenden.**' if reg['control'] else ''), '',
         f'![Progreso y pesos]({os.path.basename(salida)}.png)', '',
         'Examen con el cuerpo suelto, sin premio y con el aprendizaje parado. Entre paréntesis, cada episodio.', '',
         '| Después de | Minutos | ' + ' | '.join(f'{n} ({LECCIONES[n].clave.replace("_", " ")})' for n in lecs) + ' | Cambio de las microzonas |',
         '|' + '---|' * (len(lecs) + 3)]
    for e in et:
        L.append(f'| {e["etapa"]} | {_num(e["minutos"], 1)} | ' + ' | '.join(
            f'{_num(e["examen"][n]["media"])} ({" ".join(_num(x, 1) for x in e["examen"][n]["episodios"])})' if n in e['examen'] else '—' for n in lecs)
            + f' | {_num(e.get("cambio_microzonas"), 3)} |')
    L.append('| *el maestro, llevando el cuerpo* | | ' + ' | '.join(_num(reg['maestro'].get(n)) for n in lecs) + ' | |')
    ult = pesos[-1]
    if ult.get('musculos'):
        L += ['', '## Los músculos que más han cambiado', '',
              'Peso medio de las fibras paralelas de su microzona, en proporción al máximo. Si baja, las células de Purkinje frenan menos y el músculo tira más.', '',
              '| Músculo | ' + ' | '.join(p['etapa'] for p in pesos) + ' |', '|' + '---|' * (len(pesos) + 1)]
        for k in sorted(ult['musculos'], key=lambda k: -ult['musculos'][k]['cambio'])[:14]:
            L.append(f'| {k} | ' + ' | '.join(_num(p['musculos'][k]['peso']) for p in pesos) + ' |')
    for aprenden, titulo, texto, n in (
            (True, 'Las vías que más han aprendido', 'Cuánto se ha apartado cada sinapsis de su peso de partida, en proporción al máximo '
             '(raíz de la media de los cuadrados).', 14),
            (False, 'Las vías inhibidoras que más se han reajustado', 'Su regla solo acomoda el freno de cada neurona a su actividad: aquí no hay nada '
             'aprendido, pero dice qué partes del cerebro trabajan de otra manera.', 5)):
        L += ['', f'## {titulo}', '', texto, '', '| Vía | ' + ' | '.join(p['etapa'] for p in pesos) + ' |', '|' + '---|' * (len(pesos) + 1)]
        for k in sorted(que_aprenden(ult, aprenden), key=lambda k: -ult['vias'][k]['cambio'])[:n]:
            L.append(f'| `{k}` | ' + ' | '.join(_num(p['vias'].get(k, {}).get('cambio'), 3) for p in pesos) + ' |')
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
    s = Escuela(a.nombre, a.plantilla, a.escala, a.semilla, a.dispositivo, a.plasticidad, a.control, a.hilos, a.examen, a.eta)
    s.cursar(plan, a.repaso)
    if a.recarga:
        otra = Escuela(a.nombre, dispositivo=a.dispositivo, plasticidad=a.plasticidad, hilos=a.hilos, examen=a.examen)
        otra.examen('guardado y vuelto a cargar')
    print(informe(a.nombre))


if __name__ == '__main__':
    main()
