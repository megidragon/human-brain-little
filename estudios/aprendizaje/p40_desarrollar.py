# -*- coding: utf-8 -*-
"""p40: desarrolla el cerebro adulto del genoma con el ensayo de la guía (variable CEREBRO_GUIA) y lo guarda en
datos/estado_p40_ETIQUETA.  Mismo procedimiento que experimentos/desarrollo.py.

    CEREBRO_GUIA="ib=0.3" ESCALA=0.1 DISPOSITIVO=gpu python p40_desarrollar.py
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
from cerebro import Cerebro                                    # noqa: E402
from cerebro.genoma import construir_genoma                     # noqa: E402

ESCALA = float(os.environ.get('ESCALA', '0.1'))
GUIA = os.environ.get('CEREBRO_GUIA', '')
assert GUIA, 'falta CEREBRO_GUIA'
ETIQUETA = os.environ.get("NOMBRE") or GUIA.replace('=', '').replace(',', '_')
CARPETA = os.path.join(AQUI, 'datos', f'estado_p40_{ETIQUETA}_e{ESCALA:g}')
VER = {'piramidales': 'ctx.*.L5_IT', 'salida M1': 'ctx.m1.*.L5_ET', 'premotoras': 'med.premotora.*.glu', 'Ia': 'med.ia.*.GABA',
       'motoneuronas': 'sal.medular.*.motoneuronas', 'Purkinje': 'cbl.*.purkinje', 'oliva': 'bul.oliva.*.IO',
       'oliva zonas': 'bul.oliva.*.zonas', 'Purkinje zonas': 'cbl.zonas.*.purkinje', 'núcleo zonas': 'cbl.zonas.*.nucleo',
       'rojo zonas': 'mes.rojo.*.zonas', 'interpuesto': 'cbl.interpuesto.*.glu', 'dopamina': 'gb.vta.*.DA'}

if __name__ == '__main__':
    c = Cerebro(escala=ESCALA, semilla=int(os.environ.get('SEMILLA', '1')), hilos=int(os.environ.get('HILOS', '6')), verbose=False,
                dispositivo=os.environ.get('DISPOSITIVO', 'gpu'), genoma=construir_genoma())
    c.desarrollar(30.0, informe=30.0)
    c.madurar()
    c.guardar(CARPETA)
    m = c.medir(10000)
    for k, v in VER.items():
        try:
            print(f'  {k:16s} {float(m.tasa(v)):7.2f} Hz')
        except Exception:
            pass
    print(CARPETA)
