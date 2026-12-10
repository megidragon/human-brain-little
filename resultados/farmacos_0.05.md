# Reacción a los químicos · escala 0.05

Red de 400.176 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.4 | 4.4 | 11.8 | 6.1 | 10.3 | 10.7 | 1.3 | 1.5 | 39.5 | 60.0 | 3.6 | 3.1 | 4.2 | 1.8 | 1.9 | 5.0 | 3.8 | 3.7 | 39.9 | 3.6 | 3.0 |
| *ruido (placebo, %)* | 5.8 | 3.4 | 4.8 | 4.4 | 8.1 | 4.5 | 14.3 | 7.3 | 0.7 | 0.5 | 21.4 | 15.9 | 7.8 | 6.2 | 22.6 | 6.4 | 7.4 | 4.0 | 1.5 | 9.0 | 15.0 |
| cocaina | **+17** | **+16** | **+19** | **+21** | **+38** | **+28** | **+153** | **-33** | -0 | **-3** | +54 | **+77** | -5 | +9 | -27 | -0 | +8 | -9 | -0 | **+38** | -12 |
| anfetamina | **+27** | **+21** | **+27** | **+21** | **+54** | **+23** | **+260** | **-31** | +1 | **-6** | **+115** | **+115** | -3 | **+42** | -9 | +15 | +11 | -4 | +3 | **+36** | +13 |
| isrs | **-21** | **-12** | **-18** | **-15** | **-25** | -1 | -35 | **-25** | +0 | +0 | -44 | **-51** | +2 | **-39** | -14 | **-21** | -10 | -6 | -3 | +10 | +1 |
| reserpina | -17 | **-26** | **-25** | **-30** | **-52** | **-66** | **-81** | **+152** | **-2** | **+4** | +11 | **-56** | **+27** | **-30** | +18 | +9 | **-46** | +0 | +0 | **-53** | +42 |
| haloperidol | +3 | +2 | +2 | +4 | +4 | +3 | +20 | **+116** | -2 | +0 | +16 | +17 | **+31** | +13 | +27 | +2 | +0 | +1 | -0 | +7 | +14 |
| cafeina | **+32** | **+24** | **+27** | **+26** | **+52** | **+14** | **+78** | +9 | +1 | **-2** | **+76** | **+74** | +16 | **+39** | +13 | **+32** | **+39** | **+15** | +2 | +16 | +14 |
| nicotina | -15 | **-19** | -10 | -2 | +7 | -3 | -25 | **-34** | +2 | +0 | -0 | -14 | +11 | +0 | +0 | -3 | +4 | +8 | -1 | -17 | +20 |
| morfina | -8 | -9 | -9 | -10 | -19 | **-15** | **-59** | -1 | +1 | **+3** | +12 | -19 | -1 | -1 | -30 | -4 | -5 | -1 | -0 | -7 | +10 |
| benzodiacepina | **-51** | **-48** | **-55** | **-61** | **-73** | **-57** | **-85** | **-70** | **-13** | **-15** | **-83** | **-88** | **-33** | **-71** | -68 | **-22** | **-49** | -5 | **-12** | **-58** | +33 |
| ketamina | -15 | **-16** | **-18** | **-19** | **-32** | **-17** | **-53** | **-36** | -1 | -1 | -58 | -46 | -11 | **-30** | -7 | -14 | **-23** | -11 | -2 | -16 | +2 |
| clonidina | -12 | **-10** | -12 | -11 | **-25** | -8 | -4 | -19 | +1 | -0 | +16 | -27 | +6 | -5 | -25 | -10 | +3 | -5 | -1 | -14 | -22 |
| psilocibina | **+21** | **+31** | **+20** | +12 | **+28** | **+34** | **+51** | **+28** | +1 | +0 | +47 | **+65** | +14 | **+23** | +27 | +7 | +14 | +2 | +4 | **+61** | +12 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 0.95 | 0.96 | 0.96 | 1.13 | 1.06 | 1.22 | 1.21 | 1.20 | 1.03 | 0.25 | 0.68 |
| *ruido (placebo, %)* | 7.6 | 8.3 | 8.3 | 5.1 | 12.1 | 6.2 | 2.3 | 4.4 | 7.1 | 10.8 | 6.6 |
| cocaina | **+159** | **+188** | **+188** | **+62** | **+69** | +6 | +4 | -8 | -1 | +6 | +0 |
| anfetamina | **+339** | **+382** | **+382** | +13 | **+72** | +16 | +7 | -8 | +0 | +5 | -15 |
| isrs | -7 | +1 | +1 | **+59** | -21 | **-29** | **-13** | -7 | -2 | +27 | -4 |
| reserpina | **-81** | **-82** | **-82** | **-92** | **-82** | +5 | **-38** | -0 | +4 | **+39** | **-29** |
| haloperidol | **+29** | +25 | +25 | +6 | +8 | +4 | -3 | +0 | +0 | +12 | **-23** |
| cafeina | +5 | +14 | +14 | **+16** | +3 | **+37** | **+30** | +11 | -1 | -6 | **-23** |
| nicotina | +7 | +4 | +4 | -7 | -14 | -9 | **-7** | -2 | +1 | +17 | -8 |
| morfina | -6 | +4 | +4 | **-20** | -34 | -12 | **-7** | -0 | +0 | **+36** | -8 |
| benzodiacepina | **-39** | **-27** | **-27** | **-79** | **-65** | **-27** | **-40** | -9 | +3 | **+35** | -14 |
| ketamina | -17 | -14 | -14 | **-25** | -17 | **-21** | **-25** | -7 | -0 | +5 | -8 |
| clonidina | +1 | +3 | +3 | -4 | -31 | -11 | -5 | -8 | -1 | +26 | -14 |
| psilocibina | +10 | +19 | +19 | +13 | +16 | +9 | +3 | -1 | +0 | -5 | -6 |

