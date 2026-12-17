#!/bin/bash
# ¿aguanta una parte del cuerpo mientras se premia otra si la compuerta se cierra cuando la dopamina sube?
# comer por bloques de 8 min (brazo, mano, cabeza), 24 min; sin la compuerta nueva y con ella a 0,15 y 0,25.
# Tope de la consigna 12, velocidad 0,03.  Al acabar, la consigna de cada mapa de M1
cd "$(dirname "$0")/../../../.."
export PYTHONIOENCODING=utf-8
S="C:/Users/Agustin/AppData/Local/Temp/claude/9d4ef610c7397afc/c1d82099-17a7-4321-909d-6044efe22d07/scratchpad"
for v in 0 0.15 0.25; do
  (f=estudios/aprendizaje/datos/p83_sube$v.log
   rm -rf entrenamiento/alumnos/Prueba_sube$v
   CEREBRO_MEMORIA="consigna=0.03,sube_da=$v" python -m entrenamiento entrenar --alumno Prueba_sube$v --escala 0.1 --lecciones comer --minutos 24 \
     --bloque 8 --evaluar-cada 8 --dispositivo gpu > $f 2>&1
   echo "sube_da=$v: fin $?"; grep "^== .*: acierto" $f | cut -c1-200
   grep "^EVAL" $f | grep -o "acierto [0-9.]*\|ac_[a-zA-Z_]* [0-9.]*\|bocados [0-9]*" | tr '\n' ' ' | sed 's/acierto/\n  acierto/g'; echo
   CEREBRO_MEMORIA="consigna=0.03,sube_da=$v" python "$S/consignas.py" entrenamiento/alumnos/Prueba_sube$v/cerebro 2>&1 | grep -v "^GPU\|^cerebro adulto" | cut -c1-220) &
done
wait
