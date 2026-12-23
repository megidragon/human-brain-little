# -*- coding: utf-8 -*-
"""
El maestro: un piloto automático que sabe hacer lo que el cerebro tiene que aprender.

Actúa solo como lo haría el propio cerebro, a través del mismo cuerpo.  En cada tic dice qué quiere:
- el ángulo de las articulaciones que guía;
- la postura de la cabeza (giro, cabeceo, ladeo);
- la apertura de la boca.
No tiene otros mandos: no teletransporta el cuerpo ni la comida.  El cuerpo anda, gira, se sienta y
coge las cosas con las reglas del mod (mundo.py, cinematica.py).

Lo que mira el maestro está al alcance de los sentidos del cerebro: la comida se ve y se huele, y la
casa y la cama se ven.  El maestro lo sabe sin tener que percibirlo, pero no usa nada que el
cerebro no pudiera aprender a notar.

Cada lección es un guion de pasos (generadores de Python): mirar, girar, andar por un camino,
alcanzar, llevar a la boca, sentarse, levantarse, tumbarse.

Los patrones de movimiento son de diseño (no salen de la base de conocimiento), elegidos para que
funcionen con la regla de la marcha del mod:
- la marcha y el giro en el sitio se definen por la posición de los tobillos, y para cambiar de patrón los pies
  se recolocan por el aire, uno cada vez (la regla de la marcha cuenta como empuje cualquier desplazamiento de un
  pie apoyado);
- el brazo, por una búsqueda inversa de ángulos.
"""
import heapq
import math

import numpy as np

from .cinematica import (ANTEBRAZO, BRAZO, CADERA, CODO, DE_PIE, DEDOS_MANO, DER, HOMBRO, HOMBRO_LAT, IZQ, MANO,
                         MUNECA, MUSLO, PIERNA, RODILLA, SENTADO, TALON, TOBILLO, TRONCO, TRONCO_L, TUMBADO,
                         Cinematica, acota, grados, q_de)
from .mundo import LADOS_I, TIC_S, angulo, yaw_hacia

NAN = float('nan')
E_PIE = 0.85                   # altura de la cadera de pie y andando (m)
T_PASO = 0.8                   # un ciclo de la marcha (s): unos 0,74 m/s, el paso corto de quien empieza a andar
X_PASO = 0.15                  # medio paso: el tobillo va de +X a -X bajo la cadera
X_GIRO = 0.08                  # medio barrido del giro en el sitio: unos 32°/s
ALTO_PIE = 0.08                # lo que se levanta el pie en el aire
# El paso sencillo, para aprender a andar: caderas y rodillas van y vienen alrededor de la postura de reposo (centro, amplitud,
# grados de adelanto) y el tobillo se queda en la suya.  El paso de arriba, con el pie plano y las rodillas dobladas, pide el
# tobillo a -0,65 todo el rato, y hecho a medias apenas anda (sin mover el tobillo, a tres cuartos y con temblor: de 2 a 14
# metros por minuto; este, 15).  Los primeros pasos de un niño también van con caderas y rodillas dobladas y sin juego de tobillo
PASITO_CADERA, PASITO_RODILLA = (-0.08, 0.19, 0.0), (0.21, 0.18, 102.0)
DEDOS_ABIERTOS, DEDOS_CERRADOS, DEDOS_SUELTOS = -0.4, 0.5, 0.0   # cierre 0,3 / 0,75 / 0,5
DEDOS_SOLTAR = -0.7                               # cierre 0,15: por debajo de 0,25 la mano suelta lo que lleva (Bot.manos)
BOCA_ABIERTA = 0.7
MORDER_S = 1.0                                    # lo que la mano sigue en la boca, abierta, después de que entre el bocado: sin eso el
                                                  # alumno pasaba en esa postura un 2 % del tiempo y no la aprendía (p121_posturas.py)


