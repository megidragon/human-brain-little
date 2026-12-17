#!/bin/bash
# mapa y tono (corriente propia) en el motor, con la gota de verdad: dos semillas y sus controles acoplados
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo PYTHONIOENCODING=utf-8 HILOS=2
B=$(cat datos/guia_base.txt); A="ritmo=0 linea=3 minutos=24 cola=3 media=4 pct=85 guardar=1"
export CEREBRO_GUIA="$B,mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15" PLANTILLA=datos/estado_p40_w1_e0.1
export CEREBRO_MEMORIA=consigna=0.01,explora_mapa=0.7,explora=3
for k in 1 2; do python p95_andar_premio.py m_con$k contingente semilla=$k $A > datos/p95_m_con$k.log 2>&1 & done; wait
for k in 1 2; do python p95_andar_premio.py m_aco$k acoplado gotas=m_con$k semilla=$k $A > datos/p95_m_aco$k.log 2>&1 & done; wait
grep -h antes datos/p95_m_*.log
