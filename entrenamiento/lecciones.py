# -*- coding: utf-8 -*-
"""
Las lecciones del entrenamiento por imitación, de la más fácil a la más difícil (y, al final, las de mover cosas).

Cada lección:
- prepara el mundo (dónde está el cuerpo, la comida y la hora);
- da el guion del maestro;
- dice qué canales cuentan para el premio (lo que se aprende en ella);
- mide cómo le va al cuerpo.
El maestro guía también lo demás que haga falta (las piernas de pie mientras come, por ejemplo),
pero el premio solo mira lo que se aprende.
"""
import math

import numpy as np

from .cinematica import CADERA, CODO, DEDOS_MANO, DER, HOMBRO, MUNECA, RODILLA, SENTADO, TOBILLO, TRONCO, TUMBADO
from .maestro import BRAZO_REPOSO, DEDOS_ABIERTOS, DEDOS_CERRADOS, DEDOS_SOLTAR, Maestro, acota, alcance
from .mundo import ALTO_MANO, COMIDAS, LADOS_I, TIC_S, angulo, yaw_hacia

PIERNAS = [(l, s) for l in LADOS_I for s in (CADERA, RODILLA, TOBILLO)]
BRAZO_D = [(DER, s) for s in (HOMBRO, CODO, MUNECA, DEDOS_MANO)]
TRONCO_AMBOS = [(l, TRONCO) for l in LADOS_I]
TODO = [(l, s) for l in LADOS_I for s in range(10)]


class Relevantes:
    """Los canales que cuentan para el premio: articulaciones (lado, segmento), cabeza (giro, cabeceo, ladeo) y boca."""

    def __init__(self, articulaciones=(), cabeza=(), boca=False):
        self.q = np.zeros((2, 10), bool)
        for l, s in articulaciones:
            self.q[l, s] = True
        self.cabeza = np.zeros(3, bool)
        for k in cabeza:
            self.cabeza[k] = True
        self.boca = bool(boca)


def partes(relevantes):
    """Los canales de una lección repartidos en partes del cuerpo, para premiar una cada vez: de cada lado, la
    pierna (cadera y rodilla), el pie (tobillo y dedos), el brazo (hombro y codo) y la mano (muñeca y dedos); el
    tronco con el cuello; la cabeza; la boca.  Devuelve [(nombre, Relevantes)], solo las que cuentan en la lección."""
    from cerebro.genoma.salidas import SEGMENTOS
    from .cinematica import LADOS
    grupos = dict(pierna=('cadera', 'rodilla'), pie=('tobillo', 'dedos_pie'), brazo=('hombro', 'codo'),
                  mano=('muneca', 'dedos_mano'))
    out = []
    for nombre, segs in grupos.items():
        for l in LADOS_I:
            art = [(l, SEGMENTOS.index(s)) for s in segs if relevantes.q[l, SEGMENTOS.index(s)]]
            if art:
                out.append((f'{nombre}_{LADOS[l]}', Relevantes(articulaciones=art)))
    art = [(l, SEGMENTOS.index(s)) for l in LADOS_I for s in ('tronco', 'cuello') if relevantes.q[l, SEGMENTOS.index(s)]]
    if art:
        out.append(('tronco', Relevantes(articulaciones=art)))
    if relevantes.cabeza.any():
        out.append(('cabeza', Relevantes(cabeza=np.nonzero(relevantes.cabeza)[0])))
    if relevantes.boca:
        out.append(('boca', Relevantes(boca=True)))
    return out


