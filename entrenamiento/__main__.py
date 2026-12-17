# -*- coding: utf-8 -*-
"""
Entrenamiento por imitación: un proceso aparte, sin Minecraft ni los bots del servidor.

    python -m entrenamiento entrenar --alumno NOMBRE [--lecciones mirar,comer] [--minutos 10]
    python -m entrenamiento evaluar (--alumno NOMBRE | --plantilla) [--lecciones ...] [--episodios 3]
    python -m entrenamiento lecciones

Cada alumno es un cerebro propio, en entrenamiento/alumnos/NOMBRE/:
- cerebro/          el estado del cerebro y del cuerpo, que se puede cargar en cualquier mundo;
- progreso.json     lo hecho, el acierto de partida de cada lección y lo ganado desde entonces;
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
    --metodo M           partes | guia (partes).  «partes»: el cuerpo suelto y el premio por una parte del cuerpo cada
                         episodio, por turno.  «guia»: el maestro lleva el cuerpo y el premio mira todos los canales
    --demostracion N     en «partes», el maestro lleva el cuerpo sin premio un episodio de cada N (0: nunca)
    --bloque K           en «partes», episodios seguidos con la misma parte antes de pasar a la siguiente (1)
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
ALFA_MIN = 0.2                   # con el método «guia» el maestro nunca suelta del todo (en la evaluación, α = 0)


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


def evaluar(sesion, leccion_cls, episodios, base=1000, alfa=0.0):
    """Episodios sin premio y sin aprender, siempre en las mismas situaciones.

    alfa = 0: el cuerpo va suelto y se mide lo que hace.  Lo que el maestro pide depende entonces de lo que haga el
    alumno (si suelta la comida, el maestro va a por ella), y la nota cambia de una vez a otra sin que el cerebro
    haya cambiado.  alfa = 1: el maestro lleva el cuerpo, la lección es siempre la misma y se mide lo que el cerebro
    manda a sus músculos (su intención) frente a lo que hace el maestro."""
    from .lecciones import partes
    out = []
    for k in range(episodios):
        lec = leccion_cls(sesion.m, np.random.default_rng(base + k))
        out.append(sesion.episodio(lec, alfa, entrenar=False, medir=partes(leccion_cls.relevantes)))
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
    e.add_argument('--metodo', default='partes', choices=('partes', 'guia'))
    e.add_argument('--demostracion', type=int, default=0)
    e.add_argument('--bloque', type=int, default=1)
    e.add_argument('--alfa-partes', type=float, default=0.0)
    e.add_argument('--alfa-evaluacion', type=float, default=0.0)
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

    from .lecciones import LECCIONES, ORDEN, partes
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
    print(f'método: {a.metodo}; premio: {a.premio}; plasticidad ×{a.plasticidad:g}; {a.minutos:g} min por lección: '
          f'{", ".join(nombres)}', flush=True)
    try:
        for n in nombres:
            L = LECCIONES[n]
            antes = evaluar(s, L, a.episodios_evaluacion, alfa=a.alfa_evaluacion)
            for r in antes:
                print(_linea(r), flush=True)
                _fila(carpeta, r, a.alumno)
            print(f'== {n}, antes: {_media(antes)}', flush=True)
            ac0 = _media(antes).get('acierto')
            if ac0 is not None:                         # el acierto de partida de la lección: con él se mide lo aprendido
                prog.setdefault('acierto0', {}).setdefault(n, ac0)
            alfa = float(prog['alfa'].get(n, 1.0)) if a.metodo == 'guia' else 0.0
            ema = prog.setdefault('parte', {}).get(n)
            trozos = partes(L.relevantes)
            turno = prog.setdefault('turno', {})
            hecho, k = 0.0, 0
            while hecho < a.minutos * 60.0:
                if a.metodo == 'guia':
                    r = s.episodio(L(s.m, rng), alfa, entrenar=True)
                elif a.demostracion and k % a.demostracion == 0:
                    r = s.episodio(L(s.m, rng), 1.0, entrenar=True, premiar=False)      # el maestro enseña el movimiento
                else:
                    t = turno.get(n, 0)
                    r = s.episodio(L(s.m, rng), a.alfa_partes, entrenar=True, foco=trozos[(t // max(1, a.bloque)) % len(trozos)])
                    turno[n] = t + 1
                print(_linea(r), flush=True)
                _fila(carpeta, r, a.alumno)
                hecho += r['segundos']
                k += 1
                prog['episodios'] = prog.get('episodios', 0) + 1
                prog['minutos'] = round(prog.get('minutos', 0.0) + r['segundos'] / 60.0, 3)
                if a.metodo == 'guia':
                    if r['parte'] is not None:          # el maestro pone lo que el cerebro aún no hace solo
                        ema = r['parte'] if ema is None else 0.7 * ema + 0.3 * r['parte']
                        alfa = min(1.0, max(ALFA_MIN, 1.0 - ema))
                        prog['parte'][n] = round(ema, 4)
                    prog['alfa'][n] = round(alfa, 3)
                if a.evaluar_cada and k % a.evaluar_cada == 0 and hecho < a.minutos * 60.0:
                    rs = evaluar(s, L, a.episodios_evaluacion if a.alfa_evaluacion else 1, alfa=a.alfa_evaluacion)
                    for r in rs:
                        print(_linea(r), flush=True)
                        _fila(carpeta, r, a.alumno)
                    guardar(cu, carpeta, prog)
            despues = evaluar(s, L, a.episodios_evaluacion, alfa=a.alfa_evaluacion)
            for r in despues:
                print(_linea(r), flush=True)
                _fila(carpeta, r, a.alumno)
            print(f'== {n}, después: {_media(despues)}', flush=True)
            ac1 = _media(despues).get('acierto')
            if ac1 is not None and n in prog.get('acierto0', {}):
                prog.setdefault('ganado', {})[n] = round(ac1 - prog['acierto0'][n], 4)
                print(f'== {n}: acierto {prog["acierto0"][n]:.4f} al empezar el entrenamiento, {ac1:.4f} ahora '
                      f'({prog["ganado"][n]:+.4f})', flush=True)
            guardar(cu, carpeta, prog)
    except KeyboardInterrupt:
        print('interrumpido: se guarda el alumno', flush=True)
    finally:
        guardar(cu, carpeta, prog)
        print(f'alumno guardado en {os.path.relpath(carpeta, RAIZ)}', flush=True)


if __name__ == '__main__':
    main()
