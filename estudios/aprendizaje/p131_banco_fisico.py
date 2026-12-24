# -*- coding: utf-8 -*-
"""P131. Banco en el simulador de física: ¿con qué regla aprende una microzona a sostener, a mirar y a alcanzar?

El cuerpo, las lecciones, el maestro y los exámenes son los de verdad (entrenamiento/fisica).  El cerebro se cambia por lo que hay en el circuito
de las microzonas, a tasas, como en p112_banco.py: así diez minutos de práctica son tres de reloj, y caben varios a la vez.

  musgosas     de cada articulación que se siente, cuánto está doblada y cómo de deprisa va, en neuronas con ruido de Poisson.  `siente`: cuáles
               (`propio`, solo lo que se aprende; `oido`, además la inclinación y el giro de la cabeza; `todo`, además dónde está la cosa)
  granulosas   cada una junta 4 musgosas al azar y dispara por encima de su media, a `hzg` Hz
  Purkinje     una por músculo.  Lo que baja de su tasa de siempre tensa el músculo, como mucho `mando`; a eso se suma el `tono`
               `curva=0.27`: en vez de en proporción, como en el cerebro (p130_tensar.py): 0,1 sin aprender, media fuerza con un quinto menos
               del peso de las fibras, y 0,87 como mucho
  tardanza     la orden llega `retraso` ms después, y por un filtro de `lento` ms: lo medido en el cerebro (gy1, 200-300 ms en total)
  temblor      `tiembla`: cuánto se aparta la orden de su media a media fuerza, a golpes de 200 ms (en el cerebro, de 0,10 a 0,20)
  reflejo      `refl`: cuánta fuerza más hace un músculo por cada radián que lo estiran, 20 ms después y por el filtro de 80 ms; crece con su
               tensión y está entero desde 0,4, como el del genoma (opciones `mio` y `gam`)
  trepadora    `base_cf` Hz en reposo y hasta 12 con lo que empuja el maestro hacia donde tira ese músculo

La regla, en cada espiga de fibra paralela:     w -= eta · (propia + k · contraria - afloja),   con k = b mientras la contraria avisa de un error, y -1 si no
  b = -1                 la del motor de fábrica («signo»): lo que gana un músculo lo pierde su contrario
  b = 0                  cada uno aprende solo de su error
  b > 0                  la de Franklin y cols. (2008), en V: el error de cualquiera de los dos tensa a los dos, más al suyo; con `afloja` > 0, sin
                         errores se aflojan los dos poco a poco

    python p131_banco_fisico.py LECCION variante [variante…] [minutos=10] [semillas=1,2] [salida=NOMBRE]

Cada variante, sus opciones separadas por comas: b=-1   b=0.33,afloja=0.02
"""
import copy
import itertools
import json
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
from entrenamiento.fisica.maestro import CARGA                      # noqa: E402

DT = 0.02
AVISA = 0.15                                           # con qué parte del aviso entero la oliva contraria cuenta como error y no como fondo


