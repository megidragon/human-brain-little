#!/bin/bash
# y4 (vía directa media, microzonas de 12): ¿la memoria de dos velocidades consolida lo que enseña la guía?
cd "$(dirname "$0")/../.."
G="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12,zmin=12,sal=0.3"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo CEREBRO_GUIA="$G" PLANTILLA="$PWD/datos/estado_p40_y4_e0.1"
for par in "andar 1" "descansar 1" "descansar 0"; do
  set -- $par
  (python p41_guia.py p65_y4_$1_m$2 leccion=$1 minutos=8 memoria=$2 pausa=mirar:5,dormir:5 > datos/p65_y4_$1_m$2.log 2>&1
   echo "$1 memoria=$2:"; grep "acierto sin maestro\|retención\|Traceback" datos/p65_y4_$1_m$2.log | cut -c1-150) &
done
wait
