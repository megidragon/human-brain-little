#!/bin/bash
# validación del genoma adoptado (vía directa pequeña, sal=0.1, microzonas de 12) sobre la plantilla oficial del 10 %:
# mando de la corteza y par operante con dos velocidades de consigna
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
python p56_autoridad.py > datos/p78_autoridad.log 2>&1; echo "autoridad: $(grep 'premotora.D\|medular.D' datos/p78_autoridad.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ')"
for k in 0.01 0.03; do
  (python p14_operante.py p78_c$k contingente 16 $O consigna=$k > datos/p78_c$k.log 2>&1
   python p14_operante.py p78_c${k}_aco azar 16 $O consigna=$k gotas=p78_c$k > datos/p78_c${k}_aco.log 2>&1
   python p14_resumen.py p78_c$k p78_c${k}_aco 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
   for x in p78_c$k p78_c${k}_aco; do echo "   $x $(grep 'consigna:' datos/$x.log | tail -n 1 | cut -c7-70) | $(grep '^  min' datos/$x.log | tail -n 1 | grep -o 'M1 brazo.*D [0-9.]*')"; done) &
done
wait