class Leccion:
    nombre = ''
    descripcion = ''
    duracion_s = 60.0
    relevantes = Relevantes()
    clave, mejor = '', 1                    # la cifra del resultado que dice si sabe hacerlo, y si es mejor más (1) o menos (-1)
    hora = (1000, 11000)                    # de día
    presion = None                          # presión de sueño durante la lección (None: descansado; cerebro/sueno.py)

    def __init__(self, mundo, rng):
        self.m = mundo
        self.rng = rng
        self.maestro = Maestro(mundo, rng)
        self.medidas = {}

    def preparar(self):
        m = self.m
        m.objetos = []
        m.hora0 = int(self.rng.integers(*self.hora)) - m.tic
        self.maestro.mirada = None
        self.maestro.fase = 0.0
        self.medidas = dict(segundos=0.0)
        self._preparar()
        self.maestro.medir_pies()

    def inicio(self):
        """El guion entero: primero se recolocan los pies (por el aire, sin empujar) y luego la lección."""
        yield from self.maestro.juntar_pies('preparar')
        yield from self.guion()

    def _preparar(self):
        pass

    def guion(self):
        while True:
            yield from self.maestro.quieto(1.0)

    def tic(self, accion, andado):
        self.medidas['segundos'] += TIC_S
        self._tic(accion, andado)

    def _tic(self, accion, andado):
        pass

    def resultado(self):
        return dict(self.medidas)

    # ---- ayudas
    def sitio_libre(self, centro, r0, r1, intentos=200):
        m = self.m
        for _ in range(intentos):
            a = self.rng.uniform(0, 2 * math.pi)
            r = self.rng.uniform(r0, r1)
            x, z = centro[0] + r * math.cos(a), centro[2] + r * math.sin(a)
            if m.libre(x, z) and m.libre(x + 0.4, z) and m.libre(x - 0.4, z) and m.libre(x, z + 0.4) \
                    and m.libre(x, z - 0.4) and not m.dentro_de_casa(x, z):
                return np.array([x, 0.0, z])
        return np.asarray(centro, np.float64).copy()

    def comida_al_azar(self):
        return str(self.rng.choice(list(COMIDAS)))


# ====================================================================== 1. mirar
class Mirar(Leccion):
    nombre = 'mirar'
    descripcion = 'girar la cabeza hacia la comida que aparece en el patio'
    clave, mejor = 'mirando', 1
    relevantes = Relevantes(cabeza=(0, 1))

    def _preparar(self):
        m = self.m
        m.colocar(m.patio[0], m.patio[2], float(self.rng.uniform(-180, 180)))
        self.medidas.update(con_comida_s=0.0, error_medio=0.0, mirando_s=0.0)
        self.objeto = None

    def guion(self):
        m = self.m
        while True:
            for o in list(m.objetos):
                m.quitar(o)
            az = m.yaw + float(self.rng.uniform(-80, 80))
            d = float(self.rng.uniform(1.5, 3.0))
            x, z = m.pos[0] - d * math.sin(math.radians(az)), m.pos[2] + d * math.cos(math.radians(az))
            if not m.libre(x, z):
                yield from self.maestro.quieto(0.5)
                continue
            self.objeto = m.poner_comida(self.comida_al_azar(), x, z)
            self.maestro.mirada = lambda: m.pos_objeto(self.objeto)
            yield from self.maestro.quieto(float(self.rng.uniform(3.0, 5.0)), 'mirar')
            self.maestro.mirada = None
            self.objeto = None
            yield from self.maestro.quieto(float(self.rng.uniform(0.5, 1.5)), 'esperar')

    def _tic(self, accion, andado):
        if self.objeto is None or self.objeto not in self.m.objetos:
            return
        m, c = self.m, self.m.cin
        d = m.pos_objeto(self.objeto) - m.en_mundo(c.ojos)
        d /= np.linalg.norm(d)
        err = math.degrees(math.acos(max(-1.0, min(1.0, float(d @ c.cab_adelante)))))
        self.medidas['con_comida_s'] += TIC_S
        self.medidas['error_medio'] += err * TIC_S
        if err < 20.0:
            self.medidas['mirando_s'] += TIC_S

    def resultado(self):
        r = dict(self.medidas)
        t = max(r['con_comida_s'], 1e-9)
        r['error_medio'] = r['error_medio'] / t
        r['mirando'] = r.pop('mirando_s') / t
        return r


