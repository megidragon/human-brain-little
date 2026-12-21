# -*- coding: utf-8 -*-
"""
Medidas de marcha a partir de la trayectoria del cuerpo: separan andar hacia algún sitio de dar vueltas,
de girar sobre el sitio, de retroceder y de estar quieto.

Solo usa NumPy y no importa nada del proyecto: no toca el cerebro, el mundo ni los guiones del estudio.

Entradas (una muestra por tic, o cada varios tics):

    t      instante de cada muestra, en segundos, creciente
    x, z   posición horizontal, en metros (Mundo.pos[0] y Mundo.pos[2])
    rumbo  hacia dónde mira el cuerpo, en grados (Mundo.yaw)

Convenio del rumbo, el de entrenamiento/mundo.py y el de Minecraft: con rumbo 0 el cuerpo mira hacia +z; el vector
de avance es (-sen rumbo, cos rumbo) en (x, z).  El rumbo crece al girar hacia la derecha del propio cuerpo (en el
sentido de las agujas del reloj visto desde arriba, con +x a la derecha y +z hacia abajo).  Puede venir en
cualquier vuelta (-180..180, 0..360 o sin acotar): cada cambio entre dos muestras se lleva a -180..180, de modo que
pasar de +179 a -179 son +2 grados y no -358.  Eso exige que entre dos muestras el cuerpo gire menos de media
vuelta: el mundo gira como mucho 8 grados por tic (160 grados/s), así que vale muestrear hasta una vez por segundo.
Con `giro_max_grados_s` se comprueba; un salto mayor delata un muestreo demasiado lento o un cuerpo recolocado.

Lo que devuelve `medir` (un diccionario; distancias en metros, ángulos en grados, tiempos en segundos):

    longitud_m           camino recorrido: suma de los pasos entre muestras.  Nunca es negativa: cuenta igual avanzar,
                         retroceder y dar vueltas
    desplazamiento_m     distancia en línea recta entre el primer punto y el último (0 en un círculo cerrado)
    avance_eje_m         parte del desplazamiento a lo largo del rumbo inicial; positivo hacia donde miraba al empezar,
                         negativo si acaba detrás
    deriva_lateral_m     la otra parte; positivo a la derecha del rumbo inicial
    avance_rumbo_m       suma de cada paso proyectado sobre el rumbo de ese momento, con signo.  Es lo que mide
                         p95_andar_premio.py (Mundo.v por tic): un círculo andado de frente lo cuenta entero
    adelante_m, atras_m  las partes positiva y negativa de avance_rumbo_m (las dos, sin signo)
    giro_neto_grados     rumbo final menos inicial, sin recortar a una vuelta; positivo a la derecha
    giro_acumulado_grados  suma de los giros sin signo: un zigzag suma aunque el neto sea 0
    vueltas              giro_neto_grados / 360
    rectitud             desplazamiento_m / longitud_m, de 0 (vuelve al origen) a 1 (línea recta); 0 si no se movió
    eficacia_eje         avance_eje_m / longitud_m, de -1 a 1; 0 si no se movió
    radio_giro_m         longitud_m / |giro neto en radianes|: el radio del círculo que daría ese camino con ese
                         giro; infinito si no hay giro neto
    *_m_min, *_grados_min  lo anterior por minuto de registro

Y si se da un objetivo (x, z):

    distancia_inicial_m, distancia_final_m, distancia_minima_m
    progreso_objetivo_m  distancia inicial menos final: positivo si acaba más cerca
    progreso_relativo    progreso_objetivo_m / distancia_inicial_m (1 = llega; None si ya empezaba encima)
    llegada_s            primer instante, desde el comienzo, a menos de `radio_llegada` del objetivo; None si no llega
    longitud_tras_llegar_m  camino recorrido después de llegar: 0 si se para al llegar; None si no llega

`clasificar` pone una etiqueta a esas medidas con umbrales explícitos y provisionales.  `por_ventanas` repite la
medida en tramos de duración fija, cada uno respecto a su propio punto y rumbo de partida.
`trayectoria_de_avance` reconstruye la posición a partir del avance por tic y el rumbo, para registros que solo
guardan eso.

    python estudios/aprendizaje/medidas_marcha.py REGISTRO.npz [--objetivo X Z] [--ventana S]

lee un NPZ con las series t, x, z y rumbo.  Las pruebas están en pruebas/prueba_medidas_marcha.py.
"""
import argparse
import json
import math
import sys

import numpy as np

