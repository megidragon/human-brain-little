#!/bin/bash
# regenera las plantillas del genoma adoptado (la del 10 % primero) y la documentación
cd "$(dirname "$0")/../../../.."
export CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8
for e in ${ESCALAS:-0.1 0.01 0.02 0.03 0.04 0.05 0.25 0.5 0.75 1}; do
  python experimentos/desarrollo.py $e > estudios/aprendizaje/datos/reg/des_$e.log 2>&1
  echo "$e: $(tail -n 1 estudios/aprendizaje/datos/reg/des_$e.log | cut -c1-110)"
done
python -m cerebro.documentar > estudios/aprendizaje/datos/reg/documentar.log 2>&1; echo "documentar: $? $(tail -n 1 estudios/aprendizaje/datos/reg/documentar.log | cut -c1-120)"