# ====================================================================== 2. comer
class Comer(Leccion):
    nombre = 'comer'
    descripcion = 'llevarse a la boca la comida que tiene en la mano derecha'
    clave, mejor = 'bocados_por_minuto', 1
    relevantes = Relevantes(articulaciones=BRAZO_D, cabeza=(0, 1), boca=True)

    def _preparar(self):
        m = self.m
        m.colocar(m.patio[0], m.patio[2], float(self.rng.uniform(-180, 180)))
        self.medidas.update(bocados=0, con_comida_s=0.0, cerca_s=0.0)

    def guion(self):
        m, mae = self.m, self.maestro
        while True:
            yield from mae.quieto(float(self.rng.uniform(0.6, 1.2)), 'esperar')
            if m.mano[DER] is None and m.en_boca is None:
                m.dar(DER, self.comida_al_azar())
            for g in mae.quieto(0.3, 'agarrar'):
                g.q[DER, DEDOS_MANO] = DEDOS_CERRADOS
                yield g
            yield from mae.a_la_boca(DER)
            yield from mae.quieto(1.0, 'masticar')

    def _tic(self, accion, andado):
        m = self.m
        self.medidas['bocados'] = len(m.bocados)
        if m.mano[DER] is not None:
            self.medidas['con_comida_s'] += TIC_S
            if np.linalg.norm(m.en_mundo(m.cin.mano[DER]) - m.en_mundo(m.cin.boca)) < 0.25:
                self.medidas['cerca_s'] += TIC_S

    def resultado(self):
        r = dict(self.medidas)
        r['bocados_por_minuto'] = 60.0 * r['bocados'] / max(r['segundos'], 1e-9)
        r['cerca'] = r.pop('cerca_s') / max(r['con_comida_s'], 1e-9)
        return r


# ====================================================================== 3. andar
class Andar(Leccion):
    nombre = 'andar'
    descripcion = 'andar por el prado hasta sitios al azar, girando para esquivar árboles y mesas'
    clave, mejor = 'adelante_por_minuto', 1
    relevantes = Relevantes(articulaciones=PIERNAS)

    def _preparar(self):
        m = self.m
        p = self.sitio_libre(m.patio, 0.0, 6.0)
        m.colocar(p[0], p[2], float(self.rng.uniform(-180, 180)))
        self.destino, self.previo, self.antes = None, None, m.pos.copy()
        self.medidas.update(metros=0.0, adelante=0.0, acercado=0.0)

    def guion(self):
        m, mae = self.m, self.maestro
        while True:
            destino = self.destino = self.sitio_libre(m.pos, 5.0, 11.0)
            mae.mirada = lambda d=destino: d + np.array([0.0, 1.4, 0.0])
            yield from mae.andar_a(destino, parar_a=0.8)
            yield from mae.quieto(float(self.rng.uniform(0.5, 1.5)), 'quieto')

    def _tic(self, accion, andado):
        # tres medidas, de menos a más: `metros` suma también lo que el cuerpo se mece adelante y atrás (unas piernas que solo
        # tiemblan hacen 40 por minuto); `adelante` solo lo que avanza hacia donde mira el cuerpo, restando lo que retrocede; y
        # `acercado`, lo que se acerca a donde iba (dar vueltas en redondo no lleva a ningún sitio)
        self.medidas['metros'] += andado
        self.medidas['adelante'] += float((self.m.pos - self.antes) @ self.m.cin.adelante)
        self.antes = self.m.pos.copy()
        if self.destino is not None:
            d = math.hypot(self.destino[0] - self.m.pos[0], self.destino[2] - self.m.pos[2])
            if self.previo is not None and self.previo[0] is self.destino:
                self.medidas['acercado'] += self.previo[1] - d
            self.previo = (self.destino, d)

    def resultado(self):
        r = dict(self.medidas)
        r['metros_por_minuto'] = 60.0 * r['metros'] / max(r['segundos'], 1e-9)
        for k in ('adelante', 'acercado'):
            r[f'{k}_por_minuto'] = 60.0 * r.pop(k) / max(r['segundos'], 1e-9)
        return r


