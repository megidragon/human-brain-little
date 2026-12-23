# -*- coding: utf-8 -*-
"""
Capa 3: el PROTOCOLO, para que el mundo sea otro programa.

El cerebro y su cuerpo son el SERVIDOR; el mundo (un simulador de físicas, un
juego, un robot) es el cliente y puede estar escrito en cualquier lenguaje.
Transporte: TCP.  Mensajes: un objeto JSON por línea (UTF-8, terminado en \\n).
Es petición-respuesta estricta: el mundo envía una línea y espera una línea.

    mundo -> cerebro                                  cerebro -> mundo
    ------------------------------------------------  ----------------------------------------
    {"tipo": "hola", "cliente": "..."}                {"tipo": "manifiesto", ...}
    {"tipo": "paso", "dt_ms": 20, "obs": {...}}       {"tipo": "accion", ...}
    {"tipo": "configurar", "dt_ms": 50, ...}          {"tipo": "ok"}
    {"tipo": "estado"}                                {"tipo": "estado", "cerebro": ..., "cuerpo": ...}
    {"tipo": "reposo"}                                {"tipo": "ok"}
    {"tipo": "reanimar"}                              {"tipo": "ok"}   (el medio interno vuelve a su estado inicial)
    {"tipo": "guardar", "nombre": "sesion1"}          {"tipo": "ok", "carpeta": "..."}
    {"tipo": "adios"}                                 {"tipo": "ok"}
    (cualquier petición mal formada)                  {"tipo": "error", "mensaje": "..."}

`obs` y la acción son las de `Cuerpo.paso` (sus campos van en el manifiesto).
Las matrices (imágenes, ondas de sonido) pueden ir como listas JSON o, más
compacto, como {"b64": "<bytes en base64>", "forma": [alto, ancho], "tipo": "u8"}
con tipo u8 (0-255), f4 (float32) o f8 (float64), en orden de filas y little-endian.

El reloj es el de la red: cada «paso» hace vivir al cerebro `dt_ms` y el mundo
avanza lo mismo.  Con `tiempo_real` el servidor además espera lo necesario para
no ir más deprisa que el reloj de pared (solo tiene sentido en redes que
simulan más rápido que el tiempo real).

Seguridad: escucha solo en 127.0.0.1 salvo que se pida otra cosa; no ejecuta
nada que llegue por la red; «guardar» escribe solo dentro de la carpeta que se
le dio al arrancar, en un subdirectorio de nombre alfanumérico.

En el mismo número de puerto, pero en UDP, el cerebro atiende además al panel de
control (panel.py): una lectura en vivo por segundo mientras el panel la pide,
preparada entre dos tics y después de contestar al mundo.
"""
import base64
import json
import os
import re
import socket
import time

import numpy as np

TIPOS = {'u8': np.uint8, 'f4': '<f4', 'f8': '<f8'}
MAX_LINEA = 64 * 1024 * 1024


def empaquetar(a):
    """Matriz numpy -> objeto JSON compacto."""
    a = np.asarray(a)
    if a.dtype == np.uint8:
        tipo = 'u8'
    elif a.dtype == np.float64:
        tipo = 'f8'
    else:
        tipo, a = 'f4', a.astype('<f4')
    return dict(b64=base64.b64encode(np.ascontiguousarray(a).tobytes()).decode('ascii'), forma=list(a.shape), tipo=tipo)


