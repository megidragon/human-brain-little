# Curvas dosis-respuesta · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 2.84 | 7.33 | 0.81 | 0.81 | 2.17 | 0.92 | 1.18 |
| *ruido (placebo, %)* | | 8.1 | 9.7 | 29.3 | 18.3 | 14.4 | 9.2 | 12.7 |
| benzodiacepina | 0.25 | -20 | -24 | -32 | -18 | -9 | -17 | -4 |
| benzodiacepina | 0.5 | **-31** | **-40** | -68 | -21 | -2 | **-41** | -9 |
| benzodiacepina | 1 | **-62** | **-70** | **-96** | -53 | -28 | **-61** | -30 |
| benzodiacepina | 2 | **-86** | **-85** | **-100** | -28 | **-78** | **-85** | **-67** |
| cafeina | 0.25 | **+26** | **+50** | +65 | +19 | +25 | +11 | +20 |
| cafeina | 0.5 | **+30** | **+45** | +68 | +19 | -3 | +0 | -1 |
| cafeina | 1 | **+47** | **+79** | **+110** | +36 | +23 | +7 | +17 |
| cafeina | 2 | **+55** | **+97** | **+153** | +33 | +23 | +13 | +19 |
| cocaina | 0.25 | +8 | +18 | +56 | -4 | -11 | +25 | +25 |
| cocaina | 0.5 | +8 | +23 | **+104** | -36 | -8 | **+78** | **+47** |
| cocaina | 1 | +15 | **+38** | **+226** | -47 | -28 | **+183** | **+67** |
| cocaina | 2 | **+28** | **+78** | **+337** | -48 | -42 | **+300** | **+131** |
| haloperidol | 0.25 | -2 | +4 | -0 | **+57** | +6 | +2 | +2 |
| haloperidol | 0.5 | +0 | -0 | +14 | **+104** | +0 | +19 | +1 |
| haloperidol | 1 | +4 | +7 | +24 | **+208** | +0 | +24 | -2 |
| haloperidol | 2 | +1 | +3 | -0 | **+285** | +17 | +27 | +7 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
