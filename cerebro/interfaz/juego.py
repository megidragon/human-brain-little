# -*- coding: utf-8 -*-
"""
Adaptador para JUEGOS: la pantalla a las retinas, el sonido a las cócleas, los
músculos al mando.

    cuerpo = Cuerpo(cerebro, fisiologia=False)          # o un `Cliente` conectado a un servidor
    jugador = Jugador(cuerpo)
    mando = jugador.mando.neutro()
    while True:
        pantalla, premio, castigo = mi_juego.avanzar(mando, jugador.dt_ms)
        mando = jugador.paso(pantalla, premio=premio, castigo=castigo)

EL MANDO.  El cerebro no «pulsa botones»: contrae músculos.  `Mando` declara qué
músculos mueven cada eje y cada botón; un eje es la diferencia de activación
entre dos grupos (como una palanca que empujan dos manos) y un botón se pulsa
cuando un grupo supera un umbral.  El reparto por omisión usa grupos grandes,
porque en una red pequeña cada músculo tiene muy pocas motoneuronas:

    eje x     brazo derecho - brazo izquierdo   (la orden de la corteza motora de un
              hemisferio baja cruzada: es el canal motor más robusto de la red)
    eje y     flexores - extensores de los dos brazos
    botón A   pierna derecha;  botón B: pierna izquierda

PREMIO Y CASTIGO.  La red no tiene entrada de recompensa.  Lo que este adaptador
hace es un CONVENIO, el mismo que se usa con un animal de laboratorio: cada
premio es una gota dulce en la lengua (las fibras gustativas del dulce llegan
al hipotálamo lateral y al núcleo pedunculopontino, y de ahí a las neuronas de
dopamina) y cada castigo una gota amarga (habénula lateral: baja la dopamina) o,
si se prefiere, un pinchazo en las manos.  Que eso refuerce o no la conducta
que lo precedió depende de la plasticidad de la red; la interfaz solo pone el
estímulo.

RESOLUCIÓN.  La retina de la red es pequeña (al 5 % cada ojo tiene 12 x 5 campos
receptores ON y otros tantos OFF; a escala completa, 50 x 24): los juegos tienen
que dibujar con formas grandes y mucho contraste, y sin depender del color.
"""
import math

import numpy as np

from ..genoma.salidas import MUSCULOS

LADOS = ('I', 'D')
GRUPOS = {
    'brazo': ('hombro', 'codo', 'muneca', 'dedos_mano'),
    'mano': ('muneca', 'dedos_mano'),
    'pierna': ('cadera', 'rodilla', 'tobillo', 'dedos_pie'),
    'pie': ('tobillo', 'dedos_pie'),
    'eje': ('tronco', 'cuello'),
}


def musculos_de(termino):
    """Nombre de un grupo -> lista de músculos.

        'codo_flexor_D'          ese músculo (cualquier nombre de la lista de músculos del manifiesto)
        'brazo_D'                los ocho músculos del brazo derecho
        'brazo_flexores_D'       sus cuatro flexores;  'pierna_extensores_I', 'mano_I', ...
    """
    partes = termino.split('_')
    lado = partes[-1]
    if partes[0] in GRUPOS and lado in LADOS:
        tipos = {'flexores': ('flexor',), 'extensores': ('extensor',)}.get(partes[1] if len(partes) == 3 else '',
                                                                          ('flexor', 'extensor'))
        if len(partes) not in (2, 3) or (len(partes) == 3 and partes[1] not in ('flexores', 'extensores')):
            raise KeyError(f'grupo de músculos no reconocido: {termino}')
        return [f'{seg}_{t}_{lado}' for seg in GRUPOS[partes[0]] for t in tipos]
    return [termino]


