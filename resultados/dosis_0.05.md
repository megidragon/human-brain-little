# Curvas dosis-respuesta · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 2.99 | 9.00 | 1.22 | 1.29 | 2.23 | 0.99 | 1.14 |
| *ruido (placebo, %)* | | 5.9 | 9.1 | 10.5 | 10.2 | 10.5 | 6.1 | 10.3 |
| benzodiacepina | 0.25 | **-23** | **-31** | **-56** | -27 | -15 | **-25** | -14 |
| benzodiacepina | 0.5 | **-45** | **-55** | **-78** | **-49** | -16 | **-42** | -21 |
| benzodiacepina | 1 | **-72** | **-82** | **-97** | **-87** | **-58** | **-54** | **-50** |
| benzodiacepina | 2 | **-93** | **-91** | **-100** | **-77** | **-88** | **-82** | **-80** |
| cafeina | 0.25 | +16 | +25 | +30 | +16 | -4 | +7 | +5 |
| cafeina | 0.5 | **+30** | **+48** | **+54** | **+31** | +10 | +1 | +15 |
| cafeina | 1 | **+41** | **+66** | **+86** | +29 | +21 | +9 | +15 |
| cafeina | 2 | **+52** | **+84** | **+118** | **+39** | +18 | +4 | +21 |
| cocaina | 0.25 | +3 | +11 | **+39** | -11 | -6 | **+36** | +23 |
| cocaina | 0.5 | +12 | **+28** | **+94** | -22 | -22 | **+80** | **+53** |
| cocaina | 1 | +6 | +18 | **+120** | **-41** | **-34** | **+142** | **+56** |
| cocaina | 2 | **+24** | **+58** | **+232** | **-45** | **-36** | **+308** | **+145** |
| haloperidol | 0.25 | -0 | -1 | -5 | **+51** | +0 | -1 | -0 |
| haloperidol | 0.5 | -5 | -7 | -6 | **+73** | -13 | +8 | -10 |
| haloperidol | 1 | -1 | +7 | +11 | **+116** | -6 | **+28** | -5 |
| haloperidol | 2 | -6 | -8 | -5 | **+169** | -1 | **+30** | -1 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
