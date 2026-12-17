#!/bin/bash
# ¿lo que enseña el premio sigue creciendo con más tiempo o satura?  operante de 40 min, genoma adoptado
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
python p14_operante.py p73_largo contingente 40 $O cola=10 > datos/p73_largo.log 2>&1
grep '^  min' datos/p73_largo.log | awk '{printf "%s:%s/%s/%s ", $2, $4, $8, $10}'; echo
grep 'consigna:' datos/p73_largo.log | awk 'NR%4==0' | cut -c7-32 | tr '\n' ';'
