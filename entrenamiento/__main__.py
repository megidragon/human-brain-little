# -*- coding: utf-8 -*-
"""
Entrenamiento por imitación: un proceso aparte, sin Minecraft ni los bots del servidor.

    python -m entrenamiento entrenar --alumno NOMBRE [--lecciones mirar,comer] [--minutos 10]
    python -m entrenamiento evaluar (--alumno NOMBRE | --plantilla) [--lecciones ...] [--episodios 3]
    python -m entrenamiento lecciones

Cada alumno es un cerebro propio, en entrenamiento/alumnos/NOMBRE/:
- cerebro/          el estado del cerebro y del cuerpo, que se puede cargar en cualquier mundo;
- progreso.json     α de cada lección y lo hecho;
- episodios.csv     una fila por episodio.
La primera vez parte de la plantilla de cerebro nuevo de su escala y su semilla
(resultados/estado_adulto_E[_sS]), que no se toca.

Opciones de entrenar:
    --alumno NOMBRE      el alumno (se crea si no existe)
    --escala E           escala de la red (0.02); al reanudar, la del alumno
    --semilla S          individuo de la plantilla (1)
    --lecciones L        lecciones por orden, separadas por comas (todas: ver `lecciones`)
    --minutos M          minutos simulados de entrenamiento por lección (10)
    --premio P           dulce | caricia | azar | ninguno (dulce)
    --evaluar-cada N     evaluar (α = 0, sin aprender) cada N episodios de entrenamiento (5); 0: solo al principio y
                         al final
    --dispositivo D      cpu | gpu (por omisión, CEREBRO_DISPOSITIVO o cpu)
    --hilos N            hilos de cálculo
    --plasticidad F      factor de la plasticidad sináptica (2, como los bots de Minecraft)
    --mundo S            semilla del mundo: dónde están la casa y los árboles (1)
    --azar S             semilla de las situaciones de cada episodio (0)
"""
import argparse
import csv
import json
import os
import sys
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALUMNOS = os.path.join(RAIZ, 'entrenamiento', 'alumnos')
ALFA_MIN = 0.2                   # en el entrenamiento el maestro nunca suelta del todo (en la evaluación, α = 0)


