# -*- coding: utf-8 -*-
"""
El enlace con el simulador de física (github.com/megidragon/trainig-physics-simulator).

El simulador es quien llama: se conecta por TCP a un cerebro y conversa por turnos, un objeto JSON por
línea.  En cada turno cuenta lo que siente el cuerpo y recibe las órdenes de los motores, que aplica en el
siguiente.  Aquí está el lado que contesta:

    with Enlace() as enlace, Simulador('…/experimento.toml', enlace, segundos=60) as sim:
        for turno in enlace.turnos():
            enlace.responder(ordenes(turno.obs))
        print(sim.resumen())

`cerebro.interfaz` ya sabe contestar a un simulador (python -m cerebro.interfaz).  Este enlace es para lo que
va en medio de los dos: el maestro, los exámenes y las pruebas sin cerebro.
"""
import functools
import json
import os
import re
import socket
import subprocess
import threading
import time
from typing import NamedTuple

from cerebro.interfaz.protocolo import a_json

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# dónde está el simulador: la variable de entorno SIMULADOR, o la carpeta «personal», junto a la de este proyecto
CARPETA = os.environ.get('SIMULADOR') or os.path.join(os.path.dirname(RAIZ), 'personal', 'trainig-physics-simulator')


class Turno(NamedTuple):
    obs: dict            # lo que siente el cuerpo
    dt_ms: int           # lo que dura el turno
    empieza: bool        # el cuerpo acaba de volver al principio: es el primer turno de un intento
    numero: int          # cuántos turnos van, desde 0


class Enlace:
    """Escucha en un puerto (0: uno libre) y conversa con el simulador que se conecte."""

    def __init__(self, puerto=0, host='127.0.0.1', espera_s=120.0):
        self.sock, self.espera_s = socket.create_server((host, int(puerto))), espera_s
        self.sock.settimeout(0.5)
        self.host, self.puerto = self.sock.getsockname()[:2]
        self.f = None
        self._debe = False                   # el simulador espera respuesta
        self.numero = 0

    @property
    def direccion(self):
        return f'{self.host}:{self.puerto}'

    def _enviar(self, msg):
        self.f.write(json.dumps(msg, ensure_ascii=False, separators=(',', ':'), default=a_json).encode('utf-8') + b'\n')
        self.f.flush()

    def _espera(self, vendra):
        """La conexión del simulador, o None si ya no va a venir.  Se mira cada poco, y así se puede parar con Ctrl+C."""
        fin = time.monotonic() + self.espera_s
        while vendra is None or vendra():
            try:
                return self.sock.accept()[0]
            except TimeoutError:
                if time.monotonic() > fin:
                    raise TimeoutError(f'nadie se ha conectado a {self.direccion} en {self.espera_s:.0f} segundos') from None
        return None

    def turnos(self, manifiesto=None, guardar=None, vendra=None):
        """Los turnos de una sesión, hasta que el simulador se despida.  Hay que `responder` a cada uno.

        manifiesto   lo que se cuenta de este cerebro al conectarse
        guardar      función(nombre) a la que se llama cuando el simulador guarda un estado
        vendra       función que dice si todavía puede conectarse alguien"""
        con = self._espera(vendra)
        if con is None:
            return
        con.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        con.settimeout(None)
        self.f = con.makefile('rwb')
        try:
            while linea := self.f.readline():
                msg = json.loads(linea)
                tipo = msg.get('tipo')
                if tipo == 'paso':
                    self._debe = True
                    yield Turno(msg.get('obs') or {}, msg['dt_ms'], bool(msg.get('empieza')), self.numero)
                    if self._debe:
                        raise RuntimeError('falta responder a un turno antes de pedir el siguiente')
                    self.numero += 1
                elif tipo == 'hola':
                    self._enviar(dict(manifiesto or {}, tipo='manifiesto', interfaz='cerebro', version=1))
                elif tipo == 'guardar':
                    if guardar is not None:
                        guardar(msg.get('nombre'))
                    self._enviar(dict(tipo='ok'))
                elif tipo == 'adios':
                    self._enviar(dict(tipo='ok'))
                    return
                else:
                    self._enviar(dict(tipo='error', mensaje=f'tipo de mensaje desconocido: {tipo!r}'))
        except ConnectionError:
            return                                       # el simulador se cerró sin despedirse
        finally:
            self.f = None
            con.close()

    def responder(self, accion):
        self._enviar(dict(accion, tipo='accion'))
        self._debe = False

    def cerrar(self):
        self.sock.close()

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.cerrar()


