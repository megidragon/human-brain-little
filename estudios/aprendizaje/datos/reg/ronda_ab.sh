#!/bin/bash
# premio por dos articulaciones con el cuerpo suelto, 20 min: diseño adoptado (B, sal=0.3) frente al de más mando de la
# corteza (A = y1, sal=0.1), con dos velocidades de consigna y el control de gotas al azar
cd "$(dirname "$0")/../.."
A="ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12,zmin=12"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
uno() {   # nombre, premio, consigna, diseño
  if [ "$4" = "A" ]; then export CEREBRO_GUIA="$A" PLANTILLA="$PWD/datos/estado_p40_y1_e0.1"; fi
  CEREBRO_MEMORIA="consigna=$3" python p41_guia.py p77_$1 leccion=descansar minutos=20 alfa=0 premio=$2 foco=D.hombro+D.codo > datos/p77_$1.log 2>&1
  echo "$1:"; grep "acierto sin maestro\|parte del\|Traceback" datos/p77_$1.log | cut -c1-150
  grep "^entrena" datos/p77_$1.log | awk '{printf "%s ", $6}' | cut -c1-400; echo
}
(uno B_c03 dulce 0.03 B) &
(uno A_c01 dulce 0.01 A) &
(uno A_c03 dulce 0.03 A) &
(uno A_c03_azar azar 0.03 A) &
wait
