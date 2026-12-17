#!/bin/bash
# ¿la pérdida de mando era por microzonas de 3 neuronas?  vía directa fuerte (sal=0.6 y 0.3) con microzonas de 12
cd "$(dirname "$0")/../.."
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12,zmin=12"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
for par in "y3 0.6" "y4 0.3"; do
  set -- $par; x=$1; G="$B,sal=$2"; P="$PWD/datos/estado_p40_${x}_e0.1"
  CEREBRO_GUIA="$G" NOMBRE=$x python p40_desarrollar.py > datos/p40_$x.log 2>&1
  CEREBRO_GUIA="$G" PLANTILLA="$P" python p56_autoridad.py > datos/p56_$x.log 2>&1
  echo "$x (sal=$2) autoridad: $(grep 'premotora.D\|medular.D' datos/p56_$x.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ')"
done
