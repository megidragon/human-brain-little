# Curvas dosis-respuesta · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.43 | 10.63 | 1.25 | 0.98 | 2.43 | 1.12 | 1.25 |
| *ruido (placebo, %)* | | 6.0 | 8.4 | 10.8 | 30.1 | 6.9 | 6.8 | 4.5 |
| benzodiacepina | 0.25 | **-32** | **-39** | **-66** | -47 | **-24** | **-33** | **-27** |
| benzodiacepina | 0.5 | **-60** | **-67** | **-91** | -72 | **-50** | **-53** | **-49** |
| benzodiacepina | 1 | **-86** | **-87** | **-99** | -84 | **-73** | **-70** | **-71** |
| benzodiacepina | 2 | **-98** | **-96** | **-100** | -75 | **-93** | **-85** | **-89** |
| cafeina | 0.25 | +14 | +23 | +29 | +1 | +4 | +1 | +3 |
| cafeina | 0.5 | **+29** | **+46** | **+65** | +26 | +15 | +9 | +11 |
| cafeina | 1 | **+38** | **+59** | **+88** | +5 | +20 | +13 | +11 |
| cafeina | 2 | **+53** | **+83** | **+123** | +9 | **+28** | **+21** | **+25** |
| cocaina | 0.25 | +1 | +0 | +28 | -8 | **-21** | **+28** | +6 |
| cocaina | 0.5 | +9 | +25 | **+91** | -30 | -19 | **+81** | **+37** |
| cocaina | 1 | +15 | **+36** | **+145** | -49 | **-32** | **+168** | **+70** |
| cocaina | 2 | +18 | **+41** | **+195** | -60 | **-49** | **+277** | **+98** |
| haloperidol | 0.25 | +7 | +8 | +17 | +67 | +3 | +12 | +3 |
| haloperidol | 0.5 | +5 | +5 | +17 | **+97** | +1 | +19 | +0 |
| haloperidol | 1 | +5 | +6 | +23 | **+165** | +3 | **+30** | +4 |
| haloperidol | 2 | +7 | +1 | +29 | **+267** | -1 | **+37** | -2 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
