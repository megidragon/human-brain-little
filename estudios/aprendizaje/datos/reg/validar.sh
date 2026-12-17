#!/bin/bash
# validación del genoma adoptado sobre la plantilla oficial del 10 %: par operante de p37, mando y guía con retención
cd "$(dirname "$0")/../.."
until grep -q "tiempo real total" datos/reg/des_0.1.log 2>/dev/null; do sleep 10; done
O="memoria=1 plast=2 n_rafaga=3 banda_da=0.5 banda_na=0.5 banda_global=0.46 tau_permiso=10 k_permiso=1 tau_cons=40 tau_vuelta=600 ritmo=10 linea=2 media_da=60 aclimatar=3 consigna=0.003"
export ESCALA=0.1 DISPOSITIVO=gpu PYTHONIOENCODING=utf-8 GENOMA=nuevo
unset CEREBRO_GUIA PLANTILLA
(python p56_autoridad.py > datos/p61_autoridad.log 2>&1; echo "autoridad:"; grep "premotora.D\|medular.D" datos/p61_autoridad.log | cut -c1-110) &
(python p14_operante.py p61_contingente contingente 16 $O > datos/p61_contingente.log 2>&1
 python p14_operante.py p61_acoplado azar 16 $O gotas=p61_contingente > datos/p61_acoplado.log 2>&1
 python p14_resumen.py p61_contingente p61_acoplado 2>&1 | grep "gotas;\|respuestas" | cut -c1-210
 for x in contingente acoplado; do echo "   $x $(grep 'consigna:' datos/p61_$x.log | tail -n 1 | cut -c7-70)"; done) &
(PLANTILLA="C:/Users/Agustin/Proyects/brain/resultados/estado_adulto_0.1" python p41_guia.py p61_guia leccion=andar minutos=8 pausa=mirar:5,dormir:5 > datos/p61_guia.log 2>&1
 echo "guía:"; grep "acierto sin maestro\|retención\|Traceback" datos/p61_guia.log | cut -c1-150) &
wait
