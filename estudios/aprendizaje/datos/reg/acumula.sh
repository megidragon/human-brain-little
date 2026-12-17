#!/bin/bash
# ¿se acumula de una sesión a otra lo que queda de cada lección?  El entrenador real, tres rondas cortas (alumno de prueba)
cd "$(dirname "$0")/../../../.."
for r in 1 2 3 ${RONDAS}; do
  f=estudios/aprendizaje/datos/p67_ronda_$r.log
  PYTHONIOENCODING=utf-8 python -m entrenamiento entrenar --alumno Prueba_acumula --escala 0.1 \
    --lecciones andar,descansar --minutos 6 --dispositivo gpu > $f 2>&1
  echo "ronda $r: fin $?"; grep "^==\|antes\|después" $f | cut -c1-160 | tail -n 6
done
