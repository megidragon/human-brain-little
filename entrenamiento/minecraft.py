# -*- coding: utf-8 -*-
"""
El maestro en Minecraft: el piloto automático del entrenamiento por imitación mueve un bot del servidor, sin red
neuronal, para ver cómo salen sus patrones de movimiento en el cuerpo del mod.

    python -m entrenamiento.minecraft --puerto 8779

Lo arranca el mod como si fuera un cerebro, con un bot así en minecraft-server/config/cerebro.json:

    {"nombre": "Maestro", "programa": "entrenamiento.minecraft", "criar": false, "puerto": 8779, ...}

`programa` es el módulo que el mod arranca con python -m, con las mismas opciones que cerebro.interfaz (aquí solo
cuentan --host, --puerto y --semilla).  Con `criar` en false, ni el cuidador ni la Madre se ocupan de él.  Habla el
protocolo de cerebro/interfaz/protocolo.py y no tiene nada que guardar.

El maestro solo sabe lo que siente el bot, nada del mapa:
- la postura (de pie, sentado, tumbado), por el sentido de la postura;
- si lleva algo en una mano, por el tacto de la mano que sostiene algo;
- si se ha sentado en algo blando como una cama, por el tacto del asiento (la lana roba poco calor: efusividad baja);
- lo que llega a los labios, por la boca;
- cuánto ha girado, por el vestíbulo (con la cabeza quieta, la velocidad angular de la cabeza es la del cuerpo).
Para su registro (logs/cerebro-Maestro.log en el servidor) apunta además cuánto gira en cada media vuelta y cuánto
avanza la cabeza en cada tramo andado.  Lo segundo sale del vestíbulo del mod, que calcula la aceleración por doble
diferencia de la posición de la cabeza: sumándola dos veces (con la cabeza al frente) vuelve el desplazamiento.  Es una
medida para comprobar el cuerpo, no algo que haga un oído interno.

Así que su rutina va a ciegas, en bucle:
1. si está tumbado o sentado, se levanta;
2. mira alrededor: a la izquierda, a la derecha, arriba y al suelo de delante;
3. si lleva algo en una mano, se lo lleva a la boca; si es comida, entra y se traga sola 0,6 s después (como con la
   deglución refleja de la interfaz);
4. anda unos pasos, da media vuelta, vuelve y da otra media vuelta (así no se aleja);
5. se sienta a descansar; si está en una cama, antes se tumba un rato; y se levanta.

Los movimientos son los de maestro.py, con los objetivos suavizados como en el entrenamiento (100 ms).  El mod pone los
ángulos tal cual y aplica sus reglas de la marcha y de la postura.  Lo que el maestro no guía vuelve poco a poco a su
punto neutro, y los ojos van abiertos (el maestro no los guía).
"""
import argparse
import json
import math
import socket
import sys

import numpy as np

from .cinematica import DE_PIE, DEDOS_MANO, DER, IZQ, LADOS, POSTURAS, SEGMENTOS, SENTADO, TUMBADO, Cinematica
from .maestro import DEDOS_CERRADOS, X_PASO, Maestro
from .mundo import G, G_MC, TIC_S

DT_MS = 50                                   # un tic de Minecraft: los patrones del maestro van con este tic
K_GUIA = 1.0 - math.exp(-DT_MS / 100.0)      # suavizado de los objetivos del maestro (como en sesion.py)
T_ORAL_MS = 600.0                            # la deglución refleja de la interfaz (efectores.Boca)
BOCA_REPOSO = 0.15                           # la mandíbula sin guiar (la del mod sin acción)
EFUSIVIDAD_BLANDA = 40.0                     # el asiento en la lana de una cama da 0,3·60; la hierba, 0,3·500
NOMBRES = [[f'{s}_{lado}' for s in SEGMENTOS] for lado in LADOS]
MAX_LINEA = 64 * 1024 * 1024                 # como protocolo.py
# a dónde mira al mirar alrededor: (nombre, a la izquierda, delante, arriba) en metros desde los ojos
MIRADAS = (('a la izquierda', 3.0, 2.0, 0.0), ('a la derecha', -3.0, 2.0, 0.0), ('arriba', 0.0, 3.0, 2.5),
           ('al suelo', 0.0, 1.5, -1.5))


