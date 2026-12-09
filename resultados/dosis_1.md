# Curvas dosis-respuesta · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.17 | 9.44 | 0.83 | 0.74 | 2.27 | 0.97 | 1.12 |
| *ruido (placebo, %)* | | 5.0 | 5.2 | 13.7 | 14.7 | 3.7 | 6.4 | 4.2 |
| benzodiacepina | 0.25 | **-28** | **-40** | **-63** | -40 | **-27** | **-26** | **-25** |
| benzodiacepina | 0.5 | **-74** | **-81** | **-96** | **-85** | **-61** | **-49** | **-62** |
| benzodiacepina | 1 | **-97** | **-95** | **-100** | **-92** | **-89** | **-69** | **-86** |
| benzodiacepina | 2 | **-99** | **-98** | **-100** | **-72** | **-97** | **-84** | **-95** |
| cafeina | 0.25 | **+18** | **+27** | +37 | -6 | +7 | +10 | +11 |
| cafeina | 0.5 | **+34** | **+61** | **+112** | +7 | **+21** | **+26** | **+20** |
| cafeina | 1 | **+49** | **+81** | **+150** | +1 | **+26** | **+36** | **+24** |
| cafeina | 2 | **+57** | **+92** | **+166** | +8 | **+31** | **+27** | **+27** |
| cocaina | 0.25 | +4 | +10 | **+47** | -33 | **-11** | **+42** | **+18** |
| cocaina | 0.5 | +10 | **+24** | **+110** | **-45** | **-15** | **+93** | **+42** |
| cocaina | 1 | +8 | **+30** | **+163** | **-66** | **-34** | **+171** | **+63** |
| cocaina | 2 | **+25** | **+60** | **+314** | **-60** | **-40** | **+354** | **+106** |
| haloperidol | 0.25 | +11 | +15 | **+42** | **+63** | +9 | **+26** | +8 |
| haloperidol | 0.5 | -1 | +3 | +15 | **+67** | -1 | **+29** | -1 |
| haloperidol | 1 | +4 | +3 | +26 | **+141** | -1 | **+43** | +1 |
| haloperidol | 2 | +3 | +4 | +29 | **+231** | +7 | **+58** | +4 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
