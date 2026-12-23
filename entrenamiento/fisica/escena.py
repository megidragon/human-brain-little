# -*- coding: utf-8 -*-
"""
Una escena del simulador en marcha, contada por turnos a quien entrena.

En cada turno el simulador manda lo que siente el cuerpo y, aparte, en `maestro`, lo que el alumno no siente: los
ángulos en radianes, dónde está cada cosa, con cuánta fuerza está empujando el maestro y lo que miden los medidores.
Aquí se separan.  Nada de `maestro` llega nunca al alumno.

    with Escena('cuerpo-humano/experimentos/maestro-sentado.toml', segundos=30) as escena:
        for m in escena:
            escena.responder(alumno(m.obs), guia.ordenes(postura, 1.0, m))
"""
import json
import os
import tempfile
import tomllib
from types import SimpleNamespace

import numpy as np

from cerebro.genoma.salidas import SEGMENTOS

from .enlace import CARPETA, Enlace, Simulador

LADOS = ('I', 'D')
ARTICULACIONES = tuple(f'{s}_{lado}' for lado in LADOS for s in SEGMENTOS)
EXPERIMENTOS = os.path.join('cuerpo-humano', 'experimentos')
MODELOS = os.path.join(CARPETA, 'cuerpo-humano', 'modelos')
# lo que el simulador lee de la acción de un alumno; lo demás se queda aquí
RELAJADO = dict(articulaciones={a: dict(flexor=0.0, extensor=0.0) for a in ARTICULACIONES},
                cabeza=dict(giro=0.0, cabeceo=0.0, ladeo=0.0), boca=dict(mandibula=0.0))


class Momento(SimpleNamespace):
    """Lo que hay en un turno.

    obs        lo que siente el alumno
    q, v, par  ángulo (rad), velocidad (rad/s) y par que pone el maestro (N·m; + flexiona) en cada articulación guiada
    lugar      {cuerpo: posición};  giro {cuerpo: cuaternión}
    medidas    {medidor: {medida: valor}}: lo que dice el simulador, no quien entrena
    empieza    el cuerpo acaba de volver al principio
    t          segundos desde que empezó este intento;  dt lo que dura un turno, en segundos"""


def separar(turno, t):
    obs = dict(turno.obs)
    m = obs.pop('maestro', {})
    return Momento(obs=obs, q=m.get('q', {}), v=m.get('v', {}), par=m.get('par', {}),
                   lugar={k: np.array(x) for k, x in m.get('lugar', {}).items()},
                   giro={k: np.array(x) for k, x in m.get('giro', {}).items()},
                   medidas=m.get('medidas', {}), empieza=turno.empieza, numero=turno.numero, t=t, dt=turno.dt_ms / 1000.0)


# ====================================================================== el experimento
def _toml(v):
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, dict):
        return '{ ' + ', '.join(f'{json.dumps(k)} = {_toml(x)}' for k, x in v.items()) + ' }'
    if isinstance(v, (list, tuple)):
        return '[' + ', '.join(map(_toml, v)) + ']'
    return json.dumps(v, ensure_ascii=False)


def _con(todo, cambios):
    """Un diccionario con otro encima, también por dentro."""
    todo = dict(todo)
    for k, v in cambios.items():
        todo[k] = _con(todo[k], v) if isinstance(v, dict) and isinstance(todo.get(k), dict) else v
    return todo


def leer_experimento(experimento, cambios=None):
    """Lo que dice el archivo de un experimento, con las rutas completas y otro valor en lo que se quiera cambiar:
    leer_experimento('ir', {'variacion': {'objetos': {'meta': [1, 2, 0]}}})."""
    ruta = os.path.join(CARPETA, archivo_de(experimento))
    with open(ruta, 'rb') as f:
        e = _con(tomllib.load(f), cambios or {})
    carpeta = os.path.dirname(ruta)

    def completa(x):
        return os.path.normpath(os.path.join(carpeta, x)).replace(os.sep, '/')
    e['modelo'] = completa(e['modelo'])
    e['control']['nervios'] = completa(e['control']['nervios'])
    for otro in e.get('agrega', ()):
        otro['modelo'] = completa(otro['modelo'])
    return e


