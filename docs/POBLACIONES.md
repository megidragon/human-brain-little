# Poblaciones de la red

> Documento generado por `python -m cerebro.documentar` a partir del genoma. Recuentos a escala 1.

**8.000.000 neuronas** en **1079 poblaciones** de 86 regiones (identificadores del atlas 3D del proyecto, `web/js/data/SCHEMA.md`).

| División | Prefijo | Neuronas | % | Poblaciones |
|---|---|---:|---:|---:|
| Entradas (receptores) | `ent.` | 15.656 | 0,2 | 37 |
| Neocorteza | `ctx.` | 1.475.232 | 18,44 | 648 |
| Sistema olfatorio | `olf.` | 6.400 | 0,08 | 8 |
| Hipocampo | `hip.` | 12.800 | 0,16 | 14 |
| Amígdala | `amg.` | 4.600 | 0,06 | 12 |
| Claustro | `cla.` | 800 | 0,01 | 4 |
| Tálamo | `tal.` | 21.400 | 0,27 | 28 |
| Ganglios basales, SNc y ATV | `gb.` | 21.500 | 0,27 | 40 |
| Prosencéfalo basal y septum | `prb.` | 1.980 | 0,02 | 12 |
| Habénula | `epi.` | 400 | 0,01 | 4 |
| Hipotálamo | `hpt.` | 3.420 | 0,04 | 34 |
| Mesencéfalo | `mes.` | 8.200 | 0,1 | 29 |
| Protuberancia | `pon.` | 12.720 | 0,16 | 25 |
| Bulbo raquídeo | `bul.` | 6.340 | 0,08 | 31 |
| Médula espinal (interneuronas) | `med.` | 4.400 | 0,06 | 8 |
| Cerebelo | `cbl.` | 6.400.000 | 80 | 96 |
| Salidas (efectores) | `sal.` | 4.152 | 0,05 | 49 |
| **Total** | | **8.000.000** | 100 | 1079 |

El reparto sigue la base de conocimiento (`02-celular/01`): el cerebelo tiene el 80 % de las neuronas (69 de 86 mil millones) y la corteza cerebral el 19 %. Los núcleos pequeños (locus coeruleus, rafe, sustancia negra, hipotálamo, tronco) están **sobrerrepresentados** a propósito: a 1/10 000 de la escala real se quedarían con una o dos neuronas y no podrían funcionar como población. También lo están las células de Purkinje respecto de las granulosas.

## Tipos celulares

