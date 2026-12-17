#!/bin/bash
# el entrenador real con el método «partes» y el diseño adoptado: dos rondas de comer y descansar (16 min cada una,
# bloques de 8 min por parte del cuerpo), frente al mismo entrenamiento con las gotas al azar.
# ¿Sube de una ronda a otra?  ¿Se conserva lo de una lección mientras se entrena la otra?
cd "$(dirname "$0")/../../../.."
export PYTHONIOENCODING=utf-8
for m in dulce azar; do
  (rm -rf entrenamiento/alumnos/Prueba_final_$m
   for r in 1 2 ${RONDAS}; do
     f=estudios/aprendizaje/datos/p85_${m}_ronda_$r.log
     python -m entrenamiento entrenar --alumno Prueba_final_$m --escala 0.1 --lecciones comer,descansar --minutos 16 \
       --premio $m --bloque 8 --evaluar-cada 8 --dispositivo gpu > $f 2>&1
     echo "$m ronda $r: fin $?"; grep "^== .*: acierto\|^== .*antes\|^== .*después" $f | cut -c1-95
   done) &
done
wait
