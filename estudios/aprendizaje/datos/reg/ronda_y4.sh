#!/bin/bash
# y4: vía directa media (sal=0.3) con microzonas de 12: la corteza conserva la mitad del mando.  ¿Operante y guía a la vez?
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
G="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,vlm=0.2,vlk=8,nsim=12,zmin=12,sal=0.3"
export ESCALA=0.1 DISPOSITIVO=gpu CEREBRO_DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo CEREBRO_GUIA="$G" PLANTILLA="$PWD/datos/estado_p40_y4_e0.1"
(python p41_guia.py p64_y4_andar leccion=andar minutos=8 pausa=mirar:5,dormir:5 > datos/p64_y4_andar.log 2>&1
 echo "y4 guía:"; grep "acierto sin maestro\|parte del\|retención\|Traceback" datos/p64_y4_andar.log | cut -c1-150) &
(python p14_operante.py p64_y4 contingente 16 $O > datos/p64_y4.log 2>&1
 python p14_resumen.py p64_y4 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
 echo "   y4 $(grep 'consigna:' datos/p64_y4.log | tail -n 1 | cut -c7-70)") &
wait
