# -*- coding: utf-8 -*-
"""
Cómo es una lección, y cómo se vive.

Una lección es un guion: qué postura quiere el maestro en cada turno, qué pasa alrededor (quién ofrece qué, y dónde) y
cómo se mide si salió.  El guion no sabe quién mueve el cuerpo.  Con la mano del maestro puesta (α = 1) es una
demostración; con el maestro suelto (α = 0) es el examen, y el guion solo decide lo que pasa alrededor.

**Lo que se mide sale de los medidores del simulador**, no de lo que el maestro quería: así no hay forma de aprobar sin
que la cosa haya ocurrido.
"""
import math

import numpy as np

from .escena import LADOS
from .maestro import MANO_FLOJA, Brazo, Guia, en_los_dos, rad, suave

PIERNAS = tuple(f'{s}_{lado}' for lado in LADOS for s in ('cadera', 'rodilla', 'tobillo', 'dedos_pie'))
CORREA = ('tronco', 'tronco_lado')                     # la correa de la silla
CABEZA = ('cuello', 'cuello_giro', 'cuello_lado')


def brazo(lado):
    return tuple(f'{s}_{lado}' for s in ('hombro', 'codo', 'muneca', 'dedos_mano'))


SENTADO = {**en_los_dos(cadera=83.5, rodilla=83.5, tobillo=0, dedos_pie=0, hombro=2, codo=62, muneca=0),
           'dedos_mano_I': MANO_FLOJA, 'dedos_mano_D': MANO_FLOJA, 'mandibula': 0.0,
           **rad(tronco=0, tronco_lado=0, cuello=0, cuello_giro=0, cuello_lado=0)}


