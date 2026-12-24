# -*- coding: utf-8 -*-
"""
Prueba de lo que la memoria cambia en las microzonas del cerebelo (Cerebro.activar_memoria: coac_cb, bloque_cb, afloja_cb, homeo_oliva
y postura_cb).
(un par de minutos; desarrolla su propia red pequeña con la receta gy1 y no toca ningún estado del proyecto)

    python pruebas/prueba_microzonas.py            # CEREBRO_DISPOSITIVO=gpu para el motor de la tarjeta

A la oliva de un músculo se le da un empujón de corriente, como si avisara de un error, y se mira qué escribe en las fibras paralelas de su
microzona y en las de la del músculo contrario:

  1. como siempre (coac_cb = -1), lo que gana un músculo lo pierde el otro;
  2. con 0 gana solo el suyo, y con 0,33 los dos, el suyo más;
  3. la oliva que avisa es la única que se toma por aviso, y sin aviso la descarga de fondo casi no escribe nada;
  4. con el empujón la oliva se va acostumbrando, y con homeo_oliva = 0, no;
  5. guardado en mitad de un aviso y vuelto a cargar, sigue igual;
  6. con postura_cb, la regla que tensa y la que afloja son solo para el cuello y el tronco.

Termina con código 0 si todo pasa y 1 si algo falla.
"""
import os
import shutil
import sys
import tempfile
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
with open(os.path.join(RAIZ, 'estudios', 'aprendizaje', 'datos', 'guia_gy1.txt'), encoding='utf-8') as _f:
    os.environ['CEREBRO_GUIA'] = _f.read().strip() + ',pft=1'       # se lee al importar el genoma.  «pft» lo pide postura_cb
os.environ['CEREBRO_MEMORIA'] = ''

from cerebro import Cerebro  # noqa: E402
from cerebro.genoma.aprendizaje import MEMORIA  # noqa: E402
from cerebro.registro import _ocupadas  # noqa: E402

ESCALA, EMPUJON, SUYO, CONTRARIO = 0.01, 8.0, 'codo_flexor', 'codo_extensor'
FALLOS = []


def comprobar(nombre, ok, detalle=''):
    print(f"  {'✔' if ok else '✘'} {nombre}" + (f'  ({detalle})' if detalle else ''), flush=True)
    if not ok:
        FALLOS.append(nombre)


def nuevo():
    return Cerebro(escala=ESCALA, semilla=1, verbose=False)


def fibras(c, musculo):
    """Las sinapsis de las fibras paralelas de la microzona de un músculo, de los dos lados, y su tope."""
    r, donde, tope = c.red, [], []
    for h in 'ID':
        a, b = r.rango(f'cbl.zonas.{h}.purkinje', musculo)
        for q, pr in enumerate(r.proys):
            if pr.regla == 'cerebelo_signo' and pr.destino == f'cbl.zonas.{h}.purkinje':
                k = _ocupadas(r, q)
                k = k[(r.syn_tgt[k] >= a) & (r.syn_tgt[k] < b)]
                donde.append(k)
                tope.append(np.full(k.size, r.pr_wmax[q]))
    return np.concatenate(donde), np.concatenate(tope)


class Ensayo:
    """El mismo cerebro cada vez, con otras opciones de la memoria."""

    def __init__(self, c, plantilla, **opciones):
        c.cargar(plantilla)
        c.activar_memoria(**{**MEMORIA, **opciones})
        c.q.plast, c.estructural = 3.0, False
        c.al_dia('syn_tgt', 'syn_cnt')
        self.c, self.suyo, self.contrario = c, fibras(c, SUYO), fibras(c, CONTRARIO)
        o = c._olivas
        self.quien = [] if o is None else [(c.red.nombres[p], g[0]) for p in sorted({int(c.red.pr_src[q]) for q in o['contra']})
                                           for g in c.red.grupos[c.red.nombres[p]]]
        self.bloques = []
        self.vivir(1.0)

    def oliva(self):
        r = self.c.red
        return np.concatenate([np.arange(*r.rango(f'bul.oliva.{h}.zonas', SUYO)) for h in 'ID'])

    def empujar(self, cuanto):
        self.c.al_dia('ibias')
        self.c.red.ibias[self.oliva()] += np.float32(cuanto)
        self.c.a_la_tarjeta('ibias')

    def vivir(self, segundos):
        """Devuelve cuánto se ha movido el peso medio de las fibras del suyo y del contrario, en partes de su tope."""
        antes = self.pesos()
        for _ in range(round(segundos * 100)):
            self.c.avanzar(10)
            if self.c._olivas is not None:
                self.bloques.append(self.c._olivas['bloque'].copy())
        return self.pesos() - antes

    def pesos(self):
        self.c.al_dia('syn_w')
        return np.array([float((self.c.red.syn_w[k] / t).mean()) for k, t in (self.suyo, self.contrario)])