class Pasos(Andar):
    nombre = 'pasos'
    descripcion = 'dar pasos seguidos hacia delante, sin pararse, con curvas suaves para seguir por donde hay sitio'
    CONO, LEJOS = 40.0, 9.0                 # grados a cada lado y metros por delante donde se elige el siguiente destino

    def _hueco(self, yaw):
        """Metros libres en línea recta mirando a `yaw` (hasta LEJOS)."""
        m, a = self.m, math.radians(yaw)
        for d in np.arange(0.4, self.LEJOS + 0.01, 0.2):
            x, z = m.pos[0] - d * math.sin(a), m.pos[2] + d * math.cos(a)
            if not (m.libre(x, z) and m.libre(x + 0.3, z) and m.libre(x - 0.3, z) and m.libre(x, z + 0.3) and m.libre(x, z - 0.3)) \
                    or m.dentro_de_casa(x, z):
                return d - 0.2
        return self.LEJOS

    def _delante(self):
        """El destino siguiente: hacia delante, por un lado al azar de los que tienen sitio."""
        m = self.m
        rumbos = self.rng.uniform(-self.CONO, self.CONO, 9)
        libres = np.array([self._hueco(m.yaw + r) for r in rumbos])
        k = int(np.argmax(np.minimum(libres, 5.0) + 0.01 * self.rng.random(9)))
        if libres[k] < 2.0:
            return None
        a, d = math.radians(m.yaw + rumbos[k]), libres[k]
        return m.pos + d * np.array([-math.sin(a), 0.0, math.cos(a)])

    def guion(self):
        m, mae = self.m, self.maestro
        mae.fase = 0.25
        while True:
            destino = self.destino = self._delante()
            if destino is None:                                    # un rincón: media vuelta en el sitio y a seguir
                mae.mirada = None
                yield from mae.juntar_pies()
                lado = max((-90.0, 90.0, 180.0), key=lambda r: self._hueco(m.yaw + r))
                a = math.radians(m.yaw + lado)
                yield from mae.girar_hacia(m.pos + 5.0 * np.array([-math.sin(a), 0.0, math.cos(a)]))
                mae.fase = 0.25
                continue
            mae.mirada = lambda d=destino: d + np.array([0.0, 1.4, 0.0])
            for _ in range(int(20.0 / TIC_S)):
                r = mae.rumbo(destino)
                if math.hypot(destino[0] - m.pos[0], destino[2] - m.pos[2]) < 1.2 or abs(r) > 80.0:
                    break
                g = mae.guia('andar')
                mae.piernas_pasito(g, acota(r / 40.0, -0.6, 0.6))
                yield g


# ====================================================================== 4. ir a la comida
class IrAComida(Leccion):
    nombre = 'ir_a_comida'
    descripcion = 'ir hasta la comida que se ve en una mesa, cogerla y comérsela'
    clave, mejor = 'bocados', 1
    relevantes = Relevantes(articulaciones=PIERNAS + BRAZO_D + TRONCO_AMBOS, cabeza=(0, 1), boca=True)
    duracion_s = 45.0
    de_espaldas = False

    def _preparar(self):
        m = self.m
        fuera = [t for t in m.mesas if not m.dentro_de_casa(t[0] + 0.5, t[1] + 0.5)]
        tx, tz = fuera[int(self.rng.integers(len(fuera)))]
        self.mesa = np.array([tx + 0.5, 1.0, tz + 0.5])
        x = tx + float(self.rng.uniform(0.3, 0.7))
        z = tz + float(self.rng.uniform(0.3, 0.7))
        self.objeto = m.poner_comida(self.comida_al_azar(), x, z)
        p = self.sitio_libre(self.mesa, 3.0, 7.0)
        hacia = yaw_hacia(self.mesa[0] - p[0], self.mesa[2] - p[2])
        yaw = hacia + (float(self.rng.uniform(140, 220)) if self.de_espaldas else float(self.rng.uniform(-60, 60)))
        m.colocar(p[0], p[2], angulo(yaw))
        self.medidas.update(bocados=0, primer_bocado_s=None, distancia_inicial=self._distancia(), distancia_final=None)

    def _distancia(self):
        m = self.m
        if self.objeto not in m.objetos:
            return 0.0
        p = m.pos_objeto(self.objeto)
        return float(math.hypot(p[0] - m.pos[0], p[2] - m.pos[2]))

    def guion(self):
        m, mae = self.m, self.maestro
        o = self.objeto
        if self.de_espaldas:                       # buscar: gira en el sitio, mirando al frente, hasta tenerla a la vista
            sentido = 1 if self.rng.random() < 0.5 else -1
            t = [0]

            def seguir():
                t[0] += 1
                return t[0] < 14.0 / TIC_S and abs(mae.rumbo(m.pos_objeto(o))) >= 35.0

            mae.mirada = lambda: m.pos + 3.0 * m.cin.adelante + np.array([0.0, 0.8, 0.0])
            yield from mae.girar(sentido, seguir, 'buscar')
        mae.mirada = lambda: m.pos_objeto(o)
        yield from mae.girar_hacia(m.pos_objeto(o))
        llegar = mae.sitio_para_alcanzar(m.pos_objeto(o))
        if llegar is not None:
            yield from mae.andar_a(llegar, parar_a=0.15)
        p = m.pos_objeto(o)
        lejos = math.hypot(p[0] - m.pos[0], p[2] - m.pos[2])
        yield from mae.orientar(p, rumbo=math.degrees(math.atan2(0.19, max(lejos, 0.3))))
        yield from mae.alcanzar(o, DER)
        if m.mano[DER] is o:
            yield from mae.a_la_boca(DER)
        mae.mirada = None
        while True:
            yield from mae.quieto(1.0, 'quieto')

    def _tic(self, accion, andado):
        m = self.m
        if m.bocados and self.medidas['primer_bocado_s'] is None:
            self.medidas['primer_bocado_s'] = round(self.medidas['segundos'], 2)
        self.medidas['bocados'] = len(m.bocados)
        self.medidas['distancia_final'] = self._distancia()


