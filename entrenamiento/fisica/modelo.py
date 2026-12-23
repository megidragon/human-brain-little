# -*- coding: utf-8 -*-
"""
La geometría de un cuerpo de MuJoCo, leída de su archivo: dónde queda cada parte con unos ángulos dados, y qué
ángulos hacen falta para llevarla a un sitio.  Es lo que necesita un maestro para saber cómo se hace algo.

Solo cinemática y pesos, y solo lo que usan los cuerpos del simulador (bisagras, guías y un cuerpo suelto).  La física es
cosa del simulador.  Todo en metros, kilogramos y radianes.
"""
import math
import xml.etree.ElementTree as ET
from typing import NamedTuple

import numpy as np


def _numeros(texto, por_omision):
    return np.array([float(v) for v in texto.split()] if texto else por_omision, float)


def giro(eje, angulo):
    """Matriz de un giro alrededor de un eje unitario (Rodrigues)."""
    x, y, z = eje
    c, s = math.cos(angulo), math.sin(angulo)
    k = 1.0 - c
    return np.array([[c + x * x * k, x * y * k - z * s, x * z * k + y * s],
                     [y * x * k + z * s, c + y * y * k, y * z * k - x * s],
                     [z * x * k - y * s, z * y * k + x * s, c + z * z * k]])


def de_cuaternion(q):
    w, x, y, z = np.asarray(q, float) / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


def de_euler(grados):
    """El orden de MuJoCo por omisión: x, y, z, cada uno sobre los ejes ya girados."""
    a = np.radians(grados)
    return giro((1, 0, 0), a[0]) @ giro((0, 1, 0), a[1]) @ giro((0, 0, 1), a[2])


class Giro(NamedTuple):
    nombre: str
    tipo: str            # hinge, slide o free
    eje: np.ndarray
    lugar: np.ndarray    # por dónde pasa el eje, en el marco del cuerpo
    minimo: float
    maximo: float
    inercia: float       # la que se le añade al propio giro
    rigidez: float       # par por radián con que los tejidos lo devuelven a `reposo`
    reposo: float


class Parte(NamedTuple):
    nombre: str
    padre: int           # su sitio en la lista; -1, el mundo
    lugar: np.ndarray
    marco: np.ndarray
    giros: tuple
    masa: float
    centro: np.ndarray   # el de su masa, en su marco


