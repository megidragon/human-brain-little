#!/bin/bash
# premio en pocas articulaciones con el cuerpo suelto: retención (10 min de otra cosa) y otra lección (andar, una pierna) con su control
cd "$(dirname "$0")/../.."
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
(python p41_guia.py p76_descansar_ret leccion=descansar minutos=12 alfa=0 foco=D.hombro+D.codo pausa=mirar:10 > datos/p76_descansar_ret.log 2>&1
 echo "descansar foco, retención:"; grep "acierto sin maestro\|parte del\|retención\|Traceback" datos/p76_descansar_ret.log | cut -c1-150) &
for m in dulce azar; do
  (python p41_guia.py p76_andar_$m leccion=andar minutos=12 alfa=0 premio=$m foco=D.cadera+D.rodilla > datos/p76_andar_$m.log 2>&1
   echo "andar $m foco pierna D:"; grep "acierto sin maestro\|parte del\|Traceback" datos/p76_andar_$m.log | cut -c1-150) &
done
wait