def a_json(x):
    """Prepara una observación para viajar: las matrices numpy se empaquetan."""
    if isinstance(x, np.ndarray):
        return empaquetar(x) if x.size > 16 else x.tolist()
    if isinstance(x, dict):
        return {k: a_json(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [a_json(v) for v in x]
    if isinstance(x, np.generic):
        return x.item()
    return x


def de_json(x):
    """Lo contrario: los objetos {'b64', 'forma', 'tipo'} vuelven a ser matrices."""
    if isinstance(x, dict):
        if 'b64' in x and 'forma' in x:
            a = np.frombuffer(base64.b64decode(x['b64']), dtype=TIPOS[x.get('tipo', 'u8')])
            return a.reshape(x['forma'])
        return {k: de_json(v) for k, v in x.items()}
    if isinstance(x, list):
        return [de_json(v) for v in x]
    return x


class Servidor:
    """Sirve un `Cuerpo` por TCP.  Atiende a un mundo cada vez; cuando se desconecta,
    el cerebro conserva lo aprendido y espera al siguiente."""

    def __init__(self, cuerpo, host='127.0.0.1', puerto=8765, carpeta=None, tiempo_real=False, guardar_cada_s=0.0,
                 verbose=True, panel=True):
        self.cuerpo = cuerpo
        self.host, self.puerto = host, int(puerto)
        self.carpeta = carpeta
        self.tiempo_real = tiempo_real
        self.guardar_cada_ms = float(guardar_cada_s) * 1000.0
        self.verbose = verbose
        self._ultimo_guardado = cuerpo.c.t
        self._seguir = True
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((self.host, self.puerto))
        self.puerto = self.sock.getsockname()[1]
        self.sock.listen(1)
        self.panel = None
        if panel:
            from .panel import Panel
            nombre = os.path.basename(os.path.normpath(carpeta)) if carpeta else None
            self.panel = Panel(cuerpo, self.host, self.puerto, nombre, verbose)

    def _di(self, *a):
        if self.verbose:
            print(*a, flush=True)

    # ------------------------------------------------------------------
    def atender(self, sesiones=None):
        """Bucle principal.  `sesiones`: número de mundos que atender antes de volver (None = sin fin)."""
        self._di(f'cerebro escuchando en {self.host}:{self.puerto}')
        n = 0
        while self._seguir and (sesiones is None or n < sesiones):
            con, origen = self.sock.accept()
            n += 1
            self._di(f'mundo conectado desde {origen[0]}:{origen[1]}')
            try:
                self._sesion(con)
            except (ConnectionError, OSError) as e:
                self._di(f'conexión perdida: {e}')
            finally:
                con.close()
                self.cuerpo.N.reposo()
                self._di('mundo desconectado; el cerebro conserva su estado')
        self.sock.close()
        if self.panel is not None:
            self.panel.cerrar()

    def _sesion(self, con):
        con.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        f = con.makefile('rwb')
        t_pared, t_red = time.perf_counter(), self.cuerpo.c.t
        while True:
            linea = f.readline(MAX_LINEA)
            if not linea:
                return
            try:
                msg = json.loads(linea)
                resp = self._despachar(msg)
            except Exception as e:                       # el mundo se equivocó: se le dice y se sigue
                msg, resp = {}, dict(tipo='error', mensaje=f'{type(e).__name__}: {e}')
            f.write(json.dumps(resp, ensure_ascii=False, separators=(',', ':')).encode('utf-8') + b'\n')
            f.flush()
            if self.panel is not None:                   # ya contestado: el mundo no espera por esto
                self.panel.atender()
            if msg.get('tipo') == 'adios':
                return
            if msg.get('tipo') == 'paso':
                if self.tiempo_real:
                    falta = (self.cuerpo.c.t - t_red) * 1e-3 - (time.perf_counter() - t_pared)
                    if falta > 0:
                        time.sleep(falta)
                if self.guardar_cada_ms and self.carpeta and self.cuerpo.c.t - self._ultimo_guardado >= self.guardar_cada_ms:
                    try:
                        self._guardar('automatico')
                    except OSError as e:                 # disco lleno, un archivo cogido: queda el guardado anterior
                        self._ultimo_guardado = self.cuerpo.c.t
                        self._di(f'no se pudo guardar ({type(e).__name__}: {e}); se sigue y se prueba en el siguiente')

    def _guardar(self, nombre):
        if not self.carpeta:
            raise ValueError('el servidor se arrancó sin carpeta para guardar')
        if not re.fullmatch(r'[A-Za-z0-9_\-]{1,64}', nombre or ''):
            raise ValueError('nombre no válido: solo letras, cifras, _ y - (hasta 64)')
        destino = os.path.join(self.carpeta, nombre)
        self.cuerpo.guardar(destino)
        self._ultimo_guardado = self.cuerpo.c.t
        self._di(f'estado guardado en {destino} (t = {self.cuerpo.c.t / 1000:.1f} s)')
        return destino

    def _despachar(self, msg):
        tipo = msg.get('tipo')
        cu = self.cuerpo
        if tipo == 'paso':
            a = cu.paso(de_json(msg.get('obs') or {}), msg.get('dt_ms'))
            a['tipo'] = 'accion'
            return a
        if tipo == 'hola':
            self._di(f"  cliente: {msg.get('cliente', '(sin nombre)')}")
            m = cu.manifiesto()
            m['tipo'] = 'manifiesto'
            return m
        if tipo == 'configurar':
            if 'dt_ms' in msg:
                dt = int(msg['dt_ms'])
                if dt < 10 or dt % 10:
                    raise ValueError('dt_ms tiene que ser un múltiplo de 10')
                cu.dt_ms = dt
            if 'detalle' in msg:
                cu.detalle = msg['detalle']
            if 'tiempo_real' in msg:
                self.tiempo_real = bool(msg['tiempo_real'])
            clases = len(cu.olfato.haz['I'].orden)
            for k, v in (msg.get('olores') or {}).items():
                v = np.asarray(v, np.float64)
                if v.shape != (clases,):
                    raise ValueError(f'la firma de un olor son {clases} afinidades')
                cu.olfato.tabla[k] = v
            for k, v in (msg.get('sabores') or {}).items():
                if not isinstance(v, dict) or any(q not in cu.gusto.haz['I'].orden for q in v):
                    raise ValueError('el perfil de un sabor es {cualidad: peso}')
                cu.gusto.tabla[k] = v
            return dict(tipo='ok')
        if tipo == 'estado':
            c = cu.c
            return dict(tipo='estado', t_ms=int(c.t), pasos=cu.pasos,
                        cerebro=dict(tasas_hz={k: round(v, 3) for k, v in c.tasas_recientes().items()},
                                     quimica={k: round(v, 3) for k, v in c.q.niveles().items()},
                                     sinapsis=int(c.sinapsis()['total']), aprendizaje=bool(c.aprendizaje),
                                     s_reales=round(c.t_pared, 1)),
                        cuerpo=cu.medio.estado() if cu.medio is not None else None)
        if tipo == 'reposo':
            cu.N.reposo()
            return dict(tipo='ok')
        if tipo == 'reanimar':
            if cu.medio is None:
                raise ValueError('este cuerpo no tiene medio interno')
            cu.medio.reanimar()
            return dict(tipo='ok')
        if tipo == 'guardar':
            return dict(tipo='ok', carpeta=self._guardar(msg.get('nombre', 'sesion')))
        if tipo == 'adios':
            return dict(tipo='ok')
        raise ValueError(f'tipo de mensaje desconocido: {tipo!r}')


class Cliente:
    """Cliente de referencia en Python: lo que tiene que hacer un mundo en cualquier lenguaje."""

    def __init__(self, host='127.0.0.1', puerto=8765, nombre='mundo', espera_s=600.0):
        self.sock = socket.create_connection((host, int(puerto)), timeout=espera_s)
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.f = self.sock.makefile('rwb')
        self.manifiesto = self.pedir(dict(tipo='hola', cliente=nombre))

    def pedir(self, msg):
        self.f.write(json.dumps(a_json(msg), ensure_ascii=False, separators=(',', ':')).encode('utf-8') + b'\n')
        self.f.flush()
        linea = self.f.readline()
        if not linea:
            raise ConnectionError('el cerebro cerró la conexión')
        r = json.loads(linea)
        if r.get('tipo') == 'error':
            raise RuntimeError(r.get('mensaje'))
        return r

    def paso(self, obs=None, dt_ms=None):
        msg = dict(tipo='paso', obs=obs or {})
        if dt_ms:
            msg['dt_ms'] = int(dt_ms)
        return self.pedir(msg)

    def configurar(self, **kw):
        return self.pedir(dict(tipo='configurar', **kw))

    def estado(self):
        return self.pedir(dict(tipo='estado'))

    def reposo(self):
        return self.pedir(dict(tipo='reposo'))

    def reanimar(self):
        return self.pedir(dict(tipo='reanimar'))

    def guardar(self, nombre='sesion'):
        return self.pedir(dict(tipo='guardar', nombre=nombre))

    def cerrar(self):
        try:
            self.pedir(dict(tipo='adios'))
        finally:
            self.f.close()
            self.sock.close()

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.cerrar()
