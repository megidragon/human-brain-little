#!/bin/bash
# validación del diseño adoptado el 16 de diciembre por la noche (vía directa pequeña, doble de sinapsis corticoespinales,
# tope de la consigna 12, compuerta que se cierra al subir la dopamina) sobre la plantilla oficial del 10 %
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.01 sube_da=0.15"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
python p56_autoridad.py > datos/p84_autoridad.log 2>&1; echo "autoridad: $(grep 'premotora.D\|medular.D' datos/p84_autoridad.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ')"
python p14_operante.py p84_contingente contingente 16 $O > datos/p84_contingente.log 2>&1
python p14_operante.py p84_acoplado azar 16 $O gotas=p84_contingente > datos/p84_acoplado.log 2>&1
python p14_resumen.py p84_contingente p84_acoplado 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
for x in contingente acoplado; do echo "   $x $(grep 'consigna:' datos/p84_$x.log | tail -n 1 | cut -c7-70) | $(grep '^  min' datos/p84_$x.log | tail -n 1 | grep -o 'M1 brazo.*D [0-9.]*')"; done