class Buscar(IrAComida):
    nombre = 'buscar'
    descripcion = 'buscar la comida que no se ve (está a la espalda), ir hasta ella y comérsela'
    de_espaldas = True
    duracion_s = 55.0


# ====================================================================== 5. volver a casa
class VolverACasa(Leccion):
    nombre = 'volver_a_casa'
    descripcion = 'volver a casa desde el prado y sentarse en la cama'
    clave, mejor = 'distancia_final', -1
    relevantes = Relevantes(articulaciones=PIERNAS + TRONCO_AMBOS, cabeza=(0, 1))
    duracion_s = 70.0
    hora = (9000, 12000)

    def _preparar(self):
        m = self.m
        p = self.sitio_libre(m.patio, 2.0, 12.0)
        m.colocar(p[0], p[2], float(self.rng.uniform(-180, 180)))
        self.medidas.update(en_casa_s=None, en_cama_s=None, distancia_inicial=self._distancia())

    def _distancia(self):
        m = self.m
        return float(math.hypot(m.junto_cama[0] - m.pos[0], m.junto_cama[2] - m.pos[2]))

    def guion(self):
        m, mae = self.m, self.maestro
        arriba = np.array([0.0, 1.4, 0.0])
        mae.mirada = lambda: m.fuera_puerta + arriba
        yield from mae.andar_a(m.fuera_puerta, parar_a=0.5)
        mae.mirada = lambda: m.dentro_puerta + arriba
        yield from mae.andar_a(m.dentro_puerta, parar_a=0.5)
        cama = np.array([m.cama_pie[0] + 0.5, 0.6, m.cama_pie[1] + 0.5])
        mae.mirada = lambda: cama
        yield from mae.andar_a(m.junto_cama, parar_a=0.04, preciso=True)
        yield from mae.sentarse()
        mae.mirada = None
        while True:
            yield from mae.quieto(1.0, 'en casa')

    def _tic(self, accion, andado):
        m = self.m
        t = round(self.medidas['segundos'], 2)
        if self.medidas['en_casa_s'] is None and m.dentro_de_casa(m.pos[0], m.pos[2]):
            self.medidas['en_casa_s'] = t
        if self.medidas['en_cama_s'] is None and m.asiento is not None and m.asiento.cama:
            self.medidas['en_cama_s'] = t
        self.medidas['distancia_final'] = self._distancia()


# ====================================================================== 6. descansar
class Descansar(Leccion):
    nombre = 'descansar'
    descripcion = 'sentarse en el suelo a descansar y levantarse después'
    clave, mejor = 'sentado_s', 1
    relevantes = Relevantes(articulaciones=PIERNAS + TRONCO_AMBOS)
    duracion_s = 40.0

    def _preparar(self):
        m = self.m
        p = self.sitio_libre(m.patio, 0.0, 4.0)
        m.colocar(p[0], p[2], float(self.rng.uniform(-180, 180)))
        self.medidas.update(sentado_s=0.0, sentarse=0, levantarse=0)

    def guion(self):
        mae = self.maestro
        while True:
            yield from mae.quieto(2.0, 'de pie')
            yield from mae.sentarse()
            yield from mae.reposo(float(self.rng.uniform(10.0, 18.0)))
            yield from mae.levantarse()

    def _tic(self, accion, andado):
        m = self.m
        if m.postura == SENTADO:
            self.medidas['sentado_s'] += TIC_S
        if m.cambio == 'se sienta':
            self.medidas['sentarse'] += 1
        elif m.cambio == 'se levanta':
            self.medidas['levantarse'] += 1