QUIETO_M_MIN = 2.0          # por debajo de esta longitud por minuto no se considera que ande
GIRO_SITIO_GRADOS_MIN = 90.0    # sin andar, a partir de este giro acumulado por minuto gira sobre el sitio
RECTITUD_DIRIGIDA = 0.8     # rectitud mínima de una marcha dirigida
RECTITUD_CIRCULOS = 0.5     # rectitud máxima de una marcha en círculos
VUELTA_CIRCULOS = 0.75      # vueltas netas mínimas (en valor absoluto) de una marcha en círculos
PARTE_ATRAS = 0.5           # retrocede si lo andado hacia atrás supera a lo andado de frente en esta parte del camino


def dif_angular(desde, hasta):
    """Giro más corto de `desde` a `hasta`, en grados, en -180..180 (media vuelta exacta sale -180)."""
    return (np.asarray(hasta, float) - np.asarray(desde, float) + 180.0) % 360.0 - 180.0


def direccion(rumbo):
    """Vector unitario (dx, dz) hacia donde mira un cuerpo con ese rumbo."""
    r = np.radians(np.asarray(rumbo, float))
    return -np.sin(r), np.cos(r)


def _series(t, x, z, rumbo):
    t, x, z, rumbo = (np.asarray(v, float) for v in (t, x, z, rumbo))
    if not (t.ndim == 1 and t.shape == x.shape == z.shape == rumbo.shape):
        raise ValueError('t, x, z y rumbo deben ser series de la misma longitud')
    if t.size < 2:
        raise ValueError('hacen falta al menos dos muestras')
    if not (np.isfinite(t).all() and np.isfinite(x).all() and np.isfinite(z).all() and np.isfinite(rumbo).all()):
        raise ValueError('hay valores no finitos en el registro')
    if (np.diff(t) <= 0).any():
        raise ValueError('el tiempo debe ser estrictamente creciente')
    return t, x, z, rumbo


def medir(t, x, z, rumbo, objetivo=None, radio_llegada=0.5, giro_max_grados_s=None):
    """Medidas de un tramo continuo de trayectoria (ver la cabecera del módulo)."""
    t, x, z, rumbo = _series(t, x, z, rumbo)
    dt, dx, dz = np.diff(t), np.diff(x), np.diff(z)
    giro = dif_angular(rumbo[:-1], rumbo[1:])
    if giro_max_grados_s is not None and (np.abs(giro) > giro_max_grados_s * dt + 1e-9).any():
        k = int(np.argmax(np.abs(giro) - giro_max_grados_s * dt))
        raise ValueError(f'giro de {giro[k]:+.1f} grados entre las muestras {k} y {k + 1}: '
                         'muestreo demasiado lento o cuerpo recolocado')
    paso = np.hypot(dx, dz)
    ux, uz = direccion(rumbo[1:])                       # el mundo gira y luego avanza: cada paso va con el rumbo de llegada
    de_frente = dx * ux + dz * uz
    u0x, u0z = direccion(rumbo[0])
    Dx, Dz = x[-1] - x[0], z[-1] - z[0]
    dur = float(t[-1] - t[0])
    longitud = float(paso.sum())
    despl = float(math.hypot(Dx, Dz))
    eje = float(Dx * u0x + Dz * u0z)
    neto = float(giro.sum())
    m = dict(
        muestras=int(t.size), duracion_s=dur,
        longitud_m=longitud, desplazamiento_m=despl,
        avance_eje_m=eje, deriva_lateral_m=float(-Dx * u0z + Dz * u0x),
        avance_rumbo_m=float(de_frente.sum()),
        adelante_m=float(np.clip(de_frente, 0.0, None).sum()), atras_m=float(-np.clip(de_frente, None, 0.0).sum()),
        giro_neto_grados=neto, giro_acumulado_grados=float(np.abs(giro).sum()), vueltas=neto / 360.0,
        giro_max_muestra_grados=float(np.abs(giro).max()),
        rectitud=despl / longitud if longitud > 0.0 else 0.0,
        eficacia_eje=eje / longitud if longitud > 0.0 else 0.0,
        radio_giro_m=longitud / math.radians(abs(neto)) if abs(neto) > 1e-9 else math.inf,
    )
    for k in ('longitud_m', 'desplazamiento_m', 'avance_eje_m', 'avance_rumbo_m', 'giro_acumulado_grados'):
        m[k + '_min'] = m[k] * 60.0 / dur
    if objetivo is not None:
        ox, oz = (float(v) for v in objetivo)
        d = np.hypot(x - ox, z - oz)
        dentro = np.nonzero(d <= radio_llegada)[0]
        k = int(dentro[0]) if dentro.size else None
        m.update(distancia_inicial_m=float(d[0]), distancia_final_m=float(d[-1]), distancia_minima_m=float(d.min()),
                 progreso_objetivo_m=float(d[0] - d[-1]),
                 progreso_relativo=float((d[0] - d[-1]) / d[0]) if d[0] > 0.0 else None,
                 llegada_s=None if k is None else float(t[k] - t[0]),
                 longitud_tras_llegar_m=None if k is None else float(paso[k:].sum()))
    return m


