"""Comprueba el guardado de las dos reglas motoras juntas, sin entrenar.

    python pruebas/prueba_memoria_motora.py

CPU, red pequeña sin desarrollar y carpeta temporal. Los valores impuestos
son marcadores de prueba. La retención de una conducta se mide aparte.
"""
import os
from pathlib import Path
import sys
import tempfile

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]


def main():
    # La guía se lee al importar el genoma. Ejecutar como programa independiente.
    datos = RAIZ / 'estudios' / 'aprendizaje' / 'datos'
    base = (datos / 'guia_base.txt').read_text(encoding='utf-8').strip()
    os.environ['CEREBRO_GUIA'] = base + ',mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15'
    os.environ['CEREBRO_MEMORIA'] = 'consigna=0.01,explora=3,explora_mapa=0.7'
    os.environ.pop('CEREBRO_ENSAYO', None)
    sys.path.insert(0, str(RAIZ))
    from cerebro import Cerebro
    from cerebro.genoma.aprendizaje import MEMORIA

    opciones = dict(escala=0.01, semilla=1, dispositivo='cpu', hilos=2, verbose=False)
    c = Cerebro(**opciones)
    c.activar_memoria(**MEMORIA)
    # Se reutilizan dos vectores publicados como datos de prueba, sin asumir
    # que la red del 1 % reproduce la conducta de la que los generó.
    mapa = np.load(datos / 'p95_k_con2_mapa.npy')
    tono = np.load(datos / 'p95_k_con2_tono.npy')
    c._mapa['w'][:] = mapa
    c._expl['tono'][:] = tono
    i = c.red.rango('ctx.m1.I.L5_ET')[0]
    c.consigna[i:i + 2] = (2.0, 0.5)
    c.peso_lento[0] = 0.125
    # Al guardar debe quedar fuera la exploración transitoria y al cargar
    # debe aplicarse una sola vez el tono aprendido.
    base_i = c.red.ibias.copy()
    c._mapa['x'][:] = 0.25
    c._mapa_poner(MEMORIA['explora_mapa'])
    c._explora_poner(np.full(tono.size, 0.5))
    en_curso = c.red.ibias.copy()
    with tempfile.TemporaryDirectory() as carpeta:
        c.guardar(carpeta)
        np.testing.assert_allclose(c.red.ibias, en_curso, atol=1e-6)
        otro = Cerebro(**opciones)
        # Cargar en una red nueva, recargarla y sustituir una en exploración.
        for destino in (otro, otro, c):
            destino.cargar(carpeta)
            np.testing.assert_array_equal(destino.consigna[i:i + 2], [2.0, 0.5])
            np.testing.assert_equal(destino.peso_lento[0], 0.125)
            np.testing.assert_array_equal(destino._mapa['w'], mapa)
            np.testing.assert_array_equal(destino._expl['tono'], tono)
            np.testing.assert_allclose(destino.red.pr_gan[destino._mapa['proy']], np.exp(mapa), rtol=1e-6)
            esperado = base_i.copy()
            for grupo, valor in zip(destino._expl['grupos'], tono, strict=True):
                esperado[grupo] += np.float32(MEMORIA['explora'] * valor)
            np.testing.assert_allclose(destino.red.ibias, esperado, atol=1e-6)
    print(f'Guardado y recarga en CPU correctos. Peso lento, consigna, {mapa.size} ganancias y {tono.size} tonos.')


if __name__ == '__main__':
    main()
