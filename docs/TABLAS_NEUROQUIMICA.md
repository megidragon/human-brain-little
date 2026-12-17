# Tablas neuroquímicas

> Documento generado por `python -m cerebro.documentar` a partir de `cerebro/genoma/quimica.py`. La explicación del modelo está en `NEUROQUIMICA.md`.

## Sustancias de transmisión por volumen

| Clave | Sustancia | Aclaramiento τ (ms) | Núcleos que la liberan | Neuronas liberadoras |
|---|---|---:|---|---:|
| `DA` | dopamina | 300 | `gb.snc.*.DA`, `gb.vta.*.DA` | 900 |
| `5HT` | serotonina | 800 | `mes.rafe_dorsal.M.5HT`, `mes.rafe_mediano.M.5HT`, `bul.rafe_magno.M.5HT` | 520 |
| `NA` | noradrenalina | 600 | `pon.lc.*.NA` | 200 |
| `ACh` | acetilcolina | 150 | `prb.ch4.*.ACh`, `prb.septum.*.ACh`, `mes.ppn.*.ACh`, `gb.caudate.*.ChI`, `gb.putamen.*.ChI`, `gb.accumbens.*.ChI` | 1.460 |
| `HIS` | histamina | 1.500 | `hpt.tmn.*.HIS` | 200 |
| `ORX` | orexina / hipocretina | 3.000 | `hpt.lh.*.ORX` | 200 |
| `OPI` | opioides endógenos | 2.000 | `hpt.arc.*.POMC`, `mes.pag.*.glu` | 760 |
| `OXT` | oxitocina (liberación central) | 4.000 | `sal.endo.*.oxitocina` | 96 |
| `AVP` | vasopresina (liberación central) | 4.000 | `sal.endo.*.vasopresina` | 96 |
| `CRF` | CRH central (estrés) | 3.000 | `amg.cem.*.GABA` | 400 |
| `CORT` | cortisol (bucle hipotálamo-hipófiso-adrenal) | 15.000 | `sal.endo.*.CRH` | 80 |
| `MEL` | melatonina | 10.000 | `sal.endo.M.pineal` | 48 |
| `ADO` | adenosina (presión de sueño) | 20.000 | `ctx.*.L23_IT` | 424.750 |

## Inervación: qué núcleo libera sobre qué regiones

Densidad 1 = inervación máxima. `ipsi`: cada hemisferio inerva su propio lado; `bi`: bilateral.

