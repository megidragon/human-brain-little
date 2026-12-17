#!/bin/bash
# relevo rubral casi callado en reposo (no gasta el presupuesto de las premotoras) y peso alto: ¿mando y enseñanza a la vez?
cd "$(dirname "$0")/../.."
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,zmin=12"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
for par in "y5 0.6 0.2" "y6 0.6 0.5"; do
  set -- $par; x=$1; G="$B,sal=$2,rojo=$3"; P="$PWD/datos/estado_p40_${x}_e0.1"
  CEREBRO_GUIA="$G" NOMBRE=$x python p40_desarrollar.py > datos/p40_$x.log 2>&1
  CEREBRO_GUIA="$G" PLANTILLA="$P" python p56_autoridad.py > datos/p56_$x.log 2>&1
  echo "$x (sal=$2 rojo=$3) autoridad: $(grep 'premotora.D\|medular.D' datos/p56_$x.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ') relevo $(grep 'rojo.I.zonas' datos/p56_$x.log | cut -c30-60)"
  CEREBRO_GUIA="$G" PLANTILLA="$P" python p41_guia.py p64_${x}_andar leccion=andar minutos=8 pausa=mirar:5 > datos/p64_${x}_andar.log 2>&1
  echo "$x guía:"; grep "acierto sin maestro\|parte del\|retención\|Traceback" datos/p64_${x}_andar.log | cut -c1-150
done
