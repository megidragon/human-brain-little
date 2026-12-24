# -*- coding: utf-8 -*-
"""
Las manos del maestro: llevan el cuerpo del alumno a la postura que quieren, con la fuerza que se les diga.

En cada articulación el maestro es un muelle con freno hacia el ángulo que desea:

    par = α · [K · (deseado − real) + D · (velocidad deseada − velocidad)]

Con α = 1 el cuerpo va por donde él quiere; con α = 0 no hay nadie.  El muelle vive dentro del simulador, que lo
calcula en cada tick (2 ms): aquí solo se dice hacia dónde y con cuánta fuerza.

**Lo que siente el alumno.**  El par del maestro es justo lo que al alumno le falta: si la mano pesa y él no la
sostiene, la sostiene el maestro.  Se le cuenta como la carga de sus tendones: lo que el maestro empuja hacia la
flexión es fuerza que los flexores no están haciendo.  Por la oliva inferior llega al cerebelo como señal de error, y
es cero cuando el alumno lo hace solo.

    carga = −15 · par / (par máximo de esos músculos),   entre −1 y 1

El 15 es el que ya había: la carga del cuerpo anterior era 3 · (intención − postura), y ahí la intención se corría 5
por cada unidad de fuerza.
"""
import math
import xml.etree.ElementTree as ET

import numpy as np

from .escena import LADOS
from .modelo import Modelo

CARGA = 15.0                    # cuánto pesa en los tendones el par del maestro, en partes del par máximo
TOPE = 2.0                      # la fuerza máxima del maestro, en partes de la del alumno
SUAVE_S = 0.06                  # en cuánto sigue lo que se le pide: sin saltos
COGE_S = 0.15                   # y cuánto más tarda recién cogida una parte del cuerpo, para llevarla a su sitio sin tirones


def suave(u):
    """De 0 a 1 como se mueve una mano: arranca y frena despacio (mínima sacudida)."""
    u = min(1.0, max(0.0, u))
    return u * u * u * (10.0 + u * (6.0 * u - 15.0))


class Cuerpo(Modelo):
    """El modelo, con lo que hace falta saber de sus motores."""

    def __init__(self, ruta):
        super().__init__(ruta)
        self.muelle, self.par_maximo, self.musculos = {}, {}, {}
        raiz = ET.parse(ruta).getroot()
        # los músculos de cada costado del tronco tiran en diagonal: cuánto de lado, por cada parte hacia delante
        self.flanco = next(float(x.get('coef')) for t in raiz.iter('fixed') if t.get('name') == 'tronco_I' for x in t if x.get('joint') == 'tronco_lado')
        for g in raiz.find('actuator'):
            nombre, k = g.get('name'), [float(v) for v in (g.get('gainprm') or '1').split()]
            if nombre.startswith('freno_'):                    # (rigidez, freno)
                self.muelle[nombre[6:]] = -k[1], -k[2]
            elif g.get('class') == 'musculo':
                self.par_maximo[nombre] = float(g.get('forcerange').split()[1]) / 1.5
                self.musculos[nombre] = float(g.get('gear')), *k          # hacia dónde tira, y su fuerza según el largo y la rapidez
        self.par_maximo['cuello_giro'] = self.par_maximo['cuello_lado'] = 6.0
        self.par_maximo['mandibula'] = 1.0

    def media(self, nombre):
        """La mitad de lo que recorre una articulación, en radianes."""
        if nombre.startswith('dedos_mano'):
            return 0.5 * (MANO_CERRADA - MANO_ABIERTA)
        g = self.giros[nombre]
        return 0.5 * (g.maximo - g.minimo)

    def tira(self, musculo, q, v):
        """El par que haría un músculo a tope con la articulación en q (rad) y moviéndose a v (rad/s)."""
        signo, *k = self.musculos[musculo]
        return max(1e-6, k[0] + k[1] * signo * q + k[2] * signo * v)

    def fuerza(self, nombre, sentido):
        """El par máximo con que el alumno puede mover una articulación guiada hacia la flexión (+) o la extensión (−)."""
        tipo = 'flexor' if sentido >= 0 else 'extensor'
        if nombre in self.par_maximo:
            return self.par_maximo[nombre]
        if f'{nombre}_{tipo}' in self.par_maximo:
            return self.par_maximo[f'{nombre}_{tipo}']
        if nombre == 'tronco_lado':
            return self.flanco * 2 * self.par_maximo[f'tronco_I_{tipo}']
        return 2 * self.par_maximo[f'{nombre}_I_{tipo}']       # tronco y cuello: tiran los de los dos lados


