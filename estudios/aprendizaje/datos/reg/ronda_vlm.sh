#!/bin/bash
# la salida de las microzonas llega también a M1 (vlm): operante en ri y rj, y guía con retención en ri
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2"
RI="$B,sal=0.6,vlm=0.1"
RJ="$B,sal=0.3,rojo=1,vlm=0.1"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
op() {   # nombre guia plantilla
  CEREBRO_GUIA="$2" PLANTILLA="$3" python p14_operante.py p55_$1 contingente 16 $O > datos/p55_$1.log 2>&1
  CEREBRO_GUIA="$2" PLANTILLA="$3" python p14_resumen.py p55_$1 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
  echo "   $1 $(grep 'consigna:' datos/p55_$1.log | tail -n 1 | cut -c7-70)"
}
op ri "$RI" "$PWD/datos/estado_p40_ri_e0.1" &
op rj "$RJ" "$PWD/datos/estado_p40_rj_e0.1" &
for l in andar descansar; do
  (CEREBRO_GUIA="$RI" PLANTILLA="$PWD/datos/estado_p40_ri_e0.1" python p41_guia.py p55_ri_$l leccion=$l minutos=8 pausa=mirar:5,dormir:5,mirar:5 > datos/p55_ri_$l.log 2>&1
   grep "acierto sin maestro\|retención\|Traceback\|Error" datos/p55_ri_$l.log | cut -c1-160) &
done
wait
