#!/bin/bash
# ¿por qué no sube la mano premiada con la guía?  Tres piezas sobre el operante de p37.
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
A="ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.6,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1"
OF="C:/Users/Agustin/Proyects/brain/resultados/estado_adulto_0.1"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
uno() {   # nombre guia plantilla modo opciones
  CEREBRO_GUIA="$2" PLANTILLA="$3" python p14_operante.py p52_$1 $4 16 $O $5 > datos/p52_$1.log 2>&1
  CEREBRO_GUIA="$2" PLANTILLA="$3" python p14_resumen.py p52_$1 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
}
uno fijas "$A" "$OF" contingente zonas=0 &
uno ib_pre "ib=0.3,pre=1" "$PWD/datos/estado_p40_op_ib_e0.1" contingente "" &
uno nada "$A" "$OF" nada "" &
wait