def ejecutable():
    """El simulador sin ventana, ya compilado."""
    nombre = 'simulador-cli.exe' if os.name == 'nt' else 'simulador-cli'
    ruta = os.path.join(CARPETA, 'target', 'release', nombre)
    if not os.path.exists(ruta):
        raise FileNotFoundError(f'no está {ruta}: compila el simulador con «cargo build --release» en su carpeta, o di '
                                'dónde está con la variable de entorno SIMULADOR')
    return ruta


@functools.lru_cache(maxsize=None)
def _admite(opcion):
    """¿Conoce esta opción el simulador compilado?  Uno de antes puede que no."""
    ayuda = subprocess.run([ejecutable(), '--ayuda'], cwd=CARPETA, stdin=subprocess.DEVNULL, capture_output=True, encoding='utf-8', errors='replace')
    return f'--{opcion} ' in ayuda.stdout


class Simulador:
    """El simulador sin ventana, en marcha con un experimento y conectado a un `Enlace`.

    experimento   ruta de un archivo, relativa a la carpeta del simulador, o «autor/modulo:pieza»
    en_vivo       nombre con el que se puede mirar desde el panel mientras dura.  Mirarla no la cambia
    opciones      las de simulador-cli: segundos, ticks, intentos, semilla, guardar"""

    def __init__(self, experimento, enlace=None, en_vivo=None, **opciones):
        orden = [ejecutable(), str(experimento)]
        if enlace is not None:
            orden += ['--direccion', enlace.direccion]
        if en_vivo and _admite('en-vivo'):
            opciones['en-vivo'] = re.sub(r'[^\w-]', '-', en_vivo)
        for k, v in opciones.items():
            if v is True:
                orden.append(f'--{k}')
            elif v is not None and v is not False:
                orden += [f'--{k}', str(v)]
        self.lineas = []
        self.proceso = subprocess.Popen(orden, cwd=CARPETA, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT, encoding='utf-8', errors='replace')
        self._lector = threading.Thread(target=self._leer, daemon=True)
        self._lector.start()

    def _leer(self):
        for linea in self.proceso.stdout:
            self.lineas.append(linea.rstrip())

    def esperar(self, espera_s=60.0):
        """Lo que escribió, cuando termina.  Falla si terminó mal."""
        codigo = self.proceso.wait(espera_s)
        self._lector.join(5.0)
        texto = '\n'.join(self.lineas)
        if codigo:
            raise RuntimeError(f'el simulador terminó mal ({codigo}):\n{texto}')
        return texto

    def resumen(self, espera_s=60.0):
        """{intentos, logrados, medidas: {nombre: valor}, texto}: lo que midió el simulador al terminar."""
        texto = self.esperar(espera_s)
        d = dict(texto=texto, medidas={})
        if m := re.search(r'intentos: (\d+) terminados, (\d+) logrados(?!.*intentos: )', texto, re.S):
            d['intentos'], d['logrados'] = int(m[1]), int(m[2])
        for m in re.finditer(r'^([^:\n]+): (-?\d+\.\d+) (\S+)$', texto, re.M):
            d['medidas'][m[1]] = float(m[2])
        return d

    def __enter__(self):
        return self

    def __exit__(self, *a):
        if self.proceso.poll() is None:
            try:
                self.proceso.wait(10.0)
            except subprocess.TimeoutExpired:
                self.proceso.kill()
                self.proceso.wait()
