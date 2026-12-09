# Conexiones permitidas por el genoma

> Documento generado por `python -m cerebro.documentar`. Cifras a escala 1.

El genoma **no contiene ninguna sinapsis**: solo declara qué poblaciones pueden conectarse, con cuántas entradas por neurona destino (`k`), con qué topografía y con qué regla de plasticidad. Las sinapsis las crea la propia red durante el desarrollo (crecimiento dependiente de la actividad y poda).

- Proyecciones permitidas: **8.947**.
- Sinapsis del adulto si todas alcanzan su objetivo: **175.157.701** (21,9 por neurona).

| Regla de plasticidad | Proyecciones | Sinapsis objetivo | % |
|---|---:|---:|---:|
| hebbiana (STDP) | 6.262 | 75.875.559 | 43,3 |
| fija | 1.581 | 55.559.290 | 31,7 |
| inhibitoria homeostática | 760 | 23.633.576 | 13,5 |
| cerebelosa (error de la oliva) | 20 | 19.200.000 | 11 |
| tres factores (dopamina) | 324 | 889.276 | 0,5 |

| Tipo de sinapsis | Proyecciones | Sinapsis objetivo | % |
|---|---:|---:|---:|
| excitadora (AMPA+NMDA) | 7.286 | 129.151.335 | 73,7 |
| inhibidora (GABA-A) | 1.413 | 42.350.986 | 24,2 |
| inhibidora lenta (GABA-B) | 216 | 3.531.380 | 2 |
| excitadora (NMDA) | 12 | 117.600 | 0,1 |
| fibra trepadora | 20 | 6.400 | 0 |

## Quién habla con quién (miles de sinapsis objetivo)

Filas: origen. Columnas: destino. «·» = sin conexión directa.

| Origen \ Destino | Corteza | Olf. | Hipoc. | Amíg. | Claus. | Tálamo | G. bas. | Pros. b. | Habén. | Hipot. | Mesenc. | Protub. | Bulbo | Cereb. | Salidas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Entradas (receptores)** | · | 14 | · | · | · | 69 | · | · | · | 9,8 | 19 | 26 | 39 | 4.248 | 5,8 |
| **Neocorteza** | 101.363 | · | 166 | 106 | 17 | 268 | 866 | 1,2 | 0,7 | 2,2 | 29 | 109 | 6,6 | · | 49 |
| **Sistema olfatorio** | 218 | 170 | · | 13 | · | 6,6 | 5,8 | · | · | · | · | · | · | · | · |
| **Hipocampo** | 97 | · | 327 | 12 | · | 7,4 | 23 | 6,8 | · | 6,6 | · | · | · | · | · |
| **Amígdala** | 295 | · | 10 | 81 | · | 11 | 18 | 7,2 | · | 3,8 | 1,6 | · | 0,5 | · | 0,6 |
| **Claustro** | 264 | · | · | · | 7,4 | · | · | · | · | · | · | · | · | · | · |
| **Tálamo** | 4.352 | · | 14 | 31 | · | 209 | 93 | · | · | · | · | · | · | · | · |
| **Ganglios basales, SNc y ATV** | · | · | · | · | · | 73 | 415 | · | · | · | 11 | · | · | · | · |
| **Prosencéfalo basal y septum** | · | · | 6,6 | · | · | 7,2 | 1,2 | 0,7 | 0,6 | 3,2 | · | · | · | · | 0,6 |
| **Habénula** | · | · | · | · | · | · | 0,8 | · | · | · | 4,8 | · | · | · | · |
| **Hipotálamo** | · | · | · | · | · | 12 | 2 | 3,2 | 1,4 | 15 | 15 | 5,7 | 1,6 | · | 5 |
| **Mesencéfalo** | · | · | · | · | · | 49 | 16 | 3,3 | 0,7 | 1,2 | 26 | 16 | 20 | · | 4,5 |
| **Protuberancia** | · | · | · | 4 | · | 16 | 0,8 | 1,2 | 1 | 2,2 | 22 | 8,6 | 3,6 | 20.210 | 8,3 |
| **Bulbo raquídeo** | · | · | · | 2,8 | · | 21 | · | · | 1,9 | 4,2 | 3,8 | 7,9 | 9,1 | 1.130 | 12 |
| **Cerebelo** | · | · | · | · | · | 34 | · | · | · | · | 5,9 | 25 | 30 | 39.160 | · |

