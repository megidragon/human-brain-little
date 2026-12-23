# -*- coding: utf-8 -*-
"""
Prueba de guardar, cargar y congelar: ¿un cerebro guardado es el mismo cerebro?
(menos de un minuto; desarrolla su propia red de 80.000 neuronas y no toca ningún estado del proyecto)

    python pruebas/prueba_recarga.py            # CEREBRO_DISPOSITIVO=gpu para el motor de la tarjeta

  0. la misma semilla da siempre el mismo cerebro, también en la tarjeta;
  1. el que se guarda y sigue, y el que lo carga y sigue, dan las mismas espigas, los mismos pesos y las mismas
     acciones del cuerpo; también con la exploración motora y el mapa muscular, que van apagados en el genoma;
  2. cargar en un objeto que ya ha vivido deja lo mismo que cargar en uno nuevo;
  3. con el aprendizaje parado no cambia ningún peso, y congelar es una intervención: no se guarda;
  4. el cerebro recién madurado aprende como el que se carga de su plantilla;
  5. un guardado que se corta a medias no estropea el anterior ni deja una mezcla;
  6. los estados de antes de estos cambios siguen cargándose.

Termina con código 0 si todo pasa y 1 si algo falla.
"""
import json
import os
import shutil
import sys
import tempfile
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from cerebro import Cerebro, guardado  # noqa: E402
from cerebro.genoma.aprendizaje import MEMORIA  # noqa: E402
from cerebro.interfaz import Cuerpo  # noqa: E402

ESCALA = 0.01
FALLOS = []


def comprobar(nombre, ok, detalle=''):
    print(f"  {'✔' if ok else '✘'} {nombre}" + (f'  ({detalle})' if detalle else ''), flush=True)
    if not ok:
        FALLOS.append(nombre)


def nuevo():
    return Cerebro(escala=ESCALA, semilla=1, verbose=False)


def cuerpo(c, **k):
    return Cuerpo(c, dt_ms=50, compresion=72.0, **k)


def vivir(cu, tics, desde=0):
    """Un rato con de todo: gotas dulces, luz, ruido, un bocado, contactos y una articulación llevada."""
    out = []
    for k in range(desde, desde + tics):
        r = np.random.default_rng(k)
        obs = {'vista': {'imagen': r.random((12, 16)).astype(np.float32)}, 'postura': {'tipo': 'sentado'},
               'tacto': [dict(parte='mano', lado='D', presion=0.5, radio=0.5)] if k % 7 < 3 else [],
               'oido': {'fuentes': [dict(hz=900, db=60, azimut=-40, distancia=1.0)]} if k % 11 < 4 else {},
               'olfato': {'fruta': 0.5} if k % 13 < 5 else {}}
        if k % 20 < 6:
            obs['gusto'] = {'dulce': 0.8}
        if k % 30 == 4:
            obs['boca'] = {'alimento': dict(sabores={'dulce': 0.7}, olor='fruta', nutrientes=np.float32(0.2))}
        if k % 9 == 0:
            obs['articulaciones'] = {'codo_I': dict(angulo=0.4, velocidad=0.1, carga=0.3)}
        out.append(json.dumps(cu.paso(obs), sort_keys=True))
    return out


def foto(c):
    """Todo lo que cambia al vivir.  De las tablas de sinapsis, solo las que existen."""
    if c.gpu is not None:
        c.gpu.al_dia.clear()                      # que baje lo que hay de verdad en la tarjeta
    c.al_dia()
    r = c.red
    h = {n: np.array(getattr(r, n)) for n in ('v', 'u', 'esc', 'ibias', 'cuenta', 'pop_cuenta', 'syn_cnt', 'pr_nsin', 'pr_gan')}
    vivas = np.zeros(r.syn_w.size, bool)
    for q in range(r.n_proy):
        n, K = int(r.pop_n[r.pr_src[q]]), int(r.pr_K[q])
        cnt = r.syn_cnt[r.pr_coff[q]:r.pr_coff[q] + n]
        vivas[r.pr_off[q]:r.pr_off[q] + n * K] = (np.arange(K)[None, :] < cnt[:, None]).ravel()
    h['syn_tgt'], h['syn_w'] = np.where(vivas, r.syn_tgt, 0), np.where(vivas, r.syn_w, 0)
    if c.memoria:
        h['syn_l'], h['consigna'] = np.where(vivas, c.peso_lento, 0), np.array(c.consigna)
    h['C'] = c.q.C.copy()
    return h


def distintos(a, b):
    return [k for k in a if k not in b or not np.array_equal(a[k], b[k])]


