#!/bin/bash
# ¿anula el tamaño de las microzonas (zmin=30) lo que la guía enseña?  rh = rc con zmin=30.  Y el operante en v1.
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2"
RH="$B,zmin=30,sal=0.3,rojo=1"
V1="$B,zmin=30,sal=0.1,salk=8,vlm=0.2,vlk=8"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
(CEREBRO_GUIA="$RH" PLANTILLA="$PWD/datos/estado_p40_rh_e0.1" python p41_guia.py p60_rh_andar leccion=andar minutos=8 > datos/p60_rh_andar.log 2>&1
 echo "rh guía:"; grep "acierto sin maestro\|Traceback" datos/p60_rh_andar.log | cut -c1-150) &
(CEREBRO_GUIA="$V1" PLANTILLA="$PWD/datos/estado_p40_v1_e0.1" python p14_operante.py p60_v1 contingente 16 $O > datos/p60_v1.log 2>&1
 CEREBRO_GUIA="$V1" PLANTILLA="$PWD/datos/estado_p40_v1_e0.1" python p14_resumen.py p60_v1 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
 echo "   v1 $(grep 'consigna:' datos/p60_v1.log | tail -n 1 | cut -c7-70)") &
wait