| Tipo | Descripción | Signo | Transmisor | a, b, c, d (Izhikevich) | Tasa objetivo (Hz) | Homeostasis | Neuronas |
|---|---|---|---|---|---:|---|---:|
| `PIR_IT` | piramidal intratelencefálica (L2/3, L5) | excitadora | glutamato | 0,02, 0,2, -65, 8 | 3 | escalado sináptico | 584.480 |
| `PIR_ET` | piramidal extratelencefálica de L5 (proyección subcortical) | excitadora | glutamato | 0,02, 0,2, -55, 4 | 4 | escalado sináptico | 80.506 |
| `ESTRELLADA` | neurona espinosa de L4, receptora talámica | excitadora | glutamato | 0,02, 0,2, -65, 8 | 4 | escalado sináptico | 202.844 |
| `PIR_CT` | piramidal corticotalámica de L6 | excitadora | glutamato | 0,02, 0,2, -65, 8 | 2 | escalado sináptico | 193.944 |
| `PV` | interneurona parvalbúmina (inhibición perisomática) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 10 | escalado sináptico | 163.074 |
| `SST` | interneurona somatostatina (inhibición dendrítica) | inhibidora | GABA | 0,02, 0,25, -65, 2 | 5 | escalado sináptico | 118.016 |
| `VIP` | interneurona VIP (desinhibición: VIP -| SST) | inhibidora | GABA | 0,02, 0,2, -65, 4 | 5 | escalado sináptico | 88.510 |
| `LAMP5` | neurogliaforme de L1 (inhibición lenta tipo GABA_B) | inhibidora | GABA | 0,02, 0,2, -65, 8 | 3 | escalado sináptico | 44.262 |
| `TC` | neurona de relevo talamocortical (modo tónico / ráfaga) | excitadora | glutamato | 0,02, 0,25, -65, 0,05 | 8 | escalado sináptico | 19.000 |
| `TRN` | núcleo reticular del tálamo | inhibidora | GABA | 0,02, 0,25, -65, 2 | 10 | escalado sináptico | 2.400 |
| `MSN_D1` | espinosa media de la vía directa (D1) | inhibidora | GABA | 0,02, 0,2, -65, 8 | 1 | escalado sináptico | 7.920 |
| `MSN_D2` | espinosa media de la vía indirecta (D2) | inhibidora | GABA | 0,02, 0,2, -65, 8 | 1 | escalado sináptico | 7.920 |
| `FSI` | interneurona estriatal de disparo rápido | inhibidora | GABA | 0,1, 0,2, -65, 2 | 10 | escalado sináptico | 860 |
| `CHI` | interneurona colinérgica tónica del estriado | por volumen / efectora | acetilcolina | 0,02, 0,2, -65, 8 | 5 | intrínseca (marcapasos) | 500 |
| `GPE` | globo pálido externo (tónica) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 40 | intrínseca (marcapasos) | 1.000 |
| `GPI` | globo pálido interno / salida de los ganglios basales | inhibidora | GABA | 0,1, 0,2, -65, 2 | 60 | intrínseca (marcapasos) | 500 |
| `SNR` | sustancia negra reticulada | inhibidora | GABA | 0,1, 0,2, -65, 2 | 60 | intrínseca (marcapasos) | 700 |
| `VP` | pálido ventral | inhibidora | GABA | 0,1, 0,2, -65, 2 | 30 | intrínseca (marcapasos) | 500 |
| `STN` | núcleo subtalámico | excitadora | glutamato | 0,05, 0,2, -65, 4 | 20 | intrínseca (marcapasos) | 500 |
| `DA` | neurona dopaminérgica (marcapasos lento, ráfagas con excitación) | por volumen / efectora | dopamina | 0,02, 0,2, -60, 6 | 4 | intrínseca (marcapasos) | 900 |
| `SER` | neurona serotoninérgica del rafe | por volumen / efectora | serotonina | 0,02, 0,2, -65, 8 | 1,5 | intrínseca (marcapasos) | 520 |
| `NA` | neurona noradrenérgica del locus coeruleus | por volumen / efectora | noradrenalina | 0,02, 0,2, -65, 8 | 2 | intrínseca (marcapasos) | 200 |
| `ACH_PB` | colinérgica del prosencéfalo basal (Ch1-Ch4) | por volumen / efectora | acetilcolina | 0,02, 0,2, -65, 8 | 4 | intrínseca (marcapasos) | 640 |
| `ACH_TR` | colinérgica del tronco (Ch5-Ch6, PPN/LDT) | por volumen / efectora | acetilcolina | 0,02, 0,2, -65, 8 | 4 | intrínseca (marcapasos) | 320 |
| `HIS` | histaminérgica del núcleo tuberomamilar | por volumen / efectora | histamina | 0,02, 0,2, -65, 8 | 3 | intrínseca (marcapasos) | 200 |
| `ORX` | neurona de orexina/hipocretina del hipotálamo lateral | por volumen / efectora | orexina | 0,02, 0,2, -65, 8 | 3 | intrínseca (marcapasos) | 200 |
| `GLU` | excitadora subcortical genérica | excitadora | glutamato | 0,02, 0,2, -65, 8 | 5 | escalado sináptico | 23.260 |
| `GLU_T` | excitadora subcortical tónica | excitadora | glutamato | 0,02, 0,2, -65, 8 | 10 | intrínseca (marcapasos) | 720 |
| `GLU_R` | excitadora reticular / premotora (ráfagas) | excitadora | glutamato | 0,02, 0,2, -55, 4 | 6 | escalado sináptico | 4.000 |
| `GABA` | inhibidora subcortical genérica | inhibidora | GABA | 0,1, 0,2, -65, 2 | 8 | escalado sináptico | 4.940 |
| `GABA_T` | inhibidora subcortical tónica | inhibidora | GABA | 0,1, 0,2, -65, 2 | 15 | intrínseca (marcapasos) | 600 |
| `GABA_VTA` | GABAérgica del ATV / RMTg (receptores opioides mu) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 15 | intrínseca (marcapasos) | 560 |
| `VLPO` | GABA/galanina del área preóptica ventrolateral (promotora del sueño) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 4 | intrínseca (marcapasos) | 160 |
| `AGRP` | AgRP/NPY/GABA del núcleo arcuato (hambre) | inhibidora | GABA | 0,02, 0,2, -65, 8 | 3 | intrínseca (marcapasos) | 160 |
| `SOCIAL` | preóptica medial: neurona de la necesidad social (tónica en soledad; la frenan la compañía y los opioides) | excitadora | glutamato | 0,02, 0,2, -65, 8 | 3 | intrínseca (marcapasos) | 80 |
| `GABA_SOC` | preóptica medial: neurona de la compañía (la enciende el contacto; frena la necesidad social) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 2 | escalado sináptico | 80 |
| `SCN` | núcleo supraquiasmático | inhibidora | GABA | 0,02, 0,2, -65, 8 | 6 | intrínseca (marcapasos) | 160 |
| `RITMO` | marcapasos respiratorio (complejo pre-Bötzinger) | excitadora | glutamato | 0,004, 0,2, -52, 0,7 | 6 | intrínseca (marcapasos) | 160 |
| `PIR_AMG` | principal de la amígdala basolateral | excitadora | glutamato | 0,02, 0,2, -65, 8 | 2 | escalado sináptico | 2.400 |
| `GABA_AMG` | GABAérgica amigdalina (central lateral, intercaladas) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 6 | escalado sináptico | 600 |
| `GABA_CEM` | salida de la amígdala central medial | inhibidora | GABA | 0,02, 0,2, -65, 8 | 4 | escalado sináptico | 400 |
| `GRANULO_DG` | célula granulosa del giro dentado (código disperso) | excitadora | glutamato | 0,02, 0,2, -65, 8 | 0,6 | escalado sináptico | 4.800 |
| `CA3` | piramidal de CA3 (red recurrente autoasociativa) | excitadora | glutamato | 0,02, 0,2, -55, 4 | 2 | escalado sináptico | 2.200 |
| `CA1` | piramidal de CA1 | excitadora | glutamato | 0,02, 0,2, -65, 8 | 2 | escalado sináptico | 3.400 |
| `SUB` | piramidal del subículo (salida del hipocampo) | excitadora | glutamato | 0,02, 0,2, -55, 4 | 4 | escalado sináptico | 1.300 |
| `MITRAL` | célula mitral/empenachada del bulbo olfatorio | excitadora | glutamato | 0,02, 0,2, -65, 8 | 6 | escalado sináptico | 800 |
| `GRANULO_OB` | granulosa/periglomerular del bulbo olfatorio | inhibidora | GABA | 0,1, 0,2, -65, 2 | 4 | escalado sináptico | 1.600 |
| `PURK` | célula de Purkinje | inhibidora | GABA | 0,1, 0,2, -65, 2 | 40 | intrínseca (marcapasos) | 10.400 |
| `GOLGI` | célula de Golgi | inhibidora | GABA | 0,02, 0,25, -65, 2 | 6 | intrínseca (marcapasos) | 6.400 |
| `MLI` | interneurona de la capa molecular (estrellada/en cesta) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 12 | escalado sináptico | 12.800 |
| `DCN` | neurona de proyección de los núcleos cerebelosos profundos | excitadora | glutamato | 0,02, 0,25, -65, 0,05 | 25 | intrínseca (marcapasos) | 3.300 |
| `DCN_NO` | neurona nucleo-olivar (GABA) | inhibidora | GABA | 0,1, 0,2, -65, 2 | 10 | intrínseca (marcapasos) | 380 |
| `IO` | oliva inferior (origen de las fibras trepadoras) | excitadora | glutamato | 0,02, 0,25, -65, 6 | 1 | intrínseca (marcapasos) | 1.800 |
| `GRANULO_CB` | célula granulosa del cerebelo (simulada por eventos) | excitadora | glutamato | — (integrador por eventos) | 0,3 | escala de población | 6.366.720 |
| `MOTO` | motoneurona inferior (salida) | por volumen / efectora | acetilcolina | 0,02, 0,2, -65, 8 | 3 | escalado sináptico | 1.272 |
| `PREGANG` | neurona preganglionar autónoma (salida) | por volumen / efectora | acetilcolina | 0,02, 0,2, -65, 8 | 3 | escalado sináptico | 720 |
| `NEUROEND` | neurona neuroendocrina (salida) | por volumen / efectora | neurohormona | 0,02, 0,2, -65, 8 | 2 | intrínseca (marcapasos) | 288 |
| `CRH` | neurona parvocelular de CRH (eje del estrés) | por volumen / efectora | CRH | 0,02, 0,2, -65, 8 | 2 | intrínseca (marcapasos) | 80 |
| `MAGNO` | neurona magnocelular (oxitocina / vasopresina) | por volumen / efectora | neurohormona | 0,02, 0,2, -55, 4 | 2 | intrínseca (marcapasos) | 192 |
| `RECEPTOR` | neurona receptora (fuente de Poisson) | excitadora | glutamato | — (fuente de Poisson) | — | — | 15.656 |
| `PIR_ET_R` | piramidal extratelencefálica de L5 (proyección subcortical) | excitadora | glutamato | 0,002, 0,2, -50, 0,5 | 4 | escalado sináptico | 3.596 |
| `MOTO_S` | motoneurona inferior (salida) | por volumen / efectora | acetilcolina | 0,02, 0,2, -65, 8 | 3 | escalado sináptico | 1.600 |
| `GLU_S` | excitadora subcortical genérica | excitadora | glutamato | 0,02, 0,2, -65, 8 | 5 | escalado sináptico | 800 |
| `GLU_Z` | núcleo rojo magnocelular: relevo de poca adaptación | excitadora | glutamato | 0,02, 0,25, -65, 0,05 | 3 | intrínseca (marcapasos) | 1.200 |