Las neuronas de salida y las moduladoras no tienen fila propia de sinapsis: las primeras proyectan fuera del encéfalo y las segundas actúan por volumen (ver `TABLAS_NEUROQUIMICA.md`).

## Por vía o tracto

El campo `via` de cada proyección es el identificador del tracto en el atlas (`corpus_callosum`, `arcuate`, `fornix`…) o, si no hay malla, su nombre anatómico.

| Vía | Proyecciones | Sinapsis objetivo | Regiones de origen | Regiones de destino |
|---|---:|---:|---|---|
| local | 3.350 | 75.812.088 | a1, acc, accumbens, amygdala, angular, broca… (53) | a1, acc, accumbens, amygdala, angular, broca… (53) |
| fibras paralelas | 60 | 26.240.000 | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis |
| fibras musgosas: pontocerebelosa (pedúnculo cerebeloso medio, cruzada) | 44 | 19.300.729 | pons | cb_anterior, cb_posterior, cb_vermis |
| u | 1.374 | 15.552.235 | a1, acc, angular, broca, dlpfc, dmpfc… (36) | a1, acc, angular, broca, dlpfc, dmpfc… (36) |
| glomérulo cerebeloso | 20 | 12.744.640 | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis |
| thalamic_radiation | 960 | 4.179.603 | a1, acc, angular, broca, dlpfc, dmpfc… (44) | a1, acc, angular, broca, dlpfc, dmpfc… (46) |
| fibras musgosas: espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral) | 10 | 3.732.927 | periferia | cb_anterior, cb_posterior, cb_vermis |
| corpus_callosum | 264 | 2.570.105 | a1, acc, angular, broca, dlpfc, dmpfc… (33) | a1, acc, angular, broca, dlpfc, dmpfc… (33) |
| uncinate | 214 | 1.266.905 | acc, amygdala, entorhinal, frontopolar, fusiform, insula_ant… (14) | acc, amygdala, entorhinal, frontopolar, fusiform, insula_ant… (12) |
| slf2 | 92 | 1.185.174 | angular, dlpfc, fef, smg, spl, v5mt | angular, dlpfc, fef, smg, spl, v5mt |
| fibras musgosas: reticulocerebelosa (pedúnculo cerebeloso inferior) | 6 | 1.115.156 | medulla | cb_anterior, cb_posterior, cb_vermis |
| arcuate | 118 | 1.086.247 | angular, broca, mtg, premotor, smg, wernicke | angular, broca, mtg, premotor, smg, wernicke |
| slf1 | 114 | 949.434 | dmpfc, fef, precuneus, premotor, sma, spl | dmpfc, fef, precuneus, premotor, sma, spl |
| fibras musgosas: vestibulocerebelosa secundaria | 4 | 892.124 | pons | cb_flocculonodular, cb_posterior |
| ilf | 88 | 856.172 | fusiform, itg, temporal_pole, v4 | fusiform, itg, temporal_pole, v4 |
| cingulum | 154 | 854.393 | acc, dmpfc, entorhinal, hippocampus, parahippocampal, pcc… (9) | acc, dmpfc, entorhinal, parahippocampal, pcc, precuneus… (8) |
| corticoestriatal | 260 | 728.736 | acc, angular, dlpfc, dmpfc, entorhinal, fef… (21) | accumbens, caudate, putamen |
| slf3 | 70 | 711.455 | broca, premotor, smg, vlpfc | broca, premotor, smg, vlpfc |
| fibras musgosas: vestibulocerebelosa primaria (cn8) | 4 | 512.344 | coclea | cb_flocculonodular |
| vof | 68 | 497.498 | angular, fusiform, v4, visual_assoc | angular, fusiform, v4, visual_assoc |
| optic_radiation | 10 | 399.302 | th_lgn | v1 |
| mdlf | 66 | 341.119 | angular, spl, stg, temporal_pole | angular, spl, stg, temporal_pole |
| ifof | 88 | 338.164 | broca, fusiform, ofc, v2v3, visual_assoc, vlpfc | broca, fusiform, ofc, v2v3, visual_assoc, vlpfc |
| cápsula extrema / externa | 78 | 280.688 | acc, angular, claustrum, dlpfc, insula_ant, m1… (14) | acc, angular, claustrum, dlpfc, insula_ant, m1… (14) |
| anterior_commissure | 26 | 234.906 | entorhinal, itg, piriform, temporal_pole | entorhinal, itg, piriform, temporal_pole |
| (sin nombre: conexión local o corta) | 235 | 231.662 | accumbens, amygdala, basal_forebrain, gpe, gpi, hippocampus… (21) | accumbens, amygdala, basal_forebrain, caudate, entorhinal, hippocampus… (23) |
| retículo-talámica | 26 | 190.000 | th_reticular | th_anterior, th_intralaminar, th_lgn, th_lp, th_md, th_mgn… (9) |
| fat | 22 | 151.873 | broca, sma | broca, sma |
| piriforme-orbitofrontal | 2 | 139.536 | piriform | ofc |
| corticoestriatal (callosa) | 104 | 127.660 | acc, angular, dlpfc, dmpfc, entorhinal, fef… (21) | accumbens, caudate, putamen |
| vía perforante | 10 | 124.000 | entorhinal | hippocampus |
| corticopontina (internal_capsule) | 56 | 98.760 | a1, acc, angular, broca, dlpfc, dmpfc… (27) | pons |
| colaterales de Schaffer | 6 | 90.800 | hippocampus | hippocampus |
| tálamo-estriatal | 24 | 84.640 | th_intralaminar | accumbens, caudate, putamen |
| tracto olfatorio lateral | 12 | 70.904 | olfactory_bulb | accumbens, amygdala, entorhinal, piriform |
| células estrelladas y en cesta | 20 | 64.000 | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis |
| corticonuclear | 38 | 59.800 | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis | dentate, fastigial, interposed |
| hipocampo-prefrontal | 4 | 51.840 | hippocampus | vmpfc |
| vía indirecta | 10 | 48.200 | caudate, gpe, putamen | gpe, gpi, substantia_nigra, subthalamic |
| fornix | 20 | 44.160 | hippocampus | accumbens, basal_forebrain, hypothalamus, mammillary, septum, th_anterior… (7) |
| colaterales recurrentes | 2 | 44.000 | hippocampus | hippocampus |
| vía temporoamónica | 6 | 42.400 | entorhinal | hippocampus |
| internal_capsule | 74 | 40.800 | acc, angular, broca, dlpfc, dmpfc, entorhinal… (28) | th_intralaminar, th_lp, th_md, th_pulvinar |
| vía directa | 6 | 40.000 | caudate, putamen | gpi, substantia_nigra |
| cst (cruzado en la decusación piramidal) | 10 | 35.200 | m1, premotor, s1, sma, spl | medula_espinal |
| CA1-subículo | 4 | 35.100 | hippocampus | hippocampus |
| asa lenticular | 6 | 31.000 | gpi | th_intralaminar, th_vavl |
| cn2: cruza en el quiasma óptico | 4 | 28.800 | retina | th_lgn |
| cn2: no cruza | 4 | 28.800 | retina | th_lgn |
| comisura del fórnix | 6 | 25.800 | hippocampus | hippocampus |
| sinapsis dendrodendrítica | 4 | 25.600 | olfactory_bulb | olfactory_bulb |
| nigrotalámica | 4 | 24.400 | substantia_nigra | th_md, th_vavl |
| nucleo-olivar (cerebellar_peduncles, cruzada) | 6 | 24.000 | dentate, fastigial, interposed | inferior_olive |
| colaterales musgosas | 16 | 23.600 | medulla, periferia, pons | dentate, fastigial, interposed |
| CA1-entorrinal | 4 | 19.416 | hippocampus | entorhinal |
| tálamo-reticular | 26 | 19.200 | th_anterior, th_intralaminar, th_lgn, th_lp, th_md, th_mgn… (9) | th_reticular |
| palidotalámica ventral | 2 | 17.600 | basal_forebrain | th_md |
| amígdalo-estriatal | 4 | 17.520 | amygdala | accumbens |
| tálamo-amigdalina | 6 | 16.800 | th_lp, th_mgn, th_pulvinar | amygdala |
| dentato-rubro-talámica (cerebellar_peduncles) | 2 | 16.000 | dentate | th_vavl |
| vía directa ventral | 4 | 15.600 | accumbens | basal_forebrain, substantia_nigra |
| cn1 | 4 | 14.400 | olfactory_bulb | olfactory_bulb |
| tálamo-hipocampal | 4 | 14.100 | th_intralaminar | hippocampus |
| corticotectal | 6 | 14.000 | fef, spl, v1 | superior_colliculus |
| tectopulvinar | 2 | 14.000 | superior_colliculus | th_pulvinar |
| brazo del colículo inferior | 2 | 14.000 | inferior_colliculus | th_mgn |
| corticorreticular | 14 | 13.600 | fef, m1, premotor, sma | medulla, pons |
| subtálamo-palidal | 4 | 13.000 | subthalamic | gpe, gpi |
| cn8 | 4 | 12.800 | coclea | pons |
| fastigiorreticular | 8 | 12.800 | fastigial | medulla, pons |
| flip-flop sueño-vigilia | 12 | 12.460 | hypothalamus | hypothalamus, locus_coeruleus, pons, ppn, raphe |
| vía retinotectal | 8 | 12.000 | retina | superior_colliculus |
| floculovestibular | 2 | 12.000 | cb_flocculonodular | pons |
| sistema reticular activador | 12 | 11.100 | midbrain | basal_forebrain, hypothalamus, th_intralaminar |
| amígdalo-talámica | 2 | 11.000 | amygdala | th_md |
| espinorreticular | 10 | 10.900 | periferia | medulla, midbrain |
| subículo-entorrinal | 2 | 10.800 | hippocampus | entorhinal |
| lemnisco medial (cruza en el bulbo) | 4 | 10.800 | medulla | th_vp |
| tracto mamilotalámico | 2 | 10.000 | mammillary | th_anterior |
| vía indirecta ventral | 2 | 10.000 | accumbens | basal_forebrain |
| haz prosencefálico medial | 26 | 9.140 | acc, hypothalamus, ofc, septum, vmpfc | hypothalamus, vta |
| lemnisco lateral (cruza) | 2 | 8.400 | pons | inferior_colliculus |
| lemnisco lateral | 2 | 8.400 | pons | inferior_colliculus |
| estría terminal | 12 | 8.100 | amygdala, basal_forebrain | basal_forebrain, hypothalamus |
| nigrotectal | 2 | 8.000 | substantia_nigra | superior_colliculus |
| freno de la dopamina | 4 | 8.000 | vta | substantia_nigra, vta |
| interpósito-talámica (cerebellar_peduncles) | 2 | 8.000 | interposed | th_vavl |
| fibras musgosas | 4 | 7.800 | hippocampus | hippocampus |
| tálamo-amigdalina (dolor) | 2 | 7.200 | th_intralaminar | amygdala |
| lemnisco trigeminal (cruza) | 2 | 7.200 | pons | th_vp |
| tracto espinotalámico | 6 | 7.200 | periferia | th_vp |
| subtálamo-nigral | 2 | 7.000 | subthalamic | substantia_nigra |
| conducta defensiva | 4 | 7.000 | hypothalamus, midbrain | medulla, midbrain |
| espino-olivar (cruzada) | 6 | 7.000 | periferia | inferior_olive |
| vía hiperdirecta | 14 | 6.788 | acc, broca, dlpfc, fef, m1, premotor… (7) | subthalamic |
| fornix (septohipocampal) | 6 | 6.600 | septum | hippocampus |
| cn5 | 4 | 6.600 | periferia | pons |
| espinoparabraquial | 6 | 6.500 | periferia | pons |
| fibras centrífugas | 2 | 6.400 | piriform | olfactory_bulb |
| tracto solitario | 4 | 6.400 | periferia | medulla |
| fibras trepadoras (cerebellar_peduncles, cruzadas) | 20 | 6.400 | inferior_olive | cb_anterior, cb_flocculonodular, cb_posterior, cb_vermis |
| dentato-talámica (cerebellar_peduncles) | 4 | 6.400 | dentate | th_intralaminar, th_md |
| corticotegmental | 18 | 6.180 | acc, m1, ofc, premotor, vmpfc | locus_coeruleus, midbrain, ppn, raphe |
| estriatonigral | 4 | 6.000 | caudate, putamen | substantia_nigra |
| fascículo cuneiforme | 4 | 6.000 | periferia | medulla |
| tracto tegmental central (rubro-olivar) | 2 | 6.000 | red_nucleus | inferior_olive |
| fascículo retroflexo | 10 | 5.600 | habenula | midbrain, raphe, vta |
| tectopontina | 2 | 5.600 | superior_colliculus | pons |
| colaterales trepadoras | 6 | 5.100 | inferior_olive | dentate, fastigial, interposed |
| tectorreticular (cruzada) | 2 | 4.800 | superior_colliculus | pons |
| fascículo grácil | 4 | 4.800 | periferia | medulla |
| reflejo miotático (arco medular) | 2 | 4.800 | periferia | medula_espinal |
| cst (directo, no cruzado) | 10 | 4.800 | m1, premotor, s1, sma, spl | medula_espinal |
| región locomotora mesencefálica | 4 | 4.800 | ppn | medulla, pons |
| corticorrubral | 12 | 4.700 | dlpfc, m1, premotor, sma | red_nucleus |
| corticocolicular | 2 | 4.200 | a1 | inferior_colliculus |
| parabraquio-amigdalina | 4 | 4.000 | pons | amygdala |
| tracto espinotalámico (medial) | 2 | 4.000 | periferia | th_intralaminar |
| cn5 (tracto espinal) | 2 | 4.000 | periferia | medulla |
| fastigiovestibular | 2 | 4.000 | fastigial | pons |
| fastigio-talámica | 2 | 4.000 | fastigial | th_vavl |
| corticobulbar (bilateral) | 8 | 3.840 | m1 | medulla, pons |
| vía amigdalofugal ventral | 6 | 3.600 | amygdala | basal_forebrain, hypothalamus, midbrain |
| tectotalámica | 2 | 3.600 | superior_colliculus | th_lp |
| trigeminotalámico ventral (cruza) | 2 | 3.600 | medulla | th_vp |
| vestíbulo-talámica | 2 | 3.600 | pons | th_vp |
| amargo -> aversión (abreviada) | 4 | 3.520 | medulla | amygdala, habenula |
| reflejo de sobresalto | 2 | 3.200 | pons | pons |
| vestibuloespinal lateral | 20 | 3.200 | pons | medula_espinal |
| barorreflejo | 6 | 3.072 | medulla | medulla |
| pedunculopontino-nigral | 2 | 3.000 | ppn | substantia_nigra |
| mapa auditivo del espacio | 2 | 3.000 | inferior_colliculus | superior_colliculus |
| bulboespinal | 2 | 2.880 | medulla | medula_espinal |
| estría medular | 8 | 2.800 | acc, hypothalamus, septum, vmpfc | habenula |
| comisura del colículo inferior | 2 | 2.800 | inferior_colliculus | inferior_colliculus |
| dentato-rúbrica (cerebellar_peduncles) | 2 | 2.640 | dentate | red_nucleus |
| pedunculopontino-tegmental | 2 | 2.400 | ppn | vta |
| tracto mamilotegmental | 2 | 2.400 | mammillary | midbrain |
| cn2 -> pretecto | 4 | 2.400 | retina | midbrain |
| cuerpo trapezoide | 2 | 2.400 | pons | pons |
| cuerpo trapezoide (cruza) | 2 | 2.400 | pons | pons |
| espinomesencefálico | 2 | 2.400 | periferia | midbrain |
| tracto tegmental central (ipsilateral) | 2 | 2.400 | medulla | th_vp |
| reflejo emético | 2 | 2.400 | medulla | medulla |
| fascículo uncinado del cerebelo | 2 | 2.400 | fastigial | pons |
| hipotálamo-espinal | 4 | 2.112 | hypothalamus | medula_espinal, medulla |
| tectonigral | 2 | 2.000 | superior_colliculus | substantia_nigra |
| dulce -> recompensa (NTS-parabraquial-hipotálamo lateral, abreviada) | 2 | 2.000 | medulla | hypothalamus |
| corticobulbar visceral | 4 | 2.000 | insula_ant | medulla, pons |
| error visual (deslizamiento retiniano) | 2 | 2.000 | midbrain | inferior_olive |
| tecto-olivar | 2 | 2.000 | superior_colliculus | inferior_olive |
| vestíbulo-olivar | 2 | 2.000 | pons | inferior_olive |
| fastigiotectal | 2 | 2.000 | fastigial | superior_colliculus |
| tracto retinohipotalámico | 4 | 1.920 | retina | hypothalamus |
| eminencia media | 4 | 1.920 | hypothalamus | hypothalamus |
| lámina terminal | 4 | 1.920 | hypothalamus | hypothalamus |
| freno de la termogénesis | 2 | 1.920 | hypothalamus | hypothalamus |
| modulación descendente del dolor | 2 | 1.920 | midbrain | raphe |
| sed -> corteza | 2 | 1.800 | hypothalamus | th_intralaminar |
| trigeminotalámico dorsal (no cruza) | 2 | 1.800 | pons | th_vp |
| dolor -> habénula | 4 | 1.680 | midbrain, pons | habenula |
| patrones orofaciales | 6 | 1.680 | medulla | medulla, pons |
| bulboespinal respiratoria | 4 | 1.600 | medulla | medula_espinal |
| reticuloespinal bulbar | 16 | 1.600 | medulla | medula_espinal |
| reticuloespinal pontino | 16 | 1.600 | pons | medula_espinal |
| rubrobulbar | 2 | 1.500 | red_nucleus | medulla |
| corticobulbar (cara superior: bilateral) | 4 | 1.440 | m1 | pons |
| quimiorreceptores centrales | 2 | 1.280 | hypothalamus | medulla |
| corticobulbar (predominio contralateral) | 2 | 1.280 | m1 | medulla |
| corticobulbar | 6 | 1.280 | m1 | medula_espinal, medulla |
| interpósito-rúbrica (cerebellar_peduncles) | 2 | 1.280 | interposed | red_nucleus |
| uncinate (extinción) | 2 | 1.200 | vmpfc | amygdala |
| umami -> recompensa (abreviada) | 2 | 1.200 | medulla | hypothalamus |
| corticobulbar (cara inferior: solo contralateral) | 2 | 1.200 | m1 | pons |
| tectoespinal (cruzado) | 4 | 1.120 | superior_colliculus | medula_espinal |
| quimiorreflejo | 4 | 1.120 | medulla | medulla |
| reflejo fotomotor (directo y consensual) | 4 | 1.024 | midbrain | midbrain |
| reflejo vestíbulo-ocular | 8 | 1.008 | pons | midbrain, pons |
| paragigantocelular -> locus coeruleus | 2 | 1.000 | medulla | locus_coeruleus |
| dulce -> recompensa (abreviada) | 2 | 960 | medulla | ppn |
| reflejo vago-vagal | 2 | 960 | medulla | medulla |
| rubroespinal (cruzado) | 6 | 960 | red_nucleus | medula_espinal |
| parabraquial -> ATV (señal aversiva; abreviada) | 2 | 800 | pons | vta |
| comisural | 2 | 800 | medulla | medulla |
| SCN-PVN-simpático-pineal (abreviada) | 2 | 768 | hypothalamus | pineal |
| tríada de cerca | 2 | 720 | visual_assoc | midbrain |
| mirada vertical | 4 | 720 | midbrain | midbrain |
| parabraquio-hipotalámica (abreviada) | 2 | 720 | periferia | hypothalamus |
| vestibuloespinal medial | 4 | 720 | pons | medula_espinal |
| mirada horizontal | 2 | 640 | pons | pons |
| deglución | 2 | 640 | medulla | medulla |
| área postrema | 2 | 500 | hypothalamus | medulla |
| reflejo corneal | 2 | 480 | medulla | pons |
| mirada vertical y párpado | 2 | 384 | midbrain | midbrain |
| fascículo longitudinal medial | 2 | 384 | pons | midbrain |
| reflejo corneal (consensual) | 2 | 360 | medulla | pons |
| parabraquio-preóptica (abreviada) | 2 | 360 | periferia | hypothalamus |
| parpadeo / sobresalto | 2 | 360 | pons | pons |
| fase cefálica | 2 | 320 | hypothalamus | medulla |
| haz noradrenérgico ascendente | 2 | 320 | medulla | hypothalamus |
| reflejo mandibular (monosináptico) | 2 | 320 | periferia | pons |
| vocalización | 2 | 320 | midbrain | medulla |
| reflejo salival | 2 | 256 | medulla | pons |
| centro pontino de la micción | 2 | 192 | pons | medula_espinal |
| lagrimeo reflejo | 2 | 96 | medulla | pons |

La lista completa, proyección a proyección, está en `proyecciones.csv`.
