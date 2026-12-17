#!/bin/bash
# techo del mapa muscular de M1 en el cerebro entero (p102): premio frente a gotas al azar
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo PYTHONIOENCODING=utf-8 HILOS=2
B=$(cat datos/guia_base.txt)
export CEREBRO_GUIA="$B,mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15" PLANTILLA=datos/estado_p40_w1_e0.1
python p102_mapa.py w1_premio_s1 premio semilla=1 minutos=24 > datos/p102_w1_premio_s1.log 2>&1 &
python p102_mapa.py w1_azar_s1 azar semilla=1 minutos=24 > datos/p102_w1_azar_s1.log 2>&1 &
wait
tail -q -n 1 datos/p102_w1_*.log
