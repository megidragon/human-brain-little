#!/bin/bash
# el filtro presináptico de las Ib (pre=1) sobre la plantilla oficial: el operante de p37 y la guía de p41
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
export CEREBRO_GUIA="ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.6,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=${PRE:-1}" ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
export PLANTILLA="${PLANTILLA:-C:/Users/Agustin/Proyects/brain/resultados/estado_adulto_0.1}"
N=${NOMBRE:-pre1}
(python p14_operante.py p51_${N}_con contingente 16 $O > datos/p51_${N}_con.log 2>&1; python p14_resumen.py p51_${N}_con 2>&1 | grep "gotas;\|respuestas" | cut -c1-210) &
for l in andar descansar; do
  (python p41_guia.py p51_${N}_$l leccion=$l minutos=8 > datos/p51_${N}_$l.log 2>&1; echo "$l: $(grep -i "acierto" datos/p51_${N}_$l.log | tail -n 3 | cut -c1-200)") &
done
wait
