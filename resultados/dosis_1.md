# Curvas dosis-respuesta · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.23 | 9.75 | 1.13 | 0.88 | 2.18 | 1.05 | 1.12 |
| *ruido (placebo, %)* | | 4.1 | 5.4 | 8.6 | 13.0 | 10.5 | 5.7 | 9.5 |
| benzodiacepina | 0.25 | **-63** | **-71** | **-88** | **-78** | **-49** | **-43** | **-47** |
| benzodiacepina | 0.5 | **-93** | **-92** | **-99** | **-95** | **-82** | **-61** | **-77** |
| benzodiacepina | 1 | **-99** | **-97** | **-100** | **-89** | **-95** | **-77** | **-91** |
| benzodiacepina | 2 | **-99** | **-99** | **-100** | **-65** | **-98** | **-88** | **-95** |
| cafeina | 0.25 | **+18** | **+32** | **+35** | -8 | +15 | +11 | +16 |
| cafeina | 0.5 | **+25** | **+45** | **+55** | -17 | +9 | **+19** | +16 |
| cafeina | 1 | **+41** | **+65** | **+85** | -20 | +25 | **+25** | +22 |
| cafeina | 2 | **+51** | **+82** | **+107** | -34 | +26 | **+31** | +27 |
| cocaina | 0.25 | -0 | +12 | **+47** | **-40** | -13 | **+55** | +24 |
| cocaina | 0.5 | +9 | **+29** | **+101** | **-43** | -18 | **+110** | **+49** |
| cocaina | 1 | +9 | **+34** | **+147** | **-56** | -24 | **+180** | **+73** |
| cocaina | 2 | **+20** | **+53** | **+223** | **-61** | **-42** | **+335** | **+125** |
| haloperidol | 0.25 | -1 | -1 | +5 | +29 | -1 | **+18** | -0 |
| haloperidol | 0.5 | +5 | +7 | +25 | **+97** | -0 | **+27** | +7 |
| haloperidol | 1 | +6 | +4 | **+29** | **+134** | -2 | **+45** | +3 |
| haloperidol | 2 | +1 | -4 | +19 | **+213** | +0 | **+50** | -1 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
