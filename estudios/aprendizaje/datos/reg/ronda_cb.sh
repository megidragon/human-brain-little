#!/bin/bash
# y4: retención de lo que enseña la guía con las dos velocidades propias del cerebelo (pausa de 25 min)
cd "$(dirname "$0")/../.."
G="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12,zmin=12,sal=0.3"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo CEREBRO_GUIA="$G" PLANTILLA="$PWD/datos/estado_p40_y4_e0.1"
for par in "base -" "cb600 tau_cons_cb_s=600,tau_vuelta_cb_s=60" "cb300 tau_cons_cb_s=300,tau_vuelta_cb_s=60"; do
  set -- $par; M=$2; [ "$M" = "-" ] && M=""
  (CEREBRO_MEMORIA="$M" python p41_guia.py p66_y4_$1 leccion=andar minutos=8 pausa=mirar:5,dormir:5,mirar:15 > datos/p66_y4_$1.log 2>&1
   echo "$1:"; grep "acierto sin maestro\|retención\|Traceback" datos/p66_y4_$1.log | cut -c1-150) &
done
wait
