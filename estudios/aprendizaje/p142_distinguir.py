# -*- coding: utf-8 -*-
"""P142. Aprender qué hacer en cada situación, y no lo mismo en todas: ¿qué regla lo aprende antes?

Una acción es una orden distinta en cada momento: abrir la mano para coger, cerrarla cuando ya hay algo dentro.  P128 midió que lo que se
aprende en una postura se aplica casi entero en las demás.  Aquí se graban las fibras paralelas mientras el maestro hace bien una lección, y se
comprueba fuera del cerebro cuánto tarda una Purkinje en aprender la orden de cada momento con varias reglas.  Todas cambian cada sinapsis con
(error) x (lo que hacía la fibra), y se diferencian en qué es «lo que hacía»:

  directa      su actividad, la regla de ahora
  covarianza   su actividad menos una parte K de su media: aprende de lo que la fibra tiene de particular en ese momento
  rafaga       solo cuenta lo que pasa de una espiga en la traza: fibras que disparan de verdad

Todas van a la misma velocidad: la que en la regla directa aprende en `comun` segundos la parte común, la que vale para todos los momentos.  Se
practica con la primera mitad de la grabación y se examina en la segunda.  Ojo: en la grabación el cuerpo lo lleva el maestro, así que la postura
ya dice lo que toca hacer (la trampa de P123).  Sirve para comparar reglas, no para saber cuánto tardará un alumno.  La «mejor lectura» no es una
regla: es lo más que se puede sacar de esas fibras sumándolas con un peso cada una (regresión con freno).

Con `memoria`, en vez de las reglas se comparan velocidades de olvido, con la directa: como en el cerebro, cada sinapsis tiene un peso rápido, que
es el que transmite y vuelve al lento en `vuelve` segundos, y uno lento, que sigue al rápido en `sigue` segundos.  Con 0:0 no se olvida nada.

    CEREBRO_GUIA=... python p142_distinguir.py graba PLANTILLA LECCION[,LECCION…] prefijo=RUTA [seg=160] [n=10000] [semilla=1]
    python p142_distinguir.py aprende prefijo=RUTA lecciones=agarrar,boca [comun=30] [memoria=0:0,15:120,60:30] [salida=NOMBRE]
"""
import json
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)
DT = 0.02


def graba(plantilla, lecciones, op):
    import p127_informacion as p127
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    seg, n, semilla = float(op.get('seg', 160)), int(op.get('n', 10000)), int(op.get('semilla', 1))
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    cu.medio.K = 1.0
    r, rng = c.red, np.random.default_rng(semilla)
    for leccion in lecciones:
        pob = r.idx[op.get('poblacion', 'cbl.VIII.D.granulo')]
        ids = np.sort(rng.choice(np.arange(r.pop_ini[pob], r.pop_ini[pob] + r.pop_n[pob]), min(n, int(r.pop_n[pob])), replace=False))
        alumno = Cerebro(cu)
        alumno.empezar()
        espigas = p127.Espigas(c, ids)
        S, META, POST, FASE, juntas = [], [], [], [], []

        def apunta(m, le, accion, alfa):
            juntas[:] = le.aprende
            S.append(espigas.saca())
            META.append([le.postura[a] / le.c.media(a) for a in juntas])
            POST.append([m.q[a] / le.c.media(a) for a in juntas])
            FASE.append(le.fase)
        with alumno.sin_aprender():
            print(leccion, vivir(leccion, alumno, 1.0, semilla, None, segundos=seg, apuntes=apunta), flush=True)
        c.registros.remove(espigas)
        np.savez_compressed(op['prefijo'] + f'_{leccion}.npz', X=np.array(S), meta=np.array(META), post=np.array(POST), fase=np.array(FASE), juntas=np.array(juntas))


def traza(X, tau=0.1):
    """Lo que cada fibra ha disparado hace poco (espigas, con olvido exponencial)."""
    k, out, t = math.exp(-DT / tau), np.empty(X.shape, np.float32), np.zeros(X.shape[1], np.float32)
    for i, x in enumerate(X):
        t = t * k + x
        out[i] = t
    return out


def reglas():
    return {'directa': lambda p, m: p, 'covarianza 0,5': lambda p, m: p - 0.5 * m, 'covarianza 0,8': lambda p, m: p - 0.8 * m, 'covarianza 0,9': lambda p, m: p - 0.9 * m,
            'covarianza 1': lambda p, m: p - m, 'rafaga': lambda p, m: np.maximum(p - 1.0, 0.0)}


