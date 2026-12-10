# -*- coding: utf-8 -*-
"""
La imagen que llega a la retina en el mundo de entrenamiento.

Es un trazado de rayos como el del mod de Minecraft (Vision.java).  La imagen está fija a la
cabeza, es equiangular (proyección 'angular': cada píxel abarca los mismos grados) y cubre
210° x 160°: lo que los ojos pueden recorrer más el campo de la retina.  El cuerpo recorta en ella
lo que ve cada ojo ('mirada': 'recorte').

Es luminancia, no color.  En cada bloque entran:
- el color del bloque;
- la luz que le llega: el cielo según la hora y el fuego de la casa;
- el sombreado por cara de Minecraft;
- la niebla de la distancia.

También se ven el cielo con el sol y la luna, los objetos (cajas con la luz de donde están) y el
cuerpo propio sin la cabeza (piezas orientadas: brazos, manos, piernas, tronco).

Igual que en el mod, hay un solo punto de vista para los dos ojos y no hay sombras proyectadas
ni texturas.
"""
import math

import numpy as np
from numba import njit


def direcciones(grados_por_pixel=3.0, campo_h=210.0, campo_v=160.0):
    """Dirección de cada píxel en los ejes de la cabeza (derecha, arriba, adelante), como en el mod."""
    ancho = max(8, int(round(campo_h / grados_por_pixel)))
    alto = max(6, int(round(campo_v / grados_por_pixel)))
    fila = (np.arange(alto) + 0.5) / alto
    col = (np.arange(ancho) + 0.5) / ancho
    el = np.radians((0.5 - fila) * campo_v)[:, None]
    az = np.radians((col - 0.5) * campo_h)[None, :]
    dr = (np.cos(el) * np.sin(az)).ravel()
    du = (np.sin(el) * np.ones_like(az)).ravel()
    df = (np.cos(el) * np.cos(az)).ravel()
    return ancho, alto, dr, du, df


@njit(cache=True)
def brillo(luz):
    """La curva de brillo de Minecraft (luz 0-15 -> 0-1)."""
    b = luz / 15.0
    return b / (4.0 - 3.0 * b)


@njit(cache=True)
def _suave(a, b, x):
    t = (x - a) / (b - a)
    t = 0.0 if t < 0.0 else (1.0 if t > 1.0 else t)
    return t * t * (3.0 - 2.0 * t)


@njit(cache=True)
def _caja(ox, oy, oz, dx, dy, dz, x0, y0, z0, x1, y1, z1, t_min, t_max):
    """Distancia a la que el rayo entra en la caja alineada con los ejes (o -1) y eje de esa cara."""
    t0, t1, eje = t_min, t_max, -1
    for k in range(3):
        if k == 0:
            o, d, a, b = ox, dx, x0, x1
        elif k == 1:
            o, d, a, b = oy, dy, y0, y1
        else:
            o, d, a, b = oz, dz, z0, z1
        if abs(d) < 1e-12:
            if o < a or o > b:
                return -1.0, -1
        else:
            ta, tb = (a - o) / d, (b - o) / d
            if ta > tb:
                ta, tb = tb, ta
            if ta > t0:
                t0, eje = ta, k
            if tb < t1:
                t1 = tb
            if t0 > t1:
                return -1.0, -1
    return t0, eje


@njit(cache=True)
def _pieza(ox, oy, oz, dx, dy, dz, p, t_max):
    """Choque con una caja orientada p = [centro(3), eje u(3), eje v(3), eje w(3), mitades(3), lum]: (t, sombreado)."""
    rx, ry, rz = ox - p[0], oy - p[1], oz - p[2]
    t0, t1 = 0.0, t_max
    nx = ny = nz = 0.0
    for k in range(3):
        ax, ay, az = p[3 + 3 * k], p[4 + 3 * k], p[5 + 3 * k]
        h = p[12 + k]
        o = rx * ax + ry * ay + rz * az
        d = dx * ax + dy * ay + dz * az
        if abs(d) < 1e-12:
            if o < -h or o > h:
                return -1.0, 0.0
        else:
            ta, tb = (-h - o) / d, (h - o) / d
            if ta > tb:
                ta, tb = tb, ta
            if ta > t0:
                t0 = ta
                s = -1.0 if d > 0 else 1.0                 # la cara que mira hacia el ojo
                nx, ny, nz = s * ax, s * ay, s * az
            if tb < t1:
                t1 = tb
            if t0 > t1:
                return -1.0, 0.0
    sombra = nx * nx * 0.6 + nz * nz * 0.8 + ny * ny * (1.0 if ny > 0 else 0.5)
    return t0, sombra


