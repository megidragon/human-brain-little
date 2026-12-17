#!/bin/bash
# ¿qué impide aprender en el motor?  A: gota de verdad sin el resto de la plasticidad; B: premio perfecto con ella
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo PYTHONIOENCODING=utf-8 HILOS=2
B=$(cat datos/guia_base.txt); A="ritmo=0 linea=3 minutos=24 cola=3 media=4 pct=85"
export CEREBRO_GUIA="$B,mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15" PLANTILLA=datos/estado_p40_w1_e0.1
CEREBRO_MEMORIA=consigna=0,explora_mapa=0.7,explora=3 python p95_andar_premio.py i_sinplast contingente plast=0 $A > datos/p95_i_sinplast.log 2>&1 &
CEREBRO_MEMORIA=consigna=0 python p102_mapa.py i_plast premio minutos=24 plast=1 > datos/p102_i_plast.log 2>&1 &
wait
tail -q -n 1 datos/p95_i_sinplast.log datos/p102_i_plast.log
