# Curvas dosis-respuesta · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.44 | 11.09 | 1.40 | 1.28 | 2.47 | 1.10 | 1.26 |
| *ruido (placebo, %)* | | 4.5 | 11.7 | 18.1 | 10.7 | 10.4 | 9.3 | 9.9 |
| benzodiacepina | 0.25 | **-31** | -32 | **-55** | **-56** | -21 | -22 | -19 |
| benzodiacepina | 0.5 | **-50** | **-60** | **-85** | **-70** | **-40** | **-46** | **-43** |
| benzodiacepina | 1 | **-90** | **-90** | **-99** | **-91** | **-81** | **-68** | **-76** |
| benzodiacepina | 2 | **-98** | **-97** | **-100** | **-82** | **-94** | **-84** | **-89** |
| cafeina | 0.25 | **+28** | **+56** | **+62** | -9 | **+41** | +22 | **+40** |
| cafeina | 0.5 | **+41** | **+78** | **+76** | -15 | **+52** | **+28** | **+49** |
| cafeina | 1 | **+55** | **+102** | **+97** | -14 | **+71** | +25 | **+66** |
| cafeina | 2 | **+72** | **+133** | **+143** | -7 | **+98** | **+39** | **+93** |
| cocaina | 0.25 | +3 | +13 | +40 | **-39** | -14 | **+50** | +26 |
| cocaina | 0.5 | +9 | +28 | **+90** | **-43** | -17 | **+103** | **+49** |
| cocaina | 1 | **+14** | **+38** | **+147** | **-49** | -21 | **+190** | **+84** |
| cocaina | 2 | **+20** | **+48** | **+194** | **-60** | **-48** | **+318** | **+127** |
| haloperidol | 0.25 | +5 | +6 | +16 | **+37** | +9 | +15 | +6 |
| haloperidol | 0.5 | +4 | +10 | +23 | **+46** | +8 | **+30** | +4 |
| haloperidol | 1 | +5 | +11 | +31 | **+90** | +12 | **+42** | +9 |
| haloperidol | 2 | +8 | +15 | +42 | **+167** | +10 | **+57** | +9 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