Niveles: 1 = concentración tónica. «CV corteza»: coeficiente de variación de la tasa poblacional de la corteza en ventanas de 10 ms (sincronía). «beta STN»: fracción de la potencia del núcleo subtalámico entre 13 y 30 Hz. Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

### Qué hace cada fármaco en el modelo

| Fármaco | Mecanismo |
|---|---|
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| anfetamina | liberación de catecolaminas y bloqueo de su recaptación |
| isrs | inhibidor selectivo de la recaptación de serotonina |
| reserpina | vacía las vesículas de monoaminas |
| haloperidol | antagonista D2 (antipsicótico típico) |
| cafeina | antagonista de los receptores de adenosina |
| nicotina | agonista nicotínico |
| morfina | agonista opioide mu |
| benzodiacepina | modulador positivo del receptor GABA_A |
| ketamina | antagonista del receptor NMDA |
| clonidina | agonista alfa-2 |
| psilocibina | agonista 5-HT2A |

## B1) Lesión de la sustancia negra compacta (parkinsonismo)

Se destruyen 22 neuronas dopaminérgicas (90 % de la SNc de ambos lados). Según el modelo clásico de los ganglios basales (`01-anatomia/04`), sin dopamina la vía directa (D1) pierde excitación y la indirecta (D2) se desinhibe: baja el pálido externo, sube el subtalámico y la salida inhibidora (GPi/SNr), y el tálamo motor queda frenado. La columna «±» es la variación propia de la red sana (máxima diferencia, en %, entre la medida de referencia y otras dos con distinto ruido de fondo): un cambio menor que eso no es interpretable.

| Lectura | sano | ± (%) | lesión del 90 % de la SNc | lesión + levodopa (dosis 4) | lesión + agonista D2 |
|---|---:|---:|---:|---:|---:|
| dopamina en el putamen (nivel) | 0.93 | 2.2 | 0.11 (-88 %) | 0.54 (-42 %) | 0.07 (-92 %) |
| estriado · vía directa (dMSN) | 1.20 | 1.3 | 0.21 (-83 %) | 0.90 (-25 %) | 0.23 (-81 %) |
| estriado · vía indirecta (iMSN) | 1.48 | 2.9 | 5.25 (+256 %) | 2.74 (+86 %) | 2.26 (+53 %) |
| globo pálido externo | 39.48 | 0.2 | 36.22 (-8 %) | 39.05 (-1 %) | 37.24 (-6 %) |
| núcleo subtalámico | 21.12 | 1.1 | 21.86 (+3 %) | 22.82 (+8 %) | 22.34 (+6 %) |
| salida: GPi y SNr | 60.01 | 0.1 | 63.26 (+5 %) | 60.09 (+0 %) | 62.89 (+5 %) |
| tálamo motor (VA/VL) | 10.23 | 4.7 | 8.11 (-21 %) | 11.11 (+9 %) | 8.83 (-14 %) |
| corteza motora · capa 5 | 4.15 | 6.1 | 4.11 (-1 %) | 5.04 (+21 %) | 4.08 (-2 %) |
| motoneuronas medulares | 3.71 | 9.8 | 3.75 (+1 %) | 4.18 (+13 %) | 3.62 (-3 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.67 | 11.4 | 0.57 (-15 %) | 0.53 (-20 %) | 0.63 (-6 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 11.1 → 17.6 (+6.5) | 8.6 → 11.9 (+3.3) | 10.7 → 19.6 (+8.9) | 7.1 → 13.6 (+6.5) |
| intralaminares derechos | 12.0 → 21.6 (+9.6) | 9.7 → 13.6 (+3.9) | 11.5 → 25.0 (+13.6) | 8.3 → 17.4 (+9.1) |
| sustancia gris periacueductal derecha | 5.6 → 10.5 (+4.9) | 6.8 → 8.2 (+1.4) | 5.7 → 10.9 (+5.2) | 5.4 → 9.3 (+3.9) |
| parabraquial derecho | 5.0 → 9.8 (+4.8) | 4.9 → 7.2 (+2.3) | 5.2 → 11.2 (+6.0) | 4.7 → 9.0 (+4.3) |
| locus coeruleus | 2.4 → 3.6 (+1.2) | 1.6 → 2.1 (+0.5) | 2.2 → 3.5 (+1.2) | 1.7 → 2.7 (+1.0) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.62 → 6.58 | 3.92 → 6.38 | 5.27 → 7.47 | 5.48 → 7.70 |
| accumbens · dMSN | 2.42 → 2.49 | 4.93 → 4.78 | 2.15 → 2.38 | 0.57 → 0.71 |
| accumbens · iMSN | 2.56 → 1.81 | 1.85 → 1.64 | 3.77 → 3.42 | 3.73 → 4.05 |
| dopamina en el accumbens (nivel) | 1.05 → 1.36 | 2.83 → 3.28 | 1.25 → 1.53 | 0.19 → 0.23 |