**Homeostasis lenta o ninguna.** En el adulto la homeostasis de la red tarda del orden de un minuto en devolver cada neurona a su tasa objetivo, y con eso borra cualquier respuesta sostenida. Las poblaciones que regulan la temperatura tienen que sostener su respuesta durante horas (un escalofrío, una fiebre): en el adulto no tienen homeostasis (el desarrollo calibra su punto de trabajo y se queda así). La necesidad social la tiene más lenta, porque una soledad dura horas (parámetro `homeostasis` de la población; valores elegidos):

| Población | Qué es | Velocidad de su homeostasis |
|---|---|---:|
| `prb.ch4.{h}.ACh` | núcleo basal de Meynert (Ch4): acetilcolina a neocorteza y amígdala | ninguna |
| `hpt.vlpo.{h}.GABA` | preóptico ventrolateral (interruptor del sueño) | ninguna |
| `hpt.mpo.{h}.GABA` | preóptico medial: neuronas sensibles al calor (tónicas a 37 °C: frenan la termogénesis) | ninguna |
| `hpt.mpo.{h}.glu` | preóptico medial: neuronas sensibles al calor que ordenan perder calor (sudoración) | ninguna |
| `hpt.mpo.{h}.social` | preóptico medial: neuronas de la necesidad social (tónicas en soledad) | × 0,05 |
| `hpt.mpo.{h}.compania` | preóptico medial: neuronas de la compañía (las enciende el contacto; frenan la necesidad social) | × 0,05 |
| `hpt.dmh.{h}.glu` | dorsomedial (estrés, termogénesis, ritmo) | ninguna |
| `hpt.lh.{h}.ORX` | hipotálamo lateral: orexina | ninguna |
| `hpt.tmn.{h}.HIS` | tuberomamilar: histamina | ninguna |
| `mes.ppn.{h}.ACh` | pedunculopontino / laterodorsal (Ch5-Ch6): acetilcolina al tálamo | ninguna |
| `mes.rafe_dorsal.M.5HT` | rafe dorsal (B6-B7): serotonina al prosencéfalo | ninguna |
| `mes.rafe_mediano.M.5HT` | rafe mediano (B8): serotonina al hipocampo y septum | ninguna |
| `pon.lc.{h}.NA` | locus coeruleus (A6): noradrenalina difusa | ninguna |
| `bul.rafe_magno.M.5HT` | rafe magno / caudal (B1-B3): serotonina descendente | ninguna |
| `bul.rafe_palido.{h}.glu` | rafe pálido / bulbo rostral medial: premotor simpático de la termogénesis y la vasoconstricción cutánea | ninguna |
| `sal.medular.{h}.motoneuronas` | motoneuronas alfa del asta anterior, un par flexor/extensor por segmento corporal, en orden somatotópico | ninguna |
| `sal.auto.{h}.simpatico` | neuronas preganglionares simpáticas de la médula toracolumbar | ninguna |
| `med.premotora.{h}.glu` | interneuronas premotoras de la médula: un grupo por músculo (flexores y después extensores) | ninguna |
| `med.ia.{h}.GABA` | interneuronas inhibidoras Ia: inhibición recíproca del antagonista | ninguna |
| `cbl.zonas.{h}.purkinje` | zona intermedia del cerebelo: células de Purkinje de la microzona de cada músculo | ninguna |
| `cbl.zonas.{h}.nucleo` | núcleo interpuesto: la salida de la microzona de cada músculo | ninguna |
| `mes.rojo.{h}.zonas` | núcleo rojo magnocelular, parte somatotópica: una columna por músculo (rubroespinal) | ninguna |

## Neocorteza

36 áreas × 2 hemisferios × 9 poblaciones (microcircuito canónico). Neuronas **por hemisferio**:

