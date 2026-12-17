#!/bin/bash
# lección con el cuerpo suelto y la velocidad de consigna 0,01: premio de la lección frente a gotas al azar
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
for par in "descansar dulce D.hombro+D.codo" "descansar azar D.hombro+D.codo" "descansar dulce -" "descansar azar -"; do
  set -- $par; F="foco=$3"; n=foco; [ "$3" = "-" ] && F="" && n=todo
  (python p41_guia.py p75_$1_$2_$n leccion=$1 minutos=12 alfa=0 premio=$2 $F > datos/p75_$1_$2_$n.log 2>&1
   echo "$1 $2 $n:"; grep "acierto sin maestro\|parte del\|Traceback" datos/p75_$1_$2_$n.log | cut -c1-150
   grep "^entrena" datos/p75_$1_$2_$n.log | awk '{printf "%s/%s ", $6, $8}' | cut -c1-300; echo) &
done
wait
