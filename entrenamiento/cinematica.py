# -*- coding: utf-8 -*-
"""
El cuerpo articulado del bot de Minecraft, en Python.

Es la misma cadena cinemática, la misma regla de la marcha y la misma manera de tumbarse que el mod
(minecraft-server/mod/src/main/java/cerebro/minecraft/Cinematica.java), para que lo que un
cerebro aprenda en el mundo de entrenamiento valga después dentro de Minecraft.  Si se cambia
allí, hay que cambiarlo aquí.

Cada articulación del genoma (cerebro/genoma/salidas.py, SEGMENTOS) es de un grado de libertad,
flexión-extensión, con su ángulo normalizado q en -1..+1 (+ = flexión).  q = 0, el de los dos
músculos en equilibrio, es la postura neutra de un cuerpo relajado (caderas, rodillas y codos algo
doblados).  Las medidas, los rangos y la regla de la marcha son PARÁMETROS ELEGIDOS en el mod (un
cuerpo de 1,8 m, el alto del jugador de Minecraft), no datos de la base de conocimiento.

El flexor del tobillo sube la punta del pie, como el tibial anterior: es el que contraen con los flexores de la cadera
y de la rodilla la retirada y el generador de pasos del genoma.  Hasta el 23 de diciembre de 2026 la bajaba.

Ejes: los de Minecraft.  y hacia arriba; el yaw en grados, 0 = +z, 90 = -x; adelante =
(-sen ψ, 0, cos ψ) e izquierda = (cos ψ, 0, sen ψ).  Las posiciones son relativas al punto de los
pies (de pie), del asiento (sentado) o del centro del colchón (tumbado).
"""
import math

import numpy as np

from cerebro.genoma.salidas import SEGMENTOS as _SEGMENTOS_GENOMA

SEGMENTOS = ('dedos_pie', 'tobillo', 'rodilla', 'cadera', 'tronco', 'cuello', 'hombro', 'codo', 'muneca', 'dedos_mano')
assert tuple(_SEGMENTOS_GENOMA) == SEGMENTOS, 'los segmentos del genoma ya no son los del cuerpo de Minecraft'
DEDOS_PIE, TOBILLO, RODILLA, CADERA, TRONCO, CUELLO, HOMBRO, CODO, MUNECA, DEDOS_MANO = range(10)
LADOS = ('I', 'D')
IZQ, DER = 0, 1
DE_PIE, SENTADO, TUMBADO = 0, 1, 2
POSTURAS = ('de_pie', 'sentado', 'tumbado')

# rango de cada articulación en grados: (q = -1 extensión, q = 0 reposo, q = +1 flexión)
RANGO = {
    DEDOS_PIE: (-30.0, 0.0, 30.0),
    TOBILLO: (-25.0, 0.0, 40.0),                              # - baja la punta del pie, + la sube
    RODILLA: (0.0, 40.0, 140.0),
    CADERA: (-20.0, 30.0, 120.0),
    TRONCO: (-25.0, 0.0, 80.0),
    CUELLO: (-40.0, 0.0, 50.0),
    HOMBRO: (-50.0, 20.0, 170.0),
    CODO: (0.0, 60.0, 145.0),
    MUNECA: (-60.0, 0.0, 70.0),
    DEDOS_MANO: (0.0, 45.0, 90.0),
}

# medidas en metros (un bloque = 1 m)
MUSLO, PIERNA, TALON, PIE = 0.44, 0.42, 0.06, 0.22
TRONCO_L, CUELLO_L, CABEZA = 0.50, 0.08, 0.24
HOMBRO_LAT, CADERA_LAT = 0.19, 0.09
BRAZO, ANTEBRAZO, MANO = 0.30, 0.26, 0.10
K_GIRO = 0.25                 # fracción del empuje lateral de un pie que hace girar el cuerpo
CADERA_SENTADO, CADERA_TUMBADO = 0.10, 0.12


def acota(x, a, b):
    return a if x < a else (b if x > b else x)


def grados(seg, q):
    """Grados de una articulación con el ángulo normalizado q."""
    r0, r1, r2 = RANGO[seg]
    q = acota(q, -1.0, 1.0)
    return r1 + q * (r2 - r1) if q >= 0 else r1 + q * (r1 - r0)


