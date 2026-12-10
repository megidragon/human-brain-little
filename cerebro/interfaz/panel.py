# -*- coding: utf-8 -*-
"""
Lectura en vivo para el panel de control (minecraft-server/panel): cómo van el cerebro y su cuerpo,
por UDP y solo mientras alguien la pide.

El panel manda cada segundo una petición al puerto del cerebro: el mismo número que el del
protocolo, pero en UDP (TCP y UDP tienen cada uno sus puertos).

    {"pide": "resumen"}                     lo que hace falta para la vista general
    {"pide": "detalle"}                     además lo que ve, la tasa de cada población y las sinapsis
    {"pide": "detalle", "nombres": true}    y, en la próxima lectura, el nombre y el tamaño de cada población

Una petición vale 3 s.  Mientras haya alguna en vigor, el cerebro le contesta a quien la hizo una vez
por segundo, entre dos tics: después de mandar la acción al mundo, para no retrasarlo.  Todo sale de
lo que el cerebro ya lleva: las cuentas de espigas de cada población (la tasa es la diferencia entre
dos lecturas), los niveles químicos, el medio interno y la última imagen de la retina.  Lo único que
recorre todas las sinapsis, el peso medio de cada regla, se hace solo con el detalle pedido y cada
20 s; si tarda, con una pausa 500 veces más larga que lo que tardó, para que nunca pase del 0,2 % del
tiempo (en la red completa, unos 0,2 s cada 100 s).  Sin peticiones, el cerebro solo mira el buzón
cuatro veces por segundo: una lectura sin espera de un socket UDP.

    cerebro -> panel (un objeto JSON por datagrama)
    {"tipo": "resumen", "nombre", "t_ms", "pasos", "velocidad" (s de cerebro por s real), "s_reales",
     "neuronas", "sinapsis", "plasticidad", "aprendizaje", "animo", "quimica", "sistemas" (Hz de cada
     sistema), "cuerpo" (el medio interno), "ojos"}
    {"tipo": "detalle", "nombre", "t_ms", "pops" (Hz de cada población, en el orden de "poblaciones"),
     "vista" ({"b64", "forma", "campo", "proyeccion", "mirada"}: la luminancia que llega a la retina),
     "sentidos", "sinapsis" ({"total", "objetivo", "por_regla", "pesos"})}
    {"tipo": "poblaciones", "nombre", "nombres", "n", "sistemas" ({sistema: [índices de población]})}

Las tasas y la velocidad faltan (null) en la primera lectura tras un rato sin peticiones: hacen falta
dos lecturas seguidas.  Escucha solo en la dirección del protocolo (127.0.0.1 por omisión) y solo
contesta a peticiones de la misma máquina; lo que le llega solo elige qué lectura mandar.
"""
import base64
import json
import math
import socket
import time

import numpy as np

from .. import nucleo as nk
from ..simulador import SISTEMAS

VERSION = 1
PERIODO_S = 1.0          # una lectura por segundo
BUZON_S = 0.25           # el buzón se mira cuatro veces por segundo
CADUCA_S = 3.0           # lo que vale una petición
PESOS_CADA_S = 20.0      # el peso medio de cada regla recorre todas las sinapsis...
PESOS_PAUSA = 500.0      # ...y, si tarda, espera 500 veces lo que tardó: como mucho el 0,2 % del tiempo
MAX_DATAGRAMA = 60000
REGLAS = {nk.R_FIJA: 'fija', nk.R_STDP: 'hebbiana', nk.R_DA_D1: 'tres factores (D1)',
          nk.R_DA_D2: 'tres factores (D2)', nk.R_CEREBELO: 'cerebelosa', nk.R_INH: 'inhibitoria'}
PESOS = {'fija': 'fija', 'stdp': 'hebbiana', 'dopamina_D1': 'tres factores (D1)',
         'dopamina_D2': 'tres factores (D2)', 'cerebelo': 'cerebelosa', 'inhibitoria': 'inhibitoria'}