def pierna(s, h):
    """(cadera, rodilla, tobillo) normalizados con el tobillo s m por delante de la cadera y h m por debajo, la rodilla
    hacia delante y el pie plano."""
    d = min(max(math.hypot(s, h), abs(MUSLO - PIERNA) + 1e-6), MUSLO + PIERNA - 1e-6)
    gamma = math.acos(acota((MUSLO ** 2 + PIERNA ** 2 - d * d) / (2 * MUSLO * PIERNA), -1.0, 1.0))
    beta = math.acos(acota((MUSLO ** 2 + d * d - PIERNA ** 2) / (2 * MUSLO * d), -1.0, 1.0))
    th = math.degrees(math.atan2(s, h) + beta)
    tk = 180.0 - math.degrees(gamma)
    return q_de(CADERA, th), q_de(RODILLA, tk), q_de(TOBILLO, th - tk)


PIE_Q = pierna(0.0, E_PIE - TALON)                 # de pie
AGACHADO_Q = pierna(0.0, 0.40 - TALON)             # en cuclillas, los tobillos bajo la cadera: extensión 0,47 < 0,5
SENTADO_Q = (q_de(CADERA, 90.0), q_de(RODILLA, 70.0), 0.0)
TUMBADO_Q = (q_de(CADERA, 5.0), q_de(RODILLA, 5.0), 0.0)
BRAZO_REPOSO = (0.0, 0.0, 0.0)                     # hombro, codo, muñeca


class Guia:
    """Lo que el maestro quiere en un tic: el ángulo de las articulaciones que guía (NaN: las que deja al cerebro), la
    cabeza (giro, cabeceo, ladeo; NaN lo que no guía) y la apertura de la boca (NaN: no la guía)."""
    __slots__ = ('q', 'cabeza', 'boca', 'fase')

    def __init__(self, fase=''):
        self.q = np.full((2, 10), NAN)
        self.cabeza = np.full(3, NAN)
        self.boca = NAN
        self.fase = fase


# ====================================================================== el brazo
def _palma(qt, qh, qc, qm, altura):
    """Centro de la palma en el plano del brazo (adelante, alto sobre la referencia) con esos ángulos (vectorizado)."""
    tt = np.radians(_grados_v(TRONCO, qt))
    hs, hh = TRONCO_L * np.sin(tt), altura + TRONCO_L * np.cos(tt)
    a_s = np.radians(_grados_v(HOMBRO, qh)) - tt
    es, eh = hs + BRAZO * np.sin(a_s), hh - BRAZO * np.cos(a_s)
    ae = a_s + np.radians(_grados_v(CODO, qc))
    ws, wh = es + ANTEBRAZO * np.sin(ae), eh - ANTEBRAZO * np.cos(ae)
    aw = ae + np.radians(_grados_v(MUNECA, qm))
    return ws + 0.5 * MANO * np.sin(aw), wh - 0.5 * MANO * np.cos(aw)


def _grados_v(seg, q):
    from .cinematica import RANGO
    r0, r1, r2 = RANGO[seg]
    q = np.clip(q, -1.0, 1.0)
    return np.where(q >= 0, r1 + q * (r2 - r1), r1 + q * (r1 - r0))


_REJ = None


def _rejilla():
    global _REJ
    if _REJ is None:
        qt, qh, qc, qm = np.meshgrid(np.linspace(0.0, 0.6, 7), np.linspace(-0.3, 1.0, 27), np.linspace(-1.0, 1.0, 21),
                                     np.linspace(-0.5, 0.5, 5), indexing='ij')
        _REJ = tuple(a.ravel() for a in (qt, qh, qc, qm))
    return _REJ


def alcance(s, h, altura, con_tronco=True):
    """Ángulos (tronco, hombro, codo, muñeca) que llevan la palma lo más cerca posible de (s adelante, h alto) en el
    plano del brazo; y la distancia que queda."""
    qt, qh, qc, qm = _rejilla()
    if not con_tronco:
        sel = qt == 0.0
        qt, qh, qc, qm = qt[sel], qh[sel], qc[sel], qm[sel]
    ps, ph = _palma(qt, qh, qc, qm, altura)
    coste = np.hypot(ps - s, ph - h) + 0.02 * qt + 0.01 * np.abs(qm)
    k = int(np.argmin(coste))
    return (float(qt[k]), float(qh[k]), float(qc[k]), float(qm[k])), float(np.hypot(ps[k] - s, ph[k] - h))


