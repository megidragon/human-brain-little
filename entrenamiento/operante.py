# -*- coding: utf-8 -*-
"""
Condicionamiento operante: un movimiento propio a cambio de una gota dulce.

Los recién nacidos aprenden así en sus primeros días: a girar la cabeza hacia el lado que les trae
algo dulce (Siqueland y Lipsitt 1966; Papoušek 1961) y, a los pocos meses, a patalear más si el
pataleo mueve un móvil (Rovee-Collier 1969).  No hay maestro: lo que se premia es un movimiento que
el cerebro hace por sí solo, y el premio llega en el acto, por el gusto, como en premio.py.

Objetivos:
- mano: subir la mano derecha (la flexión media del hombro y del codo derechos), el gesto de
  llevársela a la boca.  La mano izquierda es el control dentro del mismo cerebro: si el premio
  enseña algo, sube la derecha y no la izquierda.
- cabeza: girar la cabeza a la derecha; el control es girarla a la izquierda.  (En la red del 2 % el
  cuello casi no se mueve: cada músculo tiene una motoneurona.)

El alumno está sentado con respaldo, descansado (sin presión de sueño: en alerta tranquila; con la
presión tónica y una pared uniforme delante se dormía en 5 minutos), mirando una pared gris con una
mancha de luz que va y viene.  Cada tic (50 ms):

- contingente: si el objetivo arranca por encima del percentil 90 de sus valores de los últimos
  60 s y de un mínimo, cae una gota dulce (0,8 que se desvanece con 400 ms), con 1,5 s de periodo
  refractario.  El listón sube si el cerebro lo hace más: se premia hacerlo más de lo que suele
  (moldeado).  No pasa de TOPE: una articulación no se flexiona más de 1, y un alumno que tuviera la
  mano arriba del todo la décima parte del tiempo pondría el listón en 1 y no volvería a ganar una gota.
- azar: el control entre cerebros.  Las gotas caen al azar con el ritmo que se le diga (el que tuvo
  el contingente), sin relación con lo que hace el cuerpo.
- nada: sin gotas (línea de base o extinción).

Lo que se mide, por bloques: la media del objetivo y del control, la fracción del tiempo con el
objetivo hecho (> 0,05) y con el control hecho, las gotas por minuto y la dopamina del accumbens.

    python -m entrenamiento.operante --alumno NOMBRE --modo contingente|azar|nada --minutos M
        [--objetivo mano|cabeza] [--ritmo GOTAS_POR_MINUTO] [--bloque MIN] [--plasticidad F]
        [--dispositivo gpu] [--hasta HH:MM]

El alumno es el de entrenamiento/alumnos/NOMBRE (se crea desde la plantilla si no existe); cada
bloque se añade a operante.csv en su carpeta y el cerebro se guarda al acabar y cada 30 minutos.
"""
import argparse
import collections
import csv
import datetime
import math
import os
import time

import numpy as np

from .__main__ import cargar, guardar

DT_MS = 50
GOTA, TAU_GOTA_MS, REFRACTARIO_S = 0.8, 400.0, 1.5
PERCENTIL, VENTANA_S, MINIMO, TOPE = 90.0, 60.0, 0.005, 0.95
HECHO = 0.05
DESPERTAR_S = 120.0


def observacion(gusto, t_s=0.0):
    """Sentado con respaldo, mirando una pared gris con una mancha de luz que va y viene (para que no se
    aburra y se duerma), y la gota dulce si la hay."""
    asiento = []
    for lado in ('I', 'D'):
        asiento.append(dict(parte='tronco', lado=lado, u=0.05, v=0.5, radio=0.3, apoyo=True, blandura=0.6))
        asiento.append(dict(parte='pierna', lado=lado, u=0.8, v=0.5, radio=0.35, apoyo=True, blandura=0.6))
        asiento.append(dict(parte='tronco', lado=lado, u=0.4, v=0.5, radio=0.4, apoyo=True, blandura=0.6))
    img = np.full((16, 16), 0.35, np.float32)
    x = int(8 + 6 * math.sin(2 * math.pi * t_s / 7.0))
    y = int(8 + 4 * math.sin(2 * math.pi * t_s / 11.0))
    img[max(0, y - 2):y + 2, max(0, x - 2):x + 2] = 0.95
    obs = {'vista': {'imagen': img}, 'postura': {'tipo': 'sentado', 'respaldo': True},
           'tacto': asiento}
    if gusto > 0.01:
        obs['gusto'] = {'dulce': gusto}
    return obs


def medida(accion, objetivo):
    """(objetivo, control) de este tic."""
    if objetivo == 'cabeza':
        g = float(accion['cabeza']['giro'])
        return g, -g
    art = accion['articulaciones']
    sube = {lado: 0.5 * (art[f'hombro_{lado}']['angulo'] + art[f'codo_{lado}']['angulo']) for lado in ('I', 'D')}
    return float(sube['D']), float(sube['I'])