def gemelos():
    print('0 · La misma semilla, el mismo cerebro')
    a, b = nuevo(), nuevo()
    for c in (a, b):
        c.desarrollar(1.2, informe=1e9)           # el crecimiento reparte los huecos de cada neurona entre los que piden sitio
    d = distintos(foto(a), foto(b))
    comprobar('dos cerebros iguales crecen igual', not d, ', '.join(d))


def seguir(tmp, plantilla):
    print('1 · Seguir después de guardar es lo mismo que cargar y seguir')
    for nombre, extra in (('la memoria del genoma', None),
                          ('la exploración y el mapa muscular', dict(explora=3.0, explora_mapa=0.7, consigna_zona_ancho=0.035))):
        c = nuevo()
        c.cargar(plantilla)
        c.q.plast = 3.0
        if extra:
            c.activar_memoria(**{**MEMORIA, **extra})
        cu = cuerpo(c)
        vivir(cu, 63)                             # 3,15 s: ni en el segundo ni en el cuarto de segundo justos
        carpeta = os.path.join(tmp, 'vivo' if not extra else 'explora')
        cu.guardar(carpeta)
        a, fa = vivir(cu, 45, 63), foto(c)
        c2 = nuevo()
        cu2 = cuerpo(c2)
        cu2.cargar(carpeta)
        b, fb = vivir(cu2, 45, 63), foto(c2)
        d = distintos(fa, fb)
        comprobar(f'con {nombre}: la red queda igual', not d, ', '.join(d) or f'{len(fa)} medidas')
        iguales = sum(x == y for x, y in zip(a, b))
        comprobar(f'con {nombre}: el cuerpo hace lo mismo', iguales == len(a), f'{iguales} de {len(a)} tics')
        if not extra:
            print('2 · Cargar en un objeto que ya ha vivido')
            vivir(cu, 20, 500)
            cu.cargar(carpeta)
            d = distintos(fb, foto(c)) if vivir(cu, 45, 63) == b else ['las acciones']
            comprobar('el mismo estado, en el objeto que lo guardó', not d, ', '.join(d))
            c3, usado = nuevo(), c
            c3.cargar(plantilla)
            usado.compresion_lenta = 1.0
            usado.cargar(plantilla)
            usado.q.extra[...] = 0.0
            usado.red.tasa_ent[:] = c3.red.tasa_ent
            usado.avanzar(2000)
            c3.avanzar(2000)
            d = distintos(foto(c3), foto(usado))
            comprobar('una plantilla, en el objeto de un cerebro que había aprendido', not d, ', '.join(d))
    return carpeta.replace('explora', 'vivo')


def congelado(tmp, vivo):
    print('3 · Congelar')
    c = nuevo()
    c.cargar(vivo)
    c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
    antes = foto(c)
    for _ in range(4):
        c.corriente('ctx.m1.I.L5_ET', 3.0)
        c.estimular('ent.gusto.*.ganglios', grupo='dulce')
        c.avanzar(300)
        c.reposo()
        c.corriente('ctx.m1.I.L5_ET', 0.0)
        c.avanzar(400)
    d = [k for k in distintos(antes, foto(c)) if k in ('syn_w', 'syn_l', 'consigna', 'syn_tgt', 'syn_cnt', 'esc')]
    comprobar('con el aprendizaje parado no cambia ningún peso ni la consigna', not d, ', '.join(d))
    carpeta = os.path.join(tmp, 'congelado')
    c.guardar(carpeta)
    with open(os.path.join(carpeta, 'cerebro.json'), encoding='utf-8') as f:
        cfg = json.load(f)['cfg']
    c.congelar(False, False, False)
    comprobar('un estado guardado congelado vuelve vivo, y se puede despertar',
              cfg['eta_e'] > 0 and c.cfg['eta_e'] == cfg['eta_e'] and c.aprendizaje and c.estructural, f"eta_e {cfg['eta_e']}")


def recien(c, plantilla):
    print('4 · El recién madurado')
    comprobar('vive con la memoria del genoma', c.memoria is not None and c.memoria['consigna'] == MEMORIA['consigna'])
    with open(os.path.join(plantilla, 'cerebro.json'), encoding='utf-8') as f:
        meta = json.load(f)
    comprobar('y su plantilla se guarda sin ella (la enciende quien la carga)',
              'memoria' not in meta and not os.path.exists(os.path.join(plantilla, 'syn_l.npy')))
    c2 = nuevo()
    c2.cargar(plantilla)
    c.avanzar(1500)
    c2.avanzar(1500)
    d = distintos(foto(c), foto(c2))
    comprobar('sigue igual que el cargado de su plantilla', not d, ', '.join(d))


