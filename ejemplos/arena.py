# -*- coding: utf-8 -*-
"""
Ejemplo 1: un mundo pequeño con físicas para el cuerpo del cerebro.

Una arena cuadrada de 8 m, vista desde dentro.  El cuerpo es un disco que avanza
empujando con las dos piernas (la diferencia de empuje lo hace girar).  Dentro hay:

    frutas   claras, huelen a «fruta», saben dulces: alimentan e hidratan
    setas    oscuras, huelen a «moho», saben amargas: intoxican
    brasa    brillante, crepita y calienta la piel; tocarla quema (dolor y herida)
    paredes  a franjas, para que haya algo que ver; chocar se nota en la piel

El mundo le da al cuerpo, en cada tic, todo lo que un simulador puede dar: una
imagen por ojo, las fuentes de sonido, la concentración de cada olor en cada fosa
nasal, lo que toca la piel y a qué temperatura, lo que tiene delante de la boca,
y el giro y la aceleración de la cabeza.  Y aplica lo que el cuerpo devuelve: el
par de las articulaciones de las piernas y lo que traga.

    python ejemplos/arena.py [--escala 0.05] [--segundos 60] [--figura arena.png]
    python ejemplos/arena.py --red 127.0.0.1:8765      (con `python -m cerebro.interfaz` en marcha)

No hay nada aprendido de antemano ni ninguna orden externa: lo que el cuerpo haga
es lo que la red produce por sí sola.  Sirve de plantilla para conectar un
simulador de verdad.
"""
import argparse
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

LADO = 8.0                    # m de lado de la arena
RADIO = 0.3                   # m del cuerpo
ANCHO, ALTO = 160, 36         # píxeles de la imagen de cada ojo
CAMPO = (200.0, 90.0)         # grados que abarca (más que la retina, para que los ojos puedan girar)
FRUTA = dict(sabores={'dulce': 0.8}, olor={'fruta': 0.8}, nutrientes=3.0, agua=0.02, volumen=0.25, temperatura=20.0)
SETA = dict(sabores={'amargo': 0.9}, olor={'moho': 0.8}, toxinas=0.25, nutrientes=0.3, volumen=0.15, temperatura=20.0)


