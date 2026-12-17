#!/bin/bash
# ronda decisiva: variante silenciosa (rc) en operante y guía con retención; y el reflejo callado en reposo (rd)
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
RC="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,sal=0.3,rojo=1"
RD="ib=0.3,pre=1,ib_base=0.2"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
op() {   # nombre guia plantilla
  CEREBRO_GUIA="$2" PLANTILLA="$3" python p14_operante.py p54_$1 contingente 16 $O > datos/p54_$1.log 2>&1
  CEREBRO_GUIA="$2" PLANTILLA="$3" python p14_resumen.py p54_$1 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
  echo "   $1 $(grep 'consigna:' datos/p54_$1.log | tail -n 1 | cut -c7-70)"
}
op rc "$RC" "$PWD/datos/estado_p40_rc_e0.1" &
(CEREBRO_GUIA="$RD" NOMBRE=rd python p40_desarrollar.py > datos/p40_rd.log 2>&1; op rd "$RD" "$PWD/datos/estado_p40_rd_e0.1") &
for l in andar descansar; do
  (CEREBRO_GUIA="$RC" PLANTILLA="$PWD/datos/estado_p40_rc_e0.1" python p41_guia.py p54_rc_$l leccion=$l minutos=8 pausa=mirar:4,dormir:4 > datos/p54_rc_$l.log 2>&1
   grep "acierto sin maestro\|retención\|Traceback\|Error" datos/p54_rc_$l.log | cut -c1-160) &
done
wait