| Sustancia | Origen | Lateralidad | Regiones (densidad) |
|---|---|---|---|
| `DA` | `gb.snc.*.DA` | ipsi | caudate 1, putamen 1, substantia_nigra 0,5, gpe 0,3, gpi 0,2, subthalamic 0,2 |
| `DA` | `gb.vta.*.DA` | ipsi | accumbens 1, amygdala 0,5, vta 0,5, acc 0,5, ofc 0,4, vmpfc 0,4, dlpfc 0,35, hippocampus 0,3, septum 0,3, basal_forebrain 0,3, dmpfc 0,3, vlpfc 0,3, insula_ant 0,3, entorhinal 0,3, frontopolar 0,25, habenula 0,2, broca 0,2, temporal_pole 0,2, piriform 0,2, olfactory_bulb 0,2, premotor 0,15, sma 0,15, m1 0,15, fef 0,15 |
| `5HT` | `mes.rafe_dorsal.M.5HT` | bi | amygdala 0,8, raphe 0,8, ESTRIADO 0,7, CORTEZA 0,6, HIPOTALAMO 0,6, substantia_nigra 0,6, vta 0,6, TALAMO 0,5, basal_forebrain 0,5, habenula 0,5, locus_coeruleus 0,5, ppn 0,5, PALIDO 0,4, olfactory_bulb 0,4, claustrum 0,4, superior_colliculus 0,4, midbrain 0,4 |
| `5HT` | `mes.rafe_mediano.M.5HT` | bi | hippocampus 1, septum 0,8, entorhinal 0,5, HIPOTALAMO 0,3, habenula 0,3 |
| `5HT` | `bul.rafe_magno.M.5HT` | bi | medulla 0,8, medula_espinal 0,8, periferia 0,6, pons 0,5, inferior_olive 0,4, CEREBELO 0,2 |
| `NA` | `pon.lc.*.NA` | bi | CORTEZA 0,8, hippocampus 0,8, TALAMO 0,7, raphe 0,7, amygdala 0,6, olfactory_bulb 0,6, locus_coeruleus 0,6, HIPOTALAMO 0,5, CEREBELO 0,5, midbrain 0,5, pons 0,5, medulla 0,5, medula_espinal 0,5, basal_forebrain 0,5, septum 0,5, claustrum 0,5, periferia 0,4, superior_colliculus 0,4, inferior_colliculus 0,4, vta 0,4, ppn 0,4, habenula 0,3, ESTRIADO 0,1 |
| `ACh` | `prb.ch4.*.ACh` | ipsi | CORTEZA 1, amygdala 0,8, claustrum 0,5, olfactory_bulb 0,5 |
| `ACh` | `prb.septum.*.ACh` | ipsi | hippocampus 1 |
| `ACh` | `mes.ppn.*.ACh` | bi | TALAMO 1, substantia_nigra 0,5, vta 0,5, pons 0,5, superior_colliculus 0,4, midbrain 0,4, ppn 0,4, medulla 0,3, basal_forebrain 0,3, subthalamic 0,3 |
| `ACh` | `gb.caudate.*.ChI` | ipsi | caudate 1 |
| `ACh` | `gb.putamen.*.ChI` | ipsi | putamen 1 |
| `ACh` | `gb.accumbens.*.ChI` | ipsi | accumbens 1 |
| `HIS` | `hpt.tmn.*.HIS` | bi | HIPOTALAMO 0,8, TALAMO 0,7, CORTEZA 0,6, basal_forebrain 0,6, hippocampus 0,5, amygdala 0,5, locus_coeruleus 0,5, raphe 0,5, ppn 0,5, ESTRIADO 0,4, midbrain 0,3, pons 0,3 |
| `ORX` | `hpt.lh.*.ORX` | bi | locus_coeruleus 1, HIPOTALAMO 1, raphe 0,8, vta 0,8, basal_forebrain 0,8, ppn 0,8, th_intralaminar 0,5, septum 0,4, CORTEZA 0,3 |
| `OPI` | `hpt.arc.*.POMC` | ipsi | midbrain 0,8, vta 0,8, HIPOTALAMO 0,6, accumbens 0,5, locus_coeruleus 0,5, amygdala 0,4, TALAMO 0,3 |
| `OPI` | `mes.pag.*.glu` | bi | medula_espinal 0,8, periferia 0,8, medulla 0,6, raphe 0,5 |
| `OXT` | `sal.endo.*.oxitocina` | ipsi | amygdala 0,8, septum 0,6, accumbens 0,6, HIPOTALAMO 0,5, vta 0,5, basal_forebrain 0,4, medulla 0,3 |
| `AVP` | `sal.endo.*.vasopresina` | ipsi | amygdala 0,8, septum 0,7, HIPOTALAMO 0,5, basal_forebrain 0,4 |
| `CRF` | `amg.cem.*.GABA` | ipsi | locus_coeruleus 1, raphe 0,5, basal_forebrain 0,5, HIPOTALAMO 0,4 |
| `CORT` | `sal.endo.*.CRH` | bi | TODO 1 |
| `MEL` | `sal.endo.M.pineal` | bi | HIPOTALAMO 1, TALAMO 0,3 |
| `ADO` | `ctx.*.L23_IT` | bi | TODO 1 |

Grupos de regiones: **CORTEZA** = v1, v2v3, v4, v5mt, visual_assoc, fusiform, itg, a1, stg, wernicke, mtg, temporal_pole, s1, operculum, spl, precuneus, smg, angular, m1, premotor, sma, fef, broca, dlpfc, dmpfc, vlpfc, frontopolar, ofc, vmpfc, acc, pcc, retrosplenial, parahippocampal, entorhinal, insula_ant, insula_post, piriform; **TALAMO** = th_anterior, th_md, th_vavl, th_vp, th_lp, th_pulvinar, th_lgn, th_mgn, th_intralaminar, th_reticular; **ESTRIADO** = caudate, putamen, accumbens; **PALIDO** = gpe, gpi, subthalamic; **HIPOTALAMO** = hypothalamus, mammillary, pineal; **CEREBELO** = cb_anterior, cb_posterior, cb_vermis, cb_flocculonodular, dentate, interposed, fastigial; **TODO** = todas las regiones.

