#!/bin/bash
# microzonas y salida simpática con tamaño mínimo de verdad: y1 (12 por microzona), y2 (30); frío, mando, guía y operante
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12"
S="C:/Users/Agustin/AppData/Local/Temp/claude/9d4ef610c7397afc/c1d82099-17a7-4321-909d-6044efe22d07/scratchpad"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
uno() {
  x=$1; G="$B,zmin=$2"; P="$PWD/datos/estado_p40_${x}_e0.1"
  CEREBRO_GUIA="$G" NOMBRE=$x python p40_desarrollar.py > datos/p40_$x.log 2>&1
  (cd ../.. && CEREBRO_GUIA="$G" python "$S/frio.py" estudios/aprendizaje/datos/estado_p40_${x}_e0.1 2>&1 | tail -n 1)
  CEREBRO_GUIA="$G" PLANTILLA="$P" python p56_autoridad.py > datos/p56_$x.log 2>&1
  echo "$x autoridad: $(grep 'premotora.D\|medular.D' datos/p56_$x.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ')"
  (CEREBRO_GUIA="$G" PLANTILLA="$P" python p41_guia.py p63_${x}_andar leccion=andar minutos=8 pausa=mirar:5 > datos/p63_${x}_andar.log 2>&1
   echo "$x guía:"; grep "acierto sin maestro\|parte del\|retención\|Traceback" datos/p63_${x}_andar.log | cut -c1-150) &
  CEREBRO_GUIA="$G" PLANTILLA="$P" python p14_operante.py p63_$x contingente 16 $O > datos/p63_$x.log 2>&1
  CEREBRO_GUIA="$G" PLANTILLA="$P" python p14_resumen.py p63_$x 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
  echo "   $x $(grep 'consigna:' datos/p63_$x.log | tail -n 1 | cut -c7-70)"
  wait
}
uno y1 12 &
uno y2 30 &
wait