def liston(historia):
    """La altura que hay que superar para ganar una gota, según lo hecho en el último minuto."""
    return min(TOPE, max(MINIMO, float(np.percentile(historia, PERCENTIL))))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--alumno', required=True)
    p.add_argument('--modo', choices=('contingente', 'azar', 'nada'), required=True)
    p.add_argument('--objetivo', choices=('mano', 'cabeza'), default='mano')
    p.add_argument('--minutos', type=float, default=10.0)
    p.add_argument('--ritmo', type=float, default=10.0, help='gotas por minuto del control al azar')
    p.add_argument('--bloque', type=float, default=5.0, help='minutos de cada bloque de medida')
    p.add_argument('--plasticidad', type=float, default=2.0)
    p.add_argument('--dispositivo', type=str.lower, choices=('cpu', 'gpu'))
    p.add_argument('--hilos', type=int)
    p.add_argument('--hasta', help='hora local HH:MM a la que parar aunque falten minutos')
    p.add_argument('--azar', type=int, default=0)
    p.add_argument('--escala', type=float, default=0.02, help='solo para un alumno nuevo: la plantilla de la que parte')
    p.add_argument('--semilla', type=int, default=1, help='solo para un alumno nuevo')
    a = p.parse_args(argv)

    from cerebro.interfaz import Cuerpo
    _, carpeta, prog = None, None, None
    cu, carpeta, prog = cargar(a.alumno, False, a.escala, a.semilla, dispositivo=a.dispositivo, hilos=a.hilos)
    c = cu.c
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = float(a.plasticidad)
    # el interruptor de sueño y vigilia tiene histéresis: un alumno guardado dormido (tras `dormir`) no se
    # despierta con la presión tónica.  Primero se le despierta (sin presión de sueño), sin medir ni premiar.
    c.sueno.fija = 0.0
    for _ in range(int(DESPERTAR_S * 1000 / DT_MS)):
        cu.paso(observacion(0.0))
        if c.sueno.vigilia > 0.9:
            break
    c.sueno.fija = 0.0          # descansado: en alerta tranquila, como se entrena a los recién nacidos
    print(f'vigilia {c.sueno.vigilia:.2f} al empezar', flush=True)
    # cada sesión del mismo alumno, con otro azar: con el mismo, las gotas del control caían siempre en los mismos instantes
    sesion = prog.get('operante_sesiones', 0)
    prog['operante_sesiones'] = sesion + 1
    rng = np.random.default_rng([a.azar, sesion, 31])
    hasta = None
    if a.hasta:
        h, m = (int(x) for x in a.hasta.split(':'))
        hasta = datetime.datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)
    os.makedirs(carpeta, exist_ok=True)              # un alumno nuevo aún no tiene carpeta
    ruta = os.path.join(carpeta, 'operante.csv')
    nueva = not os.path.exists(ruta)
    f = open(ruta, 'a', encoding='utf-8', newline='')
    w = csv.writer(f)
    if nueva:
        w.writerow(['fecha', 'modo', 'objetivo', 'plasticidad', 'minuto', 'media', 'media_control', 'hecho',
                    'hecho_control', 'gotas_min', 'da_accumbens', 'vigilia', 'umbral'])
    historia = collections.deque(maxlen=int(VENTANA_S * 1000 / DT_MS))
    p_azar = a.ritmo / 60.0 * DT_MS / 1000.0
    k_gota = math.exp(-DT_MS / TAU_GOTA_MS)
    refr = int(REFRACTARIO_S * 1000 / DT_MS)
    tics_bloque = int(a.bloque * 60000 / DT_MS)
    total = int(a.minutos * 60000 / DT_MS)
    gusto, espera, previo = 0.0, 0, 0.0
    hechos = prog.get('operante_min', 0.0)
    t0, ultimo_guardado = time.time(), time.time()
    print(f'{a.alumno}: {a.modo} ({a.objetivo}), plasticidad ×{a.plasticidad:g}, {a.minutos:g} min en bloques de '
          f'{a.bloque:g}', flush=True)
    xs, cs, das, vig, gotas = [], [], [], [], 0
    umbral = MINIMO
    for k in range(total):
        accion = cu.paso(observacion(gusto, k * DT_MS / 1000.0))
        x, ctl = medida(accion, a.objetivo)
        gusto *= k_gota
        espera = max(0, espera - 1)
        if len(historia) > 200:
            umbral = liston(historia)
        historia.append(x)
        dar = False
        if a.modo == 'contingente':
            dar = espera == 0 and x > umbral and previo <= umbral
        elif a.modo == 'azar':
            dar = espera == 0 and rng.random() < p_azar
        if dar:
            gusto += GOTA
            espera = refr
            gotas += 1
        previo = x
        xs.append(x)
        cs.append(ctl)
        das.append(float(accion['animo'].get('DA_accumbens', np.nan)))
        vig.append(c.sueno.vigilia)
        if (k + 1) % tics_bloque == 0:
            g, h = np.array(xs), np.array(cs)
            hechos += a.bloque
            fila = [datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), a.modo, a.objetivo, a.plasticidad,
                    round(hechos, 2), round(float(g.mean()), 5), round(float(h.mean()), 5),
                    round(float((g > HECHO).mean()), 4), round(float((h > HECHO).mean()), 4), round(gotas / a.bloque, 2),
                    round(float(np.nanmean(das)), 4), round(float(np.mean(vig)), 3), round(umbral, 4)]
            w.writerow(fila)
            f.flush()
            print(f'  min {hechos:7.1f}  media {fila[5]:+.4f} (control {fila[6]:+.4f})  hecho {fila[7]:.3f} '
                  f'(control {fila[8]:.3f})  gotas/min {fila[9]:5.1f}  DA {fila[10]:.3f}  vigilia {fila[11]:.2f}  '
                  f'({time.time() - t0:.0f} s)', flush=True)
            xs, cs, das, vig, gotas = [], [], [], [], 0
            prog['operante_min'] = round(hechos, 2)
            if time.time() - ultimo_guardado > 1800:
                guardar(cu, carpeta, prog)
                ultimo_guardado = time.time()
            if hasta is not None and datetime.datetime.now() >= hasta:
                print('hora límite', flush=True)
                break
    prog['operante_min'] = round(hechos, 2)
    guardar(cu, carpeta, prog)
    f.close()
    print(f'alumno guardado ({hechos:.1f} min de condicionamiento)', flush=True)


if __name__ == '__main__':
    main()
