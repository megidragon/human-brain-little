#!/bin/bash
# las microzonas solo actúan a través de M1 (sal=0, vlm): operante y guía con retención en u1 y u2
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,sal=0,zmin=30"
declare -A V=( [u1]="$B,vlm=0.2,vlk=8" [u2]="$B,vlm=0.5,vlk=8" )
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
for x in ${VARIANTES:-u1 u2}; do
  (CEREBRO_GUIA="${V[$x]}" PLANTILLA="$PWD/datos/estado_p40_${x}_e0.1" python p14_operante.py p58_$x contingente 16 $O > datos/p58_$x.log 2>&1
   CEREBRO_GUIA="${V[$x]}" PLANTILLA="$PWD/datos/estado_p40_${x}_e0.1" python p14_resumen.py p58_$x 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
   echo "   $x $(grep 'consigna:' datos/p58_$x.log | tail -n 1 | cut -c7-70)") &
  (CEREBRO_GUIA="${V[$x]}" PLANTILLA="$PWD/datos/estado_p40_${x}_e0.1" python p41_guia.py p58_${x}_guia leccion=andar,descansar minutos=6 pausa=mirar:5,dormir:5 > datos/p58_${x}_guia.log 2>&1
   echo "   $x guía:"; grep "acierto sin maestro\|retención\|Traceback\|Error" datos/p58_${x}_guia.log | cut -c1-160) &
done
wait