def practica(P, y, Pe, ye, regla, comun, minutos, ruido=0.0, semilla=0):
    """LMS momento a momento.  Devuelve la parte de la orden que ya sale en el examen, minuto a minuto: 1 es toda, y por debajo de 0, peor que nada."""
    m = P.mean(0)
    eta = DT / (comun * float(m @ m))
    w, out, rng = np.zeros(P.shape[1], np.float64), [], np.random.default_rng(semilla)
    var = float(((ye - ye.mean()) ** 2).mean())
    cada = int(60 / DT)
    k = 0
    for minuto in range(minutos):
        for _ in range(cada):
            p = P[k % len(P)]
            e = y[k % len(P)] - float(w @ p)
            if ruido:
                e += ruido * rng.standard_normal()
            w += eta * e * regla(p, m)
            k += 1
        out.append(1.0 - float(((ye - Pe @ w) ** 2).mean()) / var)
    return out


def practica_y_olvida(P, y, Pe, ye, comun, minutos, vuelve, sigue, cada=25):
    """Lo mismo que `practica` con la regla directa, y además lo que se olvida: ver `memoria`, arriba."""
    w, lento, m = np.zeros(P.shape[1]), np.zeros(P.shape[1]), P.mean(0)
    kv, kc = (1.0 - math.exp(-DT * cada / x) if x > 0 else 0.0 for x in (vuelve, sigue))
    eta, var, out, k = DT / (comun * float(m @ m)), float(((ye - ye.mean()) ** 2).mean()), [], 0
    for _ in range(minutos):
        for _ in range(int(60 / DT)):
            p = P[k % len(P)]
            w += eta * (y[k % len(P)] - float(w @ p)) * p
            k += 1
            if kv and k % cada == 0:
                falta = w - lento
                lento += kc * falta
                w -= kv * falta
        out.append(1.0 - float(((ye - Pe @ w) ** 2).mean()) / var)
    return out


def mejor_lectura(P, y, Pe, ye, freno=1000.0):
    m, ym = P.mean(0), y.mean()
    A = P - m
    w = A.T @ np.linalg.solve(A @ A.T + freno * np.eye(len(A)), y - ym)
    return 1.0 - float(((ye - ym - (Pe - m) @ w) ** 2).mean()) / float(ye.var())


def aprende(op):
    comun, minutos = float(op.get('comun', 30)), int(op.get('minutos', 40))
    todo = {}
    for leccion in op['lecciones'].split(','):
        d = np.load(op['prefijo'] + f'_{leccion}.npz')
        P = traza(d['X'])[25:]
        meta = d['meta'][25:]
        vivas = P.mean(0) > 0
        P = P[:, vivas].astype(np.float64)
        mitad = len(P) // 2
        m = P.mean(0)
        D = P - m
        print(f'\n{leccion}: {len(P) * DT:.0f} s, {vivas.sum()} fibras de {vivas.size}, {d["X"].mean() / DT:.2f} Hz.  Parte común {m @ m:.1f}, particular {(D ** 2).sum(1).mean():.1f}', flush=True)
        for j, junta in enumerate(d['juntas']):
            y = meta[:, j]
            if y.std() < 0.02:
                continue
            partes = P[:mitad], y[:mitad], P[mitad:], y[mitad:]
            tope = mejor_lectura(*partes)
            print(f'   {str(junta):<16} mejor lectura    {tope:6.2f}', flush=True)
            todo.setdefault(leccion, {}).setdefault(str(junta), {})['mejor lectura'] = round(tope, 4)
            if op.get('memoria'):
                variantes = {x: (lambda x=x: practica_y_olvida(*partes, comun, minutos, *map(float, x.split(':')))) for x in op['memoria'].split(',')}
            else:
                variantes = {n: (lambda regla=regla: practica(*partes, regla, comun, minutos)) for n, regla in reglas().items()}
            for nombre, hazlo in variantes.items():
                r = hazlo()
                print(f'   {str(junta):<16} {nombre:<16} ' + ' '.join(f'{r[k - 1]:6.2f}' for k in (1, 2, 5, 10, 20, 40) if k <= minutos), flush=True)
                todo.setdefault(leccion, {}).setdefault(str(junta), {})[nombre] = [round(x, 4) for x in r]
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p142_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(todo, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    op = dict(a.split('=', 1) for a in sys.argv[2:] if '=' in a)
    if sys.argv[1] == 'graba':
        graba(sys.argv[2], sys.argv[3].split(','), op)
    else:
        aprende(op)
