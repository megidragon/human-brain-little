#!/bin/bash
# validación del genoma adoptado (vía directa media, microzonas de 12) sobre la plantilla oficial del 10 %
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
python p56_autoridad.py > datos/p68_autoridad.log 2>&1; echo "autoridad: $(grep 'premotora.D\|medular.D' datos/p68_autoridad.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ')"
python p14_operante.py p68_contingente contingente 16 $O > datos/p68_contingente.log 2>&1
python p14_operante.py p68_acoplado azar 16 $O gotas=p68_contingente > datos/p68_acoplado.log 2>&1
python p14_resumen.py p68_contingente p68_acoplado 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
for x in contingente acoplado; do echo "   $x $(grep 'consigna:' datos/p68_$x.log | tail -n 1 | cut -c7-70)"; done