| Área (`ctx.<área>.{h}.<población>`) | Descripción | Tipo laminar | Nivel | Red (I / D) | L23_IT | L4 | L5_IT | L5_ET | L6_CT | PV | SST | VIP | LAMP5 | Total |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `v1` | corteza visual primaria (BA17) | konio | 1 | visual | 8.990 | 7.912 | 2.877 | 1.438 | 4.675 | 3.956 | 2.877 | 2.158 | 1.079 | 35.962 |
| `v2v3` | V2/V3 (BA18) | gran | 1,5 | visual | 11.188 | 6.393 | 3.996 | 1.998 | 5.194 | 4.395 | 3.197 | 2.397 | 1.199 | 39.957 |
| `v4` | V4 (vía ventral, color/forma) | gran | 2 | visual | 4.475 | 2.557 | 1.598 | 799 | 2.078 | 1.758 | 1.279 | 959 | 480 | 15.983 |
| `v5mt` | V5/MT (movimiento) | gran | 2 | dorsal_attention | 1.790 | 1.023 | 639 | 320 | 831 | 703 | 511 | 384 | 192 | 6.393 |
| `visual_assoc` | asociación visual (BA19) | gran | 2 | visual | 8.951 | 5.115 | 3.197 | 1.598 | 4.156 | 3.516 | 2.557 | 1.918 | 959 | 31.967 |
| `fusiform` | giro fusiforme (BA37; caras, objetos) | gran | 2,5 | visual | 6.713 | 3.836 | 2.397 | 1.199 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `itg` | giro temporal inferior (BA20) | gran | 2,5 | default | 8.951 | 5.115 | 3.197 | 1.598 | 4.156 | 3.516 | 2.557 | 1.918 | 959 | 31.967 |
| `a1` | corteza auditiva primaria (BA41) | konio | 1 | somatomotor | 1.598 | 1.407 | 511 | 256 | 831 | 703 | 511 | 384 | 192 | 6.393 |
| `stg` | giro temporal superior (BA22) | gran | 2 | somatomotor | 6.713 | 3.836 | 2.397 | 1.199 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `wernicke` | área de Wernicke / unión temporoparietal (BA22p) | gran | 3 | language / ventral_attention | 3.356 | 1.918 | 1.199 | 599 | 1.558 | 1.319 | 959 | 719 | 360 | 11.987 |
| `mtg` | giro temporal medio (BA21) | gran | 3 | default | 10.069 | 5.754 | 3.596 | 1.798 | 4.675 | 3.956 | 2.877 | 2.158 | 1.079 | 35.962 |
| `temporal_pole` | polo temporal (BA38) | disgr | 4 | limbic | 4.955 | 1.279 | 1.918 | 1.119 | 2.238 | 1.758 | 1.279 | 959 | 480 | 15.985 |
| `s1` | corteza somatosensorial primaria (BA3,1,2) | konio | 1 | somatomotor | 5.994 | 5.274 | 1.918 | 959 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `operculum` | opérculo parietal / S2 y corteza gustativa (BA43) | gran | 2 | somatomotor | 3.356 | 1.918 | 1.199 | 599 | 1.558 | 1.319 | 959 | 719 | 360 | 11.987 |
| `spl` | lóbulo parietal superior (BA5,7) | gran | 2,5 | dorsal_attention | 8.951 | 5.115 | 3.197 | 1.598 | 4.156 | 3.516 | 2.557 | 1.918 | 959 | 31.967 |
| `precuneus` | precúneo (BA7m) | gran | 3 | default | 6.713 | 3.836 | 2.397 | 1.199 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `smg` | giro supramarginal (BA40) | gran | 3 | frontoparietal / ventral_attention | 6.713 | 3.836 | 2.397 | 1.199 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `angular` | giro angular (BA39) | gran | 3 | default | 6.713 | 3.836 | 2.397 | 1.199 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `m1` | corteza motora primaria (BA4) | agran | 1 | somatomotor | 6.593 | 599 | 2.797 | 1.798 | 2.597 | 2.198 | 1.598 | 1.199 | 599 | 19.978 |
| `premotor` | corteza premotora lateral (BA6) | agran | 2 | dorsal_attention | 7.912 | 719 | 3.356 | 2.158 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `sma` | área motora suplementaria (BA6 medial) | agran | 2 | somatomotor | 3.956 | 360 | 1.678 | 1.079 | 1.558 | 1.319 | 959 | 719 | 360 | 11.988 |
| `fef` | campo ocular frontal (BA8) | disgr | 2,5 | dorsal_attention | 2.477 | 639 | 959 | 559 | 1.119 | 879 | 639 | 480 | 240 | 7.991 |
| `broca` | área de Broca (BA44/45) | gran | 3 | language / ventral_attention | 4.475 | 2.557 | 1.598 | 799 | 2.078 | 1.758 | 1.279 | 959 | 480 | 15.983 |
| `dlpfc` | prefrontal dorsolateral (BA9/46) | gran | 3 | frontoparietal | 13.426 | 7.672 | 4.795 | 2.397 | 6.233 | 5.274 | 3.836 | 2.877 | 1.438 | 47.948 |
| `dmpfc` | prefrontal dorsomedial (BA9m) | gran | 3 | default | 6.713 | 3.836 | 2.397 | 1.199 | 3.117 | 2.637 | 1.918 | 1.438 | 719 | 23.974 |
| `vlpfc` | prefrontal ventrolateral (BA47) | gran | 3 | language / ventral_attention | 4.475 | 2.557 | 1.598 | 799 | 2.078 | 1.758 | 1.279 | 959 | 480 | 15.983 |
| `frontopolar` | polo frontal (BA10) | gran | 3,5 | frontoparietal | 5.594 | 3.197 | 1.998 | 999 | 2.597 | 2.198 | 1.598 | 1.199 | 599 | 19.979 |
| `ofc` | corteza orbitofrontal (BA11) | disgr | 4 | limbic | 8.671 | 2.238 | 3.356 | 1.958 | 3.916 | 3.077 | 2.238 | 1.678 | 839 | 27.971 |
| `vmpfc` | prefrontal ventromedial (BA10m/11m) | disgr | 4 | default | 6.193 | 1.598 | 2.397 | 1.399 | 2.797 | 2.198 | 1.598 | 1.199 | 599 | 19.978 |
| `acc` | cingulada anterior (BA24/32/25) | agran | 4 | salience | 6.593 | 599 | 2.797 | 1.798 | 2.597 | 2.198 | 1.598 | 1.199 | 599 | 19.978 |
| `pcc` | cingulada posterior (BA23/31) | disgr | 3,5 | default | 4.955 | 1.279 | 1.918 | 1.119 | 2.238 | 1.758 | 1.279 | 959 | 480 | 15.985 |
| `retrosplenial` | corteza retroesplenial (BA29/30) | disgr | 4 | default | 2.477 | 639 | 959 | 559 | 1.119 | 879 | 639 | 480 | 240 | 7.991 |
| `parahippocampal` | giro parahipocampal (BA36) | disgr | 4 | default | 3.716 | 959 | 1.438 | 839 | 1.678 | 1.319 | 959 | 719 | 360 | 11.987 |
| `entorhinal` | corteza entorrinal (BA28), puerta del hipocampo | agran | 5 | default | 2.110 | 192 | 895 | 575 | 831 | 703 | 511 | 384 | 192 | 6.393 |
| `insula_ant` | ínsula anterior (agranular) | agran | 4 | salience | 3.165 | 288 | 1.343 | 863 | 1.247 | 1.055 | 767 | 575 | 288 | 9.591 |
| `insula_post` | ínsula posterior (interocepción, vestibular) | gran | 1,5 | somatomotor | 2.685 | 1.534 | 959 | 480 | 1.247 | 1.055 | 767 | 575 | 288 | 9.590 |

Tipo laminar: `konio` (koniocorteza sensorial primaria, L4 gruesa), `gran` (granular), `disgr` (disgranular), `agran` (agranular, sin L4 apreciable). Nivel jerárquico de Mesulam: 1 primaria, 2 unimodal, 3 heteromodal, 4 paralímbica, 5 límbica; decide qué conexiones entre áreas son ascendentes o descendentes.

## Sistema olfatorio

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `olf.bulbo.{h}.mitral` | `olfactory_bulb` | `MITRAL` | 400 | 800 | 6 | células mitrales, un grupo por glomérulo |
| `olf.bulbo.{h}.granulo` | `olfactory_bulb` | `GRANULO_OB` | 800 | 1.600 | 4 | interneuronas del bulbo (inhibición lateral) |
| `olf.piriforme.{h}.pir` | `piriform` | `PIR_IT` | 1.600 | 3.200 | 3 | corteza piriforme: piramidales (sin relevo talámico) |
| `olf.piriforme.{h}.int` | `piriform` | `PV` | 400 | 800 | 10 | corteza piriforme: interneuronas |

## Hipocampo

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `hip.dg.{h}.granulo` | `hippocampus` | `GRANULO_DG` | 2.400 | 4.800 | 0,6 | giro dentado: separación de patrones |
| `hip.dg.{h}.int` | `hippocampus` | `GABA` | 200 | 400 | 8 | interneuronas del hilio |
| `hip.ca3.{h}.pir` | `hippocampus` | `CA3` | 1.100 | 2.200 | 2 | CA3: red recurrente (completado de patrones) |
| `hip.ca3.{h}.int` | `hippocampus` | `GABA` | 150 | 300 | 8 | interneuronas de CA3 |
| `hip.ca1.{h}.pir` | `hippocampus` | `CA1` | 1.700 | 3.400 | 2 | CA1: comparador y salida |
| `hip.ca1.{h}.int` | `hippocampus` | `GABA` | 200 | 400 | 8 | interneuronas de CA1 |
| `hip.sub.{h}.pir` | `hippocampus` | `SUB` | 650 | 1.300 | 4 | subículo: salida hacia fórnix y corteza |

## Amígdala

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `amg.bla.{h}.pir` | `amygdala` | `PIR_AMG` | 1.200 | 2.400 | 2 | complejo basolateral: aprendizaje emocional |
| `amg.bla.{h}.int` | `amygdala` | `GABA` | 300 | 600 | 8 | interneuronas basolaterales |
| `amg.cel.{h}.GABA` | `amygdala` | `GABA_AMG` | 200 | 400 | 6 | central lateral (puerta de la salida) |
| `amg.cem.{h}.GABA` | `amygdala` | `GABA_CEM` | 200 | 400 | 4 | central medial: salida a hipotálamo y tronco |
| `amg.itc.{h}.GABA` | `amygdala` | `GABA_AMG` | 100 | 200 | 6 | células intercaladas (extinción) |
| `amg.come.{h}.glu` | `amygdala` | `GLU` | 300 | 600 | 5 | núcleos cortical y medial (amígdala olfatoria) |

## Claustro

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `cla.claustro.{h}.pir` | `claustrum` | `GLU` | 320 | 640 | 5 | claustro: proyección cortical difusa |
| `cla.claustro.{h}.int` | `claustrum` | `GABA` | 80 | 160 | 8 | claustro: interneuronas |

