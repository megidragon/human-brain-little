#!/bin/bash
# lección con el cuerpo suelto y el premio puesto en un solo brazo (como el operante): ¿moldea el premio hacia el maestro?
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
for par in "comer D.hombro+D.codo" "descansar D.hombro+D.codo" "comer -"; do
  set -- $par; F="foco=$2"; n=foco; [ "$2" = "-" ] && F="" && n=todo
  (python p41_guia.py p70_$1_$n leccion=$1 minutos=12 alfa=0 $F > datos/p70_$1_$n.log 2>&1
   echo "$1 $n:"; grep "acierto sin maestro\|parte del\|Traceback" datos/p70_$1_$n.log | cut -c1-150
   grep "^entrena" datos/p70_$1_$n.log | awk '{printf "%s/%s ", $8, $10}'; echo) &
done
wait
