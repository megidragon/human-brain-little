#!/bin/bash
# la evaluación con el maestro llevando el cuerpo (la lección es siempre la misma y se mide la intención del cerebro).
# comer por bloques de 8 episodios (brazo, mano, cabeza), 24 min, consigna 0,03 repartida por zonas del cuerpo:
#   suelto        el cuerpo suelto al entrenar, premio por la parte
#   suelto_azar   lo mismo con las gotas al azar
#   llevado       el maestro lleva el cuerpo al entrenar, premio por la intención de la parte
#   llevado_azar  lo mismo con las gotas al azar
cd "$(dirname "$0")/../../../.."
export PYTHONIOENCODING=utf-8
M="consigna=${CONSIGNA:-0.03},consigna_zona_ancho=0.035,consigna_zona_n=10"
uno() {
  x=$1; f=estudios/aprendizaje/datos/p89_$x.log
  rm -rf entrenamiento/alumnos/Prueba_p89_$x
  CEREBRO_MEMORIA="$M" python -m entrenamiento entrenar --alumno Prueba_p89_$x --escala 0.1 --lecciones ${LECCION:-comer} --minutos ${MINUTOS:-24} \
    --premio $2 --alfa-partes $3 --alfa-evaluacion 1 --bloque 8 --evaluar-cada 8 --dispositivo gpu > $f 2>&1
  echo "$x: fin $?"; grep "^== .*: acierto" $f | cut -c1-200
  grep "^EVAL" $f | grep -o "acierto [0-9.]*\|ac_[a-zA-Z_]* [0-9.]*" | tr '\n' ' ' | sed 's/acierto/\n  acierto/g'; echo
}
(uno suelto dulce 0) &
(uno suelto_azar azar 0) &
(uno llevado dulce 1) &
(uno llevado_azar azar 1) &
wait
