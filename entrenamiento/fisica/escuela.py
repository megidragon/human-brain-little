# -*- coding: utf-8 -*-
"""
La escuela en el simulador de física: un alumno sube la escalera de objetivos, y queda apuntado cómo aprende.

Va por etapas.  Cada una son unos minutos del objetivo que toca, con repasos de los que ya superó, y luego un examen: el
objetivo y dos de los superados, los que hace más que no se miran.  Al examinarse no aprende y nadie le ayuda (examen.py).

    aprueba            se le examina otra vez, en situaciones que no ha visto nunca.  Si también aprueba, está superado, se pasa al
                       siguiente y la escalera crea los que falten para que haya tres por delante
    se atasca          si en PACIENCIA etapas no mejora, se le pone delante un apoyo: lo mismo, más fácil.  Si ya no lo hay, se aparca
                       y se sigue con otra rama hasta que sepa algo más
    se le olvida       si suspende dos veces seguidas uno que tenía superado, deja de estarlo y vuelve a tocarle

En la carpeta del alumno, entrenamiento/alumnos/NOMBRE/, queda:
    cerebro/                 el estado del cerebro, que se puede cargar en cualquier mundo;
    fisica.json              lo superado, los objetivos que creó el programa y las etapas: qué se practicó, los exámenes, las tasas
                             de disparo y cuánto cambiaron las microzonas;
    pesos.npz, pesos.jsonl   cómo han cambiado las sinapsis en cada etapa (cerebro/registro.py);
    practica.csv             una fila por episodio de práctica;
    informe.md, informe.png  el resumen, que se rehace después de cada etapa.

Para parar un entrenamiento sin perder nada, se crea un archivo PARAR en esa carpeta: termina la etapa y lo guarda todo.
"""
import csv
import json
import os
import time

import numpy as np

from ..alumno import ALUMNOS, Alumno
from ..ayuda import Ayuda
from .alumnos import Cerebro, Premio
from .escalera import Escalera, Objetivo
from .examen import examinar, juzgar, varas, vivir
from .leccion import CABEZA, CORREA
from .lecciones import LECCIONES

EPISODIO_S = 60.0
DESCANSO = Objetivo('descanso', 'dormir', titulo='Noches y días, sin maestro')
PACIENCIA, MEJORA = 6, 0.05                            # etapas sin mejorar al menos esto antes de darlo por atascado
REPASA = 2                                             # superados que se examinan en cada etapa
SUELTAN = (('cabeza', 'sin_cuello', CABEZA), ('tronco', 'sin_correa', CORREA))     # la lección, y lo que deja de sujetarle el maestro cuando la supera
METABOLISMO, DE_ANTES = 1.0, 72.0                       # segundos del cuerpo por segundo de lección: aquí el tiempo es el de verdad, y con el
                                                       # de Minecraft (un día en veinte minutos) tensar el cuello un minuto gasta como más de una hora
CAMPOS = ('fecha', 'objetivo', 'leccion', 'repaso', 'minutos', 'segundos', 'ayuda', 'veces', 'fuerza_del_maestro', 'nota', 'premios',
          'reloj_s', 'medidas')


