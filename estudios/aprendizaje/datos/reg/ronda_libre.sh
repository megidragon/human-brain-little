#!/bin/bash
# lecciones con el cuerpo suelto (α fijo): ¿moldea el premio la intención hacia el maestro?  Genoma adoptado, plantilla oficial
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
for par in "descansar 0" "andar 0" "descansar 0.5"; do
  set -- $par
  (python p41_guia.py p69_$1_a$2 leccion=$1 minutos=10 alfa=$2 pausa=mirar:5 > datos/p69_$1_a$2.log 2>&1
   echo "$1 α=$2:"; grep "acierto sin maestro\|parte del\|retención\|Traceback" datos/p69_$1_a$2.log | cut -c1-150
   grep "^entrena" datos/p69_$1_a$2.log | awk '{printf "%s/%s ", $8, $10}'; echo) &
done
wait
