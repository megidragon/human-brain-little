# Curvas dosis-respuesta · escala 0.05

Red de 400.176 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.24 | 8.24 | 1.14 | 1.05 | 1.30 | 1.03 | 0.73 |
| *ruido (placebo, %)* | | 6.0 | 12.7 | 10.9 | 18.3 | 38.2 | 11.2 | 26.7 |
| benzodiacepina | 0.25 | **-19** | -34 | **-41** | -24 | -15 | -21 | -27 |
| benzodiacepina | 0.5 | **-29** | **-51** | **-64** | -43 | -8 | -25 | -27 |
| benzodiacepina | 1 | **-65** | **-80** | **-92** | **-70** | -69 | **-52** | -73 |
| benzodiacepina | 2 | **-88** | **-89** | **-100** | **-57** | -92 | **-79** | **-89** |
| cafeina | 0.25 | **+25** | **+73** | **+47** | +39 | +97 | -7 | +67 |
| cafeina | 0.5 | **+41** | **+111** | **+100** | **+71** | **+118** | +1 | **+92** |
| cafeina | 1 | **+58** | **+150** | **+136** | **+86** | **+146** | +5 | **+124** |
| cafeina | 2 | **+72** | **+180** | **+180** | **+88** | **+179** | +11 | **+147** |
| cocaina | 0.25 | +8 | +26 | **+60** | -6 | +26 | **+39** | +52 |
| cocaina | 0.5 | +6 | +33 | **+87** | -18 | +13 | **+65** | +64 |
| cocaina | 1 | **+21** | **+60** | **+194** | -30 | +15 | **+173** | **+125** |
| cocaina | 2 | **+22** | **+70** | **+242** | -25 | -23 | **+233** | **+143** |
| haloperidol | 0.25 | -1 | -5 | -8 | +53 | +0 | +1 | -10 |
| haloperidol | 0.5 | +2 | +1 | +14 | **+96** | +13 | +9 | +2 |
| haloperidol | 1 | +7 | +8 | +10 | **+176** | +49 | +14 | +20 |
| haloperidol | 2 | +9 | +18 | +18 | **+277** | +49 | +20 | +31 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