def regla(c, plantilla):
    print('1 y 2 · Qué escribe el aviso de una oliva')
    for b, que, vale in ((-1.0, 'como siempre, lo que gana uno lo pierde el otro', lambda x: -1.4 < x < -0.6),
                         (0.0, 'con 0, gana solo el suyo', lambda x: abs(x) < 0.3),
                         (0.33, 'con 0,33, los dos, y el suyo más', lambda x: 0.1 < x < 0.6)):
        e = Ensayo(c, plantilla, coac_cb=b, homeo_oliva=0.0)
        e.empujar(EMPUJON)
        suyo, contrario = e.vivir(1.0)
        comprobar(que, suyo < -1e-3 and vale(contrario / suyo), f'el peso del suyo {suyo:+.4f}, el del contrario {contrario:+.4f}')
        if b > 0:
            print('3 · Qué se toma por un aviso')
            x = np.array(e.bloques[-90:])
            suyas = np.array([g == SUYO for _, g in e.quien])
            comprobar('la que avisa, casi siempre', x[:, suyas].mean() > 0.9, f'{x[:, suyas].mean():.0%} del tiempo')
            comprobar('las demás, casi nunca', x[:, ~suyas].mean() < 0.05, f'{x[:, ~suyas].mean():.1%} del tiempo')
            e.empujar(-EMPUJON)
            e.vivir(0.3)
            e.bloques.clear()
            resto = np.abs(e.vivir(2.0)).max()
            comprobar('al acabar, casi ninguna', np.array(e.bloques).mean() < 0.05, f'{np.array(e.bloques).mean():.1%} del tiempo')
            comprobar('y sin aviso casi no se escribe', resto < 0.15 * abs(suyo), f'{resto:.4f} en dos segundos')


def costumbre(c, plantilla):
    print('4 · ¿Se acostumbra la oliva?')
    for h, que in ((1.0, 'de fábrica, sí'), (0.0, 'con homeo_oliva = 0, no')):
        e = Ensayo(c, plantilla, homeo_oliva=h)
        e.empujar(EMPUJON)
        antes = c.red.ibias[e.oliva()].copy()
        e.vivir(2.0)
        c.al_dia('ibias')
        baja = float((antes - c.red.ibias[e.oliva()]).mean())
        comprobar(que, baja > 0.05 if h else baja == 0.0, f'su umbral se ha corrido {baja:.3f}')


def guardado(c, plantilla, tmp):
    print('5 · Guardar en mitad de un aviso')
    e = Ensayo(c, plantilla, coac_cb=0.33, homeo_oliva=0.0)
    e.empujar(EMPUJON)
    e.vivir(0.5)
    carpeta = os.path.join(tmp, 'a_medias')
    c.guardar(carpeta)
    otro = nuevo()
    otro.cargar(carpeta)
    otro.estructural = False
    comprobar('conserva las opciones y quién avisaba', otro.memoria == c.memoria and np.array_equal(otro._olivas['bloque'], c._olivas['bloque'])
              and np.array_equal(otro.red.PRO[13], c.red.PRO[13]), f"{int(c._olivas['bloque'].sum())} olivas avisando")
    for x in (c, otro):
        x.avanzar(500)
        x.al_dia()
    d = [n for n in ('cuenta', 'v', 'ibias', 'syn_w') if not np.array_equal(getattr(c.red, n), getattr(otro.red, n))]
    comprobar('y sigue igual que el que no paró', not d, ', '.join(d))


def postura(c, plantilla):
    print('6 · Solo lo que sostiene el cuerpo')
    e = Ensayo(c, plantilla, coac_cb=0.0, afloja_cb=0.02, postura_cb=1, homeo_oliva=0.0)
    e.empujar(EMPUJON)
    suyo, contrario = e.vivir(1.0)
    comprobar('en el brazo, lo que gana uno lo pierde el otro', suyo < -1e-3 and -1.4 < contrario / suyo < -0.6,
              f'el peso del suyo {suyo:+.4f}, el del contrario {contrario:+.4f}')
    r, afloja = c.red, set()
    for q, pr in enumerate(r.proys):
        if pr.regla == 'cerebelo_signo' and r.PRO[13][q] != 0:
            suyos = r.pobs[int(r.pr_dst[q])].grupos
            afloja.update(suyos[round(pr.d[0] * len(suyos)):round(pr.d[1] * len(suyos))])
    comprobar('y solo se aflojan el cuello y el tronco', afloja == {f'{x}_{t}' for x in ('cuello', 'tronco') for t in ('flexor', 'extensor')},
              ', '.join(sorted(afloja)))


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    t0, tmp = time.time(), tempfile.mkdtemp(prefix='cerebro_microzonas_')
    try:
        c = nuevo()
        c.desarrollar(6.0, informe=1e9)
        c.madurar(2.0)
        plantilla = os.path.join(tmp, 'plantilla')
        c.guardar(plantilla)
        print(f'red de {c.red.N:,} neuronas en la {c.dispositivo.upper()}'.replace(',', '.'), flush=True)
        regla(c, plantilla)
        costumbre(c, plantilla)
        guardado(c, plantilla, tmp)
        postura(c, plantilla)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f'\n{"TODO CORRECTO" if not FALLOS else f"{len(FALLOS)} FALLO(S): " + "; ".join(FALLOS)}  ({time.time() - t0:.0f} s)')
    return 1 if FALLOS else 0


if __name__ == '__main__':
    sys.exit(main())