def limpio(x, dec=4):
    """Para JSON estricto: sin NaN ni infinitos (pasan a null), sin tipos de numpy y redondeado."""
    if isinstance(x, dict):
        return {str(k): limpio(v, dec) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [limpio(v, dec) for v in x]
    if isinstance(x, np.ndarray):
        return limpio(x.tolist(), dec)
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        x = float(x)
        return round(x, dec) if math.isfinite(x) else None
    return x


class Panel:
    """El buzón del panel de un cerebro.  `atender()` se llama entre dos tics."""

    def __init__(self, cuerpo, host='127.0.0.1', puerto=8765, nombre=None, verbose=True):
        self.cu = cuerpo
        self.nombre = nombre or f'puerto {puerto}'
        self.verbose = verbose
        self.subs = {}                  # dirección -> [nivel, caduca (reloj de pared), quiere los nombres]
        self.sock = None
        self._buzon = 0.0
        self._proximo = 0.0
        self._prev = None               # (t_ms, cuentas de espigas de cada población, reloj de pared)
        self._pesos = (None, -math.inf)
        self._cada_pesos = PESOS_CADA_S
        self._fallos = 0
        c = cuerpo.c
        self._pop_n = np.maximum(c.red.pop_n.astype(np.float64), 1.0)
        self._sistemas = [(nom, c.ids(pat)) for nom, pat in SISTEMAS]
        self._n_sistema = [float(c.red.pop_n[ids].sum()) for _, ids in self._sistemas]
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.bind((host, int(puerto)))
            s.setblocking(False)
            self.sock = s
        except OSError as e:
            self._di(f'panel: sin lectura en vivo (no se pudo abrir UDP {host}:{puerto}: {e})')

    def _di(self, texto):
        if self.verbose:
            print(texto, flush=True)

    def cerrar(self):
        if self.sock is not None:
            self.sock.close()
            self.sock = None

    # ------------------------------------------------------------------
    def atender(self):
        """Mira el buzón y, si alguien espera lectura y ya toca, se la manda.  Casi siempre vuelve enseguida."""
        if self.sock is None:
            return
        ahora = time.perf_counter()
        if ahora < self._buzon:
            return
        self._buzon = ahora + BUZON_S
        self._leer_buzon(ahora)
        if not self.subs or ahora < self._proximo:
            return
        self._proximo = ahora + PERIODO_S
        try:
            self._enviar(ahora)
            self._fallos = 0
        except Exception as e:                       # una lectura nunca puede tumbar al cerebro
            self._fallos += 1
            if self._fallos == 1:
                self._di(f'panel: no se pudo preparar la lectura ({type(e).__name__}: {e})')

    def _leer_buzon(self, ahora):
        for _ in range(64):
            try:
                datos, origen = self.sock.recvfrom(2048)
            except BlockingIOError:
                break
            except OSError:          # en Windows, el aviso de que un panel ya no escucha llega como error al leer
                continue
            if not origen[0].startswith('127.'):
                continue
            try:
                msg = json.loads(datos.decode('utf-8'))
            except ValueError:
                continue
            nivel = msg.get('pide') if isinstance(msg, dict) else None
            if nivel not in ('resumen', 'detalle'):
                continue
            antes = self.subs.get(origen)
            self.subs[origen] = [nivel, ahora + CADUCA_S, bool(msg.get('nombres')) or bool(antes and antes[2])]
        self.subs = {a: s for a, s in self.subs.items() if s[1] > ahora}

    # ------------------------------------------------------------------
    def _enviar(self, ahora):
        cu = self.cu
        c, r, m = cu.c, cu.c.red, cu.medio
        t = int(c.t)
        cuenta = r.pop_cuenta.copy()
        tasas = velocidad = sistemas = None
        p = self._prev
        if p is not None and t > p[0] and ahora - p[2] < 2.5 * PERIODO_S:
            tasas = np.maximum(cuenta - p[1], 0) / (self._pop_n * ((t - p[0]) / 1000.0))
            velocidad = (t - p[0]) / 1000.0 / max(ahora - p[2], 1e-6)
            espigas = tasas * self._pop_n
            sistemas = {nom: float(espigas[ids].sum()) / max(n, 1.0)
                        for (nom, ids), n in zip(self._sistemas, self._n_sistema)}
        self._prev = (t, cuenta, ahora)
        base = dict(v=VERSION, nombre=self.nombre, t_ms=t, pasos=int(cu.pasos))
        ojos = {lado: dict(azimut=e['azimut'], elevacion=e['elevacion'], parpado=e['parpado'],
                           pupila=m.pupila[lado] if m is not None else None)
                for lado, e in cu.ojos.estado.items()}
        resumen = self._datagrama(dict(
            base, tipo='resumen', velocidad=velocidad, s_reales=c.t_pared, neuronas=int(r.N),
            sinapsis=int(r.pr_nsin.sum()), plasticidad=float(c.q.plast), aprendizaje=bool(c.aprendizaje),
            animo=cu.animo.leer(), quimica=c.q.niveles(), sistemas=sistemas,
            cuerpo=m.estado() if m is not None else None, ojos=ojos))
        detalle = poblaciones = None
        if any(s[0] == 'detalle' for s in self.subs.values()):
            if ahora - self._pesos[1] >= self._cada_pesos:
                t0 = time.perf_counter()
                self._pesos = (c.pesos(), ahora)
                self._cada_pesos = max(PESOS_CADA_S, PESOS_PAUSA * (time.perf_counter() - t0))
            por_regla = np.bincount(r.pr_regla, weights=r.pr_nsin, minlength=len(REGLAS))
            detalle = self._datagrama(dict(
                base, tipo='detalle', pops=None if tasas is None else np.round(tasas, 3), vista=self._vista(),
                sentidos=cu.resumen,
                sinapsis=dict(total=int(r.pr_nsin.sum()), objetivo=int(r.pr_obj.sum()),
                              por_regla={REGLAS[k]: int(v) for k, v in enumerate(por_regla) if k in REGLAS},
                              pesos={PESOS.get(k, k): v for k, v in (self._pesos[0] or {}).items()})))
        for origen, sub in self.subs.items():
            if sub[0] == 'detalle' and sub[2]:
                if poblaciones is None:
                    poblaciones = self._datagrama(dict(base, tipo='poblaciones', nombres=list(r.nombres), n=r.pop_n,
                                                       sistemas={nom: ids for nom, ids in self._sistemas}))
                self._mandar(poblaciones, origen)
                sub[2] = False
            self._mandar(resumen, origen)
            if sub[0] == 'detalle':
                self._mandar(detalle, origen)

    def _vista(self):
        """La última imagen que llegó a la retina (la que el mundo manda con la observación)."""
        v = getattr(self.cu, 'vista_obs', None)
        img = None if not v else v.get('imagen', v.get('I'))
        if img is None:
            return None
        a = np.asarray(img)
        if a.ndim == 3:
            a = a.mean(axis=2)
        if a.dtype != np.uint8:
            escala = 255.0 if a.size and float(a.max()) <= 1.0 else 1.0
            a = np.clip(a * escala, 0, 255).astype(np.uint8)
        return dict(forma=list(a.shape), b64=base64.b64encode(np.ascontiguousarray(a).tobytes()).decode('ascii'),
                    campo=v.get('campo'), proyeccion=v.get('proyeccion', 'perspectiva'),
                    mirada=v.get('mirada', 'recorte'))

    def _datagrama(self, msg):
        datos = json.dumps(limpio(msg), ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode('utf-8')
        if len(datos) > MAX_DATAGRAMA and msg.get('tipo') == 'detalle':
            for quitar in ('vista', 'pops'):          # mejor una lectura incompleta que ninguna
                msg[quitar] = None
                datos = json.dumps(limpio(msg), ensure_ascii=False, separators=(',', ':')).encode('utf-8')
                if len(datos) <= MAX_DATAGRAMA:
                    break
        return datos if len(datos) <= MAX_DATAGRAMA else None

    def _mandar(self, datos, origen):
        if datos is None:
            return
        try:
            self.sock.sendto(datos, origen)
        except OSError:
            pass
