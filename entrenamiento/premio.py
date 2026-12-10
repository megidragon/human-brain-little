# -*- coding: utf-8 -*-
"""
El premio: cuando lo que manda el cerebro se acerca a lo que hace el maestro, algo bueno le llega por un sentido.

No hay un canal de recompensa directo a la red: el premio es un estímulo, como en juego.py.  Hay
cuatro modos:

  dulce     una gota dulce en la lengua (0,8 que se desvanece con 400 ms).  Es el estímulo que más
            sube la dopamina del accumbens en los cerebros pequeños: a escala 0,02 pasa de 1,06 a
            1,53, con el pico a unos 0,7 s.
  caricia   una caricia lenta en la espalda (3 cm/s, presión 0,2, 1 s), por las fibras C táctiles.
            A escala 0,02 no subió la dopamina en la prueba; se deja para comparar.
  azar      la gota dulce, el mismo número de veces, pero en momentos al azar: el control de que lo
            que se aprende es por el parecido y no por el dulce en sí.
  ninguno   sin premio: solo la guía del maestro (lo que llega por la propiocepción y el cerebelo).

Cuándo hay premio (sesion.py calcula la ganancia de cada tic):
- La ganancia (lo que el cerebro se acerca al maestro más que su postura de costumbre) se suaviza
  con 300 ms.
- Hay gota cuando supera el percentil 70 de los últimos 20 s y es mayor que `minimo` (0: tiene que
  acercarse, no basta con no alejarse).
- Después hay un periodo refractario de 1,5 s.
Así se premia hacerlo mejor que de costumbre, y el listón sube a medida que el cerebro mejora.
"""
import collections
import math

import numpy as np

MODOS = ('dulce', 'caricia', 'azar', 'ninguno')


class Premio:
    def __init__(self, modo='dulce', rng=None, gota=0.8, tau_ms=400.0, refractario_s=1.5, ventana_s=20.0, percentil=70.0,
                 minimo=0.0, dt_ms=50.0):
        if modo not in MODOS:
            raise ValueError(f'premio: {", ".join(MODOS)}')
        self.modo = modo
        self.rng = rng if rng is not None else np.random.default_rng(0)
        self.gota, self.tau, self.dt = float(gota), float(tau_ms), float(dt_ms)
        self.refractario = int(round(refractario_s * 1000.0 / dt_ms))
        self.historia = collections.deque(maxlen=int(round(ventana_s * 1000.0 / dt_ms)))
        self.percentil, self.minimo = float(percentil), float(minimo)
        self.k = 1.0 - math.exp(-dt_ms / 300.0)
        self.suave = None
        self.espera = 0
        self.desde = None                      # tics desde el último premio entregado
        self.criterios = 0                     # veces que el parecido cumplió el criterio
        self.entregados = 0
        self.tics = 0

    def reiniciar(self):
        """Al empezar un episodio: el parecido suavizado vuelve a empezar (la historia, que es el listón, se queda)."""
        self.suave = None
        self.espera = 0
        self.desde = None

    def paso(self, acierto):
        """Tras un tic: con la ganancia de este tic (o None si no cuenta) decide si hay premio en los siguientes."""
        self.tics += 1
        if self.desde is not None:
            self.desde += 1
        if self.espera > 0:
            self.espera -= 1
        if acierto is None or self.modo == 'ninguno':
            return False
        self.suave = acierto if self.suave is None else self.suave + self.k * (acierto - self.suave)
        h = self.historia
        cumple = (len(h) >= 40 and self.espera == 0 and self.suave > self.minimo
                  and self.suave > np.percentile(np.fromiter(h, float), self.percentil))
        h.append(self.suave)
        if cumple:
            self.criterios += 1
        if self.modo == 'azar':
            tasa = self.criterios / max(1, self.tics)
            dar = self.espera == 0 and self.rng.random() < tasa
        else:
            dar = cumple
        if dar:
            self.espera = self.refractario
            self.desde = 0
            self.entregados += 1
        return dar

    def observacion(self, obs):
        """Añade a la observación el premio en curso."""
        if self.desde is None:
            return obs
        t_ms = self.desde * self.dt
        if self.modo in ('dulce', 'azar'):
            nivel = self.gota * math.exp(-t_ms / self.tau)
            if nivel < 0.02:
                self.desde = None
                return obs
            g = dict(obs.get('gusto') or {})
            g['dulce'] = g.get('dulce', 0.0) + nivel
            obs['gusto'] = g
        elif self.modo == 'caricia':
            if t_ms >= 1000.0:
                self.desde = None
                return obs
            t = list(obs.get('tacto') or ())
            t.append(dict(parte='tronco', lado='ambos', u=0.5, v=0.5, radio=0.4, presion=0.2, temperatura=33.0,
                          efusividad=1100.0, deslizamiento=3.0))
            obs['tacto'] = t
        return obs
