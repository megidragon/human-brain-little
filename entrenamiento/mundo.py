# -*- coding: utf-8 -*-
"""
El mundo de entrenamiento: un prado con árboles, una casa y comida, para un solo cuerpo.

Reproduce lo que el mod de Minecraft da a un bot (minecraft-server/mod/.../Bot.java):
- el mismo cuerpo articulado (cinematica.py) y la misma regla de la marcha;
- sentarse, tumbarse y levantarse según la postura;
- coger y soltar con los dedos, y la comida a los labios;
- la imagen de luminancia (vision.py), el olfato, el tacto de los apoyos y de las manos y el vestíbulo;
- el reloj del día de Minecraft (un día de 20 minutos).
Las cifras (umbrales, distancias, presiones, olores) son las del mod.

No es Minecraft:
- no hay física de caída, animales, sonido ni otros jugadores;
- el suelo es llano y el cuerpo no se sube a los bloques;
- la comida no se pudre y cada objeto es un bocado.
Va más rápido que el servidor y no le hace falta.
"""
import math

import numpy as np

from . import vision as vis
from .cinematica import (CADERA, DE_PIE, DER, IZQ, LADOS, POSTURAS, RODILLA, SENTADO, TOBILLO, TRONCO,
                         TUMBADO, Cinematica, acota, extension_de, grados)

TIC_S = 0.05                     # un tic de Minecraft
G, G_MC = 9.81, 32.0             # la gravedad de verdad y la de Minecraft (el vestíbulo escala como el mod)
VEL_ANDAR = 4.317                # m/s con la tecla de avanzar a fondo
RADIO_CUERPO = 0.3               # la caja del jugador: 0,6 x 1,8 m
DIA_TICS = 24000

# materiales (Tablas.java): blandura 0-1, efusividad térmica W·s^½/m²·K, temperatura propia (None: la del aire)
MATERIALES = {'hierba': (0.4, 500.0), 'madera': (0.15, 400.0), 'lana': (0.9, 60.0), 'piedra': (0.0, 2000.0)}
COMPLETO = (0.0, 0.0, 0.0, 1.0, 1.0, 1.0)
# bloques: nombre, luminancia de su color de mapa en Minecraft, forma dentro de la celda, luz que emite, olor, material
BLOQUES = (
    ('aire', 0.0, COMPLETO, 0, None, None),
    ('tronco', 0.474, COMPLETO, 0, 'madera', 'madera'),                     # MapColor.WOOD (tronco de pie)
    ('hojas', 0.285, COMPLETO, 0, 'hojas', 'hierba'),                       # MapColor.PLANT
    ('tablas', 0.474, COMPLETO, 0, 'madera', 'madera'),
    ('piedra', 0.439, COMPLETO, 0, None, 'piedra'),                         # MapColor.STONE
    ('cama', 0.32, (0.0, 0.0, 0.0, 1.0, 0.5625, 1.0), 0, None, 'lana'),      # cama roja: MapColor.COLOR_RED
    ('losa', 0.474, (0.0, 0.0, 0.0, 1.0, 0.5, 1.0), 0, 'madera', 'madera'),  # el banco
    ('hoguera', 0.371, (0.0, 0.0, 0.0, 1.0, 0.4375, 1.0), 15, 'humo', 'piedra'),  # MapColor.PODZOL, luz 15
)
TIPO = {b[0]: k for k, b in enumerate(BLOQUES)}
LUM_HIERBA, LUM_TABLAS, LUM_TIERRA = 0.584, 0.474, 0.463   # MapColor.GRASS, WOOD y DIRT

# comida (Tablas.java): olor, sabores (dulce, salado, ácido, amargo, umami), agua, toxinas, patógenos, °C y
# la nutrición de Minecraft en puntos de comida
COMIDAS = {
    'manzana': ('manzana', (0.6, 0.0, 0.3, 0.0, 0.0), 0.01, 0.0, 0.0, 20.0, 4),
    'pan': ('pan', (0.25, 0.35, 0.0, 0.0, 0.15), 0.002, 0.0, 0.0, 22.0, 5),
    'sandia': ('sandia', (0.7, 0.0, 0.05, 0.0, 0.0), 0.03, 0.0, 0.0, 18.0, 2),
    'bayas': ('bayas', (0.5, 0.0, 0.6, 0.0, 0.0), 0.008, 0.0, 0.0, 18.0, 2),
    'galleta': ('galleta', (0.9, 0.1, 0.0, 0.0, 0.0), 0.001, 0.0, 0.0, 22.0, 2),
}
LUM_OBJETO = 0.6                 # Tablas.lumObjeto de lo que no es un bloque
LADO_OBJETO = 0.25               # la caja de un objeto suelto en Minecraft
ALTO_MANO = 1.9                  # m; desde donde se dejan las cosas en su sitio (altura_apoyo)
# luminancia del propio cuerpo que ve el bot (las piezas de la marioneta; la cabeza no se ve a sí misma)
LUM_CAMISA, LUM_PIEL, LUM_PANTALON, LUM_ZAPATO = 0.6, 0.62, 0.3, 0.3


def alimento(tipo):
    """Lo que el mundo acerca a los labios (como Tablas.alimento)."""
    olor, (du, sa, ac, am, um), agua, tox, germ, temp, nut = COMIDAS[tipo]
    return dict(sabores=dict(dulce=du, salado=sa, acido=ac, amargo=am, umami=um), olor=olor,
                nutrientes=round(1.2 * nut, 4), volumen=round(0.03 + 0.03 * nut, 4), agua=agua,
                sal=round(sa * 0.03, 4), toxinas=tox, patogenos=germ, temperatura=temp)


