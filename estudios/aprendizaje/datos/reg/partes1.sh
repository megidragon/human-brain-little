#!/bin/bash
# el entrenador con el método «partes» (cuerpo suelto, premio por una parte cada episodio): comer y andar, 16 min
# cada una, frente al mismo entrenamiento con las gotas al azar.  Velocidad de consigna 0,03
cd "$(dirname "$0")/../../../.."
export PYTHONIOENCODING=utf-8 CEREBRO_MEMORIA="consigna=0.03"
for m in dulce azar; do
  (f=estudios/aprendizaje/datos/p79_partes_$m.log
   python -m entrenamiento entrenar --alumno Prueba_partes_$m --escala 0.1 --lecciones comer,andar --minutos 16 \
     --premio $m --evaluar-cada 4 --dispositivo gpu > $f 2>&1
   echo "$m: fin $?"; grep "^==" $f | cut -c1-330) &
done
wait