class Escuela(Alumno):
    """ayuda    'a_demanda' (el alumno va solo, y el maestro le ayuda si se equivoca) o un número fijo, de 0 a 1
    premio     ver `alumnos.Premio`;  repaso   por cada minuto del objetivo, los que se repasa de lo superado
    correa_callada   ver `alumnos.Cerebro`.  Se decide al crearlo, y va con él
    suelta           lo que ya sabe sostener no se lo sujeta nadie mientras practica otra cosa.  Si se lo sujetan, en cinco minutos de
                     sentarse se le olvida la cabeza (estudio, 27.5).  En los exámenes se le sujeta lo que diga el objetivo
    en_vivo          se puede mirar desde el panel del simulador mientras dura"""
    ARCHIVO, DT_MS = 'fisica.json', 20

    def __init__(self, nombre, ayuda='a_demanda', premio='ninguno', repaso=0.25, avisa=print, correa_callada=False, en_vivo=False, suelta=True,
                 **opciones):
        super().__init__(nombre, dict(desde={}, correa_callada=bool(correa_callada), metabolismo=METABOLISMO), **opciones)
        if self.cu.medio is not None:                  # el sueño y el recambio de sinapsis siguen en el reloj lento
            self.cu.medio.K = float(self.reg.get('metabolismo', DE_ANTES))
        self.ayuda, self.premio, self.repaso, self.avisa, self.en_vivo = ayuda, premio, repaso, avisa, nombre if en_vivo else None
        self.suelta = suelta
        self.alumno = Cerebro(self.cu, self.reg.get('correa_callada', False))
        self.escalera = Escalera(self.reg)

    def _objetivo(self, nombre):
        return DESCANSO if nombre == DESCANSO.nombre else self.escalera[nombre]

    # ------------------------------------------------------------------ práctica
    def _sueltas(self, o):
        """Las partes que ya sabe sostener y que esta lección le sujetaría, como dificultades de la lección."""
        sabe = {self.escalera[n].leccion for n in self.reg['superados']} if self.suelta else ()
        return {k: True for leccion, k, partes in SUELTAN if leccion in sabe and set(partes) & set(LECCIONES[o.leccion].sujeta)}

    def _episodio(self, o, segundos, repaso=False, sueltas=None):
        """Un rato de práctica de un objetivo, en una situación nueva."""
        sueltas = self._sueltas(o) if sueltas is None else sueltas
        t0, n = time.time(), self.reg['episodios']
        rng, ayuda, fuerza = np.random.default_rng([n, self.reg['semilla']]), Ayuda(dt=self.DT_MS / 1000.0), []

        def cuanta(le, m):
            if self.ayuda != 'a_demanda':
                return float(self.ayuda)
            if m.empieza:
                ayuda.soltar()
            return ayuda.paso(le.lejos(m))[0]

        def apunta(m, le, accion, alfa):
            if alfa > 0 and le.aprende:
                fuerza.append(np.mean([abs(m.par[a]) / le.c.fuerza(a, m.par[a]) for a in le.aprende]))
        self.alumno.empezar()
        premio = Premio(self.alumno, self.premio, rng)
        r = vivir(o.leccion, premio, cuanta, 10 ** 6 + n, {**o.dificultad, **sueltas}, segundos, apunta, en_vivo=self.en_vivo)
        self.reg['episodios'] += 1
        self.reg['minutos'] += segundos / 60.0
        fila = dict(fecha=time.strftime('%Y-%m-%d %H:%M:%S'), objetivo=o.nombre, leccion=o.leccion, repaso=int(repaso),
                    minutos=round(self.reg['minutos'], 2), segundos=segundos,
                    ayuda=round(ayuda.ayudado / max(ayuda.tics, 1), 4) if self.ayuda == 'a_demanda' else self.ayuda, veces=ayuda.veces,
                    fuerza_del_maestro=round(float(np.mean(fuerza)), 4) if fuerza else 0.0, nota=r.pop('nota'), premios=premio.dados,
                    reloj_s=round(time.time() - t0, 1), medidas=json.dumps(r, ensure_ascii=False))
        ruta = os.path.join(self.carpeta, 'practica.csv')
        nuevo = not os.path.exists(ruta)
        os.makedirs(self.carpeta, exist_ok=True)
        with open(ruta, 'a', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, CAMPOS)
            if nuevo:
                w.writeheader()
            w.writerow(fila)
        return dict(fila, sueltas=sueltas)

    def practicar(self, o, minutos):
        """`minutos` del objetivo y, repartidos entre medias, repasos de los superados, empezando por los que peor lleva."""
        total, hecho, repasado, turno, filas = minutos * 60.0, 0.0, 0.0, 0, []
        sabe = sorted((x for x in self.reg['superados'] if x != o.nombre), key=self._holgura)
        while hecho < total - 1e-6:
            if sabe and repasado < self.repaso * hecho:
                filas.append(self._episodio(self.escalera[sabe[turno % len(sabe)]], EPISODIO_S, repaso=True))
                repasado, turno = repasado + EPISODIO_S, turno + 1
            else:
                filas.append(self._episodio(o, min(EPISODIO_S, total - hecho)))
                hecho += filas[-1]['segundos']
        return self._resumen(o, filas)

    @staticmethod
    def _resumen(o, filas):
        suyas = [f for f in filas if not f['repaso']]
        return dict(objetivo=o.nombre, minutos=round(sum(f['segundos'] for f in suyas) / 60.0, 2),
                    repaso_min=round(sum(f['segundos'] for f in filas if f['repaso']) / 60.0, 2),
                    **{k: [suyas[0][k], suyas[-1][k]] for k in ('ayuda', 'fuerza_del_maestro', 'nota')},
                    episodios=[[f['objetivo'], f['segundos'], f['repaso'], f['sueltas']] for f in filas])

    # ------------------------------------------------------------------ exámenes
    def notas(self, nombre):
        """Sus exámenes de un objetivo, por orden: [(número de etapa, resultado)]."""
        return [(k, e['examen'][nombre]) for k, e in enumerate(self.reg['etapas']) if nombre in e['examen']]

    def _holgura(self, nombre):
        """Cuánto le sobró para aprobar la última vez."""
        n = self.notas(nombre)
        return n[-1][1]['nota'] - self.escalera[nombre].aprobado if n else 0.0

    def examen(self, etapa, objetivos, practica=None, otras=0):
        """Lo examina de unos objetivos, apunta cómo están los pesos y lo guarda todo."""
        t0 = time.time()
        with self.alumno.sin_aprender(), self.tasas() as hz:
            esperas = [examinar(o.leccion, self.alumno, o.dificultad, otras=otras, en_vivo=self.en_vivo) for o in objetivos]
        notas = {}
        for o, espera, v in zip(objetivos, esperas, varas([o.examen for o in objetivos])):
            r = espera()
            r['aprueba'], r['por_que_no'] = juzgar(r, v, o.aprobado, o.depende)
            notas[o.nombre] = r
        fila = dict(etapa=etapa, minutos=round(self.reg['minutos'], 2), fecha=time.strftime('%Y-%m-%d %H:%M:%S'),
                    practica=practica, examen=notas, tasas=hz)
        if otras:
            fila['otras'] = otras
        cambio = self.mirar_pesos(etapa)
        if cambio is not None:
            fila['cambio_microzonas'] = cambio
        fila['reloj_s'] = round(time.time() - t0, 1)
        self.reg['etapas'].append(fila)
        self.guardar()
        self.avisa(f"{etapa:<34} {fila['minutos']:6.1f} min | " + '  '.join(f"{n} {r['nota']:.2f}{' ✔' if r['aprueba'] else ''}" for n, r in notas.items())
                   + (f' | microzonas {cambio:.3f}' if cambio is not None else '') + f"  ({fila['reloj_s']:.0f} s)")
        return notas

    def para_repasar(self, cuantos=REPASA):
        """Los superados que hace más que no se examinan."""
        ultima = {n: self.notas(n)[-1][0] for n in self.reg['superados'] if self.notas(n)}
        return [self.escalera[n] for n in sorted(ultima, key=ultima.get)[:cuantos]]

    # ------------------------------------------------------------------ subir la escalera
    def _superar(self, o):
        self.reg['superados'][o.nombre] = round(self.reg['minutos'], 2)
        if o.antes_de:
            self.reg['desde'][o.antes_de] = len(self.reg['etapas'])      # era un apoyo: el que se le resistía empieza de nuevo
        self.avisa(f'superado: {o.nombre}, «{o.titulo}»')
        self.escalera.mantener(self.avisa)
        self.guardar()

    def _olvidados(self, notas):
        """Los que ya no aprueba dos veces seguidas vuelven a tocarle."""
        for n in [n for n in notas if n in self.reg['superados']]:
            if not any(r['aprueba'] for _, r in self.notas(n)[-2:]):
                del self.reg['superados'][n]
                self.reg['desde'][n] = len(self.reg['etapas'])
                self.avisa(f'se le ha olvidado {n}: vuelve a tocarle')

    def _atascado(self, o):
        """¿Lleva PACIENCIA etapas con este objetivo sin mejorar?  Se cuenta desde que empezó con él, o desde que volvió a él."""
        xs = [r['nota'] for k, r in self.notas(o.nombre) if k >= self.reg['desde'].get(o.nombre, 0)
              and (self.reg['etapas'][k]['practica'] or {}).get('objetivo') == o.nombre]
        mitad = PACIENCIA // 2
        return len(xs) >= PACIENCIA and max(xs[-mitad:]) < max(xs[:-mitad]) + MEJORA

    def _desatascar(self, o):
        apoyo = self.escalera.apoyo(o)
        if apoyo is not None:
            self.avisa(f'se atasca en {o.nombre}: antes, {apoyo.nombre}, «{apoyo.titulo}»')
        else:
            self.reg['aparcados'][o.nombre], self.reg['desde'][o.nombre] = len(self.reg['superados']), len(self.reg['etapas'])
            self.avisa(f'se atasca en {o.nombre} y ya no se puede hacer más fácil: se aparca hasta que supere otro')
            self.escalera.mantener(self.avisa)
        self.guardar()

    def subir(self, minutos, etapa=10.0, lecciones=()):
        """Practica y se examina, objetivo a objetivo, durante esos minutos de práctica.  `lecciones`: solo los objetivos de esas."""
        from .informe import informe
        fin, parar = self.reg['minutos'] + minutos, os.path.join(self.carpeta, 'PARAR')
        self.escalera.lecciones = tuple(lecciones)
        self.escalera.mantener(self.avisa)
        while self.reg['minutos'] < fin - 1e-6:
            o = self.escalera.toca()
            if o is None:
                atascos = [x.nombre for x in self.escalera.quedan() if self.escalera.aparcado(x)]
                self.avisa('atascado en todo lo que puede practicar: ' + ', '.join(atascos)
                           + '.  Hay que mirar por qué no lo aprende, o pensar un objetivo nuevo (docs/ENTRENAMIENTO_FISICO.md)' if atascos else
                           'ya no queda nada que practicar de: ' + ', '.join(self.escalera.lecciones))
                break
            if not self.notas(o.nombre):               # lo que hace antes de practicarlo
                if self.examen(f'antes de {o.nombre}', [o])[o.nombre]['aprueba']:
                    self.avisa(f'{o.nombre}: ya lo sabía hacer')
                    self._superar(o)
                    continue
            hecho = self.practicar(o, min(etapa, fin - self.reg['minutos']))
            notas = self.examen(f'{hecho["minutos"]:g} min de {o.nombre}'.replace('.', ','), [o] + self.para_repasar(), hecho)
            self._olvidados(notas)
            if notas[o.nombre]['aprueba'] and self.examen(f'{o.nombre}, en situaciones nuevas', [o],
                                                          otras=len(self.reg['etapas']))[o.nombre]['aprueba']:
                self._superar(o)
            elif self._atascado(o):
                self._desatascar(o)
            informe(self.nombre)
            if os.path.exists(parar):
                os.remove(parar)
                self.avisa('parado, como se pidió: con la misma orden sigue donde estaba')
                break

    def seguir_a(self, otro):
        """Hace lo mismo que ya hizo otro alumno: los mismos episodios y los mismos exámenes, por el mismo orden.  Es lo que necesita un
        control.  Retoma por donde iba."""
        from .informe import informe
        with open(os.path.join(ALUMNOS, otro, self.ARCHIVO), encoding='utf-8') as f:
            suyo = json.load(f)
        if suyo.get('correa_callada', False) != self.reg.get('correa_callada', False):
            raise SystemExit(f'para comparar, los dos tienen que notar lo mismo: crea este igual que {otro}, con --correa-callada o sin ella')
        self.reg['propios'] = suyo['propios']
        self.escalera = Escalera(self.reg)
        for e in suyo['etapas'][len(self.reg['etapas']):]:
            hecho = e['practica']
            if hecho:
                hecho = self._resumen(self._objetivo(hecho['objetivo']),
                                      [self._episodio(self._objetivo(n), s, repaso, *(sueltas or [{}])) for n, s, repaso, *sueltas in hecho['episodios']])
            self.examen(e['etapa'], [self.escalera[n] for n in e['examen']], hecho, otras=e.get('otras', 0))
            informe(self.nombre)

    def descansar(self, minutos):
        """Noches y días en la colchoneta, sin maestro y con el aprendizaje en marcha.  Luego, el examen de todo lo superado: lo aprendido
        tiene que seguir ahí."""
        dura = 4.0 * LECCIONES['dormir'].dura
        filas = [self._episodio(DESCANSO, dura) for _ in range(max(1, round(minutos * 60.0 / dura)))]
        hecho = self._resumen(DESCANSO, filas)
        self.examen(f'{hecho["minutos"]:g} min de descanso'.replace('.', ','), [self.escalera[n] for n in self.reg['superados']], hecho)
