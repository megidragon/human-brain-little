# Curvas dosis-respuesta · escala 0.05

Red de 400.176 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.41 | 10.29 | 1.25 | 1.48 | 1.87 | 0.95 | 1.06 |
| *ruido (placebo, %)* | | 5.8 | 8.1 | 14.3 | 7.3 | 22.6 | 7.6 | 12.1 |
| benzodiacepina | 0.25 | **-20** | **-30** | -39 | **-38** | -14 | -11 | -23 |
| benzodiacepina | 0.5 | **-34** | **-51** | **-65** | **-51** | -32 | -22 | **-42** |
| benzodiacepina | 1 | **-51** | **-73** | **-85** | **-70** | -68 | **-39** | **-65** |
| benzodiacepina | 2 | **-87** | **-90** | **-99** | **-80** | **-88** | **-67** | **-88** |
| cafeina | 0.25 | +16 | **+25** | +32 | +14 | +18 | -4 | +8 |
| cafeina | 0.5 | **+28** | **+47** | **+77** | +13 | +34 | +16 | +18 |
| cafeina | 1 | **+32** | **+52** | **+78** | +9 | +13 | +5 | +3 |
| cafeina | 2 | **+45** | **+78** | **+129** | +20 | +29 | +17 | +28 |
| cocaina | 0.25 | -0 | -3 | +38 | **-29** | -5 | **+37** | +1 |
| cocaina | 0.5 | +8 | +20 | **+95** | **-32** | +0 | **+93** | **+39** |
| cocaina | 1 | **+17** | **+38** | **+153** | **-33** | -27 | **+159** | **+69** |
| cocaina | 2 | **+20** | **+50** | **+222** | **-40** | -25 | **+280** | **+112** |
| haloperidol | 0.25 | +2 | +6 | +15 | **+27** | +11 | +15 | +0 |
| haloperidol | 0.5 | +4 | +8 | +24 | **+65** | +13 | **+27** | -3 |
| haloperidol | 1 | +3 | +4 | +20 | **+116** | +27 | **+29** | +8 |
| haloperidol | 2 | +3 | +2 | +22 | **+167** | +16 | **+35** | +3 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