## Receptores

`K`: concentración de semiactivación (1 = nivel tónico). `I`: corriente sobre la neurona a activación completa (unidades de Izhikevich; + excita, − inhibe). `gan`: cambio de la ganancia sináptica.

| Receptor | Sustancia | K | I | gan | Activación tónica | Descripción |
|---|---|---:|---:|---:|---:|---|
| `D1` | `DA` | 2 | +3,0 | +0,25 | 0,33 | D1-like (Gs): baja afinidad, responde a ráfagas |
| `D2` | `DA` | 0,3 | −3,0 | −0,15 | 0,77 | D2-like (Gi): alta afinidad, sensible a las pausas |
| `5HT1A` | `5HT` | 0,8 | −2,5 | 0 | 0,56 | 5-HT1A (Gi): inhibidor; autorreceptor del rafe |
| `5HT2A` | `5HT` | 1,5 | +2,0 | +0,10 | 0,4 | 5-HT2A (Gq): excitador |
| `5HT3` | `5HT` | 1,5 | +2,0 | 0 | 0,4 | 5-HT3 (ionotrópico): excita interneuronas |
| `A1` | `NA` | 1,5 | +2,0 | 0 | 0,4 | alfa-1 (Gq): excitador |
| `A2` | `NA` | 0,5 | −2,5 | 0 | 0,67 | alfa-2 (Gi): inhibidor; autorreceptor del locus coeruleus |
| `B` | `NA` | 1,5 | +0,8 | +0,30 | 0,4 | beta (Gs): aumenta la ganancia |
| `M1` | `ACh` | 1,5 | +2,0 | +0,20 | 0,4 | muscarínico M1 (Gq): excitador |
| `M2` | `ACh` | 0,8 | −2,0 | 0 | 0,56 | muscarínico M2/M4 (Gi): inhibidor |
| `N` | `ACh` | 1,5 | +1,5 | 0 | 0,4 | nicotínico (ionotrópico): excitador |
| `H1` | `HIS` | 1,2 | +2,0 | 0 | 0,45 | H1 (Gq): excitador, vigilia |
| `H3` | `HIS` | 0,6 | −1,5 | 0 | 0,62 | H3 (Gi): autorreceptor |
| `OX` | `ORX` | 1 | +4,0 | 0 | 0,5 | OX1/OX2: excita los núcleos de la vigilia |
| `MOR` | `OPI` | 1 | −3,0 | 0 | 0,5 | opioide mu (Gi): inhibidor |
| `OXTR` | `OXT` | 1,2 | +2,5 | 0 | 0,45 | receptor de oxitocina |
| `V1A` | `AVP` | 1,2 | +2,0 | 0 | 0,45 | receptor V1a de vasopresina |
| `CRF1` | `CRF` | 1,2 | +3,0 | 0 | 0,45 | receptor CRF1: activación por estrés |
| `GR` | `CORT` | 1,5 | −2,5 | 0 | 0,4 | receptor de glucocorticoides: retroalimentación negativa |
| `MT` | `MEL` | 1,2 | −2,0 | 0 | 0,45 | receptores MT1/MT2 de melatonina |
| `AD1` | `ADO` | 1,5 | −2,5 | 0 | 0,4 | adenosina A1 (Gi): inhibidor |
| `AD2A` | `ADO` | 1,5 | +2,0 | 0 | 0,4 | adenosina A2A (Gs): excitador |

(Activación tónica para una región con densidad de inervación 1.)

## Perfil de receptores de cada clase celular

