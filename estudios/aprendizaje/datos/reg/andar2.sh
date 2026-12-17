#!/bin/bash
# exploración lenta con el paso corregido y solo la dopamina fásica: con el generador innato (s1) y con el ritmo artificial (m16)
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo PYTHONIOENCODING=utf-8 HILOS=2 CEREBRO_MEMORIA="consigna=0,explora=3,explora_paso=0.01"
B=$(cat datos/guia_base.txt); A="linea=4 minutos=24 cola=4 media=4 pct=85"
S="env CEREBRO_GUIA=$B,mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2 PLANTILLA=datos/estado_p40_s1_e0.1"
M="env CEREBRO_GUIA=$B,mmin=16,etmin=480 PLANTILLA=datos/estado_p40_m16_e0.1"
$S python p95_andar_premio.py f_s1_con contingente ritmo=0 $A > datos/p95_f_s1_con.log 2>&1 &
$M python p95_andar_premio.py f_m16_con contingente ritmo=5 $A > datos/p95_f_m16_con.log 2>&1 &
wait
$S python p95_andar_premio.py f_s1_aco acoplado gotas=f_s1_con ritmo=0 $A > datos/p95_f_s1_aco.log 2>&1 &
$M python p95_andar_premio.py f_m16_aco acoplado gotas=f_m16_con ritmo=5 $A > datos/p95_f_m16_aco.log 2>&1 &
wait
grep -h antes datos/p95_f_*.log