## Tálamo

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `tal.lgn.{h}.TC` | `th_lgn` | `TC` | 1.200 | 2.400 | 8 | cuerpo geniculado lateral (relevo visual de primer orden) |
| `tal.mgn.{h}.TC` | `th_mgn` | `TC` | 700 | 1.400 | 8 | cuerpo geniculado medial (relevo auditivo) |
| `tal.vpl.{h}.TC` | `th_vp` | `TC` | 900 | 1.800 | 8 | ventral posterolateral (tacto y propiocepción del cuerpo) |
| `tal.vpm.{h}.TC` | `th_vp` | `TC` | 450 | 900 | 8 | ventral posteromedial (cara) |
| `tal.vpmpc.{h}.TC` | `th_vp` | `TC` | 150 | 300 | 8 | VPM parvocelular / VMpo (gusto, víscera, temperatura) |
| `tal.vl.{h}.TC` | `th_vavl` | `TC` | 1.000 | 2.000 | 8 | ventral lateral (relevo motor: cerebelo -> M1) |
| `tal.va.{h}.TC` | `th_vavl` | `TC` | 700 | 1.400 | 8 | ventral anterior (relevo motor: ganglios basales -> premotora) |
| `tal.md.{h}.TC` | `th_md` | `TC` | 1.100 | 2.200 | 8 | mediodorsal (relevo de orden superior prefrontal) |
| `tal.an.{h}.TC` | `th_anterior` | `TC` | 500 | 1.000 | 8 | núcleos anteriores (circuito de Papez) |
| `tal.lp.{h}.TC` | `th_lp` | `TC` | 600 | 1.200 | 8 | lateral posterior / lateral dorsal (parietal) |
| `tal.pulvinar.{h}.TC` | `th_pulvinar` | `TC` | 1.400 | 2.800 | 8 | pulvinar (orden superior visual y de asociación) |
| `tal.il.{h}.TC` | `th_intralaminar` | `TC` | 500 | 1.000 | 8 | intralaminares (centromediano, parafascicular, CL): activación |
| `tal.lm.{h}.TC` | `th_intralaminar` | `TC` | 300 | 600 | 8 | línea media (reuniens, paraventricular): límbico |
| `tal.trn.{h}.TRN` | `th_reticular` | `TRN` | 1.200 | 2.400 | 10 | núcleo reticular: cada sector inhibe a su núcleo de relevo |

## Ganglios basales, SNc y ATV

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `gb.caudate.{h}.dMSN` | `caudate` | `MSN_D1` | 1.380 | 2.760 | 1 | caudate: espinosas medias de la vía directa (D1) |
| `gb.caudate.{h}.iMSN` | `caudate` | `MSN_D2` | 1.380 | 2.760 | 1 | caudate: espinosas medias de la vía indirecta (D2) |
| `gb.caudate.{h}.FSI` | `caudate` | `FSI` | 150 | 300 | 10 | caudate: interneuronas GABA de disparo rápido |
| `gb.caudate.{h}.ChI` | `caudate` | `CHI` | 90 | 180 | 5 | caudate: interneuronas colinérgicas |
| `gb.putamen.{h}.dMSN` | `putamen` | `MSN_D1` | 1.850 | 3.700 | 1 | putamen: espinosas medias de la vía directa (D1) |
| `gb.putamen.{h}.iMSN` | `putamen` | `MSN_D2` | 1.850 | 3.700 | 1 | putamen: espinosas medias de la vía indirecta (D2) |
| `gb.putamen.{h}.FSI` | `putamen` | `FSI` | 190 | 380 | 10 | putamen: interneuronas GABA de disparo rápido |
| `gb.putamen.{h}.ChI` | `putamen` | `CHI` | 110 | 220 | 5 | putamen: interneuronas colinérgicas |
| `gb.accumbens.{h}.dMSN` | `accumbens` | `MSN_D1` | 730 | 1.460 | 1 | accumbens: espinosas medias de la vía directa (D1) |
| `gb.accumbens.{h}.iMSN` | `accumbens` | `MSN_D2` | 730 | 1.460 | 1 | accumbens: espinosas medias de la vía indirecta (D2) |
| `gb.accumbens.{h}.FSI` | `accumbens` | `FSI` | 90 | 180 | 10 | accumbens: interneuronas GABA de disparo rápido |
| `gb.accumbens.{h}.ChI` | `accumbens` | `CHI` | 50 | 100 | 5 | accumbens: interneuronas colinérgicas |
| `gb.gpe.{h}.GABA` | `gpe` | `GPE` | 500 | 1.000 | 40 | globo pálido externo |
| `gb.gpi.{h}.GABA` | `gpi` | `GPI` | 250 | 500 | 60 | globo pálido interno (salida motora) |
| `gb.snr.{h}.GABA` | `substantia_nigra` | `SNR` | 350 | 700 | 60 | sustancia negra reticulada (salida oculomotora y asociativa) |
| `gb.stn.{h}.glu` | `subthalamic` | `STN` | 250 | 500 | 20 | núcleo subtalámico |
| `gb.snc.{h}.DA` | `substantia_nigra` | `DA` | 250 | 500 | 4 | sustancia negra compacta (A9): vía nigroestriatal |
| `gb.vta.{h}.DA` | `vta` | `DA` | 200 | 400 | 4 | área tegmental ventral (A10): vías mesolímbica y mesocortical |
| `gb.vta.{h}.GABA` | `vta` | `GABA_VTA` | 100 | 200 | 15 | interneuronas GABA del ATV |
| `gb.vp.{h}.GABA` | `basal_forebrain` | `VP` | 250 | 500 | 30 | pálido ventral (salida límbica) |

## Prosencéfalo basal y septum

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `prb.ch4.{h}.ACh` | `basal_forebrain` | `ACH_PB` | 200 | 400 | 4 | núcleo basal de Meynert (Ch4): acetilcolina a neocorteza y amígdala |
| `prb.ch4.{h}.GABA` | `basal_forebrain` | `GABA_T` | 150 | 300 | 15 | neuronas GABA del prosencéfalo basal |
| `prb.septum.{h}.ACh` | `septum` | `ACH_PB` | 120 | 240 | 4 | septum medial / banda diagonal (Ch1-Ch3): acetilcolina al hipocampo |
| `prb.septum.{h}.GABA` | `septum` | `GABA_T` | 120 | 240 | 15 | septum medial GABA: marcapasos del ritmo theta |
| `prb.septum.{h}.lateral` | `septum` | `GABA` | 200 | 400 | 8 | septum lateral: relevo hipocampo -> hipotálamo |
| `prb.bnst.{h}.GABA` | `basal_forebrain` | `GABA` | 200 | 400 | 8 | núcleo del lecho de la estría terminal |

## Habénula

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `epi.habenula.{h}.lateral` | `habenula` | `GLU_T` | 120 | 240 | 10 | habénula lateral: señal de «peor de lo esperado» |
| `epi.habenula.{h}.medial` | `habenula` | `GLU_T` | 80 | 160 | 10 | habénula medial |