class Guia:
    """Lleva la cuenta de por dónde va cada articulación guiada, y escribe las órdenes de los motores."""

    def __init__(self, cuerpo):
        self.cuerpo = cuerpo
        self.reiniciar()

    def reiniciar(self):
        self.ref, self.vel, self.hace = {}, {}, {}

    def ordenes(self, postura, alfa, m, motores=None):
        """postura   {articulación: radianes}: lo que quiere el maestro al final de este turno
        alfa         cuánta fuerza pone, de 0 a 1: un número, o {articulación: número}
        motores      {motor de la escena: orden}"""
        guia, freno = {}, {}
        for nombre in self.cuerpo.muelle:
            a = (alfa.get(nombre, 0.0) if isinstance(alfa, dict) else alfa) if nombre in postura else 0.0
            if nombre not in postura:
                self.ref.pop(nombre, None)
                self.vel.pop(nombre, None)
                guia[nombre] = freno[nombre] = 0.0
                continue
            antes = self.ref.get(nombre)
            if antes is None:                                  # se la coge de donde está
                antes, self.vel[nombre], self.hace[nombre] = m.q[nombre], m.v[nombre], 0.0
            self.hace[nombre] += m.dt
            tarda = SUAVE_S + COGE_S * math.exp(-self.hace[nombre] / COGE_S)
            ahora = antes + (1.0 - math.exp(-m.dt / tarda)) * (postura[nombre] - antes)
            self.vel[nombre] += 0.5 * ((ahora - antes) / m.dt - self.vel[nombre])
            self.ref[nombre] = ahora
            K, D = self.cuerpo.muelle[nombre]
            # no empuja con más fuerza que el doble de la que tendría el alumno: ni arranca un brazo ni atraviesa una mesa
            tope = TOPE * self.cuerpo.fuerza(nombre, ahora - m.q[nombre]) / K
            cerca = min(m.q[nombre] + tope, max(m.q[nombre] - tope, ahora))
            guia[nombre] = round(a * (cerca + D / K * self.vel[nombre]), 5)
            freno[nombre] = round(a, 5)
        return dict(guia=guia, freno=freno, motores=dict(motores or {}))

    def carga(self, m, nombre):
        """Lo que notan los tendones del alumno porque el maestro está empujando, de −1 a 1."""
        par = m.par.get(nombre, 0.0)
        return max(-1.0, min(1.0, -CARGA * par / self.cuerpo.fuerza(nombre, par)))

    def falta(self, m, nombre):
        """La fuerza que pone el maestro, en partes de la que podría hacer el alumno (+ flexión)."""
        par = m.par.get(nombre, 0.0)
        return par / self.cuerpo.fuerza(nombre, par)


# ====================================================================== posturas
def en_los_dos(**grados):
    return {f'{n}_{lado}': math.radians(g) for n, g in grados.items() for lado in LADOS}


def rad(**grados):
    return {n: math.radians(g) for n, g in grados.items()}


MANO_ABIERTA, MANO_CERRADA, MANO_FLOJA = -1.3, 1.6, -0.4        # largo del tendón de la mano


class Brazo:
    """Dónde poner la mano: busca los ángulos que la llevan a un sitio.

    El brazo solo tiene tres giros y todos en su plano (el codo, metido hacia dentro), así que alcanza una superficie:
    se le pide lo de delante y lo de arriba, y el costado sale solo."""

    def __init__(self, cuerpo, lado='D'):
        self.c, self.lado = cuerpo, lado
        self.mueve = [f'{s}_{lado}' for s in ('hombro', 'codo', 'muneca')]
        self.mano = f'agarre_{lado}'

    def dedos(self, q, base=None):
        """Hacia dónde apuntan los dedos."""
        return -self.c.lugar(self.mano, q, base)[1][:, 2]

    def agarrado(self, q, lugar, base=None):
        """Dónde quedó una cosa dentro de la mano, en el marco de la mano."""
        p, R = self.c.lugar(self.mano, q, base)
        return R.T @ (np.asarray(lugar, float) - p)

    def a(self, punto, q, apunta=None, peso=0.05, costado=False, base=None, dentro=(0.0, 0.0, 0.0)):
        """La postura del brazo que pone el centro del agarre en `punto`.

        apunta    dirección a la que conviene que miren los dedos (unitaria), con `peso` en metros
        costado   también cuenta lo que quede de lado
        dentro    en vez del centro del agarre, este otro punto de la mano: donde está lo que lleva
        Devuelve (postura, a cuántos metros se queda)."""
        punto, dentro = np.asarray(punto, float), np.asarray(dentro, float)
        ejes = [0, 1, 2] if costado else [0, 2]

        def lejos(x):
            p, R = self.c.lugar(self.mano, x, base)
            return (p + R @ dentro - punto)[ejes]
        metas = [lejos]
        if apunta is not None:
            metas.append(lambda x: peso * (self.dedos(x, base) - np.asarray(apunta, float)))
        semillas = [{n: q.get(n, 0.0) for n in self.mueve}, dict(zip(self.mueve, np.radians([20, 90, 40]))),
                    dict(zip(self.mueve, np.radians([60, 130, 0])))]
        mejor = None
        for s in semillas:
            x, r = self.c.buscar(metas, {**q, **s}, self.mueve, base=base, descanso=dict(zip(self.mueve, np.radians([15, 70, 20]))))
            coste = float(r @ r)
            if mejor is None or coste < mejor[0]:
                mejor = coste, x, float(np.linalg.norm(r[:len(ejes)]))
        return {n: mejor[1][n] for n in self.mueve}, mejor[2]