class Tasas:
    """El alumno a tasas."""
    nombre = 'tasas'
    OP = dict(b=-1.0, afloja=0.0, eta=0.02, siente='propio', n=1500, hzg=3.0, mando=0.5, tono=0.07, retraso=100.0, lento=150.0, base_cf=1.0, cf_max=12.0, husos=10,
              cons=120.0, vuelta=15.0, pre=0.0, ruido=1.0, w0=0.5, plazo=80.0, fuga=0.0,
              tiembla=0.0, refl=0.0, curva=0.0)

    def __init__(self, juntas, semilla=1, **op):
        o = {**self.OP, **op}
        self.o, self.juntas, self.rng = o, list(juntas), np.random.default_rng(semilla)
        r = np.random.default_rng(100 + semilla)
        self.J = len(self.juntas)
        self.ns = {'propio': 4 * self.J, 'oido': 4 * self.J + 4, 'todo': 4 * self.J + 8}[o['siente']]
        self.N = int(o['n'])
        self.con = r.integers(0, self.ns, (self.N, 4))
        self.W = np.full((2 * self.J, self.N), o['w0'], np.float32)      # flexor y extensor de cada articulación
        self.WL = self.W.copy()
        self.mu, self.des, self.media = np.full(self.N, 0.8), np.full(self.N, 0.2), np.zeros(self.N, np.float32)
        self.aprende = True
        self.empezar()

    def empezar(self):
        o = self.o
        self.cola = [np.zeros(2 * self.J)] * max(1, round(o['retraso'] / 20))
        self.x, self.y, self.tr = np.zeros(2 * self.J), np.zeros(2 * self.J), np.zeros(2 * self.J)
        self.nz, self.rf, self.u, self.q0 = np.zeros(2 * self.J), np.zeros(2 * self.J), np.zeros(2 * self.J), None
        self.hist = [np.zeros(self.N, np.float32)] * (1 + round(o['plazo'] / 20))
        self.ordenes = []

    def _siente(self, m, le):
        c, out = le.c, []
        for a in self.juntas:
            q = (m.q[a] - getattr(c.giros.get(a), 'reposo', 0.0)) / c.media(a)
            v = m.v[a] / (6.0 * c.media(a))
            out += [q, -q, v, -v]
        if self.o['siente'] in ('oido', 'todo'):
            th = math.radians(m.medidas['cabeza']['adelante'])
            v = (th - getattr(self, 'th', th)) / DT
            self.th = th
            out += [th, -th, v / 4.0, -v / 4.0]
        if self.o['siente'] == 'todo':
            d = m.medidas['mirar']
            out += [math.radians(d['derecha']), -math.radians(d['derecha']), math.radians(d['arriba']), -math.radians(d['arriba'])]
        return np.clip(np.array(out), -1.0, 1.0)

    def paso(self, obs, m, le):
        from entrenamiento.fisica.escena import RELAJADO
        o, rng = self.o, self.rng
        if m.empieza:
            self.empezar()
        s = self._siente(m, le)
        hz = np.where(s >= 0, 10 + 30 * s, 10 * (1 + s))
        x = rng.poisson(hz * DT * o['husos']) / (DT * o['husos']) / 40.0 if o['ruido'] else hz / 40.0
        e = x[self.con].sum(-1)
        if self.aprende:
            self.mu += (e - self.mu) * DT / 20.0
            self.des += (np.abs(e - self.mu) - self.des) * DT / 20.0
        n = np.maximum(e - self.mu, 0.0) / (0.5 * self.des + 1e-3) * o['hzg']
        n = rng.poisson(np.minimum(n, 60.0) * DT).astype(np.float32) if o['ruido'] else (n * DT).astype(np.float32)
        self.hist = [n] + self.hist[:-1]
        y = self.W @ n / (0.5 * o['hzg'] * DT * self.N) - 2.0 * o['w0']         # lo que se aparta de su tasa de siempre
        self.y = 0.6 * self.y + 0.4 * y
        if o['curva']:                                 # la de la fuerza de verdad: 0,1 sin aprender; 0,5 con un quinto del peso menos; 0,87 sin peso
            z = np.maximum(-self.y / (2.0 * o['w0']) + 0.35 * o['curva'], 0.0) ** 2
            sal = 0.92 * z / (z + o['curva'] ** 2)
        else:
            sal = np.clip(o['tono'] - self.y * o['mando'] / (2.0 * o['w0']), 0.0, 1.0)     # con las fibras a cero, tono + mando
        self.cola.append(sal)
        self.x += (self.cola.pop(0) - self.x) * (1.0 - math.exp(-20.0 / o['lento']))
        self.u = self.x.copy()
        if o['refl']:
            q = np.array([m.q[a] - getattr(le.c.giros.get(a), 'reposo', 0.0) for a in self.juntas])
            estira = np.stack([-q, q], 1).ravel() if self.q0 is None else self.q0
            self.q0 = np.stack([-q, q], 1).ravel()
            self.rf += (o['refl'] * estira * np.minimum(self.x / 0.4, 1.0) - self.rf) * (1.0 - math.exp(-20.0 / 80.0))
            self.u += self.rf
        if o['tiembla']:
            self.nz += -0.095 * self.nz + 0.426 * rng.standard_normal(2 * self.J)
            self.u += o['tiembla'] * self.nz * np.clip(4.0 * self.u * (1.0 - self.u), 0.0, 1.0)
        self.u = np.clip(self.u, 0.0, 1.0)
        if self.aprende:
            self._aprender(m, le)
        self.ordenes.append(self.u.copy())
        return self._accion(RELAJADO)

    def _aprender(self, m, le):
        o = self.o
        err = np.zeros(2 * self.J)
        for j, a in enumerate(self.juntas):
            par = m.par.get(a, 0.0)
            f = CARGA * par / le.c.fuerza(a, par)
            err[2 * j], err[2 * j + 1] = min(1.0, max(0.0, f)), min(1.0, max(0.0, -f))
        cf = self.rng.poisson((o['base_cf'] + o['cf_max'] * err) * DT * 8) / 8.0       # ocho Purkinje por músculo
        del_otro = np.arange(2 * self.J) ^ 1
        self.tr = self.tr * math.exp(-20.0 / 50.0) + cf + np.where(err[del_otro] > AVISA, o['b'], -1.0) * cf[del_otro]
        n = self.hist[-1]
        if o['pre']:
            self.media += (n - self.media) * DT / 60.0
            n = n - o['pre'] * self.media
        self.W -= o['eta'] * (self.tr - o['afloja'])[:, None].astype(np.float32) * n[None, :]
        if o['fuga']:
            self.W += (o['w0'] - self.W) * DT / o['fuga']
        np.clip(self.W, 0.0, 1.0, out=self.W)
        if o['cons']:
            self.WL += (self.W - self.WL) * DT / o['cons']
            self.W += (self.WL - self.W) * DT / o['vuelta']

    def _accion(self, relajado):
        a = copy.deepcopy(relajado)
        for j, n in enumerate(self.juntas):
            f, e = float(self.u[2 * j]), float(self.u[2 * j + 1])
            if n == 'cuello':
                for lado in 'ID':
                    a['articulaciones'][f'cuello_{lado}'] = dict(flexor=f, extensor=e)
            elif n in ('cuello_giro', 'cuello_lado'):
                a['cabeza'][n[7:].replace('lado', 'ladeo')] = max(-1.0, min(1.0, 2.0 * (f - e)))
            elif n == 'mandibula':
                a['boca']['mandibula'] = max(0.0, min(1.0, 0.15 + 2.5 * (f - e)))
            elif n in a['articulaciones']:
                a['articulaciones'][n] = dict(flexor=f, extensor=e)
        return a


