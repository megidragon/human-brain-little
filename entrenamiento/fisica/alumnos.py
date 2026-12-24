# -*- coding: utf-8 -*-
"""
Quién mueve el cuerpo: el cerebro, o alguien con quien compararlo.

Un alumno contesta a cada turno con una acción, como la de la interfaz del cerebro: `paso(obs, m, leccion)`.  Todos
mueven los mismos músculos.  Los que no son el cerebro sirven para saber qué vale su nota:

Relajado     no hace nada.  Lo que saque es lo que regala la lección.
Repetidor    repite lo que hizo otro en otra ocasión: moverse igual, pero sin enterarse de lo que tiene delante.
Experto      (experto.py) sabe lo que quiere el maestro y dónde está cada cosa, y lo hace con los músculos del alumno.  Es el
             techo: si él no puede, el examen es imposible y no dice nada del cerebro.
Cerebro      el de verdad.
"""
import contextlib
import math

import numpy as np

from .escena import ARTICULACIONES, LADOS, RELAJADO


class Relajado:
    nombre = 'relajado'

    def paso(self, obs, m, leccion):
        return RELAJADO


class Repetidor:
    """Las acciones de otro examen, turno a turno e intento a intento.  Si uno se acaba, se queda como terminó."""
    nombre = 'repetidor'

    def __init__(self, intentos):
        """intentos   una tabla por intento, con una fila (`en_fila`) por turno"""
        self.intentos, self.i, self.k = [x for x in intentos if len(x)], -1, 0

    def paso(self, obs, m, leccion):
        if m.empieza or self.i < 0:
            self.i, self.k = self.i + 1, 0
        filas = self.intentos[self.i % len(self.intentos)]
        self.k += 1
        return de_fila(filas[min(self.k, len(filas)) - 1])


def en_fila(accion):
    """Lo que mueve de una acción, en 44 números."""
    art, cab = accion['articulaciones'], accion['cabeza']
    return [art[a][k] for a in ARTICULACIONES for k in ('flexor', 'extensor')] + [
        cab['giro'], cab['cabeceo'], cab['ladeo'], accion['boca']['mandibula']]


def de_fila(x):
    x = [float(v) for v in x]
    return dict(articulaciones={a: dict(flexor=x[2 * i], extensor=x[2 * i + 1]) for i, a in enumerate(ARTICULACIONES)},
                cabeza=dict(giro=x[-4], cabeceo=x[-3], ladeo=x[-2]), boca=dict(mandibula=x[-1]))


class Compas:
    """El maestro que lleva las piernas le toma el compás al alumno: cuando nota que la izquierda empieza el paso (el flexor del
    generador de la médula toma el relevo), adelanta o atrasa el suyo una parte de lo que se separan.  Si no, los dos ritmos se cruzan, y
    lo que se aprende en un momento del paso se desaprende en el siguiente (docs/ESTUDIO_APRENDIZAJE.md, apartado 25)."""
    RELEVO, SIGUE = 0.45, 0.6           # por dónde va el paso del maestro cuando el flexor toma el relevo, y cuánto lo sigue

    def __init__(self, c):
        self.c, r = c, c.red
        self.ids = [np.arange(*r.rango(f'med.marcha.{h}.centro', g)) for h in 'ID' for g in ('flexor', 'extensor')] \
            if 'med.marcha.I.centro' in r.nombres else []
        self.x, self.antes = 0.0, None

    def paso(self, marcha):
        if not self.ids:
            return
        self.c.al_dia('cuenta')
        n = [int(self.c.red.cuenta[i].sum()) for i in self.ids]
        if self.antes is not None:
            d = [a - b for a, b in zip(n, self.antes)]
            x = self.x + 0.2 * ((d[0] - d[1]) - (d[2] - d[3]) - self.x)
            if self.x < 0 <= x:
                marcha.fase = (marcha.fase + self.SIGUE * ((self.RELEVO - marcha.fase + 0.5) % 1.0 - 0.5)) % 1.0
            self.x = x
        self.antes = n


def callar(obs, articulaciones):
    """Quita de lo que siente la fuerza con la que le sujetan esas articulaciones."""
    art, llevada = obs['articulaciones'], dict(obs.get('cabeza_llevada') or {})
    for n in articulaciones:
        for quien in ([f'tronco_{lado}' for lado in LADOS] if n.startswith('tronco') else [n]):
            if quien in art:
                art[quien]['carga'] = 0.0
        llevada.pop({'cuello': 'cabeceo', 'cuello_giro': 'giro', 'cuello_lado': 'ladeo'}.get(n, n), None)
    obs['cabeza_llevada'] = llevada