class Sentidos:
    """Lo que el maestro necesita saber del cuerpo (lo que en el entrenamiento le da mundo.Mundo), sacado de lo que
    siente el bot.  Las posiciones van en el marco del cuerpo: los pies en el origen, la vista hacia +z y la izquierda
    hacia +x (yaw 0)."""

    def __init__(self):
        self.cin = Cinematica()
        self.cin.calcular()
        self.postura = DE_PIE
        self.mano = [None, None]               # True en la mano que sostiene algo
        self.en_boca = None                    # el bocado que tiene en la boca
        self.blando = False                    # sentado o tumbado en algo blando, como la lana de una cama
        self.girado = 0.0                      # grados girados a la derecha (por el vestíbulo)
        self.v_adelante = 0.0                  # velocidad de la cabeza hacia delante (m/s), por el vestíbulo
        self.avance = 0.0                      # lo que ha avanzado la cabeza hacia delante (m), por el vestíbulo
        self.bocados = 0
        self.tics = 0
        self.notas = []                        # lo que el piloto apunta en el registro
        self.yaw = 0.0
        self.pos = np.zeros(3)

    def en_mundo(self, v):
        return np.asarray(v, np.float64)

    def sentir(self, obs):
        """Lee la observación del mod; devuelve lo que hay en los labios (o None)."""
        tipo = (obs.get('postura') or {}).get('tipo')     # en el agua no llega: se queda la de antes
        if tipo in POSTURAS:
            p = POSTURAS.index(tipo)
            if p != self.postura:
                self.cin.reiniciar_marcha()
            self.postura = self.cin.postura = p
        mano, blando = [None, None], False
        for c in obs.get('tacto') or ():
            # la mano que sostiene un objeto: el contacto (u 0,6, radio 0,4, presión 0,3) de Bot.tocar
            if c.get('parte') == 'mano' and c.get('lado') in LADOS and abs(c.get('u', 0.0) - 0.6) < 0.02 \
                    and abs(c.get('radio', 0.0) - 0.4) < 0.02 and c.get('presion', 1.0) < 0.4:
                mano[LADOS.index(c['lado'])] = True
            if c.get('parte') in ('pierna', 'tronco') and c.get('efusividad', 1e9) < EFUSIVIDAD_BLANDA:
                blando = True
        self.mano = mano
        self.blando = blando and self.postura != DE_PIE
        vest = obs.get('cabeza') or {}
        if vest.get('giro'):
            self.girado -= math.degrees(float(vest['giro'][0])) * TIC_S      # la guiñada viene + a la izquierda
        if vest.get('aceleracion'):
            # Bot.vestibulo: 20·Δvelocidad·G/G_MC + G·(arriba en el eje de la cabeza); hacia delante, sin la gravedad
            dv = (float(vest['aceleracion'][0]) - G * float(self.cin.cab_adelante[1])) * (G_MC / G) * TIC_S
            self.v_adelante += dv
            self.avance += self.v_adelante * TIC_S
        self.tics += 1
        return (obs.get('boca') or {}).get('alimento')


# ====================================================================== la rutina
def mirar_alrededor(mae, s, rng):
    for nombre, izq, delante, arriba in MIRADAS:
        mae.mirada = lambda iz=izq, de=delante, ar=arriba: s.cin.ojos + np.array([iz, ar, de])
        yield from mae.quieto(float(rng.uniform(1.2, 2.0)), f'mirar {nombre}')
    mae.mirada = None
    yield from mae.quieto(0.6, 'mirar al frente')


def comer(mae, s, l, bocados=3):
    """Se lleva a la boca lo que tenga en la mano l, hasta `bocados` veces; si no entra nada, no es comida."""
    for _ in range(bocados):
        if s.mano[l] is None or s.postura == TUMBADO:
            return
        antes = s.bocados
        for g in mae.quieto(0.3, 'agarrar'):
            g.q[l, DEDOS_MANO] = DEDOS_CERRADOS
            yield g
        yield from mae.a_la_boca(l)
        if s.bocados == antes:
            yield from mae.quieto(0.5, 'no se come')
            return
        yield from mae.quieto(1.0, 'masticar')


def andar(mae, s, segundos):
    """Anda hacia delante unos segundos (a ciegas: si topa con algo, se queda empujando) y junta los pies."""
    if s.postura != DE_PIE:
        return
    mae.fase = 0.25                            # se arranca con un pie bajo la cadera y el otro en el aire (andar_a)
    s.v_adelante, a0, t0 = 0.0, s.avance, s.tics     # parte de parado
    for _ in range(int(round(segundos / TIC_S))):
        if s.postura != DE_PIE:
            break
        g = mae.guia('andar')
        mae.piernas_andar(g, 0.0, X_PASO)
        yield g
    yield from mae.juntar_pies()
    s.notas.append(f'avanzó {s.avance - a0:.2f} m en {(s.tics - t0) * TIC_S:.1f} s (por el vestíbulo)')