def sesion(leccion, variante, minutos, semilla, mirar=(0, 2, 5, 10, 15, 20)):
    """Practica como en la escuela, un minuto por episodio, y se examina de vez en cuando."""
    from entrenamiento.ayuda import Ayuda
    from entrenamiento.fisica.examen import preparar, situaciones, vivir
    op = {k: (v if k == 'siente' else float(v)) for k, v in (x.split('=') for x in variante.split(',') if x)}
    al = Tasas(preparar(leccion, 1).aprende, semilla, **op)
    filas, ayuda = [], None

    def cuanta(le, m):
        if m.empieza:
            ayuda.soltar()
        return ayuda.paso(le.lejos(m))[0]

    def examen(minuto):
        al.aprende, notas, orden, res = False, [], [], []
        for s in situaciones(leccion):
            al.empezar()
            r = vivir(leccion, al, 0.0, s, None)
            notas.append(r['nota'])
            res.append(r)
            orden.append(np.array(al.ordenes)[100:])
        al.aprende = True
        o = np.concatenate(orden)
        filas.append(dict(min=minuto, nota=round(float(np.mean(notas)), 3), orden=[round(float(v), 2) for v in o.mean(0)],
                          **{k: round(float(np.mean([r[k] for r in res])), 2) for k in res[0] if k not in ('nota', 'derecha')},
                          ayuda=round(ayuda.ayudado / max(ayuda.tics, 1), 3) if ayuda else None))
    examen(0)
    for k in range(int(minutos)):
        ayuda = Ayuda(dt=DT)
        vivir(leccion, al, cuanta, 10 ** 6 + 1000 * semilla + k, None, 60.0)
        if k + 1 in mirar or k + 1 == int(minutos):
            examen(k + 1)
    return dict(leccion=leccion, variante=variante, semilla=semilla, filas=filas)


def main():
    leccion, op, variantes = sys.argv[1], dict(minutos='10', semillas='1', procesos='5'), []
    for a in sys.argv[2:]:
        k, _, v = a.partition('=')
        if k in ('minutos', 'semillas', 'procesos', 'salida'):
            op[k] = v
        else:
            variantes.append(a)
    casos = list(itertools.product(variantes, [int(s) for s in op['semillas'].split(',')]))
    todo = []
    with ProcessPoolExecutor(int(op['procesos'])) as ex:
        for f in [ex.submit(sesion, leccion, v, float(op['minutos']), s) for v, s in casos]:
            r = f.result()
            todo.append(r)
            print(f'\n{leccion}  {r["variante"]}  semilla {r["semilla"]}')
            for x in r['filas']:
                print('   ' + '  '.join(f'{k}={v}' for k, v in x.items()), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p131_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(todo, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
