# Curvas dosis-respuesta · escala 0.05

Red de 400.148 neuronas. Cableado, aprendizaje y homeostasis congelados. Cada celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se esperan 1.5 s y se miden 2.5 s. Cambio en % respecto de la simulación sin fármaco; en **negrita**, los que superan 3 veces el ruido del placebo (6 simulaciones sin fármaco con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).

| Fármaco | Dosis | Pir. | Tálamo | dMSN | iMSN | N. NA | DA estriado | NA corteza |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz o nivel)* | | 3.29 | 8.97 | 0.91 | 1.05 | 2.43 | 0.89 | 1.24 |
| *ruido (placebo, %)* | | 5.0 | 4.7 | 9.2 | 11.8 | 8.4 | 7.8 | 10.3 |
| benzodiacepina | 0.25 | **-21** | **-25** | **-48** | -24 | -15 | -19 | -10 |
| benzodiacepina | 0.5 | **-37** | **-49** | **-77** | **-48** | **-34** | **-31** | **-35** |
| benzodiacepina | 1 | **-51** | **-59** | **-92** | **-54** | **-44** | **-52** | **-41** |
| benzodiacepina | 2 | **-85** | **-87** | **-100** | **-72** | **-84** | **-75** | **-82** |
| cafeina | 0.25 | **+19** | **+34** | **+47** | +25 | +16 | +3 | +14 |
| cafeina | 0.5 | **+23** | **+41** | **+55** | +26 | +0 | +0 | +6 |
| cafeina | 1 | **+32** | **+57** | **+81** | +24 | +4 | +5 | +4 |
| cafeina | 2 | **+42** | **+68** | **+132** | +29 | -5 | +14 | +0 |
| cocaina | 0.25 | -0 | +2 | +23 | -22 | -19 | **+38** | +12 |
| cocaina | 0.5 | +4 | +11 | **+73** | -29 | **-27** | **+65** | +28 |
| cocaina | 1 | **+16** | **+42** | **+182** | -31 | **-29** | **+156** | **+86** |
| cocaina | 2 | **+17** | **+42** | **+259** | **-43** | **-33** | **+255** | **+111** |
| haloperidol | 0.25 | -3 | -7 | -7 | **+44** | -8 | +5 | -14 |
| haloperidol | 0.5 | -3 | -5 | -3 | **+81** | -1 | +9 | -3 |
| haloperidol | 1 | +3 | +2 | +16 | **+138** | +0 | **+35** | -2 |
| haloperidol | 2 | +9 | +12 | **+28** | **+240** | +12 | **+46** | +12 |

Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina en el putamen y de noradrenalina en la corteza prefrontal.

| Fármaco | Mecanismo |
|---|---|
| benzodiacepina | modulador positivo del receptor GABA_A |
| cafeina | antagonista de los receptores de adenosina |
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| haloperidol | antagonista D2 (antipsicótico típico) |
