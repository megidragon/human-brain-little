#!/bin/bash
# la regla del mapa en el motor, con la gota y la dopamina de verdad: solo mapa (g_map) y mapa más tono (g_ton), con su control acoplado
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo PYTHONIOENCODING=utf-8 HILOS=2
B=$(cat datos/guia_base.txt); A="ritmo=0 linea=3 minutos=24 cola=3 media=4 pct=85 guardar=1"
export CEREBRO_GUIA="$B,mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15" PLANTILLA=datos/estado_p40_w1_e0.1
M="env CEREBRO_MEMORIA=consigna=0,explora_mapa=0.7"; T="env CEREBRO_MEMORIA=consigna=0,explora_mapa=0.7,explora=3"
$M python p95_andar_premio.py g_map_con contingente $A > datos/p95_g_map_con.log 2>&1 &
$T python p95_andar_premio.py g_ton_con contingente $A > datos/p95_g_ton_con.log 2>&1 &
wait
$M python p95_andar_premio.py g_map_aco acoplado gotas=g_map_con $A > datos/p95_g_map_aco.log 2>&1 &
$T python p95_andar_premio.py g_ton_aco acoplado gotas=g_ton_con $A > datos/p95_g_ton_aco.log 2>&1 &
wait
grep -h antes datos/p95_g_*.log