| Clase | Tipos celulares | Receptores (densidad relativa) |
|---|---|---|
| `pir` | `PIR_IT`, `ESTRELLADA`, `PIR_CT` | D1 0,5, 5HT1A 0,5, 5HT2A 0,4, A1 0,5, B 0,5, M1 1, H1 0,5, AD1 0,6, GR 0,2 |
| `pir_et` | `PIR_ET`, `PIR_ET_R` | D1 0,5, 5HT1A 0,3, 5HT2A 0,8, A1 0,6, B 0,4, M1 1, H1 0,5, AD1 0,6 |
| `pv` | `PV` | D1 0,3, 5HT2A 0,2, A1 0,4, M1 0,3, N 0,2, H1 0,3 |
| `sst` | `SST` | M1 0,6, N 0,4, A1 0,4, 5HT2A 0,2 |
| `vip` | `VIP` | N 1, 5HT3 1, M1 0,5, A1 0,5 |
| `lamp5` | `LAMP5` | N 0,8, 5HT3 0,8 |
| `tc` | `TC` | M1 0,8, N 0,6, A1 1, B 0,5, H1 1, 5HT2A 0,2, OX 0,3, AD1 0,5 |
| `trn` | `TRN` | M2 1, A1 0,8, 5HT2A 0,5, H1 0,3 |
| `msn_d1` | `MSN_D1` | D1 1, M2 0,6, AD1 0,3, MOR 0,4 |
| `msn_d2` | `MSN_D2` | D2 1, AD2A 0,8, M1 0,5 |
| `fsi` | `FSI` | D1 0,5, N 0,5 |
| `chi` | `CHI` | D2 0,8, M2 0,5 |
| `gpe` | `GPE`, `VP` | D2 0,3, 5HT1A 0,2 |
| `gpi` | `GPI`, `SNR` | D1 0,2, 5HT1A 0,2 |
| `stn` | `STN` | D1 0,3, 5HT2A 0,2, M1 0,3 |
| `da` | `DA` | D2 0,8, N 0,8, OX 0,8, A1 0,4, 5HT2A 0,2, OXTR 0,5 |
| `gaba_vta` | `GABA_VTA` | MOR 1, N 0,4 |
| `5ht` | `SER` | 5HT1A 1, A1 1, OX 0,8, H1 0,5, CRF1 0,4 |
| `na` | `NA` | A2 1, OX 1, 5HT1A 0,4, MOR 0,6, H1 0,4, CRF1 1, AD1 1,2 |
| `ach_bf` | `ACH_PB` | AD1 2, OX 0,8, H1 0,6, A1 0,6, 5HT1A 0,5, CRF1 0,4 |
| `ach_ppn` | `ACH_TR` | M2 0,8, A2 0,6, 5HT1A 0,8, OX 0,6, H1 0,4, AD1 1,6 |
| `his` | `HIS` | OX 1, H3 0,8, AD1 0,8 |
| `orx` | `ORX` | A2 0,5, 5HT1A 0,6, AD1 1,2 |
| `pept` | `PEPT` | — |
| `vlpo` | `VLPO` | A2 1, 5HT1A 0,6, M2 0,5, AD2A 2 |
| `agrp` | `AGRP` | MOR 0,3 |
| `social` | `SOCIAL` | MOR 1, A1 0,3 |
| `compania` | `GABA_SOC` | OXTR 1, A1 0,2 |
| `scn` | `SCN` | MT 1, 5HT1A 0,3 |
| `glu` | `GLU`, `GLU_T`, `GLU_R`, `RITMO`, `GLU_S`, `GLU_Z` | A1 0,3, 5HT1A 0,3, M1 0,3 |
| `gaba` | `GABA`, `GABA_T`, `GRANULO_OB`, `GOLGI`, `MLI`, `DCN_NO` | A1 0,2 |
| `amg_pir` | `PIR_AMG` | D1 0,6, B 1, M1 0,8, 5HT2A 0,5, 5HT1A 0,4, GR 0,3 |
| `amg_gaba` | `GABA_AMG` | D1 0,5, OXTR 1, MOR 0,8 |
| `cem` | `GABA_CEM` | V1A 1, MOR 0,3 |
| `hip` | `GRANULO_DG`, `CA3`, `CA1`, `SUB` | D1 0,4, 5HT1A 0,8, A1 0,4, B 0,6, M1 1,2, H1 0,3, AD1 0,6, GR 0,6 |
| `mitral` | `MITRAL` | B 0,5, M1 0,3, D2 0,3 |
| `purk` | `PURK` | B 0,4, 5HT1A 0,2 |
| `dcn` | `DCN` | 5HT2A 0,3, B 0,3 |
| `io` | `IO` | 5HT2A 0,3 |
| `granulo` | `GRANULO_CB` | — |
| `moto` | `MOTO`, `MOTO_S` | A1 0,8, 5HT2A 1 |
| `pregang` | `PREGANG` | A2 0,5 |
| `neuroend` | `NEUROEND` | — |
| `crh` | `CRH` | GR 1, A1 0,8, 5HT2A 0,4, CRF1 0,3 |
| `mag` | `MAGNO` | A1 0,5, MOR 0,5 |