class Modelo:
    """Las partes de un modelo, del mundo hacia las puntas."""

    def __init__(self, ruta):
        raiz = ET.parse(ruta).getroot()
        clases, piezas = {}, {}

        def leer_clases(nodo, giro_de, pieza_de):
            for tabla, etiqueta, heredado in ((clases, 'joint', giro_de), (piezas, 'geom', pieza_de)):
                propio = dict(heredado)
                for j in nodo.findall(etiqueta):
                    propio.update(j.attrib)
                tabla[nodo.get('class') or 'main'] = propio
            for hija in nodo.findall('default'):
                leer_clases(hija, clases[nodo.get('class') or 'main'], piezas[nodo.get('class') or 'main'])
        for d in raiz.findall('default'):
            leer_clases(d, {}, {})

        def peso(b):
            """(kilos, centro) de las piezas de una parte."""
            masas, centros = [], []
            for g in b.findall('geom'):
                a = {**piezas.get(g.get('class') or 'main', {}), **g.attrib}
                masas.append(float(a.get('mass', 0.0)))
                centros.append(_numeros(a['fromto'], None).reshape(2, 3).mean(0) if 'fromto' in a else _numeros(a.get('pos'), (0, 0, 0)))
            total = sum(masas)
            return total, np.average(centros, axis=0, weights=masas) if total else np.zeros(3)
        self.partes, self.giros = [], {}

        def leer(nodo, padre):
            for b in nodo.findall('body'):
                giros = []
                for j in b:
                    if j.tag not in ('joint', 'freejoint'):
                        continue
                    a = {**clases.get(j.get('class') or 'main', {}), **j.attrib}
                    tipo = 'free' if j.tag == 'freejoint' else a.get('type', 'hinge')
                    eje = _numeros(a.get('axis'), (0, 0, 1))
                    lim = _numeros(a.get('range'), (-1e9, 1e9))
                    if tipo == 'hinge' and 'range' in a:
                        lim = np.radians(lim)
                    g = Giro(a.get('name', ''), tipo, eje / np.linalg.norm(eje), _numeros(a.get('pos'), (0, 0, 0)), *map(float, lim),
                             float(a.get('armature', 0.0)), float(a.get('stiffness', 0.0)), math.radians(float(a.get('springref', 0.0))))
                    giros.append(g)
                    self.giros[g.nombre] = g
                marco = de_cuaternion(_numeros(b.get('quat'), None)) if b.get('quat') else de_euler(_numeros(b.get('euler'), (0, 0, 0)))
                self.partes.append(Parte(b.get('name', ''), padre, _numeros(b.get('pos'), (0, 0, 0)), marco, tuple(giros), *peso(b)))
                leer(b, len(self.partes) - 1)
        leer(raiz.find('worldbody'), -1)
        self.indice = {p.nombre: i for i, p in enumerate(self.partes)}
        self.de_quien = {g.nombre: i for i, p in enumerate(self.partes) for g in p.giros}         # qué parte mueve cada giro

    def camino(self, parte):
        """Las partes que hay del mundo a una, en orden."""
        i, camino = self.indice[parte], []
        while i >= 0:
            camino.append(i)
            i = self.partes[i].padre
        return camino[::-1]

    def lugar(self, parte, q, base=None, desde=None):
        """(posición, matriz) de una parte.  `q`: {articulación: radianes o metros}; lo que falte, 0.

        base    (posición, matriz) del cuerpo suelto, si no está en la que dice el archivo
        desde   nombre de una parte: la respuesta va en su marco, sin contar lo que hay antes"""
        p, R = np.zeros(3), np.eye(3)
        camino = self.camino(parte)
        if desde is not None:
            camino = camino[camino.index(self.indice[desde]) + 1:]
        for i in camino:
            parte = self.partes[i]
            if base is not None and any(g.tipo == 'free' for g in parte.giros):
                p, R = np.array(base[0], float), np.array(base[1], float)
                continue
            p, R = p + R @ parte.lugar, R @ parte.marco
            for g in parte.giros:
                v = q.get(g.nombre, 0.0)
                if g.tipo == 'slide':
                    p = p + R @ (g.eje * v)
                elif g.tipo == 'hinge':
                    centro = p + R @ g.lugar
                    R = R @ giro(g.eje, v)
                    p = centro - R @ g.lugar
        return p, R

    def lugares(self, q, base=None):
        """(posición, matriz) de todas las partes, en orden, y {giro: (por dónde pasa, eje)} en el mundo."""
        todas, ejes = [], {}
        for parte in self.partes:
            p, R = todas[parte.padre] if parte.padre >= 0 else (np.zeros(3), np.eye(3))
            if base is not None and any(g.tipo == 'free' for g in parte.giros):
                todas.append((np.array(base[0], float), np.array(base[1], float)))
                continue
            p, R = p + R @ parte.lugar, R @ parte.marco
            for g in parte.giros:
                v = q.get(g.nombre, 0.0)
                if g.tipo == 'slide':
                    p = p + R @ (g.eje * v)
                elif g.tipo == 'hinge':
                    centro = p + R @ g.lugar
                    ejes[g.nombre] = centro, R @ g.eje
                    R = R @ giro(g.eje, v)
                    p = centro - R @ g.lugar
            todas.append((p, R))
        return todas, ejes

    def cuelga_de(self, parte):
        """Los índices de una parte y de todo lo que se mueve con ella."""
        i = self.indice[parte] if isinstance(parte, str) else parte
        dentro = {i}
        for j in range(i + 1, len(self.partes)):
            if self.partes[j].padre in dentro:
                dentro.add(j)
        return sorted(dentro)

    def recortar(self, nombre, valor):
        g = self.giros[nombre]
        return min(g.maximo, max(g.minimo, valor))

    def buscar(self, metas, q, mueve, base=None, vueltas=40, descanso=None, peso_descanso=0.02):
        """Los ángulos que cumplen unas metas, moviendo solo las articulaciones `mueve` (mínimos cuadrados amortiguados).

        metas      funciones(q) -> vector de lo que falta, en metros o radianes ya pesados
        descanso   {articulación: ángulo preferido}, para elegir entre las muchas posturas que valen
        Devuelve (q nuevo, lo que falta al final sin contar el descanso)."""
        q = dict(q)
        x = np.array([q.get(n, 0.0) for n in mueve], float)
        lim = np.array([(self.giros[n].minimo, self.giros[n].maximo) for n in mueve])
        x = np.clip(x, lim[:, 0], lim[:, 1])
        ref = np.array([(descanso or {}).get(n, v) for n, v in zip(mueve, x)], float)

        def falta(x):
            q.update(zip(mueve, x))
            return np.concatenate([np.atleast_1d(m(q)) for m in metas])

        mu = 1e-3
        r = falta(x)
        coste = r @ r + peso_descanso ** 2 * np.sum((x - ref) ** 2)
        for _ in range(vueltas):
            J = np.stack([(falta(x + np.eye(len(x))[i] * 1e-4) - r) / 1e-4 for i in range(len(x))], axis=1)
            A = J.T @ J + (mu + peso_descanso ** 2) * np.eye(len(x))
            paso = np.linalg.solve(A, -J.T @ r - peso_descanso ** 2 * (x - ref))
            nuevo = np.clip(x + paso, lim[:, 0], lim[:, 1])
            rn = falta(nuevo)
            cn = rn @ rn + peso_descanso ** 2 * np.sum((nuevo - ref) ** 2)
            if cn < coste:
                mejora, x, r, coste, mu = coste - cn, nuevo, rn, cn, mu * 0.3
                if mejora < 1e-10:
                    break
            else:
                mu *= 10.0
                if mu > 1e6:
                    break
        falta(x)
        return q, r