## Hipotálamo

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `hpt.scn.{h}.GABA` | `hypothalamus` | `SCN` | 80 | 160 | 6 | núcleo supraquiasmático (reloj circadiano) |
| `hpt.vlpo.{h}.GABA` | `hypothalamus` | `VLPO` | 80 | 160 | 4 | preóptico ventrolateral (interruptor del sueño) |
| `hpt.mnpo.{h}.glu` | `hypothalamus` | `GLU` | 80 | 160 | 5 | preóptico mediano: integrador osmótico y térmico |
| `hpt.mpo.{h}.GABA` | `hypothalamus` | `GABA` | 60 | 120 | 15 | preóptico medial: neuronas sensibles al calor (tónicas a 37 °C: frenan la termogénesis) |
| `hpt.mpo.{h}.glu` | `hypothalamus` | `GLU` | 40 | 80 | 3 | preóptico medial: neuronas sensibles al calor que ordenan perder calor (sudoración) |
| `hpt.mpo.{h}.social` | `hypothalamus` | `SOCIAL` | 40 | 80 | 3 | preóptico medial: neuronas de la necesidad social (tónicas en soledad) |
| `hpt.mpo.{h}.compania` | `hypothalamus` | `GABA_SOC` | 40 | 80 | 2 | preóptico medial: neuronas de la compañía (las enciende el contacto; frenan la necesidad social) |
| `hpt.pvn.{h}.preauto` | `hypothalamus` | `GLU` | 80 | 160 | 5 | paraventricular: neuronas preautonómicas |
| `hpt.arc.{h}.AgRP` | `hypothalamus` | `AGRP` | 80 | 160 | 3 | arcuato: AgRP/NPY (hambre) |
| `hpt.arc.{h}.POMC` | `hypothalamus` | `GLU` | 80 | 160 | 5 | arcuato: POMC (saciedad; beta-endorfina) |
| `hpt.vmh.{h}.glu` | `hypothalamus` | `GLU` | 150 | 300 | 5 | ventromedial (saciedad, conducta defensiva) |
| `hpt.dmh.{h}.glu` | `hypothalamus` | `GLU` | 120 | 240 | 5 | dorsomedial (estrés, termogénesis, ritmo) |
| `hpt.lh.{h}.ORX` | `hypothalamus` | `ORX` | 100 | 200 | 3 | hipotálamo lateral: orexina |
| `hpt.lh.{h}.MCH` | `hypothalamus` | `GABA` | 80 | 160 | 8 | hipotálamo lateral: MCH (promueve el sueño) |
| `hpt.lh.{h}.glu` | `hypothalamus` | `GLU` | 200 | 400 | 5 | hipotálamo lateral: neuronas glutamatérgicas (recompensa, alimentación) |
| `hpt.tmn.{h}.HIS` | `hypothalamus` | `HIS` | 100 | 200 | 3 | tuberomamilar: histamina |
| `hpt.mamilar.{h}.glu` | `mammillary` | `GLU` | 300 | 600 | 5 | cuerpos mamilares (circuito de Papez) |

## Mesencéfalo

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `mes.rmtg.{h}.GABA` | `vta` | `GABA_VTA` | 80 | 160 | 15 | núcleo tegmental rostromedial: freno GABA de la dopamina |
| `mes.ipn.M.GABA` | `midbrain` | `GABA` | 80 | 80 | 8 | núcleo interpeduncular |
| `mes.cs.{h}.superficial` | `superior_colliculus` | `GLU` | 500 | 1.000 | 5 | colículo superior, capas superficiales (mapa retinotópico) |
| `mes.cs.{h}.profundo` | `superior_colliculus` | `GLU_R` | 500 | 1.000 | 6 | colículo superior, capas profundas (mapa motor de sacadas y orientación) |
| `mes.ci.{h}.glu` | `inferior_colliculus` | `GLU` | 700 | 1.400 | 5 | colículo inferior (relevo auditivo obligado) |
| `mes.pag.{h}.glu` | `midbrain` | `GLU` | 300 | 600 | 5 | sustancia gris periacueductal: defensa y analgesia |
| `mes.pag.{h}.GABA` | `midbrain` | `GABA_VTA` | 100 | 200 | 15 | interneuronas GABA de la gris periacueductal (sensibles a opioides) |
| `mes.rojo.{h}.magno` | `red_nucleus` | `GLU_R` | 80 | 160 | 6 | núcleo rojo magnocelular (tracto rubroespinal) |
| `mes.rojo.{h}.parvo` | `red_nucleus` | `GLU` | 220 | 440 | 5 | núcleo rojo parvocelular (vía rubro-olivar) |
| `mes.ppn.{h}.ACh` | `ppn` | `ACH_TR` | 160 | 320 | 4 | pedunculopontino / laterodorsal (Ch5-Ch6): acetilcolina al tálamo |
| `mes.ppn.{h}.glu` | `ppn` | `GLU` | 120 | 240 | 5 | pedunculopontino: neuronas glutamatérgicas |
| `mes.frm.{h}.glu` | `midbrain` | `GLU_R` | 400 | 800 | 6 | formación reticular mesencefálica (sistema activador ascendente, mirada vertical) |
| `mes.pretecto.{h}.glu` | `midbrain` | `GLU` | 120 | 240 | 5 | área pretectal (reflejo fotomotor) |
| `mes.rafe_dorsal.M.5HT` | `raphe` | `SER` | 240 | 240 | 1,5 | rafe dorsal (B6-B7): serotonina al prosencéfalo |
| `mes.rafe_mediano.M.5HT` | `raphe` | `SER` | 120 | 120 | 1,5 | rafe mediano (B8): serotonina al hipocampo y septum |
| `mes.rojo.{h}.zonas` | `red_nucleus` | `GLU_Z` | 600 | 1.200 | 3 | núcleo rojo magnocelular, parte somatotópica: una columna por músculo (rubroespinal) |

## Protuberancia

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `pon.np.{h}.motor` | `pons` | `GLU` | 1.500 | 3.000 | 5 | núcleos pontinos, zona sensoriomotora (corteza -> cerebelo contralateral) |
| `pon.np.{h}.asoc` | `pons` | `GLU` | 1.900 | 3.800 | 5 | núcleos pontinos, zona asociativa (prefrontal y parietal) |
| `pon.np.{h}.visaud` | `pons` | `GLU` | 700 | 1.400 | 5 | núcleos pontinos, zona visual-auditiva |
| `pon.lc.{h}.NA` | `locus_coeruleus` | `NA` | 100 | 200 | 2 | locus coeruleus (A6): noradrenalina difusa |
| `pon.pb.{h}.glu` | `pons` | `GLU` | 250 | 500 | 5 | núcleo parabraquial: relevo visceral, gustativo, del dolor y térmico |
| `pon.frp.{h}.glu` | `pons` | `GLU_R` | 400 | 800 | 6 | formación reticular pontina (sobresalto, tono extensor, micción) |
| `pon.frpp.{h}.exc` | `pons` | `GLU_R` | 120 | 240 | 2 | formación reticular pontina paramediana: neuronas excitadoras de ráfaga (mirada horizontal hacia ese lado) |
| `pon.frpp.{h}.inh` | `pons` | `GABA` | 60 | 120 | 3 | formación reticular pontina paramediana: neuronas inhibidoras de ráfaga (frenan a los antagonistas y al centro del otro lado) |
| `pon.omnipausa.M.GABA` | `pons` | `GABA_T` | 60 | 60 | 15 | neuronas omnipausa (rafe interpósito): frenan tónicamente a las de ráfaga y callan durante la sacada |
| `pon.trigemino.{h}.principal` | `pons` | `GLU` | 300 | 600 | 5 | núcleo sensitivo principal del trigémino |
| `pon.coclear.{h}.glu` | `pons` | `GLU` | 400 | 800 | 5 | núcleos cocleares |
| `pon.oliva_sup.{h}.glu` | `pons` | `GLU` | 200 | 400 | 5 | complejo olivar superior (localización del sonido) |
| `pon.vestibular.{h}.glu` | `pons` | `GLU` | 400 | 800 | 5 | núcleos vestibulares |