def girar(mae, s, grados):
    """Gira en el sitio `grados` (+ a la derecha), contados por el vestíbulo; como mucho 3 veces lo que tardaría."""
    if s.postura != DE_PIE:
        return
    sentido = 1 if grados > 0 else -1
    inicio, t0, limite, t = s.girado, s.tics, (3.0 * abs(grados) / 32.0 + 3.0) / TIC_S, [0]

    def seguir():
        t[0] += 1
        return sentido * (s.girado - inicio) < abs(grados) - 8.0 and t[0] < limite and s.postura == DE_PIE

    yield from mae.girar(sentido, seguir, 'media vuelta')
    s.notas.append(f"giró {sentido * (s.girado - inicio):.0f}° a la {'derecha' if sentido > 0 else 'izquierda'} en "
                   f"{(s.tics - t0) * TIC_S:.1f} s (por el vestíbulo)")


def descansar(mae, s, rng):
    yield from mae.quieto(1.0, 'de pie')
    yield from mae.sentarse()
    if s.postura != SENTADO:
        return
    if s.blando:                               # en una cama: se tumba un rato (en el suelo no se puede)
        yield from mae.tumbarse()
        if s.postura == TUMBADO:
            yield from mae.reposo(float(rng.uniform(15.0, 25.0)), 'tumbado')
            yield from mae.incorporarse()
    yield from mae.reposo(float(rng.uniform(6.0, 10.0)), 'descansar')
    yield from mae.levantarse()


def rutina(mae, s, rng):
    """La rutina a ciegas del maestro, en bucle (ver el principio del módulo)."""
    yield from mae.quieto(1.0, 'despertar')
    mae.medir_pies()
    while True:
        if s.postura == TUMBADO:
            yield from mae.incorporarse()
        if s.postura == SENTADO:
            yield from mae.levantarse()
        if s.postura != DE_PIE:
            yield from mae.reposo(2.0, 'no puede levantarse')
            continue
        yield from mae.juntar_pies('ponerse derecho')
        yield from mirar_alrededor(mae, s, rng)
        for l in (DER, IZQ):
            yield from comer(mae, s, l)
        segundos = float(rng.uniform(3.0, 5.0))
        sentido = 1 if rng.random() < 0.5 else -1
        for _ in range(2):
            yield from andar(mae, s, segundos)
            yield from girar(mae, s, 180.0 * sentido)
        yield from descansar(mae, s, rng)


