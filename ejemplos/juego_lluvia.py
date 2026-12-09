# -*- coding: utf-8 -*-
"""
Ejemplo 2: el cerebro juega a un juego a través de su cuerpo.

«Lluvia»: caen gotas desde lo alto de la pantalla y abajo hay un cuenco que se
mueve a derecha e izquierda.  Las gotas CLARAS son buenas (una gota dulce en la
lengua y un tono agudo al recogerlas); las OSCURAS son malas (una gota amarga y
un tono grave).  No hay color: la retina de la red solo distingue luz y sombra.

El cerebro ve la pantalla con sus dos retinas, oye los tonos con sus cócleas y
mueve el cuenco con el eje x de un mando que empujan sus brazos (brazo derecho
contra brazo izquierdo).  Nadie le dice qué hacer: la única consecuencia de
jugar bien o mal es lo que le llega a la lengua.

    python ejemplos/juego_lluvia.py [--escala 0.05] [--segundos 300] [--quieto | --azar]

Al final se imprime, minuto a minuto, cuántas gotas de cada clase recogió.  Con
el cuenco quieto en el centro se recoge por azar una fracción fija de las gotas
(`--quieto`), y con un cuenco que se mueve al azar tanto como el del cerebro, lo
que da el azar en 200 partidas (`--azar`): esas son las referencias con las que
comparar.  Ninguna de las dos necesita el cerebro.
"""
import argparse
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

ANCHO, ALTO = 32, 24
FONDO, CLARA, OSCURA, CUENCO = 0.35, 1.0, 0.0, 0.75
MEDIO_CUENCO, MEDIA_GOTA = 4, 2


class Lluvia:
    def __init__(self, semilla=1, caida=8.0, velocidad=16.0, p_clara=0.6):
        self.rng = np.random.default_rng(semilla)
        self.caida, self.velocidad, self.p_clara = caida, velocidad, p_clara
        self.cuenco = ANCHO / 2
        self.tono = None                       # (hz, ms que le quedan)
        self.marcador = dict(claras=0, oscuras=0, caidas_claras=0, caidas_oscuras=0)
        self._gota()

    def _gota(self):
        self.gx = float(self.rng.uniform(MEDIA_GOTA, ANCHO - MEDIA_GOTA))
        self.gy = 0.0
        self.clara = bool(self.rng.random() < self.p_clara)
        self.marcador['caidas_claras' if self.clara else 'caidas_oscuras'] += 1

    def avanzar(self, mando, dt_ms):
        """Un tic de juego con el mando dado.  Devuelve (pantalla, sonido, premio, castigo)."""
        dt = dt_ms * 1e-3
        self.cuenco = float(np.clip(self.cuenco + self.velocidad * mando['ejes'].get('x', 0.0) * dt,
                                    MEDIO_CUENCO, ANCHO - MEDIO_CUENCO))
        self.gy += self.caida * dt
        premio = castigo = 0.0
        if self.gy >= ALTO - 3:
            if abs(self.gx - self.cuenco) < MEDIO_CUENCO + MEDIA_GOTA:
                if self.clara:
                    premio, self.tono = 1.0, (2000.0, 200.0)
                    self.marcador['claras'] += 1
                else:
                    castigo, self.tono = 1.0, (250.0, 200.0)
                    self.marcador['oscuras'] += 1
            self._gota()
        pantalla = np.full((ALTO, ANCHO), FONDO, np.float32)
        y, x = int(self.gy), int(self.gx)
        pantalla[max(0, y - 1):y + 2, max(0, x - MEDIA_GOTA):x + MEDIA_GOTA] = CLARA if self.clara else OSCURA
        c = int(self.cuenco)
        pantalla[ALTO - 2:, max(0, c - MEDIO_CUENCO):c + MEDIO_CUENCO] = CUENCO
        sonido = None
        if self.tono:
            hz, queda = self.tono
            sonido = {'fuentes': [dict(hz=hz, db=65.0, azimut=0.0, distancia=1.0)]}
            self.tono = (hz, queda - dt_ms) if queda > dt_ms else None
        return pantalla, sonido, premio, castigo


