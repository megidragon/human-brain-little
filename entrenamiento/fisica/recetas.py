# -*- coding: utf-8 -*-
"""
Las recetas: de qué cerebro nace un alumno nuevo y con qué regla aprende.

Cada una es un archivo de recetas/, con esto:

    guia             las opciones de ensayo del genoma (CEREBRO_GUIA), y `memoria`, las de lo que aprende (CEREBRO_MEMORIA)
    eta              cuánto cambian las microzonas del cerebelo;  correa_callada   ver `alumnos.Cerebro`

El recién nacido se cría una vez por receta, escala y semilla, en un minuto o dos, y se guarda en resultados/recien_nacidos/.  Un alumno lleva
apuntada la suya: para seguir con él no hay que decirla otra vez.
"""
import hashlib
import os
import tomllib

from ..alumno import CRIANZA, RAIZ

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'recetas')
RECIEN_NACIDOS = os.path.join(RAIZ, 'resultados', 'recien_nacidos')


def hay():
    return sorted(f[:-5] for f in os.listdir(CARPETA) if f.endswith('.toml'))


def leer(nombre):
    if nombre not in hay():
        raise SystemExit(f'no hay ninguna receta «{nombre}».  Están: {", ".join(hay())}')
    with open(os.path.join(CARPETA, nombre + '.toml'), 'rb') as f:
        return tomllib.load(f)


def poner(receta):
    """Su genoma, su memoria y sus músculos.  Hay que hacerlo antes de importar nada del cerebro."""
    for k, variable in CRIANZA.items():
        suya, mia = receta.get(k, ''), os.environ.get(variable, '')
        if mia not in ('', suya):
            raise SystemExit(f'la receta dice otra cosa que la variable {variable}: quita la variable')
        os.environ[variable] = suya


def recien_nacido(nombre, escala, semilla, dispositivo=None, hilos=None):
    """La carpeta del recién nacido de esa receta.  Si no está, lo cría.  Si la receta cambia de genoma, es otro."""
    genoma = hashlib.sha1(leer(nombre)['guia'].encode()).hexdigest()[:6]
    carpeta = os.path.join(RECIEN_NACIDOS, f'{nombre}-{genoma}_e{escala:g}_s{semilla}')
    if not os.path.exists(os.path.join(carpeta, 'cerebro.json')):
        from cerebro.interfaz.__main__ import cerebro_adulto
        cerebro_adulto(escala, carpeta, hilos, semilla=semilla, dispositivo=dispositivo)
    return carpeta
