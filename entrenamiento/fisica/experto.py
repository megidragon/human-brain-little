# -*- coding: utf-8 -*-
"""
Un alumno que ya sabe: hace las lecciones con los 40 músculos del cuerpo, sin maestro y sin cerebro.

Sirve para saber si un examen se puede aprobar.  Lo que él no consiga no dice nada de un cerebro que tampoco lo consiga.
"""
import copy
import math

import numpy as np

from .escena import LADOS, RELAJADO
from .modelo import de_cuaternion

G = 9.81


class Experto:
    """Sostiene el peso de cada parte y corrige hacia la postura del maestro, todo con los 40 músculos.

    Nota lo mismo que un cuerpo (ángulos, velocidades, cuánto aprieta el suelo cada pie), pero conoce los pesos."""
    nombre = 'experto'
    RAPIDEZ = 12.0                                     # con qué rapidez corrige, en 1/s: el turno dura 20 ms, y más deprisa oscila
    SUELTA = math.radians(8.0)                         # lo menos que dobla las rodillas

    def __init__(self, cuerpo):
        self.c = c = cuerpo
        self.giros = [n for n in c.muelle if n in c.de_quien]
        self.centros = np.array([p.centro for p in c.partes])
        self.masas = np.zeros((len(self.giros), len(c.partes)))        # lo que pesa cada parte que se mueve con cada giro
        for j, n in enumerate(self.giros):
            con_el = c.cuelga_de(c.de_quien[n])
            self.masas[j, con_el] = [c.partes[i].masa for i in con_el]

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
        punto, eje = (np.array([ejes[n][k] for n in self.giros]) for k in (0, 1))
        donde = np.array([p + R @ centro for (p, R), centro in zip(todas, self.centros)])
        r = donde[None] - punto[:, None]                               # de cada giro a cada parte
        def par_de(fuerza, x, y, e):
            """El par alrededor de un eje de una fuerza hacia arriba, aplicada a (x, y) de él."""
            return fuerza * (e[..., 0] * y - e[..., 1] * x)
        peso = par_de(-G * self.masas, r[..., 0], r[..., 1], eje[:, None]).sum(1)
        inercia = (self.masas * ((r * r).sum(-1) - np.einsum('jk,jik->ji', eje, r) ** 2)).sum(1)
        suelo = self._suelo(obs) if base is not None else None
        pares = {}
        for j, nombre in enumerate(self.giros):
            if suelo is not None and nombre[-2:] in ('_I', '_D') and nombre[:4] in ('cade', 'rodi', 'tobi'):
                pie = todas[c.indice[f'pie_{nombre[-1]}']][0] + [0.02, 0.0, 0.0] - punto[j]
                peso[j] += par_de(suelo[nombre[-1]], pie[0], pie[1], eje[j])
            g, i = c.giros[nombre], c.giros[nombre].inercia + inercia[j]
            w = min(self.RAPIDEZ, math.sqrt(0.6 * c.muelle[nombre][0] / i))
            quiere = postura.get(nombre, m.q[nombre])
            pares[nombre] = float(-peso[j] + g.rigidez * (quiere - g.reposo)
                                  + i * (w * w * (quiere - m.q[nombre]) - 1.6 * w * m.v[nombre]))
        return pares

    def sin_trabar(self, postura):
        """La misma postura, con las rodillas un poco sueltas: con ellas del todo rectas la pierna no tiene con qué corregir, y se le va el pie."""
        postura = dict(postura)
        for lado in LADOS:
            falta = self.SUELTA - postura.get(f'rodilla_{lado}', self.SUELTA)
            if falta > 0:
                for n, parte in (('rodilla', 1.0), ('cadera', 0.5), ('tobillo', 0.5)):
                    postura[f'{n}_{lado}'] = postura.get(f'{n}_{lado}', 0.0) + parte * falta
        return postura

    def paso(self, obs, m, leccion):
        c, postura = self.c, self.sin_trabar(leccion.postura)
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
            tirar(f'tronco_{lado}', 0.5 * (pares['tronco'] + s * pares['tronco_lado'] / c.flanco),
                  m.q['tronco'] + s * c.flanco * m.q['tronco_lado'], m.v['tronco'] + s * c.flanco * m.v['tronco_lado'])
            tirar(f'cuello_{lado}', 0.5 * pares['cuello'], m.q['cuello'], m.v['cuello'])
            mano = f'dedos_mano_{lado}'
            tirar(mano, 1.5 * (postura.get(mano, 0.0) - m.q[mano]), m.q[mano], m.v[mano])
        a['cabeza']['giro'] = max(-1.0, min(1.0, pares['cuello_giro'] / 6.0))
        a['cabeza']['ladeo'] = max(-1.0, min(1.0, pares['cuello_lado'] / 6.0))
        a['boca']['mandibula'] = max(0.0, min(1.0, postura.get('mandibula', 0.0) / math.radians(28)))
        a['animo'] = dict(vigilia=float(leccion.luz > 0.5 or (leccion.sueno or 0.0) < 0.5))        # a oscuras y con sueño, se duerme
        return a