_BOCA = {}


def mano_a_boca(l=DER):
    """La postura del brazo l y de la cabeza que acerca más la palma a los labios (con el tronco recto): el brazo solo
    se mueve en su plano, a 0,19 m de la línea media, así que la cabeza se gira hacia la mano.
    Devuelve ((hombro, codo, muñeca), (giro, cabeceo), distancia)."""
    if l in _BOCA:
        return _BOCA[l]
    c = Cinematica()
    for lado in LADOS_I:
        c.q[lado, CADERA], c.q[lado, RODILLA], c.q[lado, TOBILLO] = PIE_Q
    mejor = None
    signo = 1.0 if l == DER else -1.0
    qt, qh, qc, qm = (a[_rejilla()[0] == 0.0] for a in _rejilla())
    for giro in np.linspace(0.0, 1.0, 11):
        for cabeceo in np.linspace(-0.6, 0.3, 10):
            c.giro, c.cabeceo, c.ladeo = signo * giro, cabeceo, 0.0
            c.calcular()
            boca = c.boca
            lat = abs(boca @ c.izquierda - (HOMBRO_LAT if l == IZQ else -HOMBRO_LAT))
            s, h = boca @ c.adelante, boca[1]
            ps, ph = _palma(qt, qh, qc, qm, c.altura_cadera)
            d = np.sqrt((ps - s) ** 2 + (ph - h) ** 2 + lat ** 2)
            k = int(np.argmin(d))
            coste = d[k] + 0.03 * giro + 0.02 * abs(cabeceo)
            if mejor is None or coste < mejor[0]:
                mejor = (coste, (float(qh[k]), float(qc[k]), float(qm[k])), (signo * float(giro), float(cabeceo)), float(d[k]))
    _BOCA[l] = mejor[1:]
    return _BOCA[l]


# ====================================================================== caminos
def camino(mundo, desde, hasta):
    """Camino por el suelo libre (A* en la rejilla de 1 m, sin pasar junto a los bloques): lista de puntos."""
    W, L = mundo.W, mundo.L
    bloqueado = (mundo.bloques[:, 0, :] != 0) | (mundo.bloques[:, 1, :] != 0)
    cerca = bloqueado.copy()                           # el cuerpo mide 0,6 m: lejos de las esquinas
    cerca[1:, :] |= bloqueado[:-1, :]
    cerca[:-1, :] |= bloqueado[1:, :]
    cerca[:, 1:] |= bloqueado[:, :-1]
    cerca[:, :-1] |= bloqueado[:, 1:]
    ini = (int(desde[0]), int(desde[2]))
    fin = (int(hasta[0]), int(hasta[2]))

    def coste_celda(x, z):
        return 1e9 if bloqueado[x, z] else (4.0 if cerca[x, z] else 1.0)

    abiertos = [(0.0, ini)]
    previo = {ini: None}
    g = {ini: 0.0}
    while abiertos:
        _, a = heapq.heappop(abiertos)
        if a == fin:
            break
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                if not (dx or dz):
                    continue
                b = (a[0] + dx, a[1] + dz)
                if not (0 <= b[0] < W and 0 <= b[1] < L) or bloqueado[b]:
                    continue
                if dx and dz and (bloqueado[a[0] + dx, a[1]] or bloqueado[a[0], a[1] + dz]):
                    continue
                n = g[a] + math.hypot(dx, dz) * coste_celda(*b)
                if n < g.get(b, 1e18):
                    g[b] = n
                    previo[b] = a
                    heapq.heappush(abiertos, (n + math.hypot(fin[0] - b[0], fin[1] - b[1]), b))
    if fin not in previo:
        return [np.asarray(hasta, np.float64)]
    celdas = []
    a = fin
    while a is not None:
        celdas.append(a)
        a = previo[a]
    celdas.reverse()
    puntos = [np.array([x + 0.5, 0.0, z + 0.5]) for x, z in celdas[1:-1]] + [np.asarray(hasta, np.float64)]
    # se quitan los puntos intermedios que se pueden saltar en línea recta
    limpio, i = [], 0
    actual = np.asarray(desde, np.float64)
    while i < len(puntos):
        j = len(puntos) - 1
        while j > i and not _recto(mundo, actual, puntos[j]):
            j -= 1
        limpio.append(puntos[j])
        actual = puntos[j]
        i = j + 1
    return limpio