# ====================================================================== 7. dormir
class Dormir(Leccion):
    nombre = 'dormir'
    descripcion = 'de noche, ir a la cama, sentarse, tumbarse y quedarse quieto'
    clave, mejor = 'tumbado_s', 1
    relevantes = Relevantes(articulaciones=TODO)
    duracion_s = 90.0
    hora = (13200, 14000)
    presion = 0.9                           # de noche, tras un día despierto: el cuerpo tumbado se puede dormir

    def _preparar(self):
        m = self.m
        p = m.dentro_puerta
        m.colocar(p[0], p[2] + float(self.rng.uniform(-0.3, 0.3)), float(self.rng.uniform(-60, 60)))
        self.medidas.update(tumbado_s=0.0, ojos_cerrados_s=0.0, tumbado_desde_s=None)

    def guion(self):
        m, mae = self.m, self.maestro
        cama = np.array([m.cama_pie[0] + 0.5, 0.6, m.cama_pie[1] + 0.5])
        mae.mirada = lambda: cama
        yield from mae.andar_a(m.junto_cama, parar_a=0.04, preciso=True)
        yield from mae.sentarse()
        mae.mirada = None
        if m.asiento is not None and m.asiento.cama:
            yield from mae.tumbarse()
        while True:
            yield from mae.reposo(1.0, 'dormir')

    def _tic(self, accion, andado):
        m = self.m
        if m.postura == TUMBADO:
            self.medidas['tumbado_s'] += TIC_S
            if self.medidas['tumbado_desde_s'] is None:
                self.medidas['tumbado_desde_s'] = round(self.medidas['segundos'], 2)
        ojos = accion.get('ojos') or {}
        if ojos and max(o.get('parpado', 1.0) for o in ojos.values()) < 0.35:      # cerrados, como los pinta el mod
            self.medidas['ojos_cerrados_s'] += TIC_S