class Leccion:
    """Base de todas.

    escena     el experimento del cuerpo humano en el que pasa
    aprende    las articulaciones que tiene que mover el alumno: las que el maestro va soltando
    sujeta     las que el maestro no suelta nunca, tampoco en el examen
    segundos   lo que dura un examen
    logro      el medidor que decide cada intento, en las escenas que vuelven a empezar solas.  Entonces la nota es la
               parte de los intentos que se logran, y `intentos` cuántos tiene un examen
    aprobado   la nota desde la que se da por sabida (0-1)
    depende    lo que hay que hacer depende de dónde está cada cosa, y con un movimiento aprendido de memoria no se aprueba.  Un
               objetivo puede decir otra cosa
    situaciones   cuántas veces se examina, cada una con las cosas en otro sitio
    crece      por dónde se puede hacer más difícil, o más fácil (escalera.py): {dificultad: (paso, la más difícil, la más fácil)},
               con None si no hay límite, o {dificultad: [valores, de fácil a difícil]}"""
    nombre = titulo = escena = logro = ''
    aprende, sujeta = (), ()
    segundos, intentos, situaciones = 40.0, None, 2
    aprobado, depende, crece = 0.7, False, {}
    sin_correa, sin_cuello = False, False              # lo que ya no le sujeta nadie: mientras hace lo demás, tiene que aguantarlo él
    luz, sueno = 1.0, None                             # cuánta luz hay, y cuánto sueño tiene (None: el de quien está descansado)

    def __init__(self, cuerpo, rng, **dificultad):
        self.c, self.rng = cuerpo, rng
        for k, v in dificultad.items():
            if k not in self.crece and k not in ('sin_correa', 'sin_cuello'):
                raise TypeError(f'la lección {self.nombre} no tiene la dificultad «{k}» (tiene: {", ".join(self.crece)})')
            setattr(self, k, v)
        self.sueltas = tuple(n for suelta, partes in ((self.sin_correa, CORREA), (self.sin_cuello, CABEZA)) if suelta
                             for n in partes if n in self.sujeta)
        self.aprende, self.sujeta = self.aprende + self.sueltas, tuple(n for n in self.sujeta if n not in self.sueltas)
        self.guion_, self.m, self.logrado = None, None, False
        self.cuentas = {}
        self.sin_ayuda, self.aciertos, self.bien = 0.0, 0, 0.0
        self.preparar()

    # ------------------------------------------------------------------ lo que define cada lección
    reposo = SENTADO                                   # la postura con la que empieza
    arranque = {}                                      # los motores de la escena con los que empieza

    def preparar(self):
        pass

    def cambios(self):
        """Lo que cambia de la escena con la dificultad, con las claves del archivo del experimento."""
        return {}

    def guion(self):
        """Generador: cambia lo que quiere el maestro y lo que pasa alrededor, y cede el turno con `yield`.

        postura   {articulación: radianes}
        motores   {motor de la escena: orden}
        siente    {sentido: valor}: lo que nota el alumno y el simulador no sabe (olores, sabores…)
        tomadas   {articulación: fuerza}: lo que alguien le mueve en este momento, también en el examen"""
        while True:
            yield

    def medir(self, m):
        """Apunta lo que pasó en este turno."""

    def notar(self, accion):
        """Mira lo que acaba de contestar el alumno."""

    def lejos(self, m):
        """Cuánto se aparta el cuerpo de lo que haría el maestro, en lo que se aprende: 1 es media articulación."""
        return max((abs(self.postura[n] - m.q[n]) / self.c.media(n) for n in self.aprende), default=0.0)

    def erguido(self, m):
        """¿Aguanta en su sitio lo que ya no le sujeta nadie?"""
        return all(abs(m.q[n] - self.postura[n]) < math.radians(20) for n in self.sueltas)

    def nota(self):
        """De 0 a 1, en lo suyo.  Si además tenía que aguantarse, cuenta la parte del tiempo que lo hizo (`resultado`)."""
        return self.media('logrado')

    # ------------------------------------------------------------------ cómo se vive
    def paso(self, m):
        if m.empieza:
            self.terminar()
        self.m = m
        if m.empieza or self.guion_ is None:
            self.postura = dict(self.reposo)
            self.motores, self.siente, self.fase, self.en_fase = dict(self.arranque), {}, '', 0.0
            self.tomadas = {}
            self.guion_ = self.guion()
        else:
            self.medir(m)
            if self.sueltas:
                self.apuntar('erguido', self.erguido(m))
            if self.logro and not self.logrado and m.medidas[self.logro]['logrado'] > 0:
                self.logrado = True
                self.acertar()
                self.apuntar('segundos_hasta_lograrlo', m.t)
        next(self.guion_)
        self.en_fase += m.dt

    def terminar(self):
        """Se acabó un intento."""
        if self.logro and self.guion_ is not None:
            self.apuntar('logrado', self.logrado)
        self.guion_, self.logrado = None, False

    def apuntar(self, nombre, valor):
        """Suma a una cuenta; `media` da su promedio."""
        c = self.cuentas.setdefault(nombre, [0.0, 0])
        c[0] += float(valor)
        c[1] += 1

    def media(self, nombre, si_falta=0.0):
        suma, veces = self.cuentas.get(nombre, (0.0, 0))
        return suma / veces if veces else si_falta

    def acertar(self):
        """Le salió.  Solo cuenta si lo hizo sin que nadie lo llevara."""
        if self.sin_ayuda > 0.5:
            self.aciertos += 1

    def va_bien(self, si, cada=2.0):
        """En lo que se hace seguido, como aguantar: un acierto por cada par de segundos bien."""
        self.bien = self.bien + self.m.dt if si else 0.0
        if self.bien >= cada:
            self.bien = 0.0
            self.acertar()

    def resultado(self):
        return dict(nota=round(self.nota() * self.media('erguido', 1.0), 4),
                    **{k: round(s / max(v, 1), 4) for k, (s, v) in self.cuentas.items()})

    # ------------------------------------------------------------------ piezas de un guion
    def empezar(self, fase):
        self.fase, self.en_fase = fase, 0.0

    def quieto(self, segundos, fase=None):
        if fase:
            self.empezar(fase)
        for _ in range(max(1, round(segundos / self.m.dt))):
            yield

    def ir(self, postura, segundos, fase=None):
        """Lleva lo que se quiere, como se mueve una mano, hasta otra postura."""
        if fase:
            self.empezar(fase)
        desde = {n: self.postura[n] for n in postura}
        n = max(1, round(segundos / self.m.dt))
        for k in range(1, n + 1):
            u = suave(k / n)
            self.postura.update({a: desde[a] + u * (postura[a] - desde[a]) for a in postura})
            yield


