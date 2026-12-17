#!/bin/bash
# premotoras de la médula con poco ruido propio (lo que disparan es lo que se les manda): q1 solo las premotoras,
# q2 también las interneuronas Ia.  Mando de la corteza y cadena hasta el ángulo con la consigna a mano
cd "$(dirname "$0")/../.."
A="ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12,zmin=12"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
uno() {
  x=$1; export CEREBRO_GUIA="$A,$2" PLANTILLA="$PWD/datos/estado_p40_${x}_e0.1"
  NOMBRE=$x python p40_desarrollar.py > datos/p40_$x.log 2>&1
  echo "$x: $(grep 'salida M1\|premotoras\|Ia \|motoneuronas' datos/p40_$x.log | tr -s ' ' | tr '\n' ';')"
  python p56_autoridad.py > datos/p56_$x.log 2>&1
  echo "$x autoridad: $(grep 'premotora.D\|medular.D' datos/p56_$x.log | grep -o '(+[0-9.]* Hz por Hz' | tr '\n' ' ')"
  for k in 0 1; do
    python p81_tope.py cons=4 solo=$k > datos/p81_${x}_$k.log 2>&1
    echo "$x $(grep '^==' datos/p81_${x}_$k.log)"; grep "^   et_flex_hombro_I [0-9]\|hombro:\|codo:" datos/p81_${x}_$k.log | cut -c1-330
  done
  python p81_tope.py cons=8 solo=1 > datos/p81_${x}_8.log 2>&1
  echo "$x $(grep '^==' datos/p81_${x}_8.log)"; grep "^   et_flex_hombro_I [0-9]\|hombro:\|codo:" datos/p81_${x}_8.log | cut -c1-330
}
(uno q1 pru=1) &
(uno q2 pru=1,iaru=1) &
wait