## Bulbo raquídeo

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `bul.nts.{h}.gustativo` | `medulla` | `GLU` | 150 | 300 | 5 | núcleo del tracto solitario, porción gustativa |
| `bul.nts.{h}.visceral` | `medulla` | `GLU` | 250 | 500 | 5 | núcleo del tracto solitario, porción visceral |
| `bul.gracil.{h}.glu` | `medulla` | `GLU` | 200 | 400 | 5 | núcleo grácil (tacto de la mitad inferior del cuerpo) |
| `bul.cuneiforme.{h}.glu` | `medulla` | `GLU` | 250 | 500 | 5 | núcleo cuneiforme (tacto de la mitad superior del cuerpo) |
| `bul.trigemino.{h}.espinal` | `medulla` | `GLU` | 250 | 500 | 5 | núcleo espinal del trigémino (dolor y temperatura de la cara) |
| `bul.oliva.{h}.IO` | `inferior_olive` | `IO` | 500 | 1.000 | 1 | oliva inferior: fibras trepadoras al cerebelo contralateral |
| `bul.lrn.{h}.glu` | `medulla` | `GLU` | 250 | 500 | 5 | núcleo reticular lateral (fibras musgosas) |
| `bul.frb.{h}.glu` | `medulla` | `GLU_R` | 400 | 800 | 6 | formación reticular bulbar (gigantocelular): tono, patrones orofaciales |
| `bul.rvlm.{h}.glu` | `medulla` | `GLU_T` | 80 | 160 | 10 | bulbo rostral ventrolateral (premotor simpático) |
| `bul.cvlm.{h}.GABA` | `medulla` | `GABA` | 60 | 120 | 8 | bulbo caudal ventrolateral (rama inhibidora del barorreflejo) |
| `bul.prebotzinger.{h}.ritmo` | `medulla` | `RITMO` | 80 | 160 | 6 | complejo pre-Bötzinger (ritmo respiratorio) |
| `bul.rafe_magno.M.5HT` | `raphe` | `SER` | 160 | 160 | 1,5 | rafe magno / caudal (B1-B3): serotonina descendente |
| `bul.rafe_palido.{h}.glu` | `raphe` | `GLU_T` | 80 | 160 | 5 | rafe pálido / bulbo rostral medial: premotor simpático de la termogénesis y la vasoconstricción cutánea |
| `bul.deglucion.{h}.glu` | `medulla` | `GLU_R` | 100 | 200 | 0,1 | generador del patrón de la deglución (columna lateral de la formación reticular, junto al tracto solitario) |
| `bul.deglucion.{h}.inh` | `medulla` | `GABA` | 40 | 80 | 3 | interneuronas inhibidoras del generador de la deglución: terminan la ráfaga y detienen la respiración al tragar |
| `bul.oliva.{h}.zonas` | `inferior_olive` | `IO` | 400 | 800 | 1 | oliva inferior, parte de los miembros: una microzona por músculo |

## Médula espinal (interneuronas)

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `med.asta.{h}.flexora` | `medula_espinal` | `GLU_S` | 400 | 800 | 0,2 | interneuronas excitadoras del asta de la médula: reflejo flexor de retirada (somatotopía pie -> mano) |
| `med.asta.{h}.inhibidora` | `medula_espinal` | `GABA` | 200 | 400 | 3 | interneuronas inhibidoras del asta de la médula: inhibición recíproca de los extensores del miembro que se retira |
| `med.premotora.{h}.glu` | `medula_espinal` | `GLU` | 1.000 | 2.000 | 1,5 | interneuronas premotoras de la médula: un grupo por músculo (flexores y después extensores) |
| `med.ia.{h}.GABA` | `medula_espinal` | `GABA` | 600 | 1.200 | 3 | interneuronas inhibidoras Ia: inhibición recíproca del antagonista |

## Cerebelo

| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |
|---|---|---|---:|---:|---:|---|
| `cbl.ant.{h}.purkinje` | `cb_anterior` | `PURK` | 320 | 640 | 40 | lóbulo anterior (I-V), hemisferio: somatomotor: células de Purkinje |
| `cbl.ant.{h}.golgi` | `cb_anterior` | `GOLGI` | 320 | 640 | 6 | lóbulo anterior (I-V), hemisferio: somatomotor: células de Golgi |
| `cbl.ant.{h}.mli` | `cb_anterior` | `MLI` | 640 | 1.280 | 12 | lóbulo anterior (I-V), hemisferio: somatomotor: interneuronas de la capa molecular |
| `cbl.VI.{h}.purkinje` | `cb_posterior` | `PURK` | 320 | 640 | 40 | lóbulo VI: células de Purkinje |
| `cbl.VI.{h}.golgi` | `cb_posterior` | `GOLGI` | 320 | 640 | 6 | lóbulo VI: células de Golgi |
| `cbl.VI.{h}.mli` | `cb_posterior` | `MLI` | 640 | 1.280 | 12 | lóbulo VI: interneuronas de la capa molecular |
| `cbl.crusI.{h}.purkinje` | `cb_posterior` | `PURK` | 608 | 1.216 | 40 | Crus I: redes frontoparietal y por defecto: células de Purkinje |
| `cbl.crusI.{h}.golgi` | `cb_posterior` | `GOLGI` | 608 | 1.216 | 6 | Crus I: redes frontoparietal y por defecto: células de Golgi |
| `cbl.crusI.{h}.mli` | `cb_posterior` | `MLI` | 1.216 | 2.432 | 12 | Crus I: redes frontoparietal y por defecto: interneuronas de la capa molecular |
| `cbl.crusII.{h}.purkinje` | `cb_posterior` | `PURK` | 544 | 1.088 | 40 | Crus II: redes frontoparietal y por defecto: células de Purkinje |
| `cbl.crusII.{h}.golgi` | `cb_posterior` | `GOLGI` | 544 | 1.088 | 6 | Crus II: redes frontoparietal y por defecto: células de Golgi |
| `cbl.crusII.{h}.mli` | `cb_posterior` | `MLI` | 1.088 | 2.176 | 12 | Crus II: redes frontoparietal y por defecto: interneuronas de la capa molecular |
| `cbl.VIIB.{h}.purkinje` | `cb_posterior` | `PURK` | 224 | 448 | 40 | lóbulo VIIB: células de Purkinje |
| `cbl.VIIB.{h}.golgi` | `cb_posterior` | `GOLGI` | 224 | 448 | 6 | lóbulo VIIB: células de Golgi |
| `cbl.VIIB.{h}.mli` | `cb_posterior` | `MLI` | 448 | 896 | 12 | lóbulo VIIB: interneuronas de la capa molecular |
| `cbl.VIII.{h}.purkinje` | `cb_posterior` | `PURK` | 288 | 576 | 40 | lóbulo VIII: segunda representación somatomotora: células de Purkinje |
| `cbl.VIII.{h}.golgi` | `cb_posterior` | `GOLGI` | 288 | 576 | 6 | lóbulo VIII: segunda representación somatomotora: células de Golgi |
| `cbl.VIII.{h}.mli` | `cb_posterior` | `MLI` | 576 | 1.152 | 12 | lóbulo VIII: segunda representación somatomotora: interneuronas de la capa molecular |
| `cbl.IX.{h}.purkinje` | `cb_posterior` | `PURK` | 192 | 384 | 40 | lóbulo IX (amígdala cerebelosa): células de Purkinje |
| `cbl.IX.{h}.golgi` | `cb_posterior` | `GOLGI` | 192 | 384 | 6 | lóbulo IX (amígdala cerebelosa): células de Golgi |
| `cbl.IX.{h}.mli` | `cb_posterior` | `MLI` | 384 | 768 | 12 | lóbulo IX (amígdala cerebelosa): interneuronas de la capa molecular |
| `cbl.verm_ant.{h}.purkinje` | `cb_vermis` | `PURK` | 256 | 512 | 40 | vermis anterior: postura y marcha: células de Purkinje |
| `cbl.verm_ant.{h}.golgi` | `cb_vermis` | `GOLGI` | 256 | 512 | 6 | vermis anterior: postura y marcha: células de Golgi |
| `cbl.verm_ant.{h}.mli` | `cb_vermis` | `MLI` | 512 | 1.024 | 12 | vermis anterior: postura y marcha: interneuronas de la capa molecular |
| `cbl.verm_post.{h}.purkinje` | `cb_vermis` | `PURK` | 320 | 640 | 40 | vermis posterior: oculomotor y límbico: células de Purkinje |
| `cbl.verm_post.{h}.golgi` | `cb_vermis` | `GOLGI` | 320 | 640 | 6 | vermis posterior: oculomotor y límbico: células de Golgi |
| `cbl.verm_post.{h}.mli` | `cb_vermis` | `MLI` | 640 | 1.280 | 12 | vermis posterior: oculomotor y límbico: interneuronas de la capa molecular |
| `cbl.X.{h}.purkinje` | `cb_flocculonodular` | `PURK` | 128 | 256 | 40 | lóbulo floculonodular (X): vestibulocerebelo: células de Purkinje |
| `cbl.X.{h}.golgi` | `cb_flocculonodular` | `GOLGI` | 128 | 256 | 6 | lóbulo floculonodular (X): vestibulocerebelo: células de Golgi |
| `cbl.X.{h}.mli` | `cb_flocculonodular` | `MLI` | 256 | 512 | 12 | lóbulo floculonodular (X): vestibulocerebelo: interneuronas de la capa molecular |
| `cbl.dentado.{h}.glu` | `dentate` | `DCN` | 500 | 1.000 | 25 | núcleo dentado: neuronas de proyección |
| `cbl.dentado.{h}.NO` | `dentate` | `DCN_NO` | 100 | 200 | 10 | núcleo dentado: neuronas nucleo-olivares (GABA) |
| `cbl.interpuesto.{h}.glu` | `interposed` | `DCN` | 200 | 400 | 25 | núcleo interpuesto: neuronas de proyección |
| `cbl.interpuesto.{h}.NO` | `interposed` | `DCN_NO` | 50 | 100 | 10 | núcleo interpuesto: neuronas nucleo-olivares (GABA) |
| `cbl.fastigio.{h}.glu` | `fastigial` | `DCN` | 150 | 300 | 25 | núcleo fastigio: neuronas de proyección |
| `cbl.fastigio.{h}.NO` | `fastigial` | `DCN_NO` | 40 | 80 | 10 | núcleo fastigio: neuronas nucleo-olivares (GABA) |
| `cbl.zonas.{h}.purkinje` | `cb_anterior` | `PURK` | 2.000 | 4.000 | 40 | zona intermedia del cerebelo: células de Purkinje de la microzona de cada músculo |
| `cbl.zonas.{h}.nucleo` | `interposed` | `DCN` | 800 | 1.600 | 5 | núcleo interpuesto: la salida de la microzona de cada músculo |
| `cbl.ant.{h}.granulo` | `cb_anterior` | `GRANULO_CB` | 318.336 | 636.672 | 0,3 | lóbulo anterior (I-V), hemisferio: somatomotor: células granulosas |
| `cbl.VI.{h}.granulo` | `cb_posterior` | `GRANULO_CB` | 318.336 | 636.672 | 0,3 | lóbulo VI: células granulosas |
| `cbl.crusI.{h}.granulo` | `cb_posterior` | `GRANULO_CB` | 604.839 | 1.209.678 | 0,3 | Crus I: redes frontoparietal y por defecto: células granulosas |
| `cbl.crusII.{h}.granulo` | `cb_posterior` | `GRANULO_CB` | 541.171 | 1.082.342 | 0,3 | Crus II: redes frontoparietal y por defecto: células granulosas |
| `cbl.VIIB.{h}.granulo` | `cb_posterior` | `GRANULO_CB` | 222.835 | 445.670 | 0,3 | lóbulo VIIB: células granulosas |
| `cbl.VIII.{h}.granulo` | `cb_posterior` | `GRANULO_CB` | 286.502 | 573.004 | 0,3 | lóbulo VIII: segunda representación somatomotora: células granulosas |
| `cbl.IX.{h}.granulo` | `cb_posterior` | `GRANULO_CB` | 191.002 | 382.004 | 0,3 | lóbulo IX (amígdala cerebelosa): células granulosas |
| `cbl.verm_ant.{h}.granulo` | `cb_vermis` | `GRANULO_CB` | 254.669 | 509.338 | 0,3 | vermis anterior: postura y marcha: células granulosas |
| `cbl.verm_post.{h}.granulo` | `cb_vermis` | `GRANULO_CB` | 318.336 | 636.672 | 0,3 | vermis posterior: oculomotor y límbico: células granulosas |
| `cbl.X.{h}.granulo` | `cb_flocculonodular` | `GRANULO_CB` | 127.334 | 254.668 | 0,3 | lóbulo floculonodular (X): vestibulocerebelo: células granulosas |

## Entradas y salidas

Descritas neurona a neurona en `ENTRADAS_Y_SALIDAS.md`.

## Regiones que no existen como malla en el atlas 3D

- `th_intralaminar`: núcleos intralaminares y de la línea media del tálamo (no separados en el atlas).
- `th_reticular`: núcleo reticular del tálamo (no separado en el atlas).
- `habenula`: habénula (epitálamo; descrita en 01-anatomia/04, sin malla propia en el atlas).
- `olfactory_bulb`: bulbo olfatorio (par craneal I en el atlas).
- `piriform`: corteza piriforme / olfatoria primaria.
- `medula_espinal`: interfaz medular (motoneuronas y preganglionares; fuera del encéfalo).
- `retina`: retina (receptores visuales).
- `coclea`: oído interno (cóclea y laberinto vestibular).
- `periferia`: receptores periféricos somáticos y viscerales.
