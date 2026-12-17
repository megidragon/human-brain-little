#!/bin/bash
# ¿es robusta la respuesta al frío con un rafe pálido de tamaño mínimo?  dos cerebros más
cd "$(dirname "$0")/../.."
A="ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,zmin=30,vlm=0.2,vlk=8"
S="C:/Users/Agustin/AppData/Local/Temp/claude/9d4ef610c7397afc/c1d82099-17a7-4321-909d-6044efe22d07/scratchpad"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
for v in 24 40; do
  CEREBRO_GUIA="$A,nrpa=$v" NOMBRE=w_rpa$v python p40_desarrollar.py > datos/p40_w_rpa$v.log 2>&1
  (cd ../.. && CEREBRO_GUIA="$A,nrpa=$v" python "$S/frio.py" estudios/aprendizaje/datos/estado_p40_w_rpa${v}_e0.1 2>&1 | tail -n 1)
done
