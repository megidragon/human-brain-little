#!/bin/bash
# con el cuerpo arreglado (rigidez solo de la cocontracción, ganancia 5) y el doble de sinapsis corticoespinales:
# comer por bloques de 8 min (brazo, mano, cabeza), 24 min, velocidad de la consigna 0,03.
#   pob     la consigna se reparte en toda la población (como hasta ahora)
#   zonas   se reparte dentro de cada segmento del mapa del cuerpo
#   azar    zonas, con las gotas al azar (control)
cd "$(dirname "$0")/../../../.."
export PYTHONIOENCODING=utf-8
S="C:/Users/Agustin/AppData/Local/Temp/claude/9d4ef610c7397afc/c1d82099-17a7-4321-909d-6044efe22d07/scratchpad"
uno() {
  x=$1; f=estudios/aprendizaje/datos/p88_$x.log
  rm -rf entrenamiento/alumnos/Prueba_p88_$x
  CEREBRO_MEMORIA="$2" python -m entrenamiento entrenar --alumno Prueba_p88_$x --escala 0.1 --lecciones ${LECCION:-comer} --minutos ${MINUTOS:-24} \
    --premio $3 --bloque 8 --evaluar-cada 8 --dispositivo gpu > $f 2>&1
  echo "$x: fin $?"; grep "^== .*: acierto" $f | cut -c1-200
  grep "^EVAL" $f | grep -o "acierto [0-9.]*\|ac_[a-zA-Z_]* [0-9.]*\|bocados [0-9]*" | tr '\n' ' ' | sed 's/acierto/\n  acierto/g'; echo
  CEREBRO_MEMORIA="$2" python "$S/consignas.py" entrenamiento/alumnos/Prueba_p88_$x/cerebro 2>&1 | grep -v "^GPU\|^cerebro adulto" | cut -c1-220
}
(uno pob consigna=0.03 dulce) &
(uno zonas consigna=0.03,consigna_zona_ancho=0.035,consigna_zona_n=10 dulce) &
(uno azar consigna=0.03,consigna_zona_ancho=0.035,consigna_zona_n=10 azar) &
wait