# ====================================================================== el bot
class Piloto:
    """El maestro moviendo un bot: un tic por cada «paso» del mod."""

    def __init__(self, semilla=1, verbose=True):
        self.rng = np.random.default_rng(semilla)
        self.verbose = verbose
        self.s = Sentidos()
        self.mae = Maestro(self.s, self.rng)
        self.guion = rutina(self.mae, self.s, self.rng)
        self.q = np.zeros((2, 10))
        self.cab = np.zeros(3)
        self.apertura = BOCA_REPOSO
        self.en_boca_ms = 0.0
        self.pasos = 0
        self.fase = ''

    def _di(self, texto):
        if self.verbose:
            print(f'{self.pasos * TIC_S:9.1f} s  {texto}', flush=True)

    def paso(self, obs):
        s = self.s
        alimento = s.sentir(obs)
        g = next(self.guion)
        for nota in s.notas:
            self._di(nota)
        s.notas.clear()
        if g.fase != self.fase:
            self.fase = g.fase
            self._di(f'{g.fase} ({POSTURAS[s.postura]})')
        self.q += K_GUIA * (np.where(np.isnan(g.q), 0.0, g.q) - self.q)
        self.cab += K_GUIA * (np.where(np.isnan(g.cabeza), 0.0, g.cabeza) - self.cab)
        self.apertura += K_GUIA * ((BOCA_REPOSO if math.isnan(g.boca) else g.boca) - self.apertura)
        tragado = False                        # la boca de la interfaz (Boca.paso) con la deglución refleja
        if s.en_boca is not None:
            self.en_boca_ms += DT_MS
            if self.en_boca_ms >= T_ORAL_MS:
                s.en_boca, tragado = None, True
                self._di('traga')
        elif alimento and self.apertura > 0.3:
            s.en_boca, self.en_boca_ms = alimento, 0.0
            s.bocados += 1
            self._di(f"se mete en la boca: {alimento.get('olor', 'algo')}")
        c = s.cin
        c.q[:] = np.clip(self.q, -1.0, 1.0)
        c.giro, c.cabeceo, c.ladeo = (float(np.clip(v, -1.0, 1.0)) for v in self.cab)
        c.calcular()
        self.pasos += 1
        return dict(tipo='accion', t_ms=self.pasos * DT_MS,
                    articulaciones={NOMBRES[l][k]: dict(angulo=round(float(c.q[l, k]), 4))
                                    for l in (IZQ, DER) for k in range(10)},
                    cabeza=dict(giro=round(c.giro, 4), cabeceo=round(c.cabeceo, 4), ladeo=round(c.ladeo, 4)),
                    boca=dict(mandibula=round(self.apertura, 3), con_bocado=s.en_boca is not None, tragado=tragado),
                    ojos={lado: dict(parpado=1.0) for lado in LADOS},
                    maestro=dict(fase=g.fase))

    def despachar(self, msg):
        tipo = msg.get('tipo')
        if tipo == 'paso':
            if msg.get('dt_ms') not in (None, DT_MS):
                raise ValueError(f'el maestro va con tics de {DT_MS} ms')
            return self.paso(msg.get('obs') or {})
        if tipo == 'hola':
            self._di(f"cliente: {msg.get('cliente', '(sin nombre)')}")
            return dict(tipo='manifiesto', programa='el maestro del entrenamiento por imitación (sin red)',
                        red=dict(neuronas=0, receptoras=0, efectoras=0))
        if tipo == 'configurar':
            if 'dt_ms' in msg and int(msg['dt_ms']) != DT_MS:
                raise ValueError(f'el maestro va con tics de {DT_MS} ms')
            return dict(tipo='ok')
        if tipo == 'estado':
            s = self.s
            return dict(tipo='estado', t_ms=self.pasos * DT_MS, pasos=self.pasos, cerebro=None, cuerpo=None,
                        maestro=dict(fase=self.fase, postura=POSTURAS[s.postura], bocados=s.bocados,
                                     girado=round(s.girado, 1)))
        if tipo in ('reposo', 'reanimar', 'guardar', 'adios'):
            return dict(tipo='ok')                 # sin medio interno ni nada aprendido que guardar
        raise ValueError(f'tipo de mensaje desconocido: {tipo!r}')


def _sesion(con, piloto):
    """Atiende a un mundo hasta que se va.  Devuelve True si se despidió con «adios»."""
    con.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    f = con.makefile('rwb')
    while True:
        linea = f.readline(MAX_LINEA)
        if not linea:
            return False
        try:
            msg = json.loads(linea)
            resp = piloto.despachar(msg)
        except Exception as e:                 # el mundo se equivocó: se le dice y se sigue
            msg, resp = {}, dict(tipo='error', mensaje=f'{type(e).__name__}: {e}')
        f.write(json.dumps(resp, ensure_ascii=False, separators=(',', ':')).encode('utf-8') + b'\n')
        f.flush()
        if msg.get('tipo') == 'adios':
            return True


def servir(host='127.0.0.1', puerto=8779, semilla=1, verbose=True):
    """Espera al mod y mueve su bot; cada conexión empieza la rutina de nuevo.  Termina cuando el mod se despide."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, int(puerto)))
    sock.listen(1)
    if verbose:
        print(f'maestro escuchando en {host}:{sock.getsockname()[1]} (sin red neuronal: el piloto automático '
              f'del entrenamiento por imitación)', flush=True)
    try:
        while True:
            con, origen = sock.accept()
            if verbose:
                print(f'mundo conectado desde {origen[0]}:{origen[1]}', flush=True)
            try:
                if _sesion(con, Piloto(semilla, verbose)):
                    return
            except (ConnectionError, OSError) as e:
                if verbose:
                    print(f'conexión perdida: {e}', flush=True)
            finally:
                con.close()
    finally:
        sock.close()


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(prog='python -m entrenamiento.minecraft', allow_abbrev=False,
                                description='El maestro del entrenamiento por imitación moviendo un bot de Minecraft.')
    p.add_argument('--host', default='127.0.0.1')
    p.add_argument('--puerto', type=int, default=8779)
    p.add_argument('--semilla', type=int, default=1, help='el azar de la rutina (duraciones, sentido del giro)')
    a, otras = p.parse_known_args(argv)
    if otras:
        print(f"opciones de cerebro.interfaz que el maestro no usa: {' '.join(otras)}", flush=True)
    try:
        servir(a.host, a.puerto, a.semilla)
    except KeyboardInterrupt:
        print('maestro detenido', flush=True)


if __name__ == '__main__':
    main()
