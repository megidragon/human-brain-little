#!/bin/bash
# cuerpo suelto y premio durante 30 min: ¿se acumula?  (evaluaciones intermedias con el propio p41: tres tramos de 10 min)
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
for l in descansar andar; do
  (python p41_guia.py p71_${l}_a0 leccion=$l,$l,$l minutos=10 alfa=0 pausa=mirar:10 > datos/p71_${l}_a0.log 2>&1
   echo "$l α=0, 3 x 10 min:"; grep "^antes\|^después\|^tras" datos/p71_${l}_a0.log | awk '{print $1, $(NF-2), $NF}' | tr '\n' ';'; echo
   grep "^entrena" datos/p71_${l}_a0.log | awk '{printf "%s ", $8}'; echo) &
done
wait
