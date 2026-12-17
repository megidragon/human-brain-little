#!/bin/bash
# imitación con el aprendizaje por premio activado (genoma adoptado, plantilla oficial)
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
for l in andar descansar mirar; do
  (python p41_guia.py p62_$l leccion=$l minutos=8 memoria=1 pausa=mirar:5,dormir:5 > datos/p62_$l.log 2>&1
   echo "$l:"; grep "acierto sin maestro\|parte del\|retención\|Traceback" datos/p62_$l.log | cut -c1-150) &
done
wait
