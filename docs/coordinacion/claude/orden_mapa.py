# -*- coding: utf-8 -*-
"""Orden de las 160 conexiones del mapa muscular en el cerebro de ensayo w1, leído de la descripción del genoma.

No construye ninguna red ni simula: solo llama a construir_genoma() con las opciones de w1 (las de mapa6.sh) y
lista, en el orden en que el motor las recorre (Red.proys = Genoma.proys), las proyecciones cuya vía empieza por
MAPA_M.  Necesita poder importar el paquete cerebro (pide Numba).

    CEREBRO_GUIA="$(cat estudios/aprendizaje/datos/guia_base.txt),mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15" \
        python docs/coordinacion/claude/orden_mapa.py > docs/coordinacion/claude/resultados/orden_mapa_w1.json
"""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from cerebro.genoma.aprendizaje import GUIA, MAPA_M  # noqa: E402
from cerebro.genoma.ensamblar import construir_genoma  # noqa: E402

PIERNA = ('tobillo', 'rodilla', 'cadera')
G = construir_genoma(True)
filas = []
for pr in G.proys:
    if (pr.via or '').startswith(MAPA_M):
        a, b = pr.via[len(MAPA_M):].split('>')
        filas.append(dict(i=len(filas), de=a, a=b, hemisferio=pr.destino.split('.')[2],
                          pierna=a.rsplit('_', 1)[0] in PIERNA and b.rsplit('_', 1)[0] in PIERNA))
json.dump(dict(guia={k: GUIA[k] for k in sorted(GUIA)}, conexiones=filas), sys.stdout, ensure_ascii=False, indent=0)
print()
