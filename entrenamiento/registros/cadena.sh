#!/bin/bash
# Entrenamiento programado de Claudio: rondas de ocho lecciones de 6 min, una tras otra.
#   bash entrenamiento/registros/cadena.sh [primera] [última]
# Para pararlo al acabar la ronda en curso: crear el fichero entrenamiento/registros/PARAR.
cd "$(dirname "$0")/../.."
for r in $(seq -w ${1:-1} ${2:-15}); do
  [ -e entrenamiento/registros/PARAR ] && break
  f=entrenamiento/registros/Claudio_ronda_$r.log
  PYTHONIOENCODING=utf-8 python -m entrenamiento entrenar --alumno Claudio --escala 0.1 \
    --lecciones mirar,comer,andar,ir_a_comida,buscar,volver_a_casa,descansar,dormir --minutos 6 --dispositivo gpu > $f 2>&1
  echo "fin $?" >> $f
  grep -q "^fin 0" $f || break
done
echo "cadena terminada: $(date '+%F %H:%M')" >> entrenamiento/registros/cadena.log