class Cerebro:
    """Un cerebro con su interfaz (`cerebro.interfaz.Cuerpo`), en este mismo proceso.

    correa_callada   no nota lo que le sujeta lo que esa lección no enseña.  La oliva toma por error cualquier empujón, y con una
                     correa que no deja que nada se mueva el error es el temblor de sus propios músculos, unas veces a un lado y otras a
                     otro: a quien aprenda a tensarse con los errores lo pondría rígido"""
    nombre = 'cerebro'

    def __init__(self, cu, correa_callada=False):
        self.cu, self.c, self.correa_callada = cu, cu.c, correa_callada
        self.compas = Compas(cu.c)

    def empezar(self):
        """Descansado y comido: así se pueden comparar dos lecciones, o dos exámenes.  Lo aprendido no se toca."""
        if self.cu.medio is not None:
            self.cu.medio.reanimar()

    @contextlib.contextmanager
    def sin_aprender(self):
        """Mientras dura, ninguna sinapsis cambia: así se examina."""
        c = self.c
        antes = c.aprendizaje, c.estructural
        c.aprendizaje = c.estructural = False
        try:
            yield
        finally:
            c.aprendizaje, c.estructural = antes

    def paso(self, obs, m, leccion):
        from cerebro.interfaz.protocolo import de_json
        from cerebro.sueno import PRESION_TONICA
        if self.correa_callada:
            callar(obs, [*leccion.sujeta, *(leccion.tomadas if getattr(leccion, 'callada', False) else ())])
        cu, obs = self.cu, de_json(obs)
        if leccion.luz < 1.0 and 'vista' in obs:
            obs['vista'].update({o: (obs['vista'][o] * leccion.luz).astype(np.uint8) for o in LADOS})
        self.c.sueno.fija = PRESION_TONICA if leccion.sueno is None else leccion.sueno
        # la boca de este cuerpo es la del simulador: la suya la sigue, y lo que manda es lo que querría hacer con ella
        abre = m.q['mandibula'] / math.radians(28)
        cu.boca.apertura, cu.boca.v_apertura = max(0.0, min(1.0, abre)), m.v['mandibula'] / math.radians(28)
        accion = cu.paso(obs, round(1000 * m.dt))
        mu = cu.musculos
        accion['boca']['mandibula'] = max(0.0, min(1.0, 0.15 + 2.5 * (mu.par('apertura_mandibula') - mu.par('cierre_mandibula'))))
        if hasattr(leccion, 'marcha'):
            self.compas.paso(leccion.marcha)
        return accion


class Premio:
    """Otro alumno, al que cuando le sale le cae una gota dulce en la lengua.  No hay premio por lo que hizo el maestro.

    logro   la gota cae al acertar;  azar   las mismas gotas, en cualquier otro momento: el control de que lo que se aprende es
    por lo que se hizo, y no por el dulce;  ninguno"""
    MODOS = ('ninguno', 'logro', 'azar')
    GOTA, DURA_S, ESPERA_S = 0.8, 0.4, 1.5             # las de entrenamiento/premio.py, que suben la dopamina del accumbens

    def __init__(self, alumno, modo, rng):
        if modo not in self.MODOS:
            raise ValueError(f'premio: {", ".join(self.MODOS)}')
        self.alumno, self.modo, self.rng = alumno, modo, rng
        self.t, self.vistos, self.tocan, self.dados, self.cayo = 0.0, 0, 0, 0, -math.inf

    def paso(self, obs, m, leccion):
        self.t += m.dt
        acierta, self.vistos = leccion.aciertos > self.vistos, leccion.aciertos
        lista = self.t - self.cayo > self.ESPERA_S
        self.tocan += acierta and lista
        if self.modo == 'logro':
            cae = acierta and lista
        else:                                          # tantas como aciertos lleva, repartidas al azar
            cae = self.modo == 'azar' and lista and self.dados < self.tocan and self.rng.random() < m.dt / 5.0
        if cae:
            self.cayo, self.dados = self.t, self.dados + 1
        dulce = self.GOTA * math.exp((self.cayo - self.t) / self.DURA_S)
        if dulce > 0.02:
            gusto = dict(obs.get('gusto') or {})
            gusto['dulce'] = gusto.get('dulce', 0.0) + dulce
            obs['gusto'] = gusto
        return self.alumno.paso(obs, m, leccion)
