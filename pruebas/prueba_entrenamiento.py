# -*- coding: utf-8 -*-
"""
Prueba del entrenamiento por imitación: ¿el maestro sigue sabiendo hacer cada lección?
(alrededor de un minuto, en la CPU y sin cerebro)

    python pruebas/prueba_entrenamiento.py [--cerebro]

Pasa las once lecciones con un alumno perfecto, en dos situaciones cada una. El alumno perfecto es
un cuerpo que hace exactamente lo que pide el maestro, con una boca que traga sola a los 600 ms,
como la de la interfaz.  Comprueba, con márgenes amplios, que mira la comida, come, anda, va a por
la comida y la busca, vuelve a casa, se sienta y se levanta, se tumba en la cama, y coge cosas de una mesa y las deja en otro
sitio, sin moverse y llevándolas andando.

Además, en todas las mesas del prado se alcanza lo que hay encima, y al que está sujeto ante una las piernas no lo apartan.
Y cada flexor dobla su articulación hacia el lado que supone el genoma.

Y el maestro de Minecraft (entrenamiento/minecraft.py) en el mismo mundo, que hace de mod: su
rutina a ciegas tiene que comer, andar, dar medias vueltas contadas por el vestíbulo (lo que cuenta
tiene que coincidir con lo que gira el cuerpo), sentarse y, en la cama, tumbarse y levantarse.

Y el listón del aprendizaje operante (entrenamiento/operante.py): sube con lo que hace el alumno, no baja
del mínimo y nunca queda por encima de lo que da una articulación.

Con --cerebro, además, vive 20 s de la lección de comer con la plantilla de cerebro nuevo de
escala 0,02 (en CEREBRO_DISPOSITIVO, o en la CPU): comprueba que la sesión entera funciona con
un cerebro de verdad (el control compartido, el premio y lo que se mide).

Termina con código 0 si todo pasa y 1 si algo falla.  Ver docs/ENTRENAMIENTO.md.
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entrenamiento.cinematica import DER, POSTURAS, SEGMENTOS, SENTADO, Cinematica  # noqa: E402
from entrenamiento.lecciones import LECCIONES, ORDEN  # noqa: E402
from entrenamiento.minecraft import NOMBRES, Piloto, descansar  # noqa: E402
from entrenamiento.mundo import TIC_S, Mundo, angulo  # noqa: E402

# lo que tiene que conseguir el alumno perfecto en cada lección
CRITERIOS = {
    'mirar': lambda r: r['mirando'] >= 0.9 and r['error_medio'] < 5.0,
    'comer': lambda r: r['bocados'] >= 10,
    'pasos': lambda r: r['adelante_por_minuto'] >= 25.0,
    'andar': lambda r: r['metros_por_minuto'] >= 20.0 and r['acercado_por_minuto'] >= 0.7 * r['metros_por_minuto'],
    'ir_a_comida': lambda r: r['bocados'] >= 1,
    'buscar': lambda r: r['bocados'] >= 1,
    'volver_a_casa': lambda r: r['en_casa_s'] is not None and r['en_cama_s'] is not None,
    'descansar': lambda r: r['sentarse'] >= 1 and r['levantarse'] >= 1 and r['sentado_s'] >= 20.0,
    'dormir': lambda r: r['tumbado_s'] >= 60.0,
    'pasar': lambda r: r['movidos'] >= 8,
    'recoger': lambda r: r['movidos'] >= 5,
    'llevar': lambda r: r['movidos'] >= 2 and r['movido_m'] >= 4.0,
}


def alumno_perfecto(m, nombre, semilla, segundos=None):
    """Una lección entera con un cuerpo que hace lo que pide el maestro."""
    lec = LECCIONES[nombre](m, np.random.default_rng(semilla))
    lec.duracion_s = segundos or lec.duracion_s
    lec.preparar()
    guion = lec.inicio()
    q, cab, apertura = m.cin.q.copy(), np.zeros(3), 0.15
    en_boca, t_boca = None, 0
    for _ in range(int(round(lec.duracion_s / TIC_S))):
        g = next(guion)
        m.observar()
        q = np.where(np.isnan(g.q), q, g.q)
        cab = np.where(np.isnan(g.cabeza), cab, g.cabeza)
        if not math.isnan(g.boca):
            apertura = g.boca
        accion = {'boca': {'con_bocado': en_boca is not None, 'tragado': False}, 'ojos': {}}
        if en_boca is None and m.en_labios is not None and apertura > 0.3:
            en_boca, t_boca = m.en_labios, 0
            accion['boca']['con_bocado'] = True
        elif en_boca is not None:
            t_boca += 1
            if t_boca >= 12:
                accion['boca']['tragado'] = True
                en_boca = None
        m.tras_accion(accion)
        lec.tic(accion, m.paso(q, cab))
    return lec.resultado()


def _con_piloto(m, p, segundos, comida_cada_s=None):
    """El mundo hace de mod para el piloto de Minecraft: le da lo que siente el cuerpo y pone los ángulos que manda."""
    r = dict(metros=0.0, giro_mundo=0.0, posturas={})
    for k in range(int(round(segundos / TIC_S))):
        if comida_cada_s and k % int(round(comida_cada_s / TIC_S)) == 0:
            m.dar(DER, 'manzana')
        try:
            a = p.paso(m.observar())
        except StopIteration:
            break
        m.tras_accion(a)
        q = np.array([[a['articulaciones'][n]['angulo'] for n in fila] for fila in NOMBRES])
        yaw = m.yaw
        r['metros'] += m.paso(q, (a['cabeza']['giro'], a['cabeza']['cabeceo'], a['cabeza']['ladeo']))
        r['giro_mundo'] += angulo(m.yaw - yaw)
        nombre = POSTURAS[m.postura]
        r['posturas'][nombre] = r['posturas'].get(nombre, 0.0) + TIC_S
    # el vestíbulo va en la cabeza: si la prueba acaba con ella girada hacia la mano, ese giro es del cuello y no del cuerpo
    r.update(bocados=len(m.bocados), girado_vestibulo=p.s.girado - 70.0 * m.cin.giro, al_final=POSTURAS[m.postura])
    return r


def maestro_en_minecraft():
    """El piloto de Minecraft con el mundo de entrenamiento haciendo de mod: la rutina entera y la cama."""
    m = Mundo(1)
    m.colocar(m.patio[0], m.patio[2], 30.0)
    r = _con_piloto(m, Piloto(1, verbose=False), 110.0, comida_cada_s=20.0)
    bien = (r['bocados'] >= 2 and r['metros'] >= 4.0 and r['giro_mundo'] >= 300.0
            and abs(r['girado_vestibulo'] - r['giro_mundo']) < 15.0 and r['posturas'].get('sentado', 0.0) >= 10.0)
    print(f"  {'bien ' if bien else 'FALLA'} maestro en Minecraft: bocados {r['bocados']}, {r['metros']:.1f} m, "
          f"giro {r['giro_mundo']:.0f}° (vestíbulo {r['girado_vestibulo']:.0f}°), sentado "
          f"{r['posturas'].get('sentado', 0.0):.1f} s", flush=True)
    m = Mundo(1)
    m.colocar(m.junto_cama[0], m.junto_cama[2], 0.0, postura=SENTADO)
    p = Piloto(2, verbose=False)
    p.guion = descansar(p.mae, p.s, p.rng)
    p.mae.medir_pies()
    r = _con_piloto(m, p, 60.0)
    en_cama = r['posturas'].get('tumbado', 0.0) >= 10.0 and r['al_final'] == 'de_pie'
    print(f"  {'bien ' if en_cama else 'FALLA'} maestro en Minecraft, en la cama: tumbado "
          f"{r['posturas'].get('tumbado', 0.0):.1f} s, al final {r['al_final']}", flush=True)
    return bien and en_cama


def cada_flexor_dobla():
    """El genoma da por sabido hacia dónde mueve cada músculo (la retirada y el generador de pasos contraen a la vez los flexores
    de cadera, rodilla y tobillo para levantar el pie): el cuerpo tiene que doblarse así."""
    def cuerpo(**q):
        c = Cinematica()
        c.q[:] = 0.0
        for nombre, v in q.items():
            c.q[:, SEGMENTOS.index(nombre)] = v
        c.calcular()
        return c
    def altura(p, c, desde):                                     # respecto de otra parte del cuerpo, en m
        return float((getattr(c, p)[DER] - getattr(c, desde)[DER])[1])
    def delante(p, c, desde):
        return float((getattr(c, p)[DER] - getattr(c, desde)[DER]) @ c.adelante)
    lejos = lambda p, c, desde: float(np.linalg.norm(getattr(c, p)[DER] - getattr(c, desde)[DER]))
    mide = {
        'cadera': ('lleva la rodilla hacia delante', lambda c: delante('rodilla', c, 'cadera')),
        'rodilla': ('acerca el tobillo a la cadera', lambda c: -lejos('tobillo', c, 'cadera')),
        'tobillo': ('sube la punta del pie', lambda c: altura('punta', c, 'tobillo')),
        'tronco': ('inclina el cuerpo hacia delante', lambda c: float((c.cuello - c.pelvis) @ c.adelante)),
        'hombro': ('lleva el codo hacia delante', lambda c: delante('codo', c, 'hombro')),
        'codo': ('acerca la muñeca al hombro', lambda c: -lejos('muneca', c, 'hombro')),
        'muneca': ('sube la palma', lambda c: altura('mano', c, 'muneca')),
        'dedos_mano': ('cierra la mano', lambda c: c.cierre(DER)),
    }
    mal = [f'{seg} no {que}' for seg, (que, f) in mide.items()
           if not f(cuerpo(**{seg: -0.6})) < f(cuerpo()) < f(cuerpo(**{seg: 0.6}))]
    print(f"  {'FALLA' if mal else 'bien '} cada flexor dobla su articulación: {', '.join(mal) or ', '.join(mide)}", flush=True)
    return not mal


def liston_alcanzable():
    """Un alumno que mantuviera la mano arriba del todo aún tiene que poder ganar una gota al volver a levantarla."""
    from entrenamiento.operante import MINIMO, TOPE, liston
    casos = [('quieto', [0.0] * 600, MINIMO), ('a medias', [0.0] * 540 + [0.5] * 60, 0.5), ('arriba', [1.0] * 600, TOPE)]
    bien = True
    for nombre, historia, techo in casos:
        u = liston(historia)
        ok = MINIMO <= u <= techo < 1.0
        bien &= ok
        print(f"  {'bien ' if ok else 'FALLA'} listón de un alumno {nombre}: {u:.3f}", flush=True)
    return bien


def cada_mesa():
    """En todas las mesas del prado se puede coger lo que hay encima (sobre una hay un árbol: las cosas acababan en la copa, a 5 m, y
    ni el maestro las alcanzaba), y al que está sujeto ante ella las piernas no lo apartan."""
    m, vistas, bien = Mundo(1), {}, True
    for x, z in m.mesas:
        o = m.poner_comida('manzana', x + 0.5, z + 0.5)
        bien &= abs(o.pos[1] - 1.0) < 0.01
    fuera = sum(not m.dentro_de_casa(x + 0.5, z + 0.5) for x, z in m.mesas)
    for semilla in range(40):
        if len(vistas) == fuera:
            break
        r = alumno_perfecto(m, 'pasar', semilla, 10.0)
        mesa = min(m.mesas, key=lambda t: math.hypot(t[0] + 0.5 - m.pos[0], t[1] + 0.5 - m.pos[2]))
        vistas.setdefault(mesa, r['movidos'])
    bien &= len(vistas) == fuera and min(vistas.values()) >= 3
    antes = m.pos.copy()
    for k in range(100):
        m.paso(np.random.default_rng(k).uniform(-1, 1, (2, 10)), np.zeros(3))
    bien &= m.sujeto and np.array_equal(antes, m.pos) and m.asiento is None
    print(f"  {'bien ' if bien else 'FALLA'} cada mesa del prado: cosas movidas en 10 s, {vistas}", flush=True)
    return bien


def con_cerebro():
    """20 s de comer con la plantilla de 0,02: la sesión entera con un cerebro de verdad."""
    from entrenamiento.__main__ import cargar
    from entrenamiento.sesion import Sesion
    cu, _, _ = cargar(plantilla=True, escala=0.02, hilos=2)
    s = Sesion(cu, Mundo(1), np.random.default_rng(0), premio='dulce')
    lec = LECCIONES['comer'](s.m, np.random.default_rng(0))
    lec.duracion_s = 20.0
    r = s.episodio(lec, 1.0, entrenar=True)
    print(f'  con cerebro: {r}')
    return (r['acierto'] is not None and r['parte'] is not None and r['bocados'] >= 1 and r['premios'] >= 1
            and r['da_accumbens'] is not None)


def main():
    t0 = time.time()
    fallos = []
    m = Mundo(1)
    for nombre in ORDEN:
        for semilla in (0, 1):
            r = alumno_perfecto(m, nombre, semilla)
            bien = CRITERIOS[nombre](r)
            cifras = ', '.join(f'{k} {v:.2f}' if isinstance(v, float) else f'{k} {v}' for k, v in r.items())
            print(f"  {'bien ' if bien else 'FALLA'} {nombre:<14} situación {semilla}: {cifras}", flush=True)
            if not bien:
                fallos.append(f'{nombre} (situación {semilla})')
    if not maestro_en_minecraft():
        fallos.append('el maestro en Minecraft')
    if not cada_mesa():
        fallos.append('las mesas del prado')
    if not cada_flexor_dobla():
        fallos.append('hacia dónde se dobla cada articulación')
    if not liston_alcanzable():
        fallos.append('el listón del aprendizaje operante')
    if '--cerebro' in sys.argv[1:]:
        if not con_cerebro():
            fallos.append('la sesión con cerebro')
    print(f'{time.time() - t0:.0f} s')
    if fallos:
        print('FALLA: ' + ', '.join(fallos))
        sys.exit(1)
    print('todo bien')


if __name__ == '__main__':
    main()