# ====================================================================== 8 y 9. recoger y llevar
class Recoger(Leccion):
    nombre = 'recoger'
    descripcion = 'coger lo que hay en la mesa de delante, levantarlo y dejarlo en otro sitio de la mesa'
    clave, mejor = 'movidos_por_minuto', 1
    relevantes = Relevantes(articulaciones=BRAZO_D + TRONCO_AMBOS, cabeza=(0, 1))
    CERCA, LEJOS = 0.55, 0.85               # los dos sitios de la mesa, en metros por delante del cuerpo
    SOLTADO_A = 0.15                        # se cuenta como movido si queda al menos a esa distancia de donde estaba
    # Alguien lo sujeta de pie ante la mesa, como el cuidador en Minecraft al enseñarle a construir.  Suelto, las piernas lo iban
    # apartando de ella (uno a tres metros en medio minuto) y al rato no había nada al alcance de la mano, supiera cogerlo o no
    SUJETO = True
    CERCA_Q = 0.0                           # ENSAYO: > 0, sin guion (_segun_la_mano); cuánto pueden faltarle al hombro y al codo para dar por llegada la mano

    def _delante_de_una_mesa(self):
        """De pie ante una mesa del prado, con ella al alcance del brazo derecho.  Devuelve la mesa (centro)."""
        m = self.m
        fuera = [t for t in m.mesas if not m.dentro_de_casa(t[0] + 0.5, t[1] + 0.5)]
        tx, tz = fuera[int(self.rng.integers(len(fuera)))]
        mesa = np.array([tx + 0.5, 1.0, tz + 0.5])
        lados = [(dx, dz) for dx, dz in ((0, -1), (0, 1), (-1, 0), (1, 0)) if m.libre(mesa[0] + 0.85 * dx, mesa[2] + 0.85 * dz)]
        dx, dz = lados[int(self.rng.integers(len(lados)))]
        m.colocar(mesa[0] + 0.85 * dx, mesa[2] + 0.85 * dz, yaw_hacia(-dx, -dz))
        m.sujeto = self.SUJETO
        return mesa

    def _sitio(self, delante):
        """El punto de la mesa que queda a esa distancia por delante, en la línea de la mano derecha."""
        m = self.m
        p = m.pos + delante * m.cin.adelante - 0.19 * m.cin.izquierda
        return np.array([p[0], m.altura_apoyo(p[0], ALTO_MANO, p[2]), p[2]])

    def _preparar(self):
        self._delante_de_una_mesa()
        self.lejos = bool(self.rng.random() < 0.5)
        p = self._sitio(self.LEJOS if self.lejos else self.CERCA)
        self.objeto = self.m.poner_comida(self.comida_al_azar(), p[0], p[2])
        self._vigilar()

    def _vigilar(self):
        self.tenia, self.desde, self.ultimo = False, None, np.array(self.objeto.pos)
        self.medidas.update(agarres=0, movidos=0, sostenido_s=0.0, movido_m=0.0)

    def _al_otro_lado(self):
        """El sitio de la mesa, de los dos, en el que no lo cogió."""
        a, b = self._sitio(self.CERCA), self._sitio(self.LEJOS)
        d = self.desde if self.desde is not None else self.ultimo
        return b if np.linalg.norm(d - a) < np.linalg.norm(d - b) else a

    def guion(self):
        m, mae = self.m, self.maestro
        if self.CERCA_Q:
            yield from self._segun_la_mano(self._al_otro_lado)
        while True:
            o = self.objeto
            mae.mirada = lambda: m.pos_objeto(o)
            yield from mae.quieto(float(self.rng.uniform(0.4, 0.8)), 'esperar')
            if m.mano[DER] is None:
                yield from mae.alcanzar(o, DER)
            if m.mano[DER] is o:
                for g in mae.quieto(0.5, 'sostener'):
                    mae.brazo(g, DER, *BRAZO_REPOSO, DEDOS_CERRADOS)
                    yield g
                self.lejos = not self.lejos
                p = self._sitio(self.LEJOS if self.lejos else self.CERCA)
                mae.mirada = lambda p=p: p
                yield from mae.dejar(p, DER)
            elif m.mano[DER] is None and np.linalg.norm(m.pos_objeto(o) - m.en_mundo(m.cin.mano[DER])) > 1.2:
                p = self._sitio(self.LEJOS if self.lejos else self.CERCA)      # se cayó lejos: otra vez en la mesa
                o.pos = p

    def _segun_la_mano(self, destino):
        """Lo que pide el maestro depende solo de lo que el alumno puede notar: si lleva algo, y si la mano ya ha llegado.
        `destino`: a dónde hay que llevar lo que tiene en la mano."""
        m, mae, abre = self.m, self.maestro, False
        while True:
            lleva = m.mano[DER] is self.objeto
            punto = destino() if lleva else m.pos_objeto(self.objeto)
            mae.mirada = lambda p=punto: p
            p = punto - m.ref()
            (qt, qh, qc, qm), _ = alcance(float(p @ m.cin.adelante), float(p[1]) + (0.12 if lleva else 0.0), m.cin.altura_cadera)
            llega = max(abs(m.cin.q[DER, HOMBRO] - qh), abs(m.cin.q[DER, CODO] - qc)) < self.CERCA_Q
            c = m.cin.cierre(DER)
            abre = not lleva and (c > 0.45 if abre else c > 0.62)     # cerrada y sin nada: se abre y se vuelve a cerrar
            if lleva:
                fase, dedos = ('soltar', DEDOS_SOLTAR) if llega else ('acercar', DEDOS_CERRADOS)
            else:
                fase, dedos = ('coger' if llega else 'alcanzar'), DEDOS_CERRADOS if llega and not abre else DEDOS_ABIERTOS
            g = mae.guia(fase)
            mae._postura(g)
            mae.tronco(g, qt)
            mae.brazo(g, DER, qh, qc, qm, dedos)
            yield g

    def _tic(self, accion, andado):
        m, me = self.m, self.medidas
        tiene = any(x is self.objeto for x in m.mano)
        if tiene and not self.tenia:
            me['agarres'] += 1
            self.desde = self.ultimo
        if tiene:
            me['sostenido_s'] += TIC_S
        elif self.tenia and self.objeto in m.objetos:
            d = float(math.hypot(*(self.objeto.pos - self.desde)[[0, 2]]))
            me['movido_m'] = round(me['movido_m'] + d, 3)
            if d >= self.SOLTADO_A:
                me['movidos'] += 1
        self.tenia = tiene
        if self.objeto.pos is not None:
            self.ultimo = np.array(self.objeto.pos)

    def resultado(self):
        r = dict(self.medidas)
        r['movidos_por_minuto'] = 60.0 * r['movidos'] / max(r['segundos'], 1e-9)
        return r


