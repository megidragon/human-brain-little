#!/bin/bash
# retención del operante en u1 (12 min sin gotas) y un término medio v1 (vía directa pequeña + vía por M1)
cd "$(dirname "$0")/../.."
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
B="ib=0.3,zonas=1,nr=0.05,pfw=0.1,pcn=0.5,nuc=5,cfw=0.1,col=0.15,trig=0.08,pre=1,ib_base=0.2,zmin=30"
U1="$B,sal=0,vlm=0.2,vlk=8"
V1="$B,sal=0.1,salk=8,vlm=0.2,vlk=8"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
(CEREBRO_GUIA="$U1" PLANTILLA="$PWD/datos/estado_p40_u1_e0.1" python p14_operante.py p59_u1_ret contingente 12 $O cola=12 > datos/p59_u1_ret.log 2>&1
 echo "u1 retención:"; grep '^  min' datos/p59_u1_ret.log | awk '{print $2, $4, $6, $8, $10}' | tr '\n' ';' ; echo; grep 'consigna:' datos/p59_u1_ret.log | cut -c17-32 | tr '\n' ';'; echo) &
(CEREBRO_GUIA="$U1" PLANTILLA="$PWD/datos/estado_p40_u1_e0.1" python p41_guia.py p59_u1_andar leccion=andar minutos=8 pausa=mirar:5 > datos/p59_u1_andar.log 2>&1
 echo "u1 guía:"; grep "acierto sin maestro\|retención\|Traceback" datos/p59_u1_andar.log | cut -c1-150) &
(CEREBRO_GUIA="$V1" NOMBRE=v1 python p40_desarrollar.py > datos/p40_v1.log 2>&1
 CEREBRO_GUIA="$V1" PLANTILLA="$PWD/datos/estado_p40_v1_e0.1" python p56_autoridad.py > datos/p56_v1.log 2>&1
 echo "v1 autoridad:"; grep "premotora.D\|medular.D" datos/p56_v1.log | cut -c1-110
 CEREBRO_GUIA="$V1" PLANTILLA="$PWD/datos/estado_p40_v1_e0.1" python p41_guia.py p59_v1_andar leccion=andar minutos=8 pausa=mirar:5 > datos/p59_v1_andar.log 2>&1
 echo "v1 guía:"; grep "acierto sin maestro\|retención\|Traceback" datos/p59_v1_andar.log | cut -c1-150) &
wait