def q_de(seg, g):
    """El ángulo normalizado que da esos grados (la inversa de grados)."""
    r0, r1, r2 = RANGO[seg]
    if g >= r1:
        return acota((g - r1) / (r2 - r1), 0.0, 1.0)
    return acota((g - r1) / (r1 - r0), -1.0, 0.0)


def extension_de(q_cadera, q_rodilla, q_tobillo):
    """Extensión de una pierna (altura de la cadera sobre la suela) con esos ángulos."""
    th = math.radians(grados(CADERA, q_cadera))
    tk = math.radians(grados(RODILLA, q_rodilla))
    ta = math.radians(grados(TOBILLO, q_tobillo))
    rod_h = -MUSLO * math.cos(th)
    a2 = th - tk
    tob_h = rod_h - PIERNA * math.cos(a2)
    pun_h = tob_h - PIE * math.cos(a2 + math.pi / 2 + ta)
    return -min(tob_h - TALON, pun_h - 0.02)


def cierre(q_dedos):
    """Cierre de la mano (0 abierta ... 1 puño) con ese ángulo de los dedos."""
    return (acota(q_dedos, -1.0, 1.0) + 1.0) / 2.0


def _v(x=0.0, y=0.0, z=0.0):
    return np.array([x, y, z], np.float64)


