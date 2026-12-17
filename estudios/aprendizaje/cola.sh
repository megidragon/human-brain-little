#!/bin/bash
# Cola de simulaciones del estudio: de dos en dos, con 3 hilos cada una.
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
espera() { while ! grep -q "^guardado" "datos/$1.log" 2>/dev/null; do sleep 15; done; }
par() {  # par NOMBRE1 "ARGS1" NOMBRE2 "ARGS2"
  python grabar.py $1 $2 > datos/$1.log 2>&1 &
  python grabar.py $3 $4 > datos/$3.log 2>&1 &
  wait
}
case "$1" in
  a) espera m1_contingente; espera m1_nada; python m1_analizar.py > datos/m1_analisis.txt 2>&1; tail -n 80 datos/m1_analisis.txt ;;
  b) espera m1_contingente; espera m1_nada
     par m2_sesgo "nada 6 manip=sesgo_flexores t_manip=60 dur_manip=180 I=3 estructural=0" \
         m2_sesgo_sinhomeo "nada 6 manip=sesgo_flexores t_manip=60 dur_manip=180 I=3 estructural=0 homeo=0"
     echo "fin b $(date +%H:%M)" ;;
  c) espera m2_sesgo; espera m2_sesgo_sinhomeo
     par m2_techo "nada 7 manip=techo t_manip=60 estructural=0" \
         m2_techo_sinhomeo "nada 7 manip=techo t_manip=60 estructural=0 homeo=0"
     echo "fin c $(date +%H:%M)" ;;
  d) espera m2_techo; espera m2_techo_sinhomeo
     par m2_d1 "nada 6 manip=corriente_d1 t_manip=60 dur_manip=180 I=3 estructural=0 homeo=0" \
         m2_m1 "nada 6 manip=corriente_m1 t_manip=60 dur_manip=180 I=2 estructural=0"
     echo "fin d $(date +%H:%M)" ;;
  e) espera m2_d1; espera m2_m1
     par m4_perturbar "nada 21 manip=perturbar t_manip=60 fotos=1.5,2,3,6,11,21" \
         m4_perturbar_fijo "nada 21 manip=perturbar t_manip=60 estructural=0 fotos=1.5,2,3,6,11,21"
     python m4_analizar.py m4_perturbar 1 > datos/m4_perturbar.txt 2>&1
     python m4_analizar.py m4_perturbar_fijo 1 > datos/m4_perturbar_fijo.txt 2>&1
     echo "fin e $(date +%H:%M)" ;;
esac
