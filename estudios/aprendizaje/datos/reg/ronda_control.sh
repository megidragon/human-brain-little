#!/bin/bash
# control de las lecciones con el cuerpo suelto: gotas al azar y sin gotas
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
for par in "descansar azar" "descansar ninguno" "andar azar"; do
  set -- $par
  (python p41_guia.py p72_$1_$2 leccion=$1 minutos=10 alfa=0 premio=$2 > datos/p72_$1_$2.log 2>&1
   echo "$1 premio=$2:"; grep "acierto sin maestro\|parte del\|Traceback" datos/p72_$1_$2.log | cut -c1-150
   grep "^entrena" datos/p72_$1_$2.log | awk '{printf "%s/%s ", $8, $10}'; echo) &
done
wait
