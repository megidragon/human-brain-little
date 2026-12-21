"""P106. Premio contingente o desplazado con mensaje original o centrado.

Piloto corto de mapa6 en CPU. La modificación del mensaje dura solo en esta
instancia. Ver diseño y órdenes en docs/coordinacion/ensayos/2112/.
"""
import argparse
from collections import deque
import json
import math
from pathlib import Path
import time

import numpy as np

from p105_marcha import TIC, guardar, paso, posicion, preparar, resumen

PRE, ENTRENA, LAVADO, POST = (round(s / TIC) for s in (60, 300, 10, 60))
FIN = PRE + ENTRENA
DESFASE = round(30 / TIC)
TAU = 60.0


class Mensaje:
    """Calcula el mensaje una vez por tic y lo comparte entre mapa y tono."""

    def __init__(self, c, centrado):
        self.c = c
        self.original = c._mensaje
        self.centrado = centrado
        self.alfa = -math.expm1(-TIC / TAU)
        self.ultimo = None
        self.comps = np.union1d(c._mapa['comp'], c._expl['comp'])
        self.indices = np.arange(c.q.d_fasica.size)
        self.media = np.zeros(self.indices.size)
        self.traza = []

    def __call__(self, comp):
        if self.ultimo != self.c.t:
            if self.ultimo is not None and self.c.t - self.ultimo != round(1000 * TIC):
                raise ValueError('Intervalo inesperado entre mensajes')
            self.ultimo = self.c.t
            m = self.original(self.indices)
            residuo = m - self.media
            self.aplicado = residuo if self.centrado else m
            self.traza.append(np.stack([v[self.comps] for v in
                                        (self.c.q.d_fasica, m, self.media, self.aplicado)]))
            self.media += self.alfa * residuo
        return self.aplicado[comp]


def desplazar(gotas):
    g = np.asarray(gotas)
    if (g.ndim != 1 or g.dtype.kind not in 'iu' or np.any(g < PRE)
            or np.any(g >= FIN) or np.any(g[1:] <= g[:-1])):
        raise ValueError('Calendario de gotas inválido')
    return np.sort(PRE + (g.astype(int) - PRE + DESFASE) % ENTRENA)


def calendario(origen, meta):
    with np.load(origen) as z:
        con = json.loads(z['meta'].item())
        if con['modo'] != 'contingente' or any(con[k] != v for k, v in meta.items() if k != 'modo'):
            raise ValueError('El origen no es la condición contingente del mismo par')
        return set(desplazar(z['gotas']).tolist())


def entrenar(plantilla, salida, semilla, mensaje, origen=None, estado=None):
    from entrenamiento.premio import Premio

    for ruta in (salida, estado):
        if ruta is not None and ruta.exists():
            raise FileExistsError(ruta)
    cu, m, meta = preparar(plantilla, semilla)
    c = cu.c
    if not (c.aprendizaje and c.estructural) or c.cfg['T_CONS'] != 50:
        raise ValueError('Revisar parámetros del adulto')
    meta.update(modo='contingente' if origen is None else 'acoplado', mensaje=mensaje,
                compresion_cuerpo=cu.medio.K,
                tau_s=TAU, desfase_tics=DESFASE, fases_tics=[PRE, ENTRENA, LAVADO, POST],
                ventana_tics=80, historia_tics=1200, percentil=85, espera_tics=60)
    ajenas = None if origen is None else calendario(origen, meta)
    meta.update(origen=origen.name if origen else None, estado=estado.name if estado else None)
    premio = Premio('dulce', np.random.default_rng(7))
    filtro = Mensaje(c, mensaje == 'centrado')
    c._mensaje = filtro
    n = FIN + LAVADO + POST
    pos = np.empty((n + 1, 3))
    pos[0] = posicion(m)
    av, vigilia = np.empty(n), np.empty(n)
    supera = np.zeros(n, bool)
    ventana, historia = deque(maxlen=80), deque(maxlen=1200)
    gotas, espera = [], 0
    mapa, tono = [c._mapa['w'].copy()], [c._expl['tono'].copy()]
    inicio = time.monotonic()
    for k in range(n):
        dentro = PRE <= k < FIN
        c.aprendizaje = c.estructural = dentro
        av[k] = paso(cu, m, premio)
        pos[k + 1] = posicion(m)
        vigilia[k] = c.sueno.vigilia
        ventana.append(av[k])
        x = sum(ventana)
        if premio.desde is not None:
            premio.desde += 1
        espera = max(0, espera - 1)
        if dentro:
            supera[k] = x > 0 and x > np.percentile(np.fromiter(historia, float), 85)
            dar = espera == 0 and supera[k] if ajenas is None else k in ajenas
            if dar:
                gotas.append(k)
                premio.desde, espera = 0, 60
        historia.append(x)
        if dentro and ((k + 1 - PRE) % 1200 == 0 or k + 1 == FIN):
            mapa.append(c._mapa['w'].copy())
            tono.append(c._expl['tono'].copy())
        if k + 1 == FIN + LAVADO:
            if premio.desde is not None or np.any(c._mapa['x']) or np.any(c._expl['x']):
                raise ValueError('Queda premio o exploración al iniciar la evaluación')
            if estado is not None:
                estado.mkdir()
                cu.guardar(str(estado))
        if (k + 1) % 600 == 0 or k + 1 == n:
            print(f'{k+1}/{n}, {len(gotas)} gotas, {len(filtro.traza)} mensajes, '
                  f'{time.monotonic()-inicio:.1f} s reales', flush=True)

    if len(filtro.traza) != ENTRENA:
        raise ValueError('Faltan mensajes de aprendizaje')
    np.testing.assert_array_equal(mapa[-1], c._mapa['w'])
    np.testing.assert_array_equal(tono[-1], c._expl['tono'])
    meta.update(desbordes=c.desbordes, segundos=n * TIC,
                antes=resumen(np.arange(PRE + 1) * TIC, *pos[:PRE + 1].T),
                despues=resumen(np.arange(POST + 1) * TIC, *pos[-POST - 1:].T))
    guardar(salida, meta, pos, av, vigilia, gotas=np.array(gotas, int), supera=supera,
            mapa=np.array(mapa), tono=np.array(tono), comps=filtro.comps,
            traza=np.array(filtro.traza))
    print(meta['despues'], 'desbordes', c.desbordes, 'pico KiB', meta['pico_kib'])


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('plantilla', type=Path)
    p.add_argument('salida', type=Path)
    p.add_argument('--semilla', type=int, required=True)
    p.add_argument('--mensaje', choices=('original', 'centrado'), required=True)
    p.add_argument('--origen', type=Path, help='NPZ contingente solo para el control acoplado')
    p.add_argument('--estado', type=Path, help='Carpeta nueva para la copia anterior a la evaluación')
    entrenar(**vars(p.parse_args()))