## Modulación presináptica

| Vía (origen) | Receptor | Coeficiente |
|---|---|---:|
| `ent.dolor.*` | `MOR` | −0,70 |
| `ent.dolor.*` | `5HT1A` | −0,30 |
| `ent.dolor.*` | `A2` | −0,30 |

Ganancia de la vía = 1 + Σ coeficiente × cambio relativo de la activación del receptor en el compartimento del terminal, acotada a [0,1; 2].

## Fármacos

`c.farmaco(nombre, dosis)`; dosis 1 = efecto de la tabla. `recaptación ×n`: el aclaramiento es n veces más lento; `liberación ×n`; `agonista +n`: ocupación añadida en unidades de K; `antagonista ×n`: factor competitivo sobre K.

| Fármaco | Mecanismo | Parámetros |
|---|---|---|
| `cocaina` | bloqueo de la recaptación de dopamina, noradrenalina y serotonina | recaptación DA ×3; recaptación NA ×2,5; recaptación 5HT ×2 |
| `anfetamina` | liberación de catecolaminas y bloqueo de su recaptación | recaptación DA ×2; liberación DA ×2,5; liberación NA ×2 |
| `isrs` | inhibidor selectivo de la recaptación de serotonina | recaptación 5HT ×3 |
| `levodopa` | precursor de la dopamina: aumenta su síntesis | liberación DA ×2 |
| `reserpina` | vacía las vesículas de monoaminas | liberación DA ×0,15; liberación NA ×0,15; liberación 5HT ×0,15 |
| `haloperidol` | antagonista D2 (antipsicótico típico) | antagonista D2 ×4 |
| `agonista_d2` | agonista D2 (tipo pramipexol) | agonista D2 +1,5 |
| `cafeina` | antagonista de los receptores de adenosina | antagonista AD1 ×3; antagonista AD2A ×3 |
| `nicotina` | agonista nicotínico | agonista N +1,5 |
| `escopolamina` | antagonista muscarínico | antagonista M1 ×4; antagonista M2 ×4 |
| `fisostigmina` | inhibidor de la acetilcolinesterasa | recaptación ACh ×3 |
| `morfina` | agonista opioide mu | agonista MOR +2,5 |
| `naloxona` | antagonista opioide | antagonista MOR ×6 |
| `benzodiacepina` | modulador positivo del receptor GABA_A | conductancia GABA-A ×1,6 |
| `alcohol` | potencia GABA_A y frena NMDA | conductancia GABA-A ×1,3; conductancia NMDA ×0,7 |
| `ketamina` | antagonista del receptor NMDA | conductancia NMDA ×0,4 |
| `clonidina` | agonista alfa-2 | agonista A2 +2 |
| `propranolol` | antagonista beta | antagonista B ×4 |
| `psilocibina` | agonista 5-HT2A | agonista 5HT2A +2 |
| `antihistaminico` | antagonista H1 (sedante) | antagonista H1 ×4 |
| `suvorexant` | antagonista de los receptores de orexina | antagonista OX ×5 |
| `melatonina` | agonista de los receptores de melatonina | agonista MT +2 |

## No modelado

Endocannabinoides (señal retrógrada), óxido nítrico, glicina, sinapsis eléctricas (uniones comunicantes) y cotransmisión: descritos en la base de conocimiento, no implementados en esta versión.