def _cuerpo(c):
    from cerebro.interfaz import Cuerpo
    return Cuerpo(c, dt_ms=50, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')


def cargar(alumno=None, plantilla=False, escala=0.02, semilla=1, dispositivo=None, hilos=None):
    """El cuerpo con el cerebro del alumno (o de la plantilla).  Devuelve (cuerpo, carpeta del alumno o None, progreso)."""
    from cerebro.interfaz.__main__ import carpeta_adulto, cerebro_adulto
    progreso = {}
    if plantilla:
        c = cerebro_adulto(escala, semilla=semilla, hilos=hilos, dispositivo=dispositivo)
        return _cuerpo(c), None, progreso
    carpeta = os.path.join(ALUMNOS, alumno)
    estado = os.path.join(carpeta, 'cerebro')
    ruta = os.path.join(carpeta, 'progreso.json')
    if os.path.exists(ruta):
        with open(ruta, encoding='utf-8') as f:
            progreso = json.load(f)
    if os.path.exists(os.path.join(estado, 'cerebro.json')):
        c = cerebro_adulto(carpeta=estado, hilos=hilos, dispositivo=dispositivo)
        cu = _cuerpo(c)
        cu.cargar(estado, cerebro=False)
        print(f'alumno {alumno}: se reanuda ({progreso.get("minutos", 0):.1f} min entrenados)', flush=True)
    else:
        c = cerebro_adulto(escala, semilla=semilla, hilos=hilos, dispositivo=dispositivo)
        cu = _cuerpo(c)
        progreso = dict(plantilla=os.path.relpath(carpeta_adulto(escala, semilla), RAIZ), escala=escala, semilla=semilla,
                        alfa={}, episodios=0, minutos=0.0, creado=time.strftime('%Y-%m-%d %H:%M'))
        print(f'alumno {alumno}: nuevo, desde la plantilla {progreso["plantilla"]}', flush=True)
    return cu, carpeta, progreso


def guardar(cu, carpeta, progreso):
    os.makedirs(carpeta, exist_ok=True)
    cu.guardar(os.path.join(carpeta, 'cerebro'))
    with open(os.path.join(carpeta, 'progreso.json'), 'w', encoding='utf-8') as f:
        json.dump(progreso, f, ensure_ascii=False, indent=1)


def _fila(carpeta, r, alumno):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, 'episodios.csv')
    campos = ['fecha', 'alumno', 'leccion', 'entrenar', 'alfa', 'acierto', 'ganancia', 'parte', 'premios', 'da_accumbens',
              'vta_hz', 'segundos', 'reloj_s', 'medidas']
    nuevo = not os.path.exists(ruta)
    medidas = {k: v for k, v in r.items() if k not in campos}
    with open(ruta, 'a', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(campos)
        w.writerow([time.strftime('%Y-%m-%d %H:%M:%S'), alumno] + [r.get(k) for k in campos[2:-1]]
                   + [json.dumps(medidas, ensure_ascii=False)])


def _linea(r):
    medidas = ', '.join(f'{k} {v}' for k, v in r.items()
                        if k not in ('leccion', 'alfa', 'entrenar', 'acierto', 'ganancia', 'parte', 'premios', 'segundos',
                                     'reloj_s', 'da_accumbens', 'vta_hz') and v is not None)
    tipo = 'entrena' if r['entrenar'] else 'EVALÚA '
    def f(x, d):
        return '-' if x is None else f'{x:.{d}f}'
    return (f"{tipo} {r['leccion']:<13} α {r['alfa']:.2f}  acierto {f(r['acierto'], 4)}  parte {f(r['parte'], 3)}  "
            f"premios {r['premios']:>3}  DA {r['da_accumbens']}  | {medidas}  ({r['reloj_s']} s)")


def evaluar(sesion, leccion_cls, episodios, base=1000):
    """Episodios con α = 0, sin premio y sin aprender, siempre en las mismas situaciones."""
    out = []
    for k in range(episodios):
        lec = leccion_cls(sesion.m, np.random.default_rng(base + k))
        out.append(sesion.episodio(lec, 0.0, entrenar=False))
    return out


def _media(rs):
    if not rs:
        return {}
    m = {}
    for k in rs[0]:
        vs = [r[k] for r in rs if isinstance(r.get(k), (int, float)) and not isinstance(r.get(k), bool)]
        if vs and len(vs) == len(rs):
            m[k] = round(float(np.mean(vs)), 4)
    return m


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(prog='python -m entrenamiento', description='Entrenamiento por imitación (aparte de Minecraft).')
    sub = p.add_subparsers(dest='orden', required=True)
    e = sub.add_parser('entrenar')
    e.add_argument('--alumno', required=True)
    e.add_argument('--escala', type=float, default=0.02)
    e.add_argument('--semilla', type=int, default=1)
    e.add_argument('--lecciones', default='mirar,comer')
    e.add_argument('--minutos', type=float, default=10.0)
    e.add_argument('--premio', default='dulce', choices=('dulce', 'caricia', 'azar', 'ninguno'))
    e.add_argument('--evaluar-cada', type=int, default=5)
    e.add_argument('--episodios-evaluacion', type=int, default=2)
    e.add_argument('--dispositivo', type=str.lower, choices=('cpu', 'gpu'))
    e.add_argument('--hilos', type=int)
    e.add_argument('--plasticidad', type=float, default=2.0)
    e.add_argument('--mundo', type=int, default=1)
    e.add_argument('--azar', type=int, default=0)
    v = sub.add_parser('evaluar')
    v.add_argument('--alumno')
    v.add_argument('--plantilla', action='store_true')
    v.add_argument('--escala', type=float, default=0.02)
    v.add_argument('--semilla', type=int, default=1)
    v.add_argument('--lecciones', default='mirar,comer')
    v.add_argument('--episodios', type=int, default=3)
    v.add_argument('--dispositivo', type=str.lower, choices=('cpu', 'gpu'))
    v.add_argument('--hilos', type=int)
    v.add_argument('--mundo', type=int, default=1)
    sub.add_parser('lecciones')
    a = p.parse_args(argv)

    from .lecciones import LECCIONES, ORDEN
    if a.orden == 'lecciones':
        for nombre in ORDEN:
            L = LECCIONES[nombre]
            print(f'{nombre:<14} {L.duracion_s:4.0f} s  {L.descripcion}')
        return
    nombres = [x.strip() for x in a.lecciones.split(',') if x.strip()]
    for n in nombres:
        if n not in LECCIONES:
            p.error(f'lección desconocida: {n} (hay: {", ".join(ORDEN)})')

    from .mundo import Mundo
    from .sesion import Sesion
    if a.orden == 'evaluar':
        if not a.plantilla and not a.alumno:
            p.error('evaluar: --alumno NOMBRE o --plantilla')
        cu, _, _ = cargar(a.alumno, a.plantilla, a.escala, a.semilla, a.dispositivo, a.hilos)
        s = Sesion(cu, Mundo(a.mundo), np.random.default_rng(0), premio='ninguno')
        for n in nombres:
            rs = evaluar(s, LECCIONES[n], a.episodios)
            for r in rs:
                print(_linea(r), flush=True)
            print(f'== {n}: media {_media(rs)}', flush=True)
        return

    cu, carpeta, prog = cargar(a.alumno, False, a.escala, a.semilla, a.dispositivo, a.hilos)
    cu.c.q.plast = float(a.plasticidad)
    rng = np.random.default_rng(a.azar + 7919 * prog.get('episodios', 0))
    s = Sesion(cu, Mundo(a.mundo), rng, premio=a.premio)
    prog.setdefault('alfa', {})
    prog.setdefault('premio', a.premio)
    print(f'premio: {a.premio}; plasticidad ×{a.plasticidad:g}; {a.minutos:g} min por lección: {", ".join(nombres)}',
          flush=True)
    try:
        for n in nombres:
            L = LECCIONES[n]
            antes = evaluar(s, L, a.episodios_evaluacion)
            for r in antes:
                print(_linea(r), flush=True)
                _fila(carpeta, r, a.alumno)
            print(f'== {n}, antes: {_media(antes)}', flush=True)
            alfa = float(prog['alfa'].get(n, 1.0))
            ema = prog.setdefault('parte', {}).get(n)
            hecho, k = 0.0, 0
            while hecho < a.minutos * 60.0:
                r = s.episodio(L(s.m, rng), alfa, entrenar=True)
                print(_linea(r), flush=True)
                _fila(carpeta, r, a.alumno)
                hecho += r['segundos']
                k += 1
                prog['episodios'] = prog.get('episodios', 0) + 1
                prog['minutos'] = round(prog.get('minutos', 0.0) + r['segundos'] / 60.0, 3)
                if r['parte'] is not None:              # el maestro pone lo que el cerebro aún no hace solo
                    ema = r['parte'] if ema is None else 0.7 * ema + 0.3 * r['parte']
                    alfa = min(1.0, max(ALFA_MIN, 1.0 - ema))
                    prog['parte'][n] = round(ema, 4)
                prog['alfa'][n] = round(alfa, 3)
                if a.evaluar_cada and k % a.evaluar_cada == 0 and hecho < a.minutos * 60.0:
                    rs = evaluar(s, L, 1)
                    for r in rs:
                        print(_linea(r), flush=True)
                        _fila(carpeta, r, a.alumno)
                    guardar(cu, carpeta, prog)
            despues = evaluar(s, L, a.episodios_evaluacion)
            for r in despues:
                print(_linea(r), flush=True)
                _fila(carpeta, r, a.alumno)
            print(f'== {n}, después: {_media(despues)}', flush=True)
            guardar(cu, carpeta, prog)
    except KeyboardInterrupt:
        print('interrumpido: se guarda el alumno', flush=True)
    finally:
        guardar(cu, carpeta, prog)
        print(f'alumno guardado en {os.path.relpath(carpeta, RAIZ)}', flush=True)


if __name__ == '__main__':
    main()
