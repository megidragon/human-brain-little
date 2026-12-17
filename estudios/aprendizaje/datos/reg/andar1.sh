#!/bin/bash
# exploración lenta (p95): premio al avanzar frente a las mismas gotas a destiempo, con 6 y con 16 neuronas por músculo
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo PYTHONIOENCODING=utf-8 HILOS=3 CEREBRO_MEMORIA="consigna=0,explora=3,explora_paso=0.05"
B=$(cat datos/guia_base.txt); A="ritmo=5 linea=3 minutos=20 cola=4 media=4 pct=85"
M="env CEREBRO_GUIA=$B,mmin=16,etmin=480 PLANTILLA=datos/estado_p40_m16_e0.1"
python p95_andar_premio.py e_of_con contingente $A > datos/p95_e_of_con.log 2>&1 &
$M python p95_andar_premio.py e_m16_con contingente $A > datos/p95_e_m16_con.log 2>&1 &
wait
python p95_andar_premio.py e_of_aco acoplado gotas=e_of_con $A > datos/p95_e_of_aco.log 2>&1 &
$M python p95_andar_premio.py e_m16_aco acoplado gotas=e_m16_con $A > datos/p95_e_m16_aco.log 2>&1 &
wait
grep -h antes datos/p95_e_*.log