def _recto(mundo, a, b):
    d = math.hypot(b[0] - a[0], b[2] - a[2])
    n = max(2, int(d / 0.2))
    for k in range(n + 1):
        t = k / n
        x, z = a[0] + t * (b[0] - a[0]), a[2] + t * (b[2] - a[2])
        for ox, oz in ((0.35, 0.0), (-0.35, 0.0), (0.0, 0.35), (0.0, -0.35)):
            if not mundo.libre(x + ox, z + oz) and mundo.libre(x, z):
                return False
        if not mundo.libre(x, z):
            return False
    return True


# ====================================================================== el maestro
class Maestro:
    """Los movimientos del maestro, como generadores que dan una Guia por tic."""

    def __init__(self, mundo, rng):
        self.m = mundo
        self.rng = rng
        self.fase = 0.0
        self.tob = [0.0, 0.0]                  # tobillos por delante de la cadera (m)
        self.mirada = None                     # el punto que mira ahora (o None: al frente)

    # ---------------------------------------------------------------- piezas de una guía
    def guia(self, fase):
        g = Guia(fase)
        if self.mirada is not None:
            self.mirar(g, self.mirada() if callable(self.mirada) else self.mirada)
        return g

    def mirar(self, g, punto):
        """La cabeza hacia un punto (giro y cabeceo; ladeo recto)."""
        m, c = self.m, self.m.cin
        if m.postura == TUMBADO or punto is None:
            return
        ojo = m.en_mundo(c.ojos)
        d = np.asarray(punto) - ojo
        rel = angulo(yaw_hacia(d[0], d[2]) - m.yaw)
        el = math.degrees(math.atan2(d[1], math.hypot(d[0], d[2]) + 1e-9))
        g.cabeza[:] = (acota(rel / 70.0, -1.0, 1.0), acota((c.flex_tronco + el) / 50.0, -1.0, 1.0), 0.0)

    def piernas(self, g, qs):
        for l in LADOS_I:
            g.q[l, CADERA], g.q[l, RODILLA], g.q[l, TOBILLO] = qs if len(qs) == 3 else qs[l]

    def tronco(self, g, q):
        g.q[IZQ, TRONCO] = g.q[DER, TRONCO] = q

    def brazo(self, g, l, qh, qc, qm, qd=None):
        g.q[l, HOMBRO], g.q[l, CODO], g.q[l, MUNECA] = qh, qc, qm
        if qd is not None:
            g.q[l, DEDOS_MANO] = qd

    def medir_pies(self):
        """Toma la posición de los tobillos de los ángulos que tiene ahora el cuerpo."""
        c = self.m.cin
        for l in LADOS_I:
            th = math.radians(grados(CADERA, c.q[l, CADERA]))
            tk = math.radians(grados(RODILLA, c.q[l, RODILLA]))
            self.tob[l] = MUSLO * math.sin(th) + PIERNA * math.sin(th - tk)

    # ---------------------------------------------------------------- las piernas, por la posición de los tobillos
    # self.tob[l]: cuánto está el tobillo l por delante de la cadera.  Un pie apoyado solo se mueve cuando tiene que
    # empujar (andar, girar): para cambiar de patrón los pies se recolocan por el aire, uno cada vez, porque la regla de
    # la marcha cuenta como empuje cualquier desplazamiento de un pie apoyado.
    def _pies(self, g, levantado=None, alto=0.0):
        for l in LADOS_I:
            h = E_PIE - TALON - (alto if l == levantado else 0.0)
            g.q[l, CADERA], g.q[l, RODILLA], g.q[l, TOBILLO] = pierna(self.tob[l], h)

    def piernas_andar(self, g, giro=0.0, x=X_PASO):
        """Un tic de la marcha; giro -1..+1 (+ a la derecha): el pie izquierdo da el paso más largo que el derecho."""
        self.fase = (self.fase + TIC_S / T_PASO) % 1.0
        for l, desfase in ((IZQ, 0.0), (DER, 0.5)):
            xl = x * (1.0 + giro if l == IZQ else 1.0 - giro)
            f = (self.fase + desfase) % 1.0
            if f < 0.5:
                s, h = xl * (1 - 4 * f), E_PIE - TALON
            else:
                u = (f - 0.5) / 0.5
                s, h = -xl + 2 * xl * (0.5 - 0.5 * math.cos(math.pi * u)), E_PIE - TALON - ALTO_PIE * math.sin(math.pi * u)
            self.tob[l] = s
            g.q[l, CADERA], g.q[l, RODILLA], g.q[l, TOBILLO] = pierna(s, h)

    def piernas_pasito(self, g, giro=0.0, amplitud=1.0):
        """Un tic del paso sencillo; giro como en piernas_andar."""
        self.fase = (self.fase + TIC_S / T_PASO) % 1.0
        for l, desfase in ((IZQ, 0.0), (DER, 0.5)):
            a = amplitud * (1.0 + giro if l == IZQ else 1.0 - giro)
            f = 2.0 * math.pi * (self.fase + desfase)
            for seg, (centro, amp, adelanto) in ((CADERA, PASITO_CADERA), (RODILLA, PASITO_RODILLA)):
                g.q[l, seg] = centro + a * amp * math.cos(f + math.radians(adelanto))
            g.q[l, TOBILLO] = 0.0
            th = math.radians(grados(CADERA, g.q[l, CADERA]))
            self.tob[l] = MUSLO * math.sin(th) + PIERNA * math.sin(th - math.radians(grados(RODILLA, g.q[l, RODILLA])))

    def paso_aire(self, l, s_fin, segundos, fase):
        """Lleva el pie l por el aire de donde está hasta s_fin; el otro no se mueve."""
        s0 = self.tob[l]
        n = max(2, int(round(segundos / TIC_S)))
        for k in range(1, n + 1):
            u = k / n
            self.tob[l] = s0 + (s_fin - s0) * (0.5 - 0.5 * math.cos(math.pi * u))
            g = self.guia(fase)
            self._postura(g)
            self._pies(g, l, ALTO_PIE * math.sin(math.pi * u))
            yield g

    def juntar_pies(self, fase='parar'):
        """Deja los dos pies bajo la cadera, de uno en uno y por el aire."""
        if self.m.postura == DE_PIE:
            for l in sorted(LADOS_I, key=lambda l: -abs(self.tob[l])):
                if abs(self.tob[l]) > 0.01:
                    yield from self.paso_aire(l, 0.0, 0.25, fase)
        self.tob = [0.0, 0.0]
        yield from self.quieto(0.2, fase)

    def girar(self, sentido, seguir, fase='girar'):
        """Gira en el sitio (sentido +1 a la derecha) mientras seguir() sea cierto: con los dos pies en el suelo uno barre
        hacia atrás y el otro hacia delante (el cuerpo gira sin desplazarse); luego cada uno vuelve por el aire."""
        ida, vuelta = (IZQ, DER) if sentido > 0 else (DER, IZQ)
        yield from self.paso_aire(ida, X_GIRO, 0.2, fase)
        yield from self.paso_aire(vuelta, -X_GIRO, 0.2, fase)
        n = int(round(0.4 / TIC_S))
        while seguir():
            for k in range(1, n + 1):
                u = k / n
                self.tob[ida] = X_GIRO * (1 - 2 * u)
                self.tob[vuelta] = -X_GIRO * (1 - 2 * u)
                g = self.guia(fase)
                self._postura(g)
                yield g
                if not seguir():
                    break
            else:
                yield from self.paso_aire(ida, X_GIRO, 0.2, fase)
                yield from self.paso_aire(vuelta, -X_GIRO, 0.2, fase)
                continue
            break
        yield from self.juntar_pies()

    # ---------------------------------------------------------------- pasos (generadores)
    def quieto(self, segundos, fase='quieto', postura=True):
        for _ in range(max(1, int(round(segundos / TIC_S)))):
            g = self.guia(fase)
            if postura:
                self._postura(g)
            yield g

    def _postura(self, g):
        p = self.m.postura
        if p == DE_PIE:
            self._pies(g)
            self.tronco(g, 0.0)
        elif p == SENTADO:
            self.piernas(g, SENTADO_Q)
            self.tronco(g, 0.0)
        else:
            self.piernas(g, TUMBADO_Q)
            self.tronco(g, 0.0)

    def rumbo(self, punto):
        m = self.m
        return angulo(yaw_hacia(punto[0] - m.pos[0], punto[2] - m.pos[2]) - m.yaw)

    def girar_hacia(self, punto, tolerancia=12.0, limite_s=15.0, fase='girar', rumbo=0.0):
        """Gira en el sitio hasta ver `punto` con ese rumbo (grados; + a la derecha) con esa tolerancia."""
        t = [0]
        sentido = 1 if self.rumbo(punto) - rumbo > 0 else -1

        def seguir():
            t[0] += 1
            r = self.rumbo(punto) - rumbo
            return t[0] < limite_s / TIC_S and abs(r) >= tolerancia and (r > 0) == (sentido > 0)

        yield from self.girar(sentido, seguir, fase)

    def orientar(self, punto, rumbo=0.0, tolerancia=3.0, limite_s=8.0):
        yield from self.girar_hacia(punto, tolerancia, limite_s, 'orientarse', rumbo)
        if abs(self.rumbo(punto) - rumbo) >= 2 * tolerancia:           # se pasó: un poco hacia el otro lado
            yield from self.girar_hacia(punto, tolerancia, limite_s / 2, 'orientarse', rumbo)

    def sitio_para_alcanzar(self, punto, l=DER):
        """Dónde ponerse de pie para alcanzar `punto` con la mano l: el sitio libre más cercano (a 0,6-1 m), del lado
        por el que se llega."""
        m = self.m
        mejor, coste_min = None, 1e9
        hacia = math.atan2(m.pos[2] - punto[2], m.pos[0] - punto[0])
        for r in np.arange(0.6, 1.05, 0.05):
            for a in np.radians(np.arange(0, 360, 10)):
                x, z = punto[0] + r * math.cos(a), punto[2] + r * math.sin(a)
                if not (m.libre(x, z) and m.libre(x + 0.05, z) and m.libre(x - 0.05, z) and m.libre(x, z + 0.05)
                        and m.libre(x, z - 0.05)):
                    continue
                desvio = abs(angulo(math.degrees(a - hacia)))
                coste = r + 0.01 * desvio
                if coste < coste_min:
                    mejor, coste_min = np.array([x, 0.0, z]), coste
        return mejor

    def andar_a(self, punto, parar_a=0.5, limite_s=40.0, preciso=False):
        """Anda hasta `punto` (o hasta quedarse a parar_a metros) siguiendo un camino libre; los últimos pasos, más
        cortos, para pararse donde toca (`preciso`: pasitos hasta quedar a pocos centímetros)."""
        m = self.m
        final = np.asarray(punto, np.float64)
        ruta = camino(m, m.pos, final)
        atascos, antes = 0, m.pos.copy()
        t = 0
        andando = False
        for i, p in enumerate(ruta):
            ultimo = i == len(ruta) - 1
            while t < limite_s / TIC_S:
                d = math.hypot(p[0] - m.pos[0], p[2] - m.pos[2])
                if d < (parar_a if ultimo else 0.6):
                    break
                r = self.rumbo(p)
                if abs(r) > 50.0:
                    if andando:
                        yield from self.juntar_pies()
                        andando = False
                    yield from self.girar_hacia(p, tolerancia=15.0)
                    t += 30
                    continue
                if not andando:
                    self.fase = 0.25                     # se arranca con un pie apoyado bajo la cadera y el otro en el aire
                    andando = True
                falta = math.hypot(final[0] - m.pos[0], final[2] - m.pos[2])
                if preciso and ultimo and falta < 0.6 and abs(r) > 100.0:
                    break                                # se pasó por poco: ahí se queda
                x = X_PASO * acota(falta / 1.5, 0.3, 1.0)
                if preciso and ultimo:
                    x = acota(0.3 * falta, 0.012, x)
                g = self.guia('andar')
                self.piernas_andar(g, acota(r / 40.0, -0.6, 0.6), x)
                yield g
                t += 1
                if t % 40 == 0:                          # atascado
                    if math.hypot(m.pos[0] - antes[0], m.pos[2] - antes[2]) < 0.1:
                        atascos += 1
                        if atascos >= 3:
                            t = limite_s / TIC_S
                    antes = m.pos.copy()
            if t >= limite_s / TIC_S:
                break
        yield from self.juntar_pies()

    def mover_brazo(self, l, hasta, segundos, fase, dedos=None, tronco=None, boca=NAN):
        """Lleva el brazo (y el tronco) a `hasta` = (hombro, codo, muñeca) en `segundos`, con una curva suave."""
        c = self.m.cin
        desde = (c.q[l, HOMBRO], c.q[l, CODO], c.q[l, MUNECA])
        t0 = 0.5 * (c.q[IZQ, TRONCO] + c.q[DER, TRONCO])
        n = max(1, int(round(segundos / TIC_S)))
        for k in range(1, n + 1):
            u = 0.5 - 0.5 * math.cos(math.pi * k / n)
            g = self.guia(fase)
            self._postura(g)
            self.brazo(g, l, *(a + u * (b - a) for a, b in zip(desde, hasta)), qd=dedos)
            if tronco is not None:
                self.tronco(g, t0 + u * (tronco - t0))
            g.boca = boca
            yield g

    def alcanzar(self, objeto, l=DER, limite_s=4.0, recoge=True, segundos=1.0, espera=0.0):
        """Alarga el brazo hasta el objeto (inclinando el tronco si hace falta), cierra la mano y lo coge; con `recoge`, vuelve
        con él a la postura de descanso.  `segundos`, lo que tarda en llegar; `espera`, lo que se queda allí antes de cerrar la mano.
        Si la mano se cierra sin coger nada, la abre y vuelve a probar."""
        m = self.m
        p = m.pos_objeto(objeto) - m.ref()
        s, h = float(p @ m.cin.adelante), float(p[1])
        (qt, qh, qc, qm), _ = alcance(s, h, m.cin.altura_cadera)
        yield from self.mover_brazo(l, (qh, qc, qm), segundos, 'alcanzar', dedos=DEDOS_ABIERTOS, tronco=qt)
        for _ in range(int(espera / TIC_S)):
            g = self.guia('alcanzar')
            self._postura(g)
            self.tronco(g, qt)
            self.brazo(g, l, qh, qc, qm, DEDOS_ABIERTOS)
            yield g
        abre = m.cin.cierre(l) > 0.6
        for _ in range(int(limite_s / TIC_S)):
            c = m.cin.cierre(l)
            abre = c > 0.45 if abre else c > 0.62             # cerrada y sin nada: se abre y se vuelve a cerrar
            g = self.guia('coger')
            self._postura(g)
            self.tronco(g, qt)
            self.brazo(g, l, qh, qc, qm, DEDOS_ABIERTOS if abre else DEDOS_CERRADOS)
            yield g
            if m.mano[l] is objeto:
                break
        if recoge:
            yield from self.mover_brazo(l, BRAZO_REPOSO, 0.8, 'recoger', dedos=DEDOS_CERRADOS, tronco=0.0)

    def dejar(self, punto, l=DER, limite_s=3.0, retira=True, segundos=1.0, espera=0.0):
        """Lleva lo que tiene en la mano l hasta `punto` (donde se apoyará), abre la mano para soltarlo y, con `retira`, la retira."""
        m = self.m
        p = np.asarray(punto, np.float64) - m.ref()
        (qt, qh, qc, qm), _ = alcance(float(p @ m.cin.adelante), float(p[1]) + 0.12, m.cin.altura_cadera)
        yield from self.mover_brazo(l, (qh, qc, qm), segundos, 'acercar', dedos=DEDOS_CERRADOS, tronco=qt)
        for _ in range(int(espera / TIC_S)):
            g = self.guia('acercar')
            self._postura(g)
            self.tronco(g, qt)
            self.brazo(g, l, qh, qc, qm, DEDOS_CERRADOS)
            yield g
        for _ in range(int(limite_s / TIC_S)):
            g = self.guia('soltar')
            self._postura(g)
            self.tronco(g, qt)
            self.brazo(g, l, qh, qc, qm, DEDOS_SOLTAR)
            yield g
            if m.mano[l] is None:
                break
        if retira:
            yield from self.mover_brazo(l, BRAZO_REPOSO, 0.8, 'retirar', dedos=DEDOS_ABIERTOS, tronco=0.0)

    def a_la_boca(self, l=DER, limite_s=4.0):
        """Lleva a la boca lo que tiene en la mano l: gira la cabeza hacia la mano, abre la boca y espera el bocado."""
        m = self.m
        brazo, (giro, cabeceo), _ = mano_a_boca(l)
        mirada = self.mirada
        self.mirada = None
        for g in self.mover_brazo(l, brazo, 1.0, 'a la boca', dedos=DEDOS_CERRADOS):
            g.cabeza[:] = (giro * 0.8, cabeceo * 0.8, 0.0)
            yield g
        for _ in range(int(limite_s / TIC_S)):
            g = self.guia('morder')
            self._postura(g)
            self.brazo(g, l, *brazo, DEDOS_CERRADOS)
            g.cabeza[:] = (giro, cabeceo, 0.0)
            cerca = np.linalg.norm(m.en_mundo(m.cin.mano[l]) - m.en_mundo(m.cin.boca)) < 0.25
            g.boca = BOCA_ABIERTA if cerca else 0.15
            yield g
            if m.en_boca is not None or m.mano[l] is None:
                break
        for _ in range(int(MORDER_S / TIC_S)):
            g = self.guia('morder')
            self._postura(g)
            self.brazo(g, l, *brazo, DEDOS_CERRADOS)
            g.cabeza[:] = (giro, cabeceo, 0.0)
            g.boca = BOCA_ABIERTA
            yield g
        for g in self.mover_brazo(l, BRAZO_REPOSO, 0.8, 'bajar', dedos=DEDOS_SUELTOS):
            yield g
        self.mirada = mirada

    def sentarse(self, limite_s=4.0):
        m = self.m
        if m.postura == DE_PIE:
            yield from self.juntar_pies()
        for k in range(int(limite_s / TIC_S)):
            g = self.guia('sentarse')
            u = min(1.0, (k + 1) / 16.0)
            self.piernas(g, tuple(a + u * (b - a) for a, b in zip(PIE_Q, AGACHADO_Q)))
            self.tronco(g, 0.25 * u)
            yield g
            if m.postura != DE_PIE:
                break
        yield from self.quieto(0.5, 'sentado')

    def levantarse(self, limite_s=4.0):
        m = self.m
        for k in range(int(limite_s / TIC_S)):
            g = self.guia('levantarse')
            self.piernas(g, PIE_Q)
            self.tronco(g, 0.45)
            yield g
            if m.postura == DE_PIE:
                break
        self.tob = [0.0, 0.0]
        yield from self.quieto(0.6, 'de pie')

    def tumbarse(self, limite_s=4.0):
        m = self.m
        for _ in range(int(limite_s / TIC_S)):
            g = self.guia('tumbarse')
            self.piernas(g, SENTADO_Q)
            self.tronco(g, -0.9)
            yield g
            if m.postura == TUMBADO:
                break
        yield from self.quieto(0.5, 'tumbado')

    def incorporarse(self, limite_s=4.0):
        m = self.m
        for _ in range(int(limite_s / TIC_S)):
            g = self.guia('incorporarse')
            self.piernas(g, TUMBADO_Q)
            self.tronco(g, 0.65)
            yield g
            if m.postura != TUMBADO:
                break
        yield from self.quieto(0.5, 'sentado')

    def reposo(self, segundos, fase='descansar'):
        """Quieto y relajado: todas las articulaciones del cuerpo a su punto neutro (los dos músculos en equilibrio),
        salvo las piernas si está de pie."""
        for _ in range(max(1, int(round(segundos / TIC_S)))):
            g = self.guia(fase)
            g.q[:, :] = 0.0
            if self.m.postura == DE_PIE:
                self.piernas(g, PIE_Q)
            yield g