def clasificar(m, quieto_m_min=QUIETO_M_MIN, giro_sitio_grados_min=GIRO_SITIO_GRADOS_MIN,
               rectitud_dirigida=RECTITUD_DIRIGIDA, rectitud_circulos=RECTITUD_CIRCULOS, vuelta_circulos=VUELTA_CIRCULOS,
               parte_atras=PARTE_ATRAS):
    """Etiqueta de un tramo medido: 'quieto', 'giro_en_el_sitio', 'retroceso', 'marcha_dirigida', 'circulos' o
    'errante'.  Los umbrales son provisionales y dependen de la duración del tramo: una curva suave parece recta en
    10 s y un círculo en 5 min.  Comparar siempre tramos de la misma duración.  El giro acumulado no sirve para
    separar los círculos: el cuerpo se balancea a cada paso y el maestro, andando recto, acumula 2.500-2.800 grados
    por minuto (docs/coordinacion/claude/maestro_marcha.py)."""
    if m['longitud_m_min'] < quieto_m_min:
        return 'giro_en_el_sitio' if m['giro_acumulado_grados_min'] >= giro_sitio_grados_min else 'quieto'
    if m['atras_m'] - m['adelante_m'] > parte_atras * m['longitud_m']:
        return 'retroceso'
    if m['rectitud'] >= rectitud_dirigida:               # aunque antes se dé la vuelta: el eje inicial no decide
        return 'marcha_dirigida'
    if m['rectitud'] <= rectitud_circulos and abs(m['vueltas']) >= vuelta_circulos:
        return 'circulos'
    return 'errante'


def por_ventanas(t, x, z, rumbo, ventana_s=60.0, **kw):
    """Lista de medidas de tramos seguidos de `ventana_s` segundos (el último, incompleto, se descarta).  Cada tramo
    se mide respecto a su propio punto y rumbo de partida y lleva su etiqueta en 'clase' y su comienzo en 'desde_s'."""
    t, x, z, rumbo = _series(t, x, z, rumbo)
    if ventana_s <= 0:
        raise ValueError('la ventana debe durar más de 0 s')
    filas, a = [], 0
    while True:
        b = int(np.searchsorted(t, t[a] + ventana_s - 1e-9))
        if b >= t.size:
            return filas
        m = medir(t[a:b + 1], x[a:b + 1], z[a:b + 1], rumbo[a:b + 1], **kw)
        m.update(desde_s=float(t[a] - t[0]), clase=clasificar(m))
        filas.append(m)
        a = b


def trayectoria_de_avance(avance, rumbo, x0=0.0, z0=0.0, rumbo0=None):
    """Posición a partir del avance con signo de cada tic (m, lo que guarda p95 en `av`) y del rumbo tras cada tic,
    como lo hace Mundo._mover en campo abierto (sin paredes): primero gira y luego avanza con el rumbo nuevo.
    Devuelve x, z y rumbo con el punto de partida delante (una muestra más que tics); rumbo0 es el rumbo de
    partida (por omisión, el del primer tic)."""
    avance, rumbo = np.asarray(avance, float), np.asarray(rumbo, float)
    if avance.shape != rumbo.shape or avance.ndim != 1:
        raise ValueError('avance y rumbo deben ser series de la misma longitud')
    ux, uz = direccion(rumbo)
    x = np.concatenate([[x0], x0 + np.cumsum(avance * ux)])
    z = np.concatenate([[z0], z0 + np.cumsum(avance * uz)])
    return x, z, np.concatenate([[rumbo[0] if rumbo0 is None else rumbo0], rumbo])


def main(argv=None):
    p = argparse.ArgumentParser(description='Medidas de marcha de un registro NPZ con las series t, x, z y rumbo.')
    p.add_argument('registro')
    p.add_argument('--objetivo', nargs=2, type=float, metavar=('X', 'Z'))
    p.add_argument('--ventana', type=float, help='además, medidas por tramos de esta duración en segundos')
    a = p.parse_args(argv)
    d = np.load(a.registro)
    falta = [k for k in ('t', 'x', 'z', 'rumbo') if k not in d]
    if falta:
        sys.exit(f'{a.registro}: faltan las series {", ".join(falta)} (tiene {", ".join(d.files)})')
    m = medir(d['t'], d['x'], d['z'], d['rumbo'], objetivo=a.objetivo)
    m['clase'] = clasificar(m)
    if a.ventana:
        m['ventanas'] = por_ventanas(d['t'], d['x'], d['z'], d['rumbo'], a.ventana, objetivo=a.objetivo)
    for f in [m] + m.get('ventanas', []):                # JSON no tiene infinito
        if math.isinf(f['radio_giro_m']):
            f['radio_giro_m'] = None
    json.dump(m, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == '__main__':
    main()
