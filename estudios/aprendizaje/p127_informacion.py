# -*- coding: utf-8 -*-
"""P127. ¿Llega a donde se aprende lo que hace falta saber para hacer cada lección?

Una lección en el simulador de física, con el cerebro de verdad y sin aprender.  Las cosas pasan como siempre (la silla se inclina,
aparece algo a un lado…), pero al cuerpo lo llevan a posturas al azar, que no tienen nada que ver con lo que habría que hacer.  Así, lo que
se pueda leer de lo que habría que hacer no sale de la postura en la que está el cuerpo, que es la trampa de P123 (llevado del todo, la postura
que pide el maestro y la que se tiene son la misma).

De cada población se leen las espigas de hasta `n` neuronas, pasadas por un filtro de `tau` ms, y se busca la mejor lectura lineal (regresión con
freno, `p123_lectura.lee`) de dos cosas, en la parte que no se usó para ajustar:

  la meta     la postura que pide el maestro en lo que se aprende
  lo que falta   la meta menos la postura en la que está: hacia dónde hay que tirar

Al lado va lo mismo leído de lo que siente el cuerpo, sin cerebro: el techo.

    CEREBRO_GUIA=... python p127_informacion.py PLANTILLA LECCION[,LECCION…] [seg=120] [n=3000] [tau=100] [semilla=1] [salida=NOMBRE]
"""
import json
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))

# de lo que siente a lo que aprende: receptores, relevos, corteza, y las fibras paralelas de cada mapa del cerebelo
POBS = ['tal.lgn.*.TC', 'ent.vestibular.*.ganglio', 'pon.vestibular.*.glu', 'ent.propio.*.cuerpo', 'ent.tacto.*.cuerpo', 'mes.cs.*.superficial', 'mes.cs.*.profundo', 'ctx.v1.*.L5_ET', 'ctx.v1.*.L23_IT',
        'ctx.spl.*.L5_ET', 'ctx.m1.*.L5_ET', 'pon.np.*.motor', 'pon.np.*.visaud', 'cbl.ant.*.granulo', 'cbl.VIII.*.granulo', 'cbl.VI.*.granulo', 'cbl.crusI.*.granulo',
        'cbl.verm_post.*.granulo', 'cbl.X.*.granulo']


class Espigas:
    """Cuenta las espigas de unas neuronas.  Las granulosas no llevan cuenta propia, así que se leen del anillo, ciclo a ciclo."""

    def __init__(self, c, ids):
        from cerebro.simulador import CICLO
        self.c, self.ciclo, r = c, CICLO, c.red
        self.columna = np.full(int(max(r.pop_ini[-1] + r.pop_n[-1], ids.max() + 1)), -1, np.int64)
        self.columna[ids] = np.arange(ids.size)
        self.pobs = [p for p in range(len(r.nombres)) if (self.columna[r.pop_ini[p]:r.pop_ini[p] + r.pop_n[p]] >= 0).any()]
        self.n = np.zeros(ids.size, np.uint8)
        c.registros.append(self)

    def muestra(self):
        c, r = self.c, self.c.red
        ranuras = [(c.t - self.ciclo + k) & (r.r_anillo - 1) for k in range(self.ciclo)]
        if c.gpu is not None:
            c.gpu.anillo_reciente(ranuras)
        for sl in ranuras:
            for p in self.pobs:
                j = self.columna[r.anillo[sl, r.anillo_off[sl, p]:r.anillo_off[sl, p + 1]]]
                self.n[j[j >= 0]] += 1

    def saca(self):
        n, self.n = self.n, np.zeros_like(self.n)
        return n


def azar(rng, c, juntas, dt, dura):
    """Posturas al azar que cambian despacio, cada articulación por su cuenta: {articulación: serie}."""
    from entrenamiento.fisica.maestro import MANO_ABIERTA, MANO_CERRADA
    n, out = int(dura / dt) + 100, {}
    for a in juntas:
        lo, hi = (MANO_ABIERTA, MANO_CERRADA) if a.startswith('dedos_mano') else (c.giros[a].minimo, c.giros[a].maximo)
        nudos = rng.uniform(lo + 0.15 * (hi - lo), hi - 0.15 * (hi - lo), int(dura / 1.5) + 3)
        x = np.arange(n) * dt / 1.5
        k = x.astype(int)
        u = x - k
        u = u * u * (3 - 2 * u)
        out[a] = nudos[k] * (1 - u) + nudos[k + 1] * u
    return out


