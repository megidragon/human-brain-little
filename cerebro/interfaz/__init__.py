# -*- coding: utf-8 -*-
"""
Interfaz de comunicación del cerebro con el exterior (ver docs/INTERFAZ.md).

Tres capas, de dentro afuera:

    nervios      tasas (Hz) hacia cada neurona receptora; espigas de cada neurona efectora
    cuerpo       órganos de los sentidos, músculos, glándulas y medio interno:
                 magnitudes físicas hacia dentro, movimiento y estado del cuerpo hacia fuera
    protocolo    mensajes JSON por TCP para que un simulador o un juego, escrito en
                 cualquier lenguaje, sea el mundo de ese cuerpo

    from cerebro import Cerebro
    from cerebro.interfaz import Cuerpo
    c = Cerebro(escala=0.05); c.cargar('resultados/estado_adulto_0.05')
    cuerpo = Cuerpo(c)
    accion = cuerpo.paso({'gusto': {'dulce': 0.8}})
"""
from .cuerpo import ACCION, OBSERVACION, Cuerpo
from .efectores import Boca, Musculos, Ojos, Organos
from .fisiologia import MedioInterno
from .nervios import Nervios
from .sentidos import Gusto, Interocepcion, Oido, Olfato, Piel, Propiocepcion, Vestibulo, Vista

__all__ = ['Cuerpo', 'Nervios', 'MedioInterno', 'Vista', 'Oido', 'Olfato', 'Gusto', 'Piel', 'Propiocepcion',
           'Vestibulo', 'Interocepcion', 'Musculos', 'Ojos', 'Boca', 'Organos', 'OBSERVACION', 'ACCION']