class Mando:
    """Músculos -> ejes y botones de un mando.

    ejes      {'x': {'mas': [grupos], 'menos': [grupos]}}   valor = ganancia · (media(mas) - media(menos))
    botones   {'A': {'musculos': [grupos], 'umbral': 0.18}}  pulsado si la activación media supera el umbral
    ganancia, zona_muerta, suavizado_ms: de todos los ejes
    """

    def __init__(self, ejes, botones=None, ganancia=5.0, zona_muerta=0.08, suavizado_ms=120.0):
        self.ejes = {k: (sum((musculos_de(t) for t in v['mas']), []), sum((musculos_de(t) for t in v['menos']), []))
                     for k, v in ejes.items()}
        self.botones = {k: (sum((musculos_de(t) for t in v['musculos']), []), float(v.get('umbral', 0.18)))
                        for k, v in (botones or {}).items()}
        self.ganancia, self.zona, self.tau = float(ganancia), float(zona_muerta), float(suavizado_ms)
        self._eje = {k: 0.0 for k in self.ejes}
        self._boton = {k: False for k in self.botones}

    @classmethod
    def por_omision(cls, **kw):
        return cls(ejes={'x': {'mas': ['brazo_D'], 'menos': ['brazo_I']},
                         'y': {'mas': ['brazo_flexores_I', 'brazo_flexores_D'],
                               'menos': ['brazo_extensores_I', 'brazo_extensores_D']}},
                   botones={'A': {'musculos': ['pierna_D']}, 'B': {'musculos': ['pierna_I']}}, **kw)

    def neutro(self):
        return dict(ejes={k: 0.0 for k in self.ejes}, botones={k: False for k in self.botones})

    def leer(self, musculos, dt_ms=20):
        """`musculos`: {nombre: activación 0-1} (el campo 'musculos' de la acción)."""
        k = 1.0 - math.exp(-dt_ms / self.tau) if self.tau > 0 else 1.0
        ejes = {}
        for nombre, (mas, menos) in self.ejes.items():
            v = self.ganancia * (np.mean([musculos[m] for m in mas]) - np.mean([musculos[m] for m in menos]))
            self._eje[nombre] += k * (float(np.clip(v, -1.0, 1.0)) - self._eje[nombre])
            e = self._eje[nombre]
            ejes[nombre] = 0.0 if abs(e) < self.zona else round(e, 4)
        for nombre, (ms, umbral) in self.botones.items():
            a = float(np.mean([musculos[m] for m in ms]))
            # histéresis: se suelta por debajo del 80 % del umbral
            self._boton[nombre] = a > (0.8 * umbral if self._boton[nombre] else umbral)
        return dict(ejes=ejes, botones=dict(self._boton))

    def descripcion(self):
        return dict(ejes={k: dict(mas=a, menos=b) for k, (a, b) in self.ejes.items()},
                    botones={k: dict(musculos=m, umbral=u) for k, (m, u) in self.botones.items()},
                    ganancia=self.ganancia, zona_muerta=self.zona)


class Jugador:
    """Sienta al cerebro delante de un juego.

    cuerpo      un `Cuerpo` (en el mismo proceso) o un `Cliente` (cerebro servido por TCP)
    mando       un `Mando` (por omisión, `Mando.por_omision()`)
    campo       ángulo (horizontal, vertical) que ocupa la pantalla delante de los ojos, en grados
    mirada      'recorte': los ojos recorren la pantalla con sus propios músculos;
                'fija': la pantalla sigue a la fóvea (los movimientos oculares no cambian lo que se ve)
    premio      'dulce' | None;   castigo: 'amargo' | 'dolor' | None
    tau_ms      lo que dura en la boca (o en la piel) cada premio o castigo
    """

    def __init__(self, cuerpo, mando=None, campo=(110.0, 80.0), mirada='recorte', premio='dulce', castigo='amargo',
                 tau_ms=400.0):
        self.cuerpo = cuerpo
        self.mando = mando or Mando.por_omision()
        self.campo, self.mirada = [float(campo[0]), float(campo[1])], mirada
        self.premio, self.castigo, self.tau = premio, castigo, float(tau_ms)
        self.dt_ms = int(getattr(cuerpo, 'dt_ms', 0) or cuerpo.manifiesto['tic_ms'])
        self._bueno = self._malo = 0.0
        self.accion = None
        self.premios = self.castigos = 0.0

    def paso(self, pantalla=None, sonido=None, premio=0.0, castigo=0.0, obs=None, dt_ms=None):
        """Un tic de juego.

        pantalla   imagen (alto x ancho, o RGB) de este instante
        sonido     lo mismo que el campo 'oido' de una observación ({'fuentes': [...]}, {'onda', 'fs'}, ...)
        premio, castigo   0-1: lo que el juego concede en este tic (0 = nada)
        obs        campos adicionales de la observación (tacto, olfato, ...)
        Devuelve {'ejes': {...}, 'botones': {...}}; la acción completa queda en `self.accion`."""
        dt = int(dt_ms or self.dt_ms)
        o = dict(obs or {})
        if pantalla is not None:
            o['vista'] = dict(imagen=pantalla, campo=self.campo, proyeccion='angular',
                              mirada='recorte' if self.mirada == 'recorte' else 'mundo')
        if sonido:
            o['oido'] = sonido
        k = math.exp(-dt / self.tau)
        self._bueno = max(self._bueno * k, min(1.0, float(premio)))
        self._malo = max(self._malo * k, min(1.0, float(castigo)))
        self.premios += float(premio)
        self.castigos += float(castigo)
        gusto = dict(o.get('gusto') or {})
        if self.premio and self._bueno > 0.02:
            gusto[self.premio] = max(gusto.get(self.premio, 0.0), self._bueno)
        if self._malo > 0.02:
            if self.castigo == 'dolor':
                o['dolor'] = list(o.get('dolor') or ()) + [dict(parte='mano', lado='ambos', intensidad=self._malo)]
            elif self.castigo:
                gusto[self.castigo] = max(gusto.get(self.castigo, 0.0), self._malo)
        if gusto:
            o['gusto'] = gusto
        self.accion = self.cuerpo.paso(o, dt)
        if 'musculos' not in self.accion:
            raise RuntimeError("el mando lee el campo 'musculos' de la acción: el cuerpo tiene que ir con detalle='completo'")
        return self.mando.leer(self.accion['musculos'], dt)
