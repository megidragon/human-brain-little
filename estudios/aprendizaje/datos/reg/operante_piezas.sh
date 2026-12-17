#!/bin/bash
# ¿qué pieza de la guía rompe el operante?  Tres cerebros de ensayo, el contingente de p37 en cada uno.
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
uno() {
  export CEREBRO_GUIA="$2" ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
  NOMBRE=$1 python p40_desarrollar.py > datos/p40_$1.log 2>&1
  PLANTILLA="$PWD/datos/estado_p40_$1_e0.1" python p14_operante.py p49_$1 contingente 16 $O > datos/p49_$1.log 2>&1
  PLANTILLA="$PWD/datos/estado_p40_$1_e0.1" python p14_resumen.py p49_$1 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
}
uno op_sin "trig=0" &
uno op_ib "ib=0.3" &
uno op_zonas "ib=0,zonas=1,nr=0.05,pfw=0.1,sal=0.6,pcn=0.5,nuc=5,cfw=0.1,col=0.15" &
wait