def yaw_hacia(dx, dz):
    """El yaw (grados de Minecraft) que mira en la dirección (dx, dz)."""
    return math.degrees(math.atan2(-dx, dz))


def angulo(a):
    """Lleva un ángulo en grados a -180..180."""
    return (a + 180.0) % 360.0 - 180.0


def luz_a_lum(luz):
    return 0.03 + 0.97 * vis.brillo(float(luz))


class Objeto:
    """Un bocado de comida suelto (pos: centro de su base) o en una mano."""
    __slots__ = ('tipo', 'pos', 'mano')

    def __init__(self, tipo, pos, mano=None):
        self.tipo = tipo
        self.pos = np.asarray(pos, np.float64)
        self.mano = mano


class Asiento:
    """Donde descansa el cuerpo (como Bot.Asiento): punto de referencia, hacia dónde mira y sobre qué."""

    def __init__(self, postura, punto, yaw, respaldo, material, suelo, cama, hacia_cabeza=None, celda=None):
        self.postura, self.punto, self.yaw = postura, np.asarray(punto, np.float64), yaw
        self.respaldo, self.material, self.suelo, self.cama = respaldo, material, suelo, cama
        self.hacia_cabeza, self.celda = hacia_cabeza, celda


class Mundo:
    """Un prado de ancho x largo metros, con la casa y los árboles que pone `semilla` (siempre los mismos para
    la misma semilla: el terreno que el cerebro aprende a reconocer), y un cuerpo."""

    def __init__(self, semilla=1, ancho=40, largo=40, alto=8, hora=1000, grados_por_pixel=3.0):
        self.W, self.L, self.H = int(ancho), int(largo), int(alto)
        self.rng = np.random.default_rng(semilla)
        self.bloques = np.zeros((self.W, self.H, self.L), np.uint8)
        self.lum_suelo = np.full((self.W, self.L), LUM_HIERBA)
        self.suelo_madera = np.zeros((self.W, self.L), bool)
        self._casa()
        self._patio()
        self._arboles(9)
        self.mesas = []
        self._mesas()
        self.caja_bloque = np.array([b[2] for b in BLOQUES], np.float64)
        self.lum_bloque = np.array([b[1] for b in BLOQUES], np.float64)
        self.emision = np.array([b[3] for b in BLOQUES], np.float64)
        self._luces()
        self._olores_bloques()
        # la vista
        self.ancho_img, self.alto_img, self._dr, self._du, self._df = vis.direcciones(grados_por_pixel)
        self.img = np.zeros((self.alto_img, self.ancho_img), np.uint8)
        self._cajas = np.zeros((128, 7))
        self._piezas = np.zeros((32, 16))
        self.alcance = 48.0
        # el tiempo y las cosas
        self.hora0 = int(hora)
        self.tic = 0
        self.objetos = []
        self.cin = Cinematica()
        self.colocar(self.W / 2.0, self.L / 2.0, 0.0)

    # ================================================================== el terreno
    def _poner(self, x, y, z, nombre):
        if 0 <= x < self.W and 0 <= y < self.H and 0 <= z < self.L:
            self.bloques[x, y, z] = TIPO[nombre]

    def _casa(self):
        """Una casa de tablas de 7 x 6 m por fuera, con la puerta al norte (-z), una ventana a cada lado, una cama,
        un banco y una hoguera."""
        x0, z0 = self.W - 13, self.L - 13
        x1, z1 = x0 + 6, z0 + 5
        self.casa = (x0, z0, x1, z1)
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                borde = x in (x0, x1) or z in (z0, z1)
                for y in range(3):
                    if borde:
                        self._poner(x, y, z, 'tablas')
                self._poner(x, 3, z, 'tablas')                      # el tejado
                if not borde:
                    self.suelo_madera[x, z] = True
                    self.lum_suelo[x, z] = LUM_TABLAS
        self.puerta = (x0 + 3, z0)                                   # hueco de 1 x 2 m
        for y in (0, 1):
            self.bloques[self.puerta[0], y, self.puerta[1]] = 0
        for x, z in ((x0, z0 + 2), (x1, z0 + 2)):                   # ventanas
            self.bloques[x, 1, z] = 0
        # la cama: los pies junto al centro, la cabecera contra la pared del fondo (+z)
        self.cama_pie = (x1 - 2, z1 - 2)
        self.cama_cabeza = (x1 - 2, z1 - 1)
        self.hacia_cabeza = np.array([0.0, 0.0, 1.0])
        self._poner(self.cama_pie[0], 0, self.cama_pie[1], 'cama')
        self._poner(self.cama_cabeza[0], 0, self.cama_cabeza[1], 'cama')
        self.banco = (x0 + 1, z1 - 1)
        self._poner(self.banco[0], 0, self.banco[1], 'losa')
        self.hoguera = (x0 + 1, z0 + 1)
        self._poner(self.hoguera[0], 0, self.hoguera[1], 'hoguera')
        # lo que el maestro usa para guiar (puntos en el suelo): delante de la puerta, dentro y junto a la cama
        self.fuera_puerta = np.array([self.puerta[0] + 0.5, 0.0, self.puerta[1] - 1.5])
        self.dentro_puerta = np.array([self.puerta[0] + 0.5, 0.0, self.puerta[1] + 1.5])
        # junto a la cama, a su izquierda: a 0,82 m del sitio donde uno se sienta en ella (hace falta menos de 0,9 m,
        # Bot.buscarAsiento)
        self.junto_cama = np.array([self.cama_pie[0] - 0.32, 0.0, self.cama_pie[1] + 0.9])

    def _patio(self):
        """Un patio de tierra en el centro (5 m de radio) y un sendero de tierra hasta la puerta: en la hierba la comida
        apenas se distingue (su gris, 0,6, es el de la hierba, 0,58); en la tierra sí."""
        cx, cz = self.W / 2.0, self.L / 2.0
        self.patio = np.array([cx, 0.0, cz])
        for x in range(self.W):
            for z in range(self.L):
                if math.hypot(x + 0.5 - cx, z + 0.5 - cz) < 5.0:
                    self.lum_suelo[x, z] = LUM_TIERRA
        a, b = self.patio, self.fuera_puerta
        n = int(math.hypot(b[0] - a[0], b[2] - a[2]) / 0.25) + 1
        for k in range(n + 1):
            x, z = a[0] + (b[0] - a[0]) * k / n, a[2] + (b[2] - a[2]) * k / n
            for ox in (-0.5, 0.0, 0.5):
                for oz in (-0.5, 0.0, 0.5):
                    xi, zi = int(math.floor(x + ox)), int(math.floor(z + oz))
                    if 0 <= xi < self.W and 0 <= zi < self.L and not self.suelo_madera[xi, zi]:
                        self.lum_suelo[xi, zi] = LUM_TIERRA

    def dentro_de_casa(self, x, z):
        x0, z0, x1, z1 = self.casa
        return x0 < x < x1 + 1 and z0 < z < z1 + 1

    def _arboles(self, n):
        x0, z0, x1, z1 = self.casa
        self.arboles = []
        intentos = 0
        while len(self.arboles) < n and intentos < 500:
            intentos += 1
            x, z = int(self.rng.integers(2, self.W - 2)), int(self.rng.integers(2, self.L - 2))
            if x0 - 4 <= x <= x1 + 4 and z0 - 5 <= z <= z1 + 4:
                continue
            if abs(x - self.W / 2) < 4 and abs(z - self.L / 2) < 4:          # el centro queda despejado
                continue
            if any(abs(x - a) < 5 and abs(z - b) < 5 for a, b in self.arboles):
                continue
            self.arboles.append((x, z))
            for y in range(4):
                self._poner(x, y, z, 'tronco')
            for dx in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for y in (3, 4):
                        if (dx or dz) or y == 4:
                            self._poner(x + dx, y, z + dz, 'hojas')
            self._poner(x, 5, z, 'hojas')

    def _mesas(self):
        """Mesas de 1 m (un bloque de tablas) donde se deja la comida: una dentro de la casa, en el rincón, y tres en el
        prado."""
        x0, z0, x1, z1 = self.casa
        sitios = [(x1 - 1, z0 + 1), (self.W // 2 + 3, self.L // 2 - 2), (8, 10), (12, self.L - 9)]
        for x, z in sitios:
            if self.bloques[x, 0, z] == 0:
                self._poner(x, 0, z, 'tablas')
                self.mesas.append((x, z))

    def _transparente(self):
        return np.isin(self.bloques, [TIPO['aire'], TIPO['cama'], TIPO['losa'], TIPO['hoguera']])

    def _luces(self):
        """La luz del cielo y la de los bloques (0-15), propagadas como en Minecraft (-1 por bloque)."""
        transp = self._transparente()
        hojas = self.bloques == TIPO['hojas']
        cielo = np.zeros(self.bloques.shape, np.float64)
        for x in range(self.W):
            for z in range(self.L):
                luz = 15.0
                for y in range(self.H - 1, -1, -1):
                    if hojas[x, y, z]:
                        luz = max(0.0, luz - 1.0)
                    elif not transp[x, y, z]:
                        luz = 0.0
                    cielo[x, y, z] = luz
        self.luz_cielo = self._propagar(cielo, transp | hojas)
        fuente = np.zeros(self.bloques.shape, np.float64)
        fuente[self.emision[self.bloques] > 0] = 15.0
        self.luz_bloque = self._propagar(fuente, transp)

    @staticmethod
    def _propagar(luz, paso):
        luz = luz.copy()
        for _ in range(15):
            vecino = luz.copy()
            for eje in range(3):
                for s in (1, -1):
                    v = np.roll(luz, s, axis=eje)
                    borde = [slice(None)] * 3
                    borde[eje] = 0 if s == 1 else -1
                    v[tuple(borde)] = 0.0
                    vecino = np.maximum(vecino, v - 1.0)
            nuevo = np.where(paso, np.maximum(luz, vecino), luz)
            if np.array_equal(nuevo, luz):
                break
            luz = nuevo
        return luz

    def _olores_bloques(self):
        """Por cada celda, el olor de su bloque (los de tierra, bajo el suelo, los pone _oler)."""
        self._olor_bloque = {}
        for k, b in enumerate(BLOQUES):
            if b[4]:
                for x, y, z in zip(*np.nonzero(self.bloques == k)):
                    self._olor_bloque[(int(x), int(y), int(z))] = b[4]
        o = np.arange(-3, 4)
        dx, dy, dz = np.meshgrid(o, o, o, indexing='ij')
        self._vecinos = np.stack([dx.ravel(), dy.ravel(), dz.ravel()], 1)
        self._peso_vecino = 0.03 * np.exp(-np.sqrt((self._vecinos ** 2).sum(1)) / 3.0)

    def solido(self, x, y, z):
        xi, yi, zi = int(math.floor(x)), int(math.floor(y)), int(math.floor(z))
        if yi < 0:
            return True
        if not (0 <= xi < self.W and 0 <= zi < self.L and yi < self.H):
            return False
        b = self.bloques[xi, yi, zi]
        if b == 0:
            return False
        c = self.caja_bloque[b]
        return y - yi <= c[4]

    def libre(self, x, z):
        """¿Cabe el cuerpo de pie con los pies en (x, z)?"""
        r = RADIO_CUERPO
        if not (r <= x <= self.W - r and r <= z <= self.L - r):
            return False
        for xi in range(int(math.floor(x - r)), int(math.floor(x + r)) + 1):
            for zi in range(int(math.floor(z - r)), int(math.floor(z + r)) + 1):
                if 0 <= xi < self.W and 0 <= zi < self.L and (self.bloques[xi, 0, zi] or self.bloques[xi, 1, zi]):
                    return False
        return True

    def altura_apoyo(self, x, y, z):
        """La altura de la superficie sobre la que cae algo soltado en (x, y, z).  Con y=ALTO_MANO, lo que alguien deja con la mano: desde
        más arriba acabaría en el tejado o en la copa del árbol que hay sobre una de las mesas."""
        xi, zi = int(math.floor(x)), int(math.floor(z))
        if not (0 <= xi < self.W and 0 <= zi < self.L):
            return 0.0
        for yi in range(min(int(math.floor(y)), self.H - 1), -1, -1):
            b = self.bloques[xi, yi, zi]
            if b:
                return yi + self.caja_bloque[b][4]
        return 0.0

    # ================================================================== el tiempo
    @property
    def hora(self):
        return (self.hora0 + self.tic) % DIA_TICS

    def es_de_noche(self):
        return 13000 <= self.hora < 23000

    # ================================================================== el cuerpo
    def colocar(self, x, z, yaw, postura=DE_PIE):
        """Pone el cuerpo de pie (o sentado en el suelo) en (x, z) mirando a yaw, quieto y sin nada en las manos."""
        self.pos = np.array([float(x), 0.0, float(z)])
        self.yaw = float(yaw)
        self.v = 0.0
        self.zza = 0.0
        self.sujeto = False                # alguien lo sujeta de pie y quieto en su sitio (Bot.sujetar): lo pone la lección
        self.asiento = None
        for o in self.objetos:
            if o.mano is not None:
                o.mano = None
                o.pos = np.array([x, 0.0, z])
        self.objetos = [o for o in self.objetos if o.mano is None and o.pos is not None]
        self.mano = [None, None]
        self.cierre_antes = [0.0, 0.0]
        self.espera_agarre = [0, 0]
        self.dedos_antes = [None, None]
        self.vel_mano = [np.zeros(3), np.zeros(3)]
        self.tics_sentarse = self.tics_levantarse = self.tics_tumbarse = self.tics_incorporarse = 0
        self.cambio = None
        self.en_labios = None              # (objeto, de qué mano o None) que se ofrece a los labios en este tic
        self.en_boca = None
        self.bocados = []
        self.calor_cama = 20.0
        self._vest = 0
        self._ejes_antes = None
        self._cab_antes = None
        self._vel_cab_antes = np.zeros(3)
        self._olfato = {}
        self._vista = None
        self.cin.postura = DE_PIE
        self.cin.yaw = self.yaw
        self.cin.reiniciar_marcha()
        self.cin.calcular()
        if postura == SENTADO:
            self.sentar()

    def ref(self):
        """El punto al que se refieren las posiciones de la cinemática: los pies, el asiento o el colchón."""
        return self.asiento.punto if self.asiento is not None else self.pos

    def en_mundo(self, v):
        return self.ref() + v

    @property
    def postura(self):
        return DE_PIE if self.asiento is None else self.asiento.postura

    def _poner_en(self, a):
        self.asiento = a
        self.v = self.zza = 0.0
        self.cin.postura = a.postura
        self.yaw = a.yaw
        if a.hacia_cabeza is not None:
            self.cin.hacia_cabeza = np.asarray(a.hacia_cabeza, np.float64)
        self.cin.reiniciar_marcha()

    def _asientos_cerca(self):
        """Un asiento a menos de 0,9 m (como Bot.buscarAsiento): el banco o la cama."""
        mejor, dmin = None, 0.9
        cx, cz = int(math.floor(self.pos[0])), int(math.floor(self.pos[2]))
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                x, z = cx + dx, cz + dz
                if not (0 <= x < self.W and 0 <= z < self.L):
                    continue
                b = self.bloques[x, 0, z]
                a = None
                if b == TIPO['losa']:
                    a = Asiento(SENTADO, (x + 0.5, 0.5, z + 0.5), self.yaw, False, 'madera', -0.5, False, celda=(x, z))
                elif b == TIPO['cama']:
                    d = self.hacia_cabeza
                    pie = self.cama_pie
                    c = np.array([pie[0] + 0.5, 0.5625, pie[1] + 0.5]) + 0.4 * d
                    a = Asiento(SENTADO, c, yaw_hacia(-d[0], -d[2]), False, 'lana', 0.0, True, d, celda=pie)
                if a is not None:
                    dist = math.hypot(a.punto[0] - self.pos[0], a.punto[2] - self.pos[2])
                    if dist < dmin:
                        mejor, dmin = a, dist
        return mejor

    def sentar(self):
        if self.asiento is not None:
            return
        a = self._asientos_cerca()
        if a is None:
            atras = -0.45 * self.cin.adelante
            respaldo = self.solido(self.pos[0] + atras[0], 0.6, self.pos[2] + atras[2])
            mat = 'madera' if self._suelo_madera(self.pos) else 'hierba'
            a = Asiento(SENTADO, self.pos.copy(), self.yaw, respaldo, mat, 0.0, False)
        self._poner_en(a)

    def _suelo_madera(self, p):
        xi, zi = int(math.floor(p[0])), int(math.floor(p[2]))
        return 0 <= xi < self.W and 0 <= zi < self.L and bool(self.suelo_madera[xi, zi])

    def acostar(self):
        a = self.asiento
        if a is None or not a.cama:
            return
        d = a.hacia_cabeza
        self._poner_en(Asiento(TUMBADO, a.punto + 0.1 * d, yaw_hacia(-d[0], -d[2]), False, 'lana', -0.5625, True, d,
                               a.celda))

    def incorporar(self):
        a = self.asiento
        d = a.hacia_cabeza
        self._poner_en(Asiento(SENTADO, a.punto - 0.1 * d, yaw_hacia(-d[0], -d[2]), False, 'lana', 0.0, True, d,
                               a.celda))

    def levantar(self):
        a = self.asiento
        if a is None:
            return
        y_suelo = 0.0
        sitios = []
        if a.cama:
            d = a.hacia_cabeza
            lx, lz = -d[2], d[0]
            for lado in (1.0, -1.0, 1.5, -1.5):
                sitios.append((a.punto[0] + lado * lx, a.punto[2] + lado * lz))
            sitios.append((a.punto[0] - 1.6 * d[0], a.punto[2] - 1.6 * d[2]))
        else:
            psi = math.radians(a.yaw)
            sitios.append((a.punto[0] - 0.6 * math.sin(psi), a.punto[2] + 0.6 * math.cos(psi)))
        sitios.append((a.punto[0], a.punto[2]))
        yaw = a.yaw
        self.asiento = None
        self.cin.postura = DE_PIE
        for x, z in sitios:
            if self.libre(x, z):
                self.pos = np.array([x, y_suelo, z])
                break
        else:
            self.pos = np.array([a.punto[0], y_suelo, a.punto[2]])
        self.yaw = yaw
        self.v = self.zza = 0.0
        self.cin.reiniciar_marcha()

    def _decidir_postura(self):
        """Bot.decidirPostura con los ángulos que ejecuta el cuerpo."""
        if self.sujeto:
            self.cambio = None
            return
        q = self.cin.q
        ext = max(extension_de(q[IZQ, CADERA], q[IZQ, RODILLA], q[IZQ, TOBILLO]),
                  extension_de(q[DER, CADERA], q[DER, RODILLA], q[DER, TOBILLO]))
        q_tronco = 0.5 * (q[IZQ, TRONCO] + q[DER, TRONCO])
        flex = 0.5 * (grados(TRONCO, q[IZQ, TRONCO]) + grados(TRONCO, q[DER, TRONCO]))
        a = self.asiento
        self.cambio = None
        if a is None:
            self.tics_sentarse = self.tics_sentarse + 1 if ext < 0.5 else 0
            if self.tics_sentarse >= 10:
                self.sentar()
                self.cambio = 'se sienta'
        elif a.postura == SENTADO:
            self.tics_levantarse = self.tics_levantarse + 1 if ext > 0.75 and q_tronco > 0.2 else 0
            self.tics_tumbarse = self.tics_tumbarse + 1 if a.cama and flex < -15.0 else 0
            if self.tics_levantarse >= 6:
                self.levantar()
                self.cambio = 'se levanta'
            elif self.tics_tumbarse >= 10:
                self.acostar()
                self.cambio = 'se tumba'
        else:
            self.tics_incorporarse = self.tics_incorporarse + 1 if flex > 40.0 else 0
            if self.tics_incorporarse >= 10:
                self.incorporar()
                self.cambio = 'se incorpora'
        if self.cambio:
            self.tics_sentarse = self.tics_levantarse = self.tics_tumbarse = self.tics_incorporarse = 0

    def _mover(self):
        """Bot.moverCuerpo: el avance de los pies en el suelo es la tecla de andar; la diferencia, el giro."""
        c = self.cin
        if self.asiento is not None or self.sujeto:
            return 0.0
        v_pies = c.avance / TIC_S
        zza = acota(v_pies / VEL_ANDAR, -1.0, 1.0)
        self.zza += 0.5 * (zza - self.zza)
        self.v += 0.5 * (self.zza * VEL_ANDAR - self.v)
        self.yaw = angulo(self.yaw + c.giro_yaw)
        psi = math.radians(self.yaw)
        dx, dz = -math.sin(psi) * self.v * TIC_S, math.cos(psi) * self.v * TIC_S
        x, z = self.pos[0], self.pos[2]
        if self.libre(x + dx, z):
            x += dx
        if self.libre(x, z + dz):
            z += dz
        andado = math.hypot(x - self.pos[0], z - self.pos[2])
        self.pos = np.array([x, 0.0, z])
        return andado

    # ================================================================== objetos
    def poner_comida(self, tipo, x, z, y=None):
        y = self.altura_apoyo(x, ALTO_MANO, z) if y is None else y
        o = Objeto(tipo, (x, y, z))
        self.objetos.append(o)
        return o

    def dar(self, l, tipo):
        """Pone un bocado en la mano l (si está libre)."""
        if self.mano[l] is not None:
            return None
        o = Objeto(tipo, None, mano=l)
        self.objetos.append(o)
        self.mano[l] = o
        return o

    def quitar(self, o):
        if o in self.objetos:
            self.objetos.remove(o)
        for l in LADOS_I:
            if self.mano[l] is o:
                self.mano[l] = None

    def sueltos(self):
        return [o for o in self.objetos if o.mano is None]

    def pos_objeto(self, o):
        if o.mano is not None:
            return self.en_mundo(self.cin.mano[o.mano])
        return o.pos + np.array([0.0, LADO_OBJETO / 2.0, 0.0])

    def _manos(self):
        """Coger y soltar (Bot.manos): al cerrar la mano (cierre > 0,6) coge el objeto suelto más cercano a menos de
        0,35 m de la palma; al abrirla (cierre < 0,25) lo suelta."""
        c = self.cin
        for l in LADOS_I:
            rel = c.dedos[l]                                     # relativa a la referencia del cuerpo
            local = np.array([rel @ c.izquierda, rel[1], rel @ c.adelante])
            if self.dedos_antes[l] is not None:
                self.vel_mano[l] = (local - self.dedos_antes[l]) / TIC_S
            self.dedos_antes[l] = local
            cierre = c.cierre(l)
            cierra = cierre > 0.6 and self.cierre_antes[l] <= 0.6
            self.cierre_antes[l] = cierre
            if self.espera_agarre[l] > 0:
                self.espera_agarre[l] -= 1
            palma = self.en_mundo(c.mano[l])
            if self.mano[l] is None:
                if cierra and self.espera_agarre[l] == 0:
                    mejor, d2 = None, 0.35 ** 2
                    for o in self.sueltos():
                        d = float(((self.pos_objeto(o) - palma) ** 2).sum())
                        if d < d2:
                            mejor, d2 = o, d
                    if mejor is not None:
                        mejor.mano, mejor.pos = l, None
                        self.mano[l] = mejor
            elif cierre < 0.25:
                o = self.mano[l]
                o.mano = None
                o.pos = np.array([palma[0], self.altura_apoyo(palma[0], palma[1] - 0.1, palma[2]), palma[2]])
                self.mano[l] = None
                self.espera_agarre[l] = 10

    def _boca(self):
        """Lo que llega a los labios (Bot.boca): lo que hay en una mano a menos de 0,2 m de ellos o un objeto suelto a
        menos de 0,25 m.  Entra si el cuerpo abre la boca (lo decide la Boca de la interfaz)."""
        self.en_labios = None
        if self.en_boca is not None:
            return
        labios = self.en_mundo(self.cin.boca)
        for l in LADOS_I:
            o = self.mano[l]
            if o is not None and np.linalg.norm(self.en_mundo(self.cin.mano[l]) - labios) < 0.2:
                self.en_labios = o
                return
        for o in self.sueltos():
            if np.linalg.norm(self.pos_objeto(o) - labios) < 0.25:
                self.en_labios = o
                return

    def tras_accion(self, accion):
        """Lo que hizo la boca en el tic: si el bocado ofrecido entró, sale de la mano; si se tragó, se cuenta."""
        b = accion.get('boca') or {}
        if b.get('con_bocado') and self.en_boca is None and self.en_labios is not None:
            self.en_boca = self.en_labios
            self.quitar(self.en_labios)
            self.en_labios = None
        if b.get('tragado') and self.en_boca is not None:
            self.bocados.append((self.tic, self.en_boca.tipo))
            self.en_boca = None

    # ================================================================== un tic del mundo
    def paso(self, q, cabeza):
        """Mueve el cuerpo un tic con los ángulos que ejecuta (q[2, 10]) y la cabeza (giro, cabeceo, ladeo).
        Devuelve los metros andados."""
        c = self.cin
        c.q[:] = np.clip(q, -1.0, 1.0)
        c.giro, c.cabeceo, c.ladeo = (float(acota(v, -1.0, 1.0)) for v in cabeza)
        c.yaw = self.yaw
        c.calcular()
        andado = self._mover()
        self._decidir_postura()
        c.yaw = self.yaw
        c.calcular()
        self._manos()
        self._boca()
        if self.postura == TUMBADO:
            self.calor_cama += (1.0 - math.exp(-TIC_S / 120.0)) * (32.0 - self.calor_cama)
        else:
            self.calor_cama += (1.0 - math.exp(-TIC_S / 300.0)) * (self.temperatura_aire() - self.calor_cama)
        self.tic += 1
        return andado

    # ================================================================== los sentidos
    def temperatura_aire(self):
        _, _, _, sol, _ = vis.cielo(self.hora)
        dia = acota(sol[1] * 2.0 + 0.5, 0.0, 1.0)
        t = 15.0 + 5.0 * dia
        if self.dentro_de_casa(self.pos[0], self.pos[2]):
            t += 3.0
        return t

    def observar(self):
        """La observación de este tic para Cuerpo.paso (sin las articulaciones, que pone el entrenamiento)."""
        obs = {}
        if self._vista is None or self.tic % 2 == 0:
            self._vista = self.ver()
        obs['vista'] = self._vista
        if self.tic % 4 == 0:
            self._olfato = self.oler()
        if self._olfato:
            obs['olfato'] = self._olfato
        if self.en_labios is not None:
            obs['boca'] = dict(alimento=alimento(self.en_labios.tipo))
        tacto = self.tocar()
        if tacto:
            obs['tacto'] = tacto
        obs['cabeza'] = self.vestibulo()
        obs['ambiente'] = dict(temperatura=round(self.temperatura_aire(), 2), aire=1.0,
                               viento=0.6 if self.postura == TUMBADO else 1.0)
        obs['postura'] = dict(tipo=POSTURAS[self.postura], respaldo=bool(self.asiento is not None and self.asiento.respaldo))
        return obs

    def _luz_en(self, p):
        x, y, z = (int(math.floor(v)) for v in p)
        oscurece = vis.cielo(self.hora)[0]
        if not (0 <= x < self.W and 0 <= z < self.L) or y >= self.H:
            return luz_a_lum(15 - oscurece)
        y = max(0, y)
        return luz_a_lum(max(self.luz_bloque[x, y, z], self.luz_cielo[x, y, z] - oscurece, 0.0))

    def _pieza(self, k, a, b, lado, ancho, fondo, lum):
        y = b - a
        largo = float(np.linalg.norm(y))
        y = y / largo if largo > 1e-6 else np.array([0.0, -1.0, 0.0])
        x = lado - (lado @ y) * y
        nx = np.linalg.norm(x)
        x = x / nx if nx > 1e-6 else np.cross(y, [0.0, 0.0, 1.0])
        z = np.cross(x, y)
        p = self._piezas[k]
        p[0:3] = 0.5 * (a + b)
        p[3:6], p[6:9], p[9:12] = x, y, z
        p[12:15] = 0.5 * ancho, 0.5 * max(largo, 1e-3), 0.5 * fondo
        p[15] = lum

    def ver(self):
        c = self.cin
        oscurece, lum_cielo, lum_niebla, sol, luna = vis.cielo(self.hora)
        ojo = self.en_mundo(c.ojos)
        n = 0
        for o in self.sueltos():
            p = o.pos
            if n < len(self._cajas) and float(((p - ojo) ** 2).sum()) < self.alcance ** 2:
                h = LADO_OBJETO / 2.0
                self._cajas[n] = (p[0] - h, p[1], p[2] - h, p[0] + h, p[1] + LADO_OBJETO, p[2] + h,
                                  LUM_OBJETO * self._luz_en(p + [0.0, 0.1, 0.0]))
                n += 1
        # el cuerpo propio, sin la cabeza (como Marioneta.figuras con propio)
        luz = self._luz_en(self.en_mundo(c.cabeza))
        w = self.en_mundo
        k = 0
        for l in LADOS_I:
            for a, b, ancho, fondo, lum in ((c.cadera[l], c.rodilla[l], 0.16, 0.17, LUM_PANTALON),
                                            (c.rodilla[l], c.tobillo[l], 0.13, 0.14, LUM_PANTALON),
                                            (c.tobillo[l], c.punta[l], 0.11, 0.08, LUM_ZAPATO),
                                            (c.hombro[l], c.codo[l], 0.11, 0.11, LUM_CAMISA),
                                            (c.codo[l], c.muneca[l], 0.09, 0.09, LUM_CAMISA),
                                            (c.muneca[l], c.dedos[l], 0.09, 0.05 + 0.05 * c.cierre(l), LUM_PIEL)):
                self._pieza(k, w(a), w(b), c.izquierda, ancho, fondo, lum * luz)
                k += 1
            if self.mano[l] is not None:
                p = self._piezas[k]
                p[0:3] = w(c.mano[l])
                p[3:6], p[6:9], p[9:12] = (1, 0, 0), (0, 1, 0), (0, 0, 1)
                p[12:15] = 0.08
                p[15] = LUM_OBJETO * luz
                k += 1
        self._pieza(k, w(c.pelvis), w(c.cuello), c.izquierda, 0.36, 0.20, LUM_CAMISA * luz)
        k += 1
        derecha = -c.cab_izquierda
        vis.trazar(self.img, ojo[0], ojo[1], ojo[2], *c.cab_adelante, *c.cab_arriba, *derecha, self._dr, self._du,
                   self._df, self.bloques, self.caja_bloque, self.lum_bloque, self.emision, self.luz_cielo,
                   self.luz_bloque, float(oscurece), self.lum_suelo, self._cajas, n, self._piezas, k, lum_cielo,
                   lum_niebla, sol[0], sol[1], luna[0], luna[1], self.alcance)
        return dict(imagen=self.img.copy(), campo=[210.0, 160.0], proyeccion='angular', mirada='recorte')

    def oler(self):
        """Olores (Bot.oler): objetos sueltos 0,5 y en la mano 0,6 por exp(-d/3); bloques en ±3 bloques, 0,03 cada uno
        (la tierra bajo la hierba también)."""
        nariz = self.en_mundo(self.cin.boca) + np.array([0.0, 0.04, 0.0])
        c = {}
        for o in self.objetos:
            olor = COMIDAS[o.tipo][0]
            if o.mano is not None:
                d = float(np.linalg.norm(self.en_mundo(self.cin.mano[o.mano]) - nariz))
                c[olor] = c.get(olor, 0.0) + 0.6 * math.exp(-d / 3.0)
            else:
                d = float(np.linalg.norm(o.pos - nariz))
                c[olor] = c.get(olor, 0.0) + 0.5 * math.exp(-d / 3.0)
        centro = np.floor(nariz).astype(int)
        celdas = centro + self._vecinos
        for (x, y, z), peso in zip(celdas, self._peso_vecino):
            if y < 0:
                if -3 <= y and 0 <= x < self.W and 0 <= z < self.L and not self.suelo_madera[x, z]:
                    c['tierra'] = c.get('tierra', 0.0) + peso
                continue
            olor = self._olor_bloque.get((int(x), int(y), int(z)))
            if olor:
                c[olor] = c.get(olor, 0.0) + peso
        return {k: round(min(1.0, v), 4) for k, v in c.items() if v > 0.005}

    def tocar(self):
        """El tacto de los apoyos, del asiento o de la cama y de las manos (Bot.tocar)."""
        c, t = self.cin, []
        a = self.asiento

        def contacto(parte, lado, u, v, radio, presion, temp=None, efus=None):
            d = dict(parte=parte, lado=lado, u=u, v=v, radio=radio, presion=round(presion, 4))
            if temp is not None:
                d['temperatura'] = round(temp, 2)
                if efus is not None:
                    d['efusividad'] = efus
            t.append(d)

        if a is None:
            blandura = MATERIALES['madera' if self._suelo_madera(self.pos) else 'hierba'][0]
            apoyos = int(c.apoyo[0]) + int(c.apoyo[1])
            pres = (0.45 if apoyos == 2 else 0.8) * (1.0 - 0.3 * blandura)
            for l in LADOS_I:
                if c.apoyo[l] or apoyos == 0:
                    contacto('pie', LADOS[l], 0.5, 0.5, 0.5, pres)
        elif a.postura == SENTADO:
            blandura, efus = MATERIALES[a.material]
            tm, ef = self.temperatura_aire(), 0.3 * efus
            en_suelo = a.suelo > -0.05
            pres = 0.65 - 0.35 * blandura + (0.1 if en_suelo and not a.cama else 0.0)
            for l in LADOS_I:
                lado = LADOS[l]
                contacto('pierna', lado, 0.5 if en_suelo else 0.8, 0.5, 0.6 if en_suelo else 0.35, pres, tm, ef)
                contacto('tronco', lado, 0.05, 0.5, 0.3, pres, tm, ef)
                if a.respaldo:
                    contacto('tronco', lado, 0.4, 0.5, 0.4, 0.3, tm, ef)
                suela = min(c.tobillo[l][1] - 0.06, c.punta[l][1] - 0.02)
                if en_suelo:
                    contacto('pie', lado, 0.1, 0.5, 0.3, 0.25)
                elif suela - a.suelo < 0.12:
                    contacto('pie', lado, 0.5, 0.5, 0.5, 0.2)
        else:
            ef = 0.3 * MATERIALES['lana'][1]
            for lado in LADOS:
                for parte in ('tronco', 'pierna', 'brazo'):
                    contacto(parte, lado, 0.5, 0.5, 1.0, 0.25, self.calor_cama, ef)
                contacto('tronco', lado, 1.0, 0.5, 0.3, 0.2, self.calor_cama, ef)
                for parte in ('tronco', 'pierna'):
                    contacto(parte, lado, 0.5, 0.0, 1.0, 0.08, self.calor_cama, ef)
        for l in LADOS_I:
            dedos = self.en_mundo(c.dedos[l])
            if self.solido(*dedos):
                xi, yi, zi = (int(math.floor(v)) for v in dedos)
                mat = 'hierba' if yi < 0 else (BLOQUES[self.bloques[xi, yi, zi]][5] or 'madera')
                blandura, efus = MATERIALES[mat]
                rapidez = float(np.linalg.norm(self.vel_mano[l]))
                pres = acota(0.3 + rapidez / 3.0 * (0.5 + 0.5 * min(1.0, 1.0 - blandura)), 0.3, 1.6)
                contacto('mano', LADOS[l], 0.85, 0.5, 0.3, pres, self.temperatura_aire(), efus)
            if self.mano[l] is not None:
                contacto('mano', LADOS[l], 0.6, 0.5, 0.4, 0.3)
        return t

    def vestibulo(self):
        """Velocidad angular de la cabeza y fuerza específica, como Bot.vestibulo (aceleraciones escaladas 9,81/32)."""
        c = self.cin
        f, iz, ar = c.cab_adelante, c.cab_izquierda, c.cab_arriba
        cabeza = self.en_mundo(c.cabeza)
        giro = [0.0, 0.0, 0.0]
        acel = [0.0, 0.0, G]
        vel = np.zeros(3) if self._cab_antes is None else (cabeza - self._cab_antes) / TIC_S
        if self._vest >= 1:
            w = (np.cross(self._ejes_antes[0], f) + np.cross(self._ejes_antes[1], iz)
                 + np.cross(self._ejes_antes[2], ar)) * (0.5 / TIC_S)
            giro = [acota(float(w @ ar), -15.0, 15.0), acota(float(-(w @ iz)), -15.0, 15.0),
                    acota(float(w @ f), -15.0, 15.0)]
        if self._vest >= 2:
            a = (vel - self._vel_cab_antes) / TIC_S * (G / G_MC)
            a[1] += G
            acel = [acota(float(a @ f), -60.0, 60.0), acota(float(a @ iz), -60.0, 60.0), acota(float(a @ ar), -60.0, 60.0)]
        else:
            acel = [G * f[1], G * iz[1], G * ar[1]]
        self._ejes_antes = (f.copy(), iz.copy(), ar.copy())
        self._cab_antes = cabeza
        self._vel_cab_antes = vel if self._vest >= 1 else np.zeros(3)
        self._vest = min(2, self._vest + 1)
        return dict(giro=[round(v, 4) for v in giro], aceleracion=[round(v, 4) for v in acel])


LADOS_I = (IZQ, DER)