OJOS = np.array([0.093, 0.0, 0.158])                 # entre los dos ojos, en el marco de la cabeza


def mirar_a(cuerpo, q, punto, base=None):
    """El giro y el cabeceo del cuello que ponen la cara hacia un punto."""
    punto = np.asarray(punto, float)

    def desvio(x):
        """Lo que se aparta de la nariz, a los lados y arriba."""
        p, R = cuerpo.lugar('cabeza', x, base)
        d = R.T @ (punto - p) - OJOS
        return d[1:] / np.linalg.norm(d)
    p, R = cuerpo.lugar('torax', q, base)
    d = R.T @ (punto - cuerpo.lugar('cabeza', q, base)[0]) - [0.0, 0.0, OJOS[2]]
    empieza = {'cuello': -math.atan2(d[2], math.hypot(d[0], d[1])), 'cuello_giro': math.atan2(-d[1], d[0]), 'cuello_lado': 0.0}
    x, _ = cuerpo.buscar([desvio], {**q, **empieza}, ['cuello', 'cuello_giro'], base=base, vueltas=12, peso_descanso=0.0)
    return {n: x[n] for n in empieza}


class Marcha:
    """El paso: por dónde va cada tobillo, y los ángulos de las piernas que lo ponen ahí con el pie plano.

    Media vuelta el pie está en el suelo y va de delante a atrás, a velocidad constante: es lo que hace avanzar.  La otra
    media vuelve por el aire.  Las dos piernas van a contratiempo.

    fase      por dónde va el paso de la izquierda, de 0 a 1.  Se puede corregir desde fuera, para ir al compás del alumno
    tarda     segundos de un paso con cada pierna;  medio  metros que se adelanta el pie;  alto  lo que se levanta"""

    def __init__(self, cuerpo, tarda=1.2, medio=0.13, alto=0.07, abajo=0.835):
        largo = [abs(float(cuerpo.partes[cuerpo.indice[n]].lugar[2])) for n in ('pierna_D', 'pie_D')]
        self.muslo, self.pierna = largo
        self.tarda, self.medio, self.alto, self.abajo = tarda, medio, alto, abajo
        self.fase = 0.0

    def una_pierna(self, lado, adelante, abajo, punta=0.0):
        """El tobillo `adelante` metros por delante de la cadera y `abajo` por debajo, y la punta del pie `punta` rad hacia arriba."""
        a, b = self.muslo, self.pierna
        d = min(max(math.hypot(adelante, abajo), abs(a - b) + 1e-6), a + b - 1e-6)
        rodilla = math.pi - math.acos((a * a + b * b - d * d) / (2 * a * b))
        cadera = math.atan2(adelante, abajo) + math.acos((a * a + d * d - b * b) / (2 * a * d))
        return {f'cadera_{lado}': cadera, f'rodilla_{lado}': rodilla, f'tobillo_{lado}': rodilla - cadera + punta, f'dedos_pie_{lado}': 0.0}

    def quieto(self, abajo=None):
        return {n: v for lado in LADOS for n, v in self.una_pierna(lado, 0.0, abajo or self.abajo).items()}

    def postura(self, amplitud=1.0, giro=0.0):
        """La de este momento.  `amplitud` de 0 (quieto) a 1; `giro` de −1 a 1 alarga el paso de un lado (+ a la derecha)."""
        todo = {}
        for lado, desfase, signo in (('I', 0.0, 1.0), ('D', 0.5, -1.0)):
            x = self.medio * amplitud * (1.0 + signo * giro)
            f = (self.fase + desfase) % 1.0
            if f < 0.5:
                adelante, sube = x * (1.0 - 4.0 * f), 0.0
            else:
                u = 2.0 * f - 1.0
                adelante, sube = x * (2.0 * suave(u) - 1.0), self.alto * min(1.0, 2.0 * amplitud) * math.sin(math.pi * u)
            todo.update(self.una_pierna(lado, adelante, self.abajo - sube))
        return todo

    def avanzar(self, dt):
        self.fase = (self.fase + dt / self.tarda) % 1.0
