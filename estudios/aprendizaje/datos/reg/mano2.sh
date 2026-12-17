#!/bin/bash
# el operante de la mano en el cerebro nuevo (w1) con la regla nueva (sin consigna): premio frente a su control acoplado
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.01 consigna_pobs=ctx.m1.*.L5_ET sube_da=0.15 explora=3 explora_mapa=0.7"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo HILOS=2
B=$(cat datos/guia_base.txt)
export CEREBRO_GUIA="$B,mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15" PLANTILLA=datos/estado_p40_w1_e0.1
set -f
python p14_operante.py mano2_con contingente 16 $O > datos/mano2_con.log 2>&1
python p14_operante.py mano2_aco azar 16 $O gotas=mano2_con > datos/mano2_aco.log 2>&1
python p14_resumen.py mano2_con mano2_aco 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
