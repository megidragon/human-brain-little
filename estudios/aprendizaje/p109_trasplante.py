"""Transferir solo los dos vectores motores de P106 al adulto inicial de P105."""
import argparse
from pathlib import Path
import numpy as np

from p105_marcha import preparar
from p106_analisis import ENTORNO, leer
from p107_recarga import registrar_minuto


def transferir(plantilla, origen, salida):
    if salida.exists():
        raise FileExistsError(salida)
    datos = leer(origen)
    fuente = datos['meta']
    cu, m, meta = preparar(plantilla, fuente['semilla'])
    if any(fuente[k] != meta[k] for k in ENTORNO):
        raise ValueError('Estado inicial incompatible con el donante')
    c = cu.c
    c.aprendizaje = c.estructural = False
    for vector in (c._mapa['w'], c._expl['tono'], c._mapa['x'], c._expl['x']):
        np.testing.assert_array_equal(vector, 0)
    c._mapa['w'][:] = datos['mapa'][-1]
    c._expl['tono'][:] = datos['tono'][-1]
    c._mapa_poner(0.0)
    c._explora_poner(c.memoria['explora'] * c._expl['tono'])
    np.testing.assert_allclose(c.red.pr_gan[c._mapa['proy']], np.exp(datos['mapa'][-1]), rtol=1e-6)
    np.testing.assert_allclose(c._expl['puesto'], c.memoria['explora'] * datos['tono'][-1], rtol=1e-6)
    meta.update(fase='trasplante', origen=origen.name, mensaje=fuente['mensaje'], modo=fuente['modo'],
                compresion_cuerpo=cu.medio.K, pasos_iniciales=cu.pasos)
    registrar_minuto(cu, m, meta, salida)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('plantilla', type=Path)
    p.add_argument('origen', type=Path)
    p.add_argument('salida', type=Path)
    transferir(**vars(p.parse_args()))
