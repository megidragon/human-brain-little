"""Reevaluación sin premio desde el estado previo al último minuto de P106.

Se restaura el cuerpo guardado y se reinicia el mundo en una posición
común a todas las ramas. El entorno de P106 no se serializa con Cuerpo.
"""
import argparse
import json
import os
from pathlib import Path
import time

import numpy as np

from p105_marcha import TIC, guardar, paso, posicion, resumen
from p106_pares import FIN, LAVADO, POST


def restaurar(estado, origen):
    from cerebro import Cerebro
    from cerebro.interfaz.__main__ import leer_meta
    from entrenamiento.__main__ import _cuerpo
    from entrenamiento.mundo import Mundo

    with np.load(origen) as d:
        meta = json.loads(d['meta'].item())
        mapa, tono = d['mapa'][-1], d['tono'][-1]
    for archivo in ('cerebro.json', 'cuerpo.json', 'syn_l.npy', 'mapa_muscular.npy', 'tono_motor.npy'):
        if not (estado / archivo).is_file():
            raise FileNotFoundError(estado / archivo)
    guardado = leer_meta(estado)
    if (meta['estado'] != estado.name or int(guardado['semilla']) != meta['semilla']
            or meta['guia'] != os.environ.get('CEREBRO_GUIA')):
        raise ValueError('Estado, genoma u origen incompatibles')
    # Red.firma incluye la semilla. Repetir el orden de P105 para que las
    # estructuras creadas al construir la red sean las del adulto original.
    c = Cerebro(escala=meta['escala'], semilla=meta['desarrollo'],
                hilos=int(os.environ.get('HILOS', 4)), dispositivo='cpu', verbose=False)
    if c.red.firma() != meta['firma']:
        raise ValueError('Firma de desarrollo distinta de la plantilla original')
    c.red.semilla = meta['semilla']
    c.cargar(str(estado))  # Comprueba además la firma con la semilla de ruido.
    cu = _cuerpo(c)
    cu.cargar(str(estado), cerebro=False)
    if (c.t != meta['t0_ms'] + round((FIN + LAVADO) * TIC * 1000)
            or cu.pasos != FIN + LAVADO or c.red.semilla != meta['semilla']
            or c.memoria != meta['memoria'] or c.q.plast != meta['plast']
            or cu.medio.K != meta['compresion_cuerpo'] or c.desbordes != 0):
        raise ValueError('La configuración o la edad difieren de la sesión guardada')
    np.testing.assert_array_equal(c._mapa['w'], mapa)
    np.testing.assert_array_equal(c._expl['tono'], tono)
    np.testing.assert_array_equal(c.peso_lento, np.load(estado / 'syn_l.npy', mmap_mode='r'))
    np.testing.assert_allclose(c.red.pr_gan[c._mapa['proy']], np.exp(mapa), rtol=1e-6)
    # La presión fija es una intervención del ensayo y no se guarda en el adulto.
    c.sueno.fija = meta['presion']
    c.aprendizaje = c.estructural = False
    m = Mundo(meta['mundo'])
    m.libre = lambda x, z: True
    m._decidir_postura = lambda: None
    m.colocar(20.0, 34.0, 0.0)
    info = {k: meta[k] for k in ('estado', 'firma', 'semilla', 'desarrollo', 'mensaje',
                                 'modo', 'mundo', 'presion', 'compresion_cuerpo', 'plast')}
    info.update(origen=origen.name, firma_estado=guardado['firma'], t0_ms=c.t, hilos=c.red.hilos,
                dispositivo=c.dispositivo,
                fase='recarga', desbordes_iniciales=c.desbordes, pasos_iniciales=cu.pasos,
                verificados=['mapa', 'tono', 'ganancias', 'peso_lento'])
    return cu, m, info


def aplicar_rama(c, estado, sin_mapa_tono):
    """Reaplicar desde la corriente sin tono del archivo para evitar redondeos al restar."""
    inicial = c.red.ibias.copy()
    ganancias = c.red.pr_gan.copy()
    if sin_mapa_tono:
        c._mapa['w'].fill(0)
        c._expl['tono'].fill(0)
    c.red.ibias[:] = np.load(estado / 'ibias.npy')
    c._expl['puesto'].fill(0)
    c._explora_poner(c.memoria['explora'] * c._expl['tono'])
    c._mapa_poner(0.0)
    if sin_mapa_tono:
        np.testing.assert_array_equal(c.red.pr_gan[c._mapa['proy']], 1)
        np.testing.assert_array_equal(c.red.ibias, np.load(estado / 'ibias.npy'))
    else:
        np.testing.assert_array_equal(c.red.ibias, inicial)
        np.testing.assert_array_equal(c.red.pr_gan, ganancias)


def evaluar(estado, origen, salida, sin_mapa_tono=False):
    if salida.exists():
        raise FileExistsError(salida)
    cu, m, meta = restaurar(estado, origen)
    c = cu.c
    aplicar_rama(c, estado, sin_mapa_tono)
    meta['rama'] = 'sin_mapa_tono' if sin_mapa_tono else 'intacta'
    registrar_minuto(cu, m, meta, salida)


def registrar_minuto(cu, m, meta, salida):
    c = cu.c
    if c.aprendizaje or c.estructural:
        raise ValueError('Evaluar sin aprendizaje ni recambio')
    pos = np.empty((POST + 1, 3))
    pos[0] = posicion(m)
    av, vigilia = np.empty(POST), np.empty(POST)
    inicio = time.monotonic()
    for k in range(POST):
        av[k] = paso(cu, m)
        vigilia[k] = c.sueno.vigilia
        pos[k+1] = posicion(m)
        if (k + 1) % 600 == 0:
            print(f'{k+1}/{POST}, {time.monotonic()-inicio:.1f} s reales', flush=True)
    meta.update(segundos=POST * TIC, desbordes=c.desbordes,
                medidas=resumen(np.arange(POST + 1) * TIC, *pos.T))
    guardar(salida, meta, pos, av, vigilia)
    print(meta['medidas'], 'desbordes', c.desbordes, 'pico KiB', meta['pico_kib'])


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('estado', type=Path)
    p.add_argument('origen', type=Path)
    p.add_argument('salida', type=Path)
    p.add_argument('--sin-mapa-tono', action='store_true',
                   help='Anular ambos solo en memoria antes de evaluar una copia independiente')
    evaluar(**vars(p.parse_args()))