@njit(cache=True, fastmath=True)
def trazar(img, ox, oy, oz, fx, fy, fz, ux, uy, uz, rx, ry, rz, dr, du, df,
           bloques, caja_bloque, lum_bloque, emision, luz_cielo, luz_bloque, oscurece, lum_suelo,
           cajas, n_cajas, piezas, n_piezas, lum_cielo, lum_niebla, sol_x, sol_y, luna_x, luna_y, alcance):
    """Llena img (alto x ancho, 0-255) desde el ojo (o) con los ejes de la cabeza: f adelante, u arriba, r derecha.

    bloques[x, y, z]: tipo de bloque (0 = aire) en celdas de 1 m sobre el suelo, que es el plano y = 0;
    caja_bloque[tipo] = [x0, y0, z0, x1, y1, z1] de su forma dentro de la celda (la celda entera: forma completa);
    lum_bloque y emision por tipo; luz_cielo y luz_bloque: 0-15 por celda; lum_suelo[x, z]: el color del suelo;
    cajas[n, 7]: objetos (x0, y0, z0, x1, y1, z1, luminancia ya iluminada); piezas[n, 16]: cajas orientadas."""
    W, H, L = bloques.shape[0], bloques.shape[1], bloques.shape[2]
    n = dr.shape[0]
    plano = img.ravel()
    for i in range(n):
        dx = dr[i] * rx + du[i] * ux + df[i] * fx
        dy = dr[i] * ry + du[i] * uy + df[i] * fy
        dz = dr[i] * rz + du[i] * uz + df[i] * fz
        norma = math.sqrt(dx * dx + dy * dy + dz * dz)
        dx /= norma
        dy /= norma
        dz /= norma
        # ---- lo más cercano entre los objetos y las piezas del cuerpo
        t_obj = alcance
        lum_obj = -1.0
        for c in range(n_cajas):
            t, eje = _caja(ox, oy, oz, dx, dy, dz, cajas[c, 0], cajas[c, 1], cajas[c, 2], cajas[c, 3], cajas[c, 4],
                           cajas[c, 5], 0.0, t_obj)
            if t >= 0.0 and t < t_obj:
                t_obj = t
                lum_obj = cajas[c, 6]
        for c in range(n_piezas):
            t, sombra = _pieza(ox, oy, oz, dx, dy, dz, piezas[c], t_obj)
            if t >= 0.0 and t < t_obj:
                t_obj = t
                lum_obj = piezas[c, 15] * sombra
        # ---- el suelo
        t_suelo = 1e30
        if dy < -1e-9:
            t_suelo = -oy / dy
        limite = t_obj if t_obj < alcance else alcance
        if t_suelo < limite:
            limite = t_suelo
        # ---- los bloques: recorrido de celdas (Amanatides y Woo), como en el mod
        x, y, z = int(math.floor(ox)), int(math.floor(oy)), int(math.floor(oz))
        sx = 1 if dx > 0 else -1
        sy = 1 if dy > 0 else -1
        sz = 1 if dz > 0 else -1
        tdx = abs(1.0 / dx) if abs(dx) > 1e-12 else 1e30
        tdy = abs(1.0 / dy) if abs(dy) > 1e-12 else 1e30
        tdz = abs(1.0 / dz) if abs(dz) > 1e-12 else 1e30
        tmx = ((x + 1 - ox) if dx > 0 else (ox - x)) * tdx if abs(dx) > 1e-12 else 1e30
        tmy = ((y + 1 - oy) if dy > 0 else (oy - y)) * tdy if abs(dy) > 1e-12 else 1e30
        tmz = ((z + 1 - oz) if dz > 0 else (oz - z)) * tdz if abs(dz) > 1e-12 else 1e30
        t = 0.0
        cara = -1
        primero = True
        px, py, pz = x, y, z
        lum_hit = -1.0
        t_hit = limite
        while t < limite:
            fuera = x < 0 or x >= W or z < 0 or z >= L or y >= H or y < 0
            if fuera:
                if (x < 0 and dx <= 0) or (x >= W and dx >= 0) or (z < 0 and dz <= 0) or (z >= L and dz >= 0) \
                        or (y >= H and dy >= 0) or (y < 0 and dy <= 0):
                    break                                       # fuera del mundo y alejándose: solo suelo y cielo
            else:
                b = bloques[x, y, z]
                if b != 0:
                    cb = caja_bloque[b]
                    completo = cb[0] <= 0.01 and cb[1] <= 0.01 and cb[2] <= 0.01 and cb[3] >= 0.99 \
                        and cb[4] >= 0.99 and cb[5] >= 0.99
                    if not (primero and completo):
                        if completo:
                            tc, ec = t, cara
                        else:
                            tc, ec = _caja(ox, oy, oz, dx, dy, dz, x + cb[0], y + cb[1], z + cb[2], x + cb[3], y + cb[4],
                                           z + cb[5], t, t + 1.8)
                        if tc >= 0.0 and tc < limite:
                            if completo:
                                lx, ly, lz = px, py, pz
                            else:
                                lx, ly, lz = x, y, z
                            luz = 15.0 - oscurece
                            if 0 <= lx < W and 0 <= lz < L and 0 <= ly < H:
                                luz = max(luz_bloque[lx, ly, lz], luz_cielo[lx, ly, lz] - oscurece)
                            luz = max(luz, emision[b])
                            if luz < 0.0:
                                luz = 0.0
                            if ec == 0:
                                sombra = 0.6
                            elif ec == 2:
                                sombra = 0.8
                            elif ec == 1:
                                sombra = 0.5 if dy > 0 else 1.0
                            else:
                                sombra = 0.85
                            lum_hit = lum_bloque[b] * sombra * (0.03 + 0.97 * brillo(luz))
                            if emision[b] > 0:
                                lum_hit = max(lum_hit, lum_bloque[b] * emision[b] / 15.0)
                            t_hit = tc
                            break
            primero = False
            px, py, pz = x, y, z
            if tmx <= tmy and tmx <= tmz:
                x += sx
                t = tmx
                tmx += tdx
                cara = 0
            elif tmy <= tmz:
                y += sy
                t = tmy
                tmy += tdy
                cara = 1
            else:
                z += sz
                t = tmz
                tmz += tdz
                cara = 2
        # ---- qué se ve
        if lum_hit >= 0.0:
            lum = lum_hit
            tf = t_hit
        elif lum_obj >= 0.0 and t_obj <= t_suelo:
            lum = lum_obj
            tf = t_obj
        elif t_suelo <= alcance:
            gx, gz = ox + dx * t_suelo, oz + dz * t_suelo
            ix, iz = int(math.floor(gx)), int(math.floor(gz))
            luz = 15.0 - oscurece
            ls = lum_suelo[0, 0]
            if 0 <= ix < W and 0 <= iz < L:
                luz = max(luz_bloque[ix, 0, iz], luz_cielo[ix, 0, iz] - oscurece)
                ls = lum_suelo[ix, iz]
            if luz < 0.0:
                luz = 0.0
            lum = ls * (0.03 + 0.97 * brillo(luz))
            tf = t_suelo
        else:
            if dy > 0:
                lum = lum_niebla + (lum_cielo - lum_niebla) * _suave(0.0, 0.35, dy)
            else:
                lum = lum_niebla * 0.85
            if sol_y > -0.05 and dx * sol_x + dy * sol_y > 0.9976:       # disco de unos 4° de radio
                lum = max(lum, 1.0)
            if luna_y > -0.05 and dx * luna_x + dy * luna_y > 0.9986:
                lum = max(lum, 0.45)
            tf = -1.0
        if tf >= 0.0:
            k = _suave(0.55 * alcance, alcance, tf)
            lum = lum * (1.0 - k) + lum_niebla * k
        v = lum * 255.0
        plano[i] = 0 if v < 0 else (255 if v > 255 else int(v + 0.5))


def cielo(hora):
    """Luz del cielo a esa hora de Minecraft (0-24000; 6000 = mediodía): (oscurece 0-11, luminancia del cielo y de
    la niebla, dirección del sol y de la luna en el plano este-oeste).  Como en Minecraft con tiempo despejado."""
    f = (hora / 24000.0 - 0.25) % 1.0
    f = f + (1.0 - (math.cos(f * math.pi) + 1.0) / 2.0 - f) / 3.0          # el ángulo del sol de Minecraft
    k = min(1.0, max(0.0, math.cos(f * 2.0 * math.pi) * 2.0 + 0.5))
    oscurece = int((1.0 - k) * 11.0)
    factor = max(0.12, k)
    a = f * 2.0 * math.pi
    sol = (-math.sin(a), math.cos(a))
    luna = (math.sin(a), -math.cos(a))
    return oscurece, 0.64 * factor, 0.84 * factor, sol, luna