# ====================================================================== lo que siente el alumno
def sentir(m, leccion, guia, llevadas):
    """Los sentidos del alumno en este turno: los del cuerpo, más lo que nota de las manos del maestro.

    llevadas   las articulaciones que el maestro tiene agarradas"""
    obs = m.obs
    art = obs['articulaciones']
    k = -15.0
    for lado in LADOS:
        for s in ('dedos_pie', 'tobillo', 'rodilla', 'cadera', 'hombro', 'codo', 'muneca', 'dedos_mano'):
            n = f'{s}_{lado}'
            art[n]['carga'] = round(guia.carga(m, n), 4) if n in llevadas else 0.0
    if 'tronco' in llevadas:
        # los músculos de cada lado tiran en diagonal: adelante y hacia su lado
        de_lado = 0.5 * m.par['tronco_lado'] / guia.cuerpo.flanco
        lados = dict(I=0.5 * m.par['tronco'] + de_lado, D=0.5 * m.par['tronco'] - de_lado)
        for lado, par in lados.items():
            f = guia.cuerpo.par_maximo[f'tronco_{lado}_{"flexor" if par >= 0 else "extensor"}']
            art[f'tronco_{lado}']['carga'] = round(max(-1.0, min(1.0, k * par / f)), 4)
    # la cabeza y la boca tienen sus propios músculos: lo que falta para girar a la derecha, levantarla, ladearla a la izquierda y abrir
    llevada = {}
    if 'cuello_giro' in llevadas:
        llevada['giro'] = round(guia.carga(m, 'cuello_giro'), 4)
    if 'cuello' in llevadas:
        llevada['cabeceo'] = round(-guia.carga(m, 'cuello'), 4)
    if 'cuello_lado' in llevadas:
        llevada['ladeo'] = round(guia.carga(m, 'cuello_lado'), 4)
    if 'mandibula' in llevadas:
        llevada['mandibula'] = round(guia.carga(m, 'mandibula'), 4)
    if llevada:
        obs['cabeza_llevada'] = llevada
    obs['tacto'] = [c for c in obs['tacto'] if c['presion'] > 0.002]
    obs.update(leccion.siente)
    return obs


class Clase:
    """Junta una lección, un alumno y la mano del maestro, y los hace vivir turno a turno."""

    def __init__(self, escena, cuerpo, leccion, alumno, ayuda=0.0, apuntes=None):
        """ayuda     cuánto pone el maestro en lo que se aprende: un número de 0 a 1, o función(leccion, m) -> número
        apuntes     función(m, leccion, accion, alfa) que se llama en cada turno, para registrar"""
        self.escena, self.leccion, self.alumno, self.ayuda, self.apuntes = escena, leccion, alumno, ayuda, apuntes
        self.guia = Guia(cuerpo)

    def turnos(self):
        """Vive los turnos de la escena, y da cada uno a quien quiera mirarlos."""
        le, guia = self.leccion, self.guia
        for m in self.escena:
            if m.empieza:
                guia.reiniciar()
            le.paso(m)
            alfa = float(self.ayuda(le, m) if callable(self.ayuda) else self.ayuda)
            le.sin_ayuda = 0.0 if alfa > 0 else le.sin_ayuda + m.dt
            fuerza = {n: 1.0 for n in le.sujeta}
            if alfa > 0:
                fuerza.update({n: alfa for n in le.aprende})
            fuerza.update(le.tomadas)
            obs = sentir(m, le, guia, fuerza)
            accion = self.alumno.paso(obs, m, le)
            le.notar(accion)
            self.escena.responder(accion, guia.ordenes({n: le.postura[n] for n in fuerza}, fuerza, m, le.motores))
            if self.apuntes is not None:
                self.apuntes(m, le, accion, alfa)
            yield m

    def vivir(self):
        for _ in self.turnos():
            pass
        if self.leccion.logrado:                       # el que quedó a medias no cuenta
            self.leccion.terminar()
        r = self.escena.resumen()
        if self.leccion.logro and 'intentos' in r:     # los intentos los cuenta el simulador
            self.leccion.cuentas['logrado'] = [r['logrados'], r['intentos']]
        return self.leccion.resultado()


def dar(n):
    """Un número al azar entre dos, con un generador: dar((a, b))(rng)."""
    return lambda rng: float(rng.uniform(*n))


__all__ = ['Leccion', 'Clase', 'sentir', 'Brazo', 'PIERNAS', 'CORREA', 'CABEZA', 'SENTADO', 'brazo', 'np', 'math']