class Cinematica:
    """De los ángulos de las articulaciones a la posición de cada parte, la marcha y la cabeza."""

    def __init__(self):
        self.q = np.zeros((2, 10))            # lo que se ejecuta (el cerebro, o lo que impone el mundo)
        self.giro = self.cabeceo = self.ladeo = 0.0
        self.yaw = 0.0
        self.postura = DE_PIE
        self.hacia_cabeza = _v(0, 0, -1)      # tumbado: de los pies a la cabeza
        self.altura_cadera = 0.9
        self.apoyo = [False, False]
        self.extension = [0.0, 0.0]
        self.avance = self.giro_yaw = 0.0
        self.salto = self.agachado = False
        self.flex_tronco = 0.0
        self.yaw_cabeza = self.pitch_cabeza = self.roll_cabeza = 0.0
        self._pie_antes = [math.nan, math.nan]
        self._ext_antes = [0.0, 0.0]
        self._apoyo_antes = [False, False]
        for nombre in ('cadera', 'rodilla', 'tobillo', 'punta', 'hombro', 'codo', 'muneca', 'mano', 'dedos'):
            setattr(self, nombre, [_v(), _v()])
        for nombre in ('pelvis', 'cuello', 'cabeza', 'ojos', 'boca', 'adelante', 'izquierda', 'tronco_arriba',
                       'cab_adelante', 'cab_izquierda', 'cab_arriba'):
            setattr(self, nombre, _v())
        self._adelante_pie = _v(0, 0, 1)
        self._izquierda_pie = _v(1, 0, 0)

    def reiniciar_marcha(self):
        """Olvida la marcha anterior (tras mover el cuerpo de golpe)."""
        self._pie_antes = [math.nan, math.nan]
        self._apoyo_antes = [False, False]

    # ------------------------------------------------------------------ geometría
    def _punto(self, s, h, lat):
        return self._adelante_pie * s + self._izquierda_pie * lat + _v(0.0, h, 0.0)

    def _brazo(self, l, qh, qc, qm, tt, hs, hh):
        """Hombro, codo, muñeca, mano (centro de la palma) y punta de los dedos con esos ángulos."""
        lat = (1.0 if l == IZQ else -1.0) * HOMBRO_LAT
        hombro = self._punto(hs, hh, lat)
        a_s = math.radians(grados(HOMBRO, qh)) - tt          # colgando respecto del tronco = -tt
        es, eh = hs + BRAZO * math.sin(a_s), hh - BRAZO * math.cos(a_s)
        ae = a_s + math.radians(grados(CODO, qc))
        ws, wh = es + ANTEBRAZO * math.sin(ae), eh - ANTEBRAZO * math.cos(ae)
        aw = ae + math.radians(grados(MUNECA, qm))
        codo = self._punto(es, eh, lat)
        muneca = self._punto(ws, wh, lat)
        mano = self._punto(ws + 0.5 * MANO * math.sin(aw), wh - 0.5 * MANO * math.cos(aw), lat)
        dedos = self._punto(ws + MANO * math.sin(aw), wh - MANO * math.cos(aw), lat)
        return hombro, codo, muneca, mano, dedos

    def calcular(self):
        tumbado = self.postura == TUMBADO
        psi = 0.0 if tumbado else math.radians(self.yaw)      # tumbado: de pie mirando al sur y luego se gira
        self._adelante_pie = _v(-math.sin(psi), 0.0, math.cos(psi))
        self._izquierda_pie = _v(math.cos(psi), 0.0, math.sin(psi))
        self.adelante = self._adelante_pie.copy()
        self.izquierda = self._izquierda_pie.copy()

        # ---- piernas en su plano: el pie más bajo es el que apoya y fija la altura de la cadera
        rod_s, rod_h, tob_s, tob_h, pun_s, pun_h = ([0.0, 0.0] for _ in range(6))
        contacto = [0.0, 0.0]
        for l in (IZQ, DER):
            th = math.radians(grados(CADERA, self.q[l, CADERA]))
            tk = math.radians(grados(RODILLA, self.q[l, RODILLA]))
            ta = math.radians(grados(TOBILLO, self.q[l, TOBILLO]))
            rod_s[l] = MUSLO * math.sin(th)
            rod_h[l] = -MUSLO * math.cos(th)
            a2 = th - tk
            tob_s[l] = rod_s[l] + PIERNA * math.sin(a2)
            tob_h[l] = rod_h[l] - PIERNA * math.cos(a2)
            a3 = a2 + math.pi / 2 + ta
            pun_s[l] = tob_s[l] + PIE * math.sin(a3)
            pun_h[l] = tob_h[l] - PIE * math.cos(a3)
            suela = min(tob_h[l] - TALON, pun_h[l] - 0.02)
            self.extension[l] = -suela
            contacto[l] = tob_s[l]
        if self.postura == DE_PIE:
            self.altura_cadera = acota(max(self.extension), 0.3, 1.0)
            for l in (IZQ, DER):
                self.apoyo[l] = self.extension[l] >= self.altura_cadera - 0.025
            # ---- marcha: el pie que apoya no resbala, así que su barrido hacia atrás lleva el cuerpo hacia delante
            empuje = [0.0, 0.0]
            suma, n = 0.0, 0
            for l in (IZQ, DER):
                if self.apoyo[l] and self._apoyo_antes[l] and not math.isnan(self._pie_antes[l]):
                    empuje[l] = -(contacto[l] - self._pie_antes[l])
                    suma += empuje[l]
                    n += 1
            self.avance = suma / n if n else 0.0
            self.giro_yaw = acota(math.degrees(K_GIRO * (empuje[IZQ] - empuje[DER]) / (2 * CADERA_LAT)), -8.0, 8.0)
            self.salto = (self.apoyo[0] and self.apoyo[1] and self.extension[0] - self._ext_antes[0] > 0.035
                          and self.extension[1] - self._ext_antes[1] > 0.035)
            self.agachado = self.altura_cadera < 0.72
            for l in (IZQ, DER):
                self._pie_antes[l] = contacto[l]
                self._ext_antes[l] = self.extension[l]
                self._apoyo_antes[l] = self.apoyo[l]
        else:                                                   # sentado o tumbado: el asiento sostiene el cuerpo
            self.altura_cadera = 0.9 if tumbado else CADERA_SENTADO
            self.apoyo = [False, False]
            self.avance = self.giro_yaw = 0.0
            self.salto = self.agachado = False
            self.reiniciar_marcha()
            self._ext_antes = list(self.extension)

        # ---- posiciones de las piernas
        self.pelvis = _v(0.0, self.altura_cadera, 0.0)
        for l in (IZQ, DER):
            lat = (1.0 if l == IZQ else -1.0) * CADERA_LAT
            self.cadera[l] = self._punto(0.0, self.altura_cadera, lat)
            self.rodilla[l] = self._punto(rod_s[l], self.altura_cadera + rod_h[l], lat)
            self.tobillo[l] = self._punto(tob_s[l], self.altura_cadera + tob_h[l], lat)
            self.punta[l] = self._punto(pun_s[l], self.altura_cadera + pun_h[l], lat)

        # ---- tronco (la flexión media de sus dos lados) y brazos
        tt = math.radians(0.5 * (grados(TRONCO, self.q[IZQ, TRONCO]) + grados(TRONCO, self.q[DER, TRONCO])))
        self.flex_tronco = math.degrees(tt)
        t_s, t_h = math.sin(tt), math.cos(tt)
        self.tronco_arriba = _v(self.adelante[0] * t_s, t_h, self.adelante[2] * t_s)
        hs, hh = TRONCO_L * t_s, self.altura_cadera + TRONCO_L * t_h
        self.cuello = self._punto(hs, hh, 0.0)
        for l in (IZQ, DER):
            (self.hombro[l], self.codo[l], self.muneca[l], self.mano[l],
             self.dedos[l]) = self._brazo(l, self.q[l, HOMBRO], self.q[l, CODO], self.q[l, MUNECA], tt, hs, hh)

        # ---- cabeza: el cuello la gira (giro), la inclina (cabeceo) y la ladea; el tronco la lleva consigo
        self.yaw_cabeza = (0.0 if tumbado else self.yaw) + 70.0 * self.giro
        self.pitch_cabeza = acota(self.flex_tronco - 50.0 * self.cabeceo, -80.0, 90.0)
        self.roll_cabeza = 35.0 * self.ladeo
        self._bases_cabeza()
        self.cabeza = self.cuello + (CUELLO_L + CABEZA / 2) * self.tronco_arriba
        self.ojos = self.cabeza + 0.09 * self.cab_adelante + 0.03 * self.cab_arriba
        self.boca = self.cabeza + 0.11 * self.cab_adelante - 0.07 * self.cab_arriba
        if tumbado:
            self._tumbar()

    def _bases_cabeza(self):
        psi, th, ph = math.radians(self.yaw_cabeza), math.radians(self.pitch_cabeza), math.radians(self.roll_cabeza)
        f = _v(-math.sin(psi) * math.cos(th), -math.sin(th), math.cos(psi) * math.cos(th))
        r0 = _v(-math.cos(psi), 0.0, -math.sin(psi))
        u0 = np.cross(r0, f)
        u0 /= np.linalg.norm(u0)
        u = u0 * math.cos(ph) - r0 * math.sin(ph)              # ladeo +: la coronilla va hacia la izquierda
        r = r0 * math.cos(ph) + u0 * math.sin(ph)
        self.cab_adelante, self.cab_arriba, self.cab_izquierda = f, u, -r

    # ---- tumbado boca arriba: lo de arriba va a la cabecera, lo de delante al techo y lo de la izquierda a D × Y
    def _tumbar(self):
        d = self.hacia_cabeza
        eje_l = np.cross(d, _v(0, 1, 0))
        eje_l /= np.linalg.norm(eje_l)
        origen = _v(0.0, CADERA_TUMBADO, 0.0) - 0.1 * d
        h0 = self.altura_cadera

        def punto(p):
            x, y, z = p[0], p[1] - h0, p[2]
            return origen + y * d + _v(0.0, z, 0.0) + x * eje_l

        def direccion(v):
            return d * v[1] + _v(0.0, v[2], 0.0) + v[0] * eje_l

        for nombre in ('cadera', 'rodilla', 'tobillo', 'punta', 'hombro', 'codo', 'muneca', 'mano', 'dedos'):
            par = getattr(self, nombre)
            setattr(self, nombre, [punto(par[0]), punto(par[1])])
        for nombre in ('pelvis', 'cuello', 'cabeza', 'ojos', 'boca'):
            setattr(self, nombre, punto(getattr(self, nombre)))
        for nombre in ('adelante', 'izquierda', 'tronco_arriba', 'cab_adelante', 'cab_izquierda', 'cab_arriba'):
            setattr(self, nombre, direccion(getattr(self, nombre)))

    def mano_con(self, l, qh, qc, qm):
        """Dónde quedaría el centro de la palma con otros ángulos del brazo (de pie o sentado), relativo a los pies."""
        tt = math.radians(self.flex_tronco)
        hs, hh = TRONCO_L * math.sin(tt), self.altura_cadera + TRONCO_L * math.cos(tt)
        return self._brazo(l, qh, qc, qm, tt, hs, hh)[3]

    def cierre(self, l):
        return cierre(self.q[l, DEDOS_MANO])
