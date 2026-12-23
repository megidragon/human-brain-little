# -*- coding: utf-8 -*-
"""
Quién mueve el cuerpo: el cerebro, o alguien con quien compararlo.

Un alumno contesta a cada turno con una acción, como la de la interfaz del cerebro: `paso(obs, m, leccion)`.  Todos
mueven los mismos músculos.  Los que no son el cerebro sirven para saber qué vale su nota:

Relajado     no hace nada.  Lo que saque es lo que regala la lección.
Repetidor    repite lo que hizo otro en otra ocasión: moverse igual, pero sin enterarse de lo que tiene delante.
Experto      sabe lo que quiere el maestro y dónde está cada cosa, y lo hace con los músculos del alumno.  Es el techo:
             si él no puede, el examen es imposible y no dice nada del cerebro.
Cerebro      el de verdad.
"""
import copy
import math

import numpy as np

from .escena import LADOS, RELAJADO
from .modelo import de_cuaternion

G = 9.81


class Relajado:
    nombre = 'relajado'

    def paso(self, obs, m, leccion):
        return RELAJADO


class Repetidor:
    """Las acciones de otro examen, una por turno.  Si se acaban, empieza otra vez."""
    nombre = 'repetidor'

    def __init__(self, acciones):
        self.acciones, self.k = acciones, 0

    def paso(self, obs, m, leccion):
        a = self.acciones[self.k % len(self.acciones)]
        self.k += 1
        return a


def solo_lo_que_mueve(accion):
    """De una acción, lo que hace falta para repetirla."""
    return dict(
        articulaciones={a: dict(flexor=x['flexor'], extensor=x['extensor']) for a, x in accion['articulaciones'].items()},
        cabeza={k: accion['cabeza'][k] for k in ('giro', 'cabeceo', 'ladeo')}, boca=dict(mandibula=accion['boca']['mandibula']))


class Experto:
    """Sostiene el peso de cada parte y corrige hacia la postura del maestro, todo con los 40 músculos.

    Nota lo mismo que un cuerpo (ángulos, velocidades, cuánto aprieta el suelo cada pie), pero conoce los pesos."""
    nombre = 'experto'
    RAPIDEZ = 12.0                                     # con qué rapidez corrige, en 1/s: el turno dura 20 ms, y más deprisa oscila

    def __init__(self, cuerpo):
        self.c = cuerpo
        self.con_el = {}                               # qué se mueve con cada giro

    def _suelo(self, obs):
        """Con cuántos newtons empuja el suelo cada pie."""
        f = dict.fromkeys(LADOS, 0.0)
        for t in obs['tacto']:
            if t['parte'] == 'pie':
                f[t['lado']] += t['presion'] * (500.0 if t['u'] > 0.8 else 1000.0)
        return f

    def pares(self, obs, m, postura):
        """{giro: par} que lleva el cuerpo hacia la postura."""
        c = self.c
        base = (m.lugar['pelvis'], de_cuaternion(m.giro['pelvis'])) if 'pelvis' in m.giro else None
        todas, ejes = c.lugares(m.q, base)
        suelo = self._suelo(obs) if base is not None else None
        pares = {}
        for nombre in c.muelle:
            if nombre.startswith('dedos_mano') or nombre not in ejes:
                continue
            if nombre not in self.con_el:
                self.con_el[nombre] = [i for i in c.cuelga_de(c.de_quien[nombre]) if c.partes[i].masa > 0]
            punto, eje = ejes[nombre]
            peso, inercia = 0.0, c.giros[nombre].inercia
            for i in self.con_el[nombre]:
                parte = c.partes[i]
                r = todas[i][0] + todas[i][1] @ parte.centro - punto
                peso += eje @ np.cross(r, [0.0, 0.0, -G * parte.masa])
                inercia += parte.masa * float(np.sum(np.cross(eje, r) ** 2))
            if suelo is not None and nombre[-2:] in ('_I', '_D') and nombre[:4] in ('cade', 'rodi', 'tobi'):
                pie = todas[c.indice[f'pie_{nombre[-1]}']][0]
                peso += eje @ np.cross(pie + [0.02, 0.0, 0.0] - punto, [0.0, 0.0, suelo[nombre[-1]]])
            K, D = c.muelle[nombre]
            w = min(self.RAPIDEZ, math.sqrt(0.6 * K / inercia))
            quiere = postura.get(nombre, m.q[nombre])
            g = c.giros[nombre]
            pares[nombre] = (-peso + g.rigidez * (quiere - g.reposo)
                             + inercia * (w * w * (quiere - m.q[nombre]) - 1.6 * w * m.v[nombre]))
        return pares

    def paso(self, obs, m, leccion):
        c, postura = self.c, leccion.postura
        pares = self.pares(obs, m, postura)
        a = copy.deepcopy(RELAJADO)
        art = a['articulaciones']

        def tirar(nombre, par, q, v):
            for tipo, p in (('flexor', par), ('extensor', -par)):
                if p > 0:
                    art[nombre][tipo] = min(1.0, p / c.tira(f'{nombre}_{tipo}', q, v))
        for nombre, par in pares.items():
            if nombre in art:
                tirar(nombre, par, m.q[nombre], m.v[nombre])
        for lado, s in (('I', 1.0), ('D', -1.0)):
            # el tronco lo doblan los músculos de los dos lados, en diagonal; el cuello, también los dos
            tirar(f'tronco_{lado}', 0.5 * pares['tronco'] + s * pares['tronco_lado'] / 0.7,
                  m.q['tronco'] + s * 0.35 * m.q['tronco_lado'], m.v['tronco'] + s * 0.35 * m.v['tronco_lado'])
            tirar(f'cuello_{lado}', 0.5 * pares['cuello'], m.q['cuello'], m.v['cuello'])
            mano = f'dedos_mano_{lado}'
            tirar(mano, 1.5 * (postura.get(mano, 0.0) - m.q[mano]), m.q[mano], m.v[mano])
        a['cabeza']['giro'] = max(-1.0, min(1.0, pares['cuello_giro'] / 6.0))
        a['cabeza']['ladeo'] = max(-1.0, min(1.0, pares['cuello_lado'] / 6.0))
        a['boca']['mandibula'] = max(0.0, min(1.0, postura.get('mandibula', 0.0) / math.radians(28)))
        return a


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


class Cerebro:
    """Un cerebro con su interfaz (`cerebro.interfaz.Cuerpo`), en este mismo proceso."""
    nombre = 'cerebro'

    def __init__(self, cu):
        self.cu, self.c = cu, cu.c
        self.compas = Compas(cu.c)

    def empezar(self):
        """Descansado y comido: así se pueden comparar dos lecciones, o dos exámenes.  Lo aprendido no se toca."""
        if self.cu.medio is not None:
            self.cu.medio.reanimar()

    def paso(self, obs, m, leccion):
        from cerebro.interfaz.protocolo import de_json
        from cerebro.sueno import PRESION_TONICA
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
