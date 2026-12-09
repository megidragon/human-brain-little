# Curvas dosis-respuesta · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.34 | 10.47 | 1.13 | 0.96 | 2.40 | 1.11 | 1.18 |
| *ruido (placebo, %)* | | 5.7 | 4.2 | 15.2 | 18.9 | 6.2 | 3.1 | 2.5 |
| benzodiacepina | 0.25 | **-34** | **-44** | **-68** | -55 | **-27** | **-33** | **-33** |
| benzodiacepina | 0.5 | **-78** | **-83** | **-97** | **-83** | **-67** | **-59** | **-65** |
| benzodiacepina | 1 | **-97** | **-95** | **-100** | **-89** | **-89** | **-76** | **-86** |
| benzodiacepina | 2 | **-99** | **-98** | **-100** | **-68** | **-96** | **-87** | **-93** |
| cafeina | 0.25 | **+18** | **+27** | +40 | -0 | +10 | +7 | +7 |
| cafeina | 0.5 | **+28** | **+43** | **+63** | -16 | +12 | **+15** | **+8** |
| cafeina | 1 | **+44** | **+69** | **+116** | -7 | **+27** | **+28** | **+20** |
| cafeina | 2 | **+57** | **+91** | **+156** | +1 | **+31** | **+35** | **+26** |
| cocaina | 0.25 | +1 | +8 | **+48** | -28 | **-19** | **+43** | **+13** |
| cocaina | 0.5 | +5 | **+18** | **+90** | -36 | **-25** | **+90** | **+28** |
| cocaina | 1 | +9 | **+26** | **+149** | **-59** | **-38** | **+181** | **+60** |
| cocaina | 2 | **+26** | **+61** | **+260** | -50 | **-38** | **+375** | **+117** |
| haloperidol | 0.25 | +1 | +1 | +12 | +33 | -5 | **+16** | -6 |
| haloperidol | 0.5 | +10 | +8 | +38 | **+96** | +3 | **+26** | -3 |
| haloperidol | 1 | +5 | +5 | +33 | **+126** | -2 | **+40** | -2 |
| haloperidol | 2 | -3 | -2 | +16 | **+167** | -3 | **+50** | -6 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