class Pasar(Recoger):
    """El primer escalón de recoger: lo que hay que coger sale siempre en el mismo sitio y se deja siempre en otro, sin volver a la
    postura de descanso entre medias.  Así, lo que toca hacer en cada momento depende solo de dónde está la mano y de si lleva algo:
    no hace falta acordarse de lo que se hizo antes."""
    nombre = 'pasar'
    descripcion = 'coger lo que aparece siempre en el mismo sitio de la mesa y dejarlo un poco más allá'
    IR_S, ESPERA_S = 0.4, 0.5                                 # va deprisa a cada postura y se queda en ella: lo que se aprende es a dónde ir, no el camino

    def _preparar(self):
        self._delante_de_una_mesa()
        self._otro()
        self._vigilar()

    def _otro(self):
        p = self._sitio(self.CERCA)
        self.objeto = self.m.poner_comida(self.comida_al_azar(), p[0], p[2])

    def guion(self):
        m, mae = self.m, self.maestro
        if self.CERCA_Q:
            yield from self._segun_la_mano(lambda: self._sitio(self.LEJOS))
        while True:
            o = self.objeto
            mae.mirada = lambda o=o: m.pos_objeto(o)
            if m.mano[DER] is None:
                yield from mae.alcanzar(o, DER, recoge=False, segundos=self.IR_S, espera=self.ESPERA_S)
            if m.mano[DER] is self.objeto:
                p = self._sitio(self.LEJOS)
                mae.mirada = lambda p=p: p
                yield from mae.dejar(p, DER, retira=False, segundos=self.IR_S, espera=self.ESPERA_S)

    def _tic(self, accion, andado):
        m, antes = self.m, self.medidas['movidos']
        super()._tic(accion, andado)
        o = self.objeto
        if self.medidas['movidos'] > antes or o.pos is not None and np.linalg.norm(o.pos - m.en_mundo(m.cin.mano[DER])) > 1.2:
            m.quitar(o)                          # lo que ya está en su sitio (o se cayó lejos) se retira, y sale otro
            self._otro()
            self.tenia, self.ultimo = False, np.array(self.objeto.pos)


class Llevar(Recoger):
    nombre = 'llevar'
    descripcion = 'coger lo que hay en la mesa, llevarlo andando en la mano y dejarlo en el suelo a unos metros'
    SUJETO = False
    relevantes = Relevantes(articulaciones=PIERNAS + BRAZO_D + TRONCO_AMBOS, cabeza=(0, 1))
    SOLTADO_A = 1.5

    def guion(self):
        m, mae = self.m, self.maestro
        while True:
            o = self.objeto
            mae.mirada = lambda: m.pos_objeto(o)
            yield from mae.quieto(float(self.rng.uniform(0.4, 0.8)), 'esperar')
            if m.mano[DER] is None:
                yield from mae.alcanzar(o, DER)
            if m.mano[DER] is o:
                destino = self.sitio_libre(m.pos, 2.5, 4.5)
                mae.mirada = lambda d=destino: d + np.array([0.0, 0.5, 0.0])
                for g in mae.andar_a(destino, parar_a=0.4):
                    mae.brazo(g, DER, *BRAZO_REPOSO, DEDOS_CERRADOS)
                    yield g
                yield from mae.dejar(m.pos + 0.45 * m.cin.adelante, DER)
            # y otra vez desde una mesa, con otra cosa
            yield from mae.quieto(0.5, 'quieto')
            me = dict(self.medidas)
            self._preparar()
            self.medidas.update({k: me[k] for k in ('agarres', 'movidos', 'sostenido_s', 'movido_m')})
            mae.medir_pies()


LECCIONES = {c.nombre: c for c in (Mirar, Comer, Pasos, Andar, IrAComida, Buscar, VolverACasa, Descansar, Dormir, Pasar, Recoger, Llevar)}
ORDEN = list(LECCIONES)