def archivo_de(experimento):
    """De una escena del cuerpo humano, su archivo con maestro.  Una ruta se queda como está."""
    return experimento if experimento.endswith('.toml') else os.path.join(EXPERIMENTOS, f'maestro-{experimento}.toml')


def _ordenes_en_cero(e):
    """Todo lo que los nervios de un experimento esperan del maestro, en cero: {'guia': {…}, 'freno': {…}, 'motores': {…}}."""
    with open(e['control']['nervios'], 'rb') as f:
        mueve = tomllib.load(f)['mueve']
    todo = dict(guia={}, freno={}, motores={})
    for campo in mueve.values():
        if isinstance(campo, str) and campo.startswith('maestro.'):
            _, grupo, nombre = campo.split('.')
            todo[grupo][nombre] = 0.0
    return todo


class Escena:
    """Lanza el simulador con un experimento, o espera a que se conecte el panel (`lanzar=False`).

    experimento   una de las escenas del cuerpo humano (sentado, mover, comer, de-pie, ir, acostado) o la ruta de un archivo
    cambios       lo que tiene otro valor que en el archivo, con sus mismas claves (ver `leer_experimento`)
    al_guardar    función(nombre) a la que se llama cuando el simulador guarda un estado
    opciones      las de `Simulador`: segundos, intentos, semilla, guardar, en_vivo"""

    def __init__(self, experimento, puerto=0, lanzar=True, al_guardar=None, manifiesto=None, cambios=None, **opciones):
        e = leer_experimento(experimento, cambios)
        self.cero, self.temporal, self.sim = _ordenes_en_cero(e), None, None
        ruta = archivo_de(experimento)
        if lanzar and e != leer_experimento(experimento):
            fd, self.temporal = tempfile.mkstemp('.toml', 'escena_')
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.writelines(f'{json.dumps(k)} = {_toml(v)}\n' for k, v in e.items())
            ruta = self.temporal
        self.enlace = Enlace(puerto, espera_s=60.0 if lanzar else 86400.0)
        if lanzar:
            self.sim = Simulador(ruta, self.enlace, **opciones)
        self._turnos = self.enlace.turnos(manifiesto, al_guardar, (lambda: self.sim.proceso.poll() is None) if lanzar else None)

    @property
    def direccion(self):
        return self.enlace.direccion

    def __iter__(self):
        t = 0.0
        for turno in self._turnos:
            if turno.empieza:
                t = 0.0
            m = separar(turno, t)
            yield m
            t += m.dt
        if self.sim is not None:
            self.sim.esperar()                           # si terminó mal, que se sepa

    def responder(self, accion, maestro=None):
        """accion   la de un alumno (`RELAJADO`, si no hace nada)
        maestro     {'guia': {…}, 'freno': {…}, 'motores': {…}}: ver `maestro.Guia` y los motores de cada escena"""
        art = accion['articulaciones']
        self.enlace.responder(dict(
            articulaciones={a: dict(flexor=art[a]['flexor'], extensor=art[a]['extensor']) for a in ARTICULACIONES},
            cabeza={k: accion['cabeza'][k] for k in ('giro', 'ladeo')}, boca=dict(mandibula=accion['boca']['mandibula']),
            maestro={grupo: {**cero, **(maestro or {}).get(grupo, {})} for grupo, cero in self.cero.items()}))

    def resumen(self):
        """Lo que contó el simulador al terminar."""
        return self.sim.resumen() if self.sim is not None else {}

    def cerrar(self):
        self.enlace.cerrar()
        if self.sim is not None:
            self.sim.__exit__()
        if self.temporal:
            os.remove(self.temporal)
            self.temporal = None

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.cerrar()