def azar(segundos, dt, partidas=200, tau=0.3, sd=0.16):
    """Cuenco movido por un eje x aleatorio (Ornstein-Uhlenbeck: |x| medio 0,13 y unos 115 px de
    recorrido por minuto, como el cerebro del 5 % jugando), con la misma lluvia."""
    res = []
    for p in range(partidas):
        rng = np.random.default_rng(1000 + p)
        juego, x = Lluvia(), 0.0
        for _ in range(int(segundos * 1000 / dt)):
            x += -x / tau * dt * 1e-3 + sd * np.sqrt(2 * dt * 1e-3 / tau) * rng.standard_normal()
            juego.avanzar(dict(ejes={'x': float(np.clip(x, -1.0, 1.0))}, botones={}), dt)
        res.append((juego.marcador['claras'], juego.marcador['oscuras']))
    r, m = np.array(res), juego.marcador
    print(f"cuenco al azar ({partidas} partidas): claras {r[:, 0].mean():.1f} de {m['caidas_claras']} "
          f"(95 %: {np.percentile(r[:, 0], 2.5):.0f} a {np.percentile(r[:, 0], 97.5):.0f}), "
          f"oscuras {r[:, 1].mean():.1f} de {m['caidas_oscuras']} "
          f"(95 %: {np.percentile(r[:, 1], 2.5):.0f} a {np.percentile(r[:, 1], 97.5):.0f})")


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(description='El cerebro juega a «Lluvia».')
    p.add_argument('--escala', type=float, default=0.05)
    p.add_argument('--estado')
    p.add_argument('--segundos', type=float, default=300.0)
    p.add_argument('--dt', type=int, default=20)
    p.add_argument('--quieto', action='store_true', help='referencia: el cuenco no se mueve (el cerebro no juega)')
    p.add_argument('--azar', action='store_true',
                   help='referencia: 200 partidas con el cuenco movido al azar (el cerebro no juega)')
    a = p.parse_args()

    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from cerebro.interfaz.juego import Jugador

    juego = Lluvia()
    pasos = int(a.segundos * 1000 / a.dt)
    por_minuto = int(60000 / a.dt)
    if a.azar:
        azar(a.segundos, a.dt)
        return
    if a.quieto:
        mando = dict(ejes={'x': 0.0}, botones={})
        for k in range(pasos):
            juego.avanzar(mando, a.dt)
        m = juego.marcador
        print(f"cuenco quieto: {m['claras']} de {m['caidas_claras']} claras y {m['oscuras']} de {m['caidas_oscuras']} oscuras")
        return
    cuerpo = Cuerpo(cerebro_adulto(a.escala, a.estado), dt_ms=a.dt, fisiologia=False)
    jugador = Jugador(cuerpo)
    mando = jugador.mando.neutro()
    t0, antes, recorrido, x_antes = time.time(), dict(juego.marcador), 0.0, juego.cuenco
    print('minuto | claras recogidas | oscuras recogidas | recorrido del cuenco (px) | eje x medio')
    ejes = []
    for k in range(pasos):
        pantalla, sonido, premio, castigo = juego.avanzar(mando, a.dt)
        mando = jugador.paso(pantalla, sonido, premio, castigo)
        ejes.append(mando['ejes']['x'])
        recorrido += abs(juego.cuenco - x_antes)
        x_antes = juego.cuenco
        if (k + 1) % por_minuto == 0:
            m = juego.marcador
            d = {q: m[q] - antes[q] for q in m}
            print(f"{(k + 1) // por_minuto:6d} | {d['claras']:3d} de {d['caidas_claras']:3d}       | {d['oscuras']:3d} de {d['caidas_oscuras']:3d}        "
                  f"| {recorrido:8.0f}                  | {np.mean(ejes):+.3f} (|x| {np.mean(np.abs(ejes)):.3f})", flush=True)
            antes, recorrido, ejes = dict(m), 0.0, []
    m = juego.marcador
    real = time.time() - t0
    print(f"total: {m['claras']} de {m['caidas_claras']} claras, {m['oscuras']} de {m['caidas_oscuras']} oscuras "
          f"| {a.segundos:.0f} s simulados en {real:.0f} s reales")


if __name__ == '__main__':
    main()