class Arena:
    def __init__(self, semilla=1, frutas=6, setas=4):
        self.rng = np.random.default_rng(semilla)
        self.x, self.y, self.rumbo = LADO / 2, LADO / 2, 0.0        # rumbo en radianes, antihorario
        self.v = self.w = self.acel = 0.0
        self.cosas = [self._nueva('fruta') for _ in range(frutas)] + [self._nueva('seta') for _ in range(setas)]
        self.brasa = np.array([LADO * 0.8, LADO * 0.8])
        self.cuenta = dict(frutas=0, setas=0, choques=0, quemaduras=0, metros=0.0)
        self._tocaba = self._quemaba = False

    def _nueva(self, tipo):
        return dict(tipo=tipo, p=self.rng.uniform(0.6, LADO - 0.6, 2))

    # ------------------------------------------------------------------ lo que el cuerpo percibe
    def _imagen(self, ox, oy):
        """Vista en primera persona desde (ox, oy): una columna por dirección, la altura aparente por la distancia."""
        az = (np.arange(ANCHO) + 0.5) / ANCHO * CAMPO[0] - CAMPO[0] / 2            # + a la derecha
        fi = self.rumbo - np.radians(az)
        dx, dy = np.cos(fi), np.sin(fi)
        with np.errstate(divide='ignore', invalid='ignore'):                        # distancia a las cuatro paredes
            tx = np.where(dx > 0, (LADO - ox) / dx, np.where(dx < 0, -ox / dx, np.inf))
            ty = np.where(dy > 0, (LADO - oy) / dy, np.where(dy < 0, -oy / dy, np.inf))
            d = np.minimum(tx, ty)
            s = np.where(tx < ty, oy + d * dy, ox + d * dx)                         # posición a lo largo de la pared
        lum = 0.30 + 0.25 * (np.floor(s / 1.0) % 2)                                 # franjas de 1 m
        medio = np.full(ANCHO, 1.0)                                                 # semialtura del objeto visto (m)
        objetos = [(c['p'], 0.14, 0.95 if c['tipo'] == 'fruta' else 0.02, 0.14) for c in self.cosas]
        objetos.append((self.brasa, 0.25, 1.0, 0.25))
        for p, r, L, h in objetos:
            px, py = p[0] - ox, p[1] - oy
            b = px * dx + py * dy
            disc = b * b - (px * px + py * py - r * r)
            t = b - np.sqrt(np.maximum(disc, 0.0))
            ve = (disc > 0) & (t > 0.05) & (t < d)
            d, lum, medio = np.where(ve, t, d), np.where(ve, L, lum), np.where(ve, h, medio)
        el = (0.5 - (np.arange(ALTO) + 0.5) / ALTO) * CAMPO[1]                      # + arriba
        img = np.where(el[:, None] > 0, 0.45, 0.22) * np.ones((ALTO, ANCHO))        # cielo y suelo
        alto_ang = np.degrees(np.arctan2(medio, d))
        # cada objeto ocupa, a un lado y otro del horizonte, el ángulo que subtiende su semialtura
        img = np.where(np.abs(el[:, None]) < alto_ang[None, :], lum[None, :], img)
        return img.astype(np.float32)

    def observar(self):
        c, s = math.cos(self.rumbo), math.sin(self.rumbo)
        izq = np.array([-s, c])                                    # vector unitario hacia la izquierda del cuerpo
        obs = {'ambiente': {'temperatura': 22.0}}
        cabeza = np.array([self.x + 0.25 * c, self.y + 0.25 * s])
        obs['vista'] = {'I': self._imagen(*(cabeza + 0.03 * izq)), 'D': self._imagen(*(cabeza - 0.03 * izq)),
                        'campo': list(CAMPO), 'proyeccion': 'angular', 'mirada': 'recorte'}
        # olfato: cada olor decae con la distancia (1,5 m); una fosa a cada lado de la nariz
        olf = {}
        for lado, sg in (('I', 1.0), ('D', -1.0)):
            nariz = cabeza + 0.04 * sg * izq
            o = {}
            for cosa in self.cosas:
                k = 'fruta' if cosa['tipo'] == 'fruta' else 'moho'
                o[k] = o.get(k, 0.0) + math.exp(-float(np.hypot(*(cosa['p'] - nariz))) / 1.5)
            o['humo'] = math.exp(-float(np.hypot(*(self.brasa - nariz))) / 1.5)
            olf[lado] = {k: min(1.0, v) for k, v in o.items()}
        obs['olfato'] = olf
        # oído: la brasa crepita (ruido de 1 a 8 kHz, 55 dB a 1 m)
        rel = self.brasa - cabeza
        dist = float(np.hypot(*rel))
        azimut = -math.degrees(math.atan2(rel @ izq, rel @ np.array([c, s])))       # + a la derecha
        obs['oido'] = {'fuentes': [dict(bandas_db=[-40] * 6 + [55] * 6, azimut=azimut, distancia=dist)]}
        # piel: el calor de la brasa por radiación, y el contacto con ella
        calor = 8.0 / max(dist, 0.3) ** 2                      # °C que sube la piel: tibio a 1 m, quema al tocar
        lado_brasa = 'I' if rel @ izq > 0 else 'D'
        obs['temperatura_piel'] = {f'cara_{l}': 33.0 + calor * (1.0 if l == lado_brasa else 0.6) for l in 'ID'}
        obs['temperatura_piel'][f'tronco_{lado_brasa}'] = 33.0 + calor
        obs['tacto'], obs['dolor'], obs['sucesos'] = [], [], []
        quema = dist < RADIO + 0.25
        if quema:
            obs['dolor'].append(dict(parte='tronco', lado=lado_brasa, intensidad=1.0))
            if not self._quemaba:
                obs['sucesos'].append(dict(tipo='herir', region=f'tronco_{lado_brasa}', cantidad=0.15))
                self.cuenta['quemaduras'] += 1
        self._quemaba = quema
        # paredes: presión en la piel del lado que choca
        toca = False
        for nx, ny, hueco in ((1, 0, LADO - self.x), (-1, 0, self.x), (0, 1, LADO - self.y), (0, -1, self.y)):
            if hueco < RADIO + 0.02:
                toca = True
                frente, lateral = nx * c + ny * s, nx * izq[0] + ny * izq[1]
                if frente > 0.7:
                    obs['tacto'].append(dict(parte='V2', lado='ambos', presion=0.8))
                else:
                    obs['tacto'].append(dict(parte='tronco', lado='I' if lateral > 0 else 'D', presion=0.8))
        if toca and not self._tocaba:
            self.cuenta['choques'] += 1
        self._tocaba = toca
        # boca: lo que queda justo delante (a menos de 20 cm de los labios)
        self._delante = None
        for cosa in self.cosas:
            if np.hypot(*(cosa['p'] - cabeza)) < 0.2 + 0.14:
                self._delante = cosa
                obs['boca'] = {'alimento': FRUTA if cosa['tipo'] == 'fruta' else SETA}
                break
        obs['cabeza'] = {'giro': [self.w, 0.0, 0.0], 'aceleracion': [self.acel, self.v * self.w, 9.81]}
        return obs

    # ------------------------------------------------------------------ lo que el cuerpo hace
    def actuar(self, accion, dt_ms):
        dt = dt_ms * 1e-3
        art = accion['articulaciones']
        empuje = {}
        for lado in 'ID':        # extender la pierna empuja: par negativo (extensor > flexor) de cadera, rodilla y tobillo
            p = np.mean([art[f'{seg}_{lado}']['par'] for seg in ('cadera', 'rodilla', 'tobillo')])
            empuje[lado] = max(0.0, -p - 0.03)
        acel = 12.0 * (empuje['I'] + empuje['D']) - 2.4 * self.v
        self.w += dt * (20.0 * (empuje['D'] - empuje['I']) - 4.0 * self.w)          # la pierna derecha gira a la izquierda
        self.v += dt * acel
        self.acel = acel
        self.rumbo = (self.rumbo + dt * self.w + math.pi) % (2 * math.pi) - math.pi
        nx = self.x + dt * self.v * math.cos(self.rumbo)
        ny = self.y + dt * self.v * math.sin(self.rumbo)
        self.cuenta['metros'] += abs(self.v) * dt
        self.x, self.y = float(np.clip(nx, RADIO, LADO - RADIO)), float(np.clip(ny, RADIO, LADO - RADIO))
        if (self.x, self.y) != (nx, ny):
            self.v *= 0.2                                                           # el choque frena
        if accion['boca'].get('tragado') and self._delante is not None:
            self.cuenta['frutas' if self._delante['tipo'] == 'fruta' else 'setas'] += 1
            self.cosas[self.cosas.index(self._delante)] = self._nueva(self._delante['tipo'])
            self._delante = None


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(description='Arena con físicas para el cuerpo del cerebro.')
    p.add_argument('--escala', type=float, default=0.05)
    p.add_argument('--estado')
    p.add_argument('--segundos', type=float, default=60.0)
    p.add_argument('--dt', type=int, default=20)
    p.add_argument('--compresion', type=float, default=60.0)
    p.add_argument('--red', help='HOST:PUERTO de un servidor `python -m cerebro.interfaz` ya en marcha')
    p.add_argument('--figura', help='guarda la trayectoria en este PNG')
    a = p.parse_args()

    if a.red:
        from cerebro.interfaz.protocolo import Cliente
        host, puerto = a.red.rsplit(':', 1)
        cuerpo = Cliente(host, int(puerto), nombre='arena')
        cuerpo.configurar(dt_ms=a.dt)
        print(f"conectado: red de {cuerpo.manifiesto['red']['neuronas']:,} neuronas")
    else:
        from cerebro.interfaz import Cuerpo
        from cerebro.interfaz.__main__ import cerebro_adulto
        cuerpo = Cuerpo(cerebro_adulto(a.escala, a.estado), dt_ms=a.dt, compresion=a.compresion)

    mundo = Arena()
    camino = []
    t0 = time.time()
    pasos = int(a.segundos * 1000 / a.dt)
    for k in range(pasos):
        accion = cuerpo.paso(mundo.observar(), a.dt)
        mundo.actuar(accion, a.dt)
        camino.append((mundo.x, mundo.y))
        if (k + 1) % int(5000 / a.dt) == 0:
            i, c = accion.get('interno') or {}, mundo.cuenta
            energia, enf = i.get('energia', {}), i.get('enfermedad', {})
            print(f"t {accion['t_ms'] / 1000:6.1f} s | pos ({mundo.x:4.1f}, {mundo.y:4.1f}) rumbo {math.degrees(mundo.rumbo):+5.0f}° "
                  f"| {c['metros']:5.1f} m, {c['frutas']} frutas, {c['setas']} setas, {c['choques']} choques, {c['quemaduras']} quemaduras "
                  f"| glucosa {energia.get('glucosa', float('nan')):.2f} hambre {energia.get('hambre', float('nan')):.2f} "
                  f"malestar {enf.get('malestar', float('nan')):.2f} dolor {accion['sentidos']['dolor']:.3f}", flush=True)
    real = time.time() - t0
    print(f'{a.segundos:.0f} s simulados en {real:.0f} s reales ({real / a.segundos:.2f} s reales por segundo simulado)')
    if a.red:
        cuerpo.cerrar()
    if a.figura:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(5, 5))
        cam = np.array(camino)
        ax.plot(cam[:, 0], cam[:, 1], lw=0.8, color='#3366aa')
        for cosa in mundo.cosas:
            ax.plot(*cosa['p'], 'o', color='#e0a000' if cosa['tipo'] == 'fruta' else '#553311', ms=7)
        ax.plot(*mundo.brasa, '*', color='#dd2200', ms=16)
        ax.set(xlim=(0, LADO), ylim=(0, LADO), aspect='equal', title='Trayectoria del cuerpo en la arena')
        fig.savefig(a.figura, dpi=120)
        print('figura guardada en', a.figura)


if __name__ == '__main__':
    main()