def grabar(cu, leccion, seg, n, semilla):
    """Vive la lección con el cuerpo llevado al azar.  Devuelve las espigas por turno de cada población, la meta y lo que siente el cuerpo."""
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.escena import Escena
    from entrenamiento.fisica.examen import preparar
    from entrenamiento.fisica.leccion import Guia, sentir
    import fnmatch
    c, r, rng = cu.c, cu.c.red, np.random.default_rng(semilla)
    cuales = {}
    for p in POBS:
        ids = np.concatenate([np.arange(r.pop_ini[i], r.pop_ini[i] + r.pop_n[i]) for i, x in enumerate(r.nombres) if fnmatch.fnmatch(x, p)] or [np.zeros(0, int)])
        if ids.size:
            cuales[p] = np.sort(rng.choice(ids, min(n, ids.size), replace=False))
    todas = np.concatenate(list(cuales.values()))
    alumno = Cerebro(cu)
    alumno.empezar()
    le = preparar(leccion, 10 ** 6 + semilla)
    guia, juntas = Guia(le.c), le.aprende
    al_azar = azar(rng, le.c, juntas, 0.02, seg)
    S, META, POST, CUERPO, k = [], [], [], [], 0
    espigas = Espigas(c, todas)
    with alumno.sin_aprender(), Escena(le.escena, cambios=le.cambios(), segundos=seg, semilla=semilla) as escena:
        for m in escena:
            if m.empieza:
                guia.reiniciar()
            le.paso(m)
            le.sin_ayuda = 0.0
            fuerza = {a: 1.0 for a in (*le.sujeta, *juntas)}
            fuerza.update(le.tomadas)
            quiere = {a: le.postura[a] for a in fuerza}
            quiere.update({a: float(al_azar[a][k]) for a in juntas})
            obs = sentir(m, le, guia, fuerza)
            CUERPO.append(cuerpo(obs, m))
            accion = alumno.paso(obs, m, le)
            le.notar(accion)
            escena.responder(accion, guia.ordenes(quiere, fuerza, m, le.motores))
            S.append(espigas.saca())
            META.append([le.postura[a] / le.c.media(a) for a in juntas])
            POST.append([m.q[a] / le.c.media(a) for a in juntas])
            k += 1
    c.registros.remove(espigas)
    ini = np.cumsum([0] + [x.size for x in cuales.values()])
    return {p: np.array(S)[:, ini[i]:ini[i + 1]] for i, p in enumerate(cuales)}, np.array(META), np.array(POST), np.array(CUERPO), juntas


def cuerpo(obs, m):
    """Lo que siente el cuerpo, sin cerebro: postura, oído interno, tacto, y por dónde cae lo que ve."""
    x = [m.q[a] for a in sorted(m.q)] + [m.v[a] for a in sorted(m.v)]
    cab = obs.get('cabeza') or {}
    x += list(cab.get('giro', (0, 0, 0))) + list(cab.get('aceleracion', (0, 0, 0)))
    ve = [0.0] * 6
    for i, lado in enumerate('ID'):
        im = (obs.get('vista') or {}).get(lado)
        if im is not None:
            im = np.asarray(im if not isinstance(im, dict) else 0, float)
            if im.ndim >= 2:
                im = im.mean(-1) if im.ndim == 3 else im
                d = np.abs(im - np.median(im))
                d[d < 20] = 0
                s = d.sum() + 1e-6
                ve[3 * i:3 * i + 3] = [float((d.sum(0) @ np.linspace(-1, 1, d.shape[1])) / s), float((d.sum(1) @ np.linspace(1, -1, d.shape[0])) / s), float(d.mean() / 50.0)]
    x += ve
    x.append(sum(t['presion'] for t in obs['tacto'] if t['parte'].startswith('mano') or t['parte'].startswith('dedo')))
    return x


def suaviza(X, tau, dt=20.0):
    a, Y, y = math.exp(-dt / tau), np.empty(X.shape, np.float32), np.zeros(X.shape[1], np.float32)
    for i, x in enumerate(X):
        y = a * y + x
        Y[i] = y
    return Y


def leer(X, Y, trozos=5):
    """Correlación, en lo no visto, entre lo que hay que saber y su mejor lectura lineal: la media de dejar fuera cada quinto de la sesión."""
    from p123_lectura import lee
    n, out = len(X), []
    for k in range(trozos):
        fuera = np.zeros(n, bool)
        fuera[k * n // trozos:(k + 1) * n // trozos] = True
        cerca = np.zeros(n, bool)                      # ni lo que está pegado: el filtro lo arrastra
        cerca[max(0, k * n // trozos - 50):min(n, (k + 1) * n // trozos + 50)] = True
        dentro = ~cerca
        out.append(lee(np.vstack([X[dentro][::3], X[fuera][::3]]), np.vstack([Y[dentro][::3], Y[fuera][::3]]), int(dentro[dentro][::3].sum())))
    return np.nanmean(np.array(out, float), 0)


def main():
    plantilla, lecciones, op = sys.argv[1], sys.argv[2].split(','), dict(a.split('=', 1) for a in sys.argv[3:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    seg, n, tau, semilla = float(op.get('seg', 120)), int(op.get('n', 3000)), float(op.get('tau', 100)), int(op.get('semilla', 1))
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')       # como un alumno de la escuela
    todo = {}
    for leccion in lecciones:
        S, meta, post, siente, juntas = grabar(cu, leccion, seg, n, semilla)
        util = meta.std(0) > 0.02
        juntas = [a for a, u in zip(juntas, util) if u]
        meta, falta = meta[:, util], (meta - post)[:, util]
        print(f'\n{leccion}: {len(meta) * 0.02:.0f} s.  Correlación en lo no visto con la meta | con lo que falta para llegar ({", ".join(juntas)})', flush=True)
        siente = (siente - siente.mean(0)) / (siente.std(0) + 1e-6)
        filas = {'el cuerpo, sin cerebro': siente}
        filas.update({p: suaviza(x, tau) for p, x in S.items()})
        for q, X in filas.items():
            a, b = leer(X, meta), leer(X, falta)
            hz = f'{S[q].mean() / 0.02:5.1f} Hz' if q in S else ' ' * 8
            print(f'   {q:<28} {hz}   {np.nanmean(a):5.2f} | {np.nanmean(b):5.2f}     ' + ' '.join(f'{x:5.2f}' for x in a) + '  | ' + ' '.join(f'{x:5.2f}' for x in b), flush=True)
            todo.setdefault(leccion, {})[q] = dict(meta=[round(float(x), 3) for x in a], falta=[round(float(x), 3) for x in b])
        todo[leccion]['juntas'] = juntas
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p127_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(todo, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