def cortes(tmp, vivo):
    print('5 · Guardados que se cortan')
    carpeta = os.path.join(tmp, 'cortes')
    shutil.copytree(vivo, carpeta)
    ver = lambda: {n: open(os.path.join(carpeta, n), 'rb').read() for n in sorted(os.listdir(carpeta))}  # noqa: E731
    antes = ver()

    def peta(prov):
        np.save(os.path.join(prov, 'syn_w.npy'), np.zeros(3))
        raise KeyboardInterrupt
    try:
        guardado.guardar(carpeta, peta)
    except KeyboardInterrupt:
        pass
    comprobar('si se corta al escribir, queda el anterior entero', ver() == antes)
    # muerte del proceso con todo escrito y a medio pasar: se simula dejando de pasar archivos a la mitad
    c = nuevo()
    c.cargar(carpeta)
    c.avanzar(1000)
    pasar, hechos = guardado._pasar, []

    def a_medias(a, b, **k):
        if len(hechos) >= 9:
            raise RuntimeError('se fue la luz')
        hechos.append(b)
        pasar(a, b, **k)
    guardado._pasar = a_medias
    try:
        c.guardar(carpeta)
    except RuntimeError:
        pass
    finally:
        guardado._pasar = pasar
    mezcla = os.path.exists(os.path.join(carpeta, guardado.PROVISIONAL, guardado.LISTO))
    c2 = nuevo()
    c2.cargar(carpeta)
    d = distintos(foto(c), foto(c2))
    comprobar('si se corta al pasar los archivos, quien lo carga lo completa',
              mezcla and not d and c2.t == c.t and not os.path.exists(os.path.join(carpeta, guardado.PROVISIONAL)),
              ', '.join(d) or f'{len(hechos)} archivos pasados antes del corte')
    # un cerebro sin memoria guardado donde había uno con ella
    c.memoria, c._cons_viva = None, False
    c.guardar(carpeta)
    comprobar('no quedan archivos del cerebro que había antes',
              not any(os.path.exists(os.path.join(carpeta, n)) for n in ('syn_l.npy', 'consigna.npy')))


def antiguo(tmp, vivo):
    print('6 · Estados de antes')
    carpeta = os.path.join(tmp, 'antiguo')
    shutil.copytree(vivo, carpeta)
    os.remove(os.path.join(carpeta, 'cuerpo.npz'))
    for nombre, quedan in (('aux.npz', ('gr_prev', 'gr_tasa')), ('quimica.npz', ('C', 'ref_da', 'ref_5ht', 'r0_f'))):
        ruta = os.path.join(carpeta, nombre)
        with np.load(ruta) as z:
            d = {k: z[k] for k in quedan}
        np.savez(ruta, **d)
    for nombre, sobran in (('cerebro.json', ('formato',)), ('cuerpo.json', ('boca', 'animo'))):
        ruta = os.path.join(carpeta, nombre)
        with open(ruta, encoding='utf-8') as f:
            m = json.load(f)
        for k in sobran:
            m.pop(k)
        if 'medio' in m:
            m['medio'].update(K=18.0, tono=0.05)
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(m, f)
    c = nuevo()
    cu = cuerpo(c)
    cu.cargar(carpeta)
    cons = np.load(os.path.join(carpeta, 'consigna.npy'))
    comprobar('se cargan, con lo aprendido', np.array_equal(c.consigna, cons) and c.memoria is not None)
    comprobar('la compresión del cuerpo es la de quien lo crea, no la guardada', cu.medio.K == 72.0 == c.compresion_lenta,
              f'{cu.medio.K:g}')
    a = [json.loads(x) for x in vivir(cu, 20, 63)]
    pico = max(max(x['musculos'].values()) for x in a[:2])
    comprobar('y el primer tic no trae una ráfaga falsa', pico < 0.9 and a[0]['animo']['dopamina'] < 60.0,
              f"músculo más activo {pico:.2f}, dopamina {a[0]['animo']['dopamina']:.1f} Hz")


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    t0 = time.time()
    tmp = tempfile.mkdtemp(prefix='cerebro_recarga_')
    try:
        gemelos()
        c = nuevo()
        c.desarrollar(6.0, informe=1e9)
        c.madurar(2.0)
        plantilla = os.path.join(tmp, 'plantilla')
        c.guardar(plantilla)
        print(f'red de {c.red.N:,} neuronas en la {c.dispositivo.upper()}'.replace(',', '.'))
        vivo = seguir(tmp, plantilla)
        congelado(tmp, vivo)
        recien(c, plantilla)
        cortes(tmp, vivo)
        antiguo(tmp, vivo)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f'\n{"TODO CORRECTO" if not FALLOS else f"{len(FALLOS)} FALLO(S): " + "; ".join(FALLOS)}  ({time.time() - t0:.0f} s)')
    return 1 if FALLOS else 0


if __name__ == '__main__':
    sys.exit(main())
