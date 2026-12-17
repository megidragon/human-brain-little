#!/bin/bash
# método «partes» por bloques: 8 min seguidos con cada parte del cuerpo, evaluando al cambiar de parte (acierto de
# cada parte: ¿aguanta lo aprendido mientras se entrena la siguiente?).  comer y andar, 32 min; consigna 0,03
cd "$(dirname "$0")/../../../.."
export PYTHONIOENCODING=utf-8 CEREBRO_MEMORIA="consigna=0.03"
for l in comer andar; do
  (f=estudios/aprendizaje/datos/p80_bloques_$l.log
   rm -rf entrenamiento/alumnos/Prueba_bloques_$l
   python -m entrenamiento entrenar --alumno Prueba_bloques_$l --escala 0.1 --lecciones $l --minutos 32 \
     --bloque 8 --evaluar-cada 8 --dispositivo gpu > $f 2>&1
   echo "$l: fin $?"; grep "^== .*: acierto" $f | cut -c1-200
   grep "^EVAL" $f | grep -o "acierto [0-9.]*\|ac_[a-zA-Z_]* [0-9.]*" | tr '\n' ' ' | sed 's/acierto/\n  acierto/g'; echo) &
done
wait
