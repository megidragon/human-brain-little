# Reacción a los químicos · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.3 | 4.3 | 11.5 | 5.8 | 10.5 | 11.5 | 1.1 | 1.0 | 40.0 | 60.3 | 2.5 | 2.2 | 4.4 | 2.0 | 2.4 | 4.3 | 4.0 | 3.3 | 40.1 | 3.3 | 2.9 |
| *ruido (placebo, %)* | 5.7 | 0.8 | 3.6 | 5.8 | 4.2 | 1.3 | 15.2 | 18.9 | 0.7 | 0.2 | 22.0 | 14.7 | 6.1 | 5.4 | 6.2 | 6.1 | 3.2 | 4.2 | 1.1 | 24.2 | 4.8 |
| cocaina | +9 | **+14** | **+14** | +16 | **+26** | **+23** | **+149** | **-59** | +0 | **-2** | +10 | **+88** | -3 | -8 | **-38** | -8 | -4 | **-20** | -1 | +54 | -8 |
| anfetamina | **+37** | **+25** | **+37** | **+34** | **+70** | **+26** | **+300** | -48 | +1 | **-5** | **+143** | **+206** | +13 | **+45** | -16 | **+26** | **+11** | -12 | +1 | **+77** | -8 |
| isrs | -17 | **-11** | **-15** | -7 | **-20** | +1 | -13 | -2 | -1 | +1 | -32 | **-46** | -6 | **-44** | **-19** | **-21** | -7 | -11 | -2 | +28 | -5 |
| reserpina | **-79** | **-70** | **-74** | **-89** | **-84** | **-80** | **-98** | -9 | **+2** | **-2** | **-100** | **-99** | +18 | **-80** | **-44** | -18 | **-88** | **-24** | **-6** | **-98** | **+65** |
| haloperidol | +5 | -0 | +5 | +5 | +5 | -0 | +33 | **+126** | -1 | -1 | +48 | +32 | **+38** | +4 | -2 | +7 | +1 | +0 | -0 | +9 | -4 |
| cafeina | **+44** | **+29** | **+37** | **+37** | **+69** | **+19** | **+116** | -7 | +2 | **-2** | **+123** | **+135** | **+27** | **+43** | **+27** | **+45** | **+36** | **+15** | -1 | +59 | -9 |
| nicotina | -10 | **-17** | -5 | +5 | +11 | -2 | -17 | -27 | +0 | +0 | -17 | -2 | +9 | -8 | -3 | +1 | +1 | +6 | -0 | -10 | +3 |
| morfina | -14 | **-13** | **-17** | -16 | **-31** | **-21** | **-52** | +16 | -1 | **+2** | -3 | -35 | +1 | **-19** | **-40** | -2 | **-14** | +0 | -3 | +4 | **+20** |
| benzodiacepina | **-97** | **-92** | **-90** | **-99** | **-95** | **-67** | **-100** | **-89** | **-15** | **-22** | **-100** | **-100** | **-73** | **-88** | **-89** | **-53** | **-91** | **-48** | **-15** | **-100** | **+44** |
| ketamina | **-19** | **-17** | **-22** | **-22** | **-35** | **-19** | **-47** | -6 | **-3** | -1 | -61 | **-58** | **-22** | **-32** | **-26** | -14 | **-18** | -1 | -1 | -29 | -3 |
| clonidina | **-23** | **-15** | **-21** | **-22** | **-33** | **-12** | -16 | -11 | +0 | -1 | -5 | -43 | -8 | -12 | **-38** | -11 | -2 | -9 | -1 | -30 | **-23** |
| psilocibina | **+18** | **+28** | **+18** | +10 | **+21** | **+24** | +42 | +10 | +1 | +1 | +3 | **+62** | +13 | +7 | +8 | +6 | +3 | +0 | +3 | **+106** | -4 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 1.11 | 1.14 | 1.14 | 1.45 | 1.18 | 1.11 | 1.29 | 1.08 | 1.01 | 0.34 | 0.79 |
| *ruido (placebo, %)* | 3.1 | 4.3 | 4.3 | 6.8 | 2.5 | 5.2 | 1.2 | 2.2 | 1.5 | 12.7 | 4.7 |
| cocaina | **+181** | **+179** | **+179** | **+76** | **+60** | -0 | -0 | **-11** | -2 | -4 | +5 |
| anfetamina | **+479** | **+460** | **+460** | **+30** | **+82** | **+36** | **+11** | **-8** | +0 | -23 | +10 |
| isrs | -4 | -6 | -6 | **+58** | **-20** | **-26** | **-6** | -6 | -4 | +34 | +5 |
| reserpina | **-82** | **-82** | **-82** | **-95** | **-89** | **-27** | **-66** | **-10** | **+5** | **+40** | +8 |
| haloperidol | **+40** | **+38** | **+38** | -3 | -2 | +5 | +1 | -1 | -0 | -3 | **-18** |
| cafeina | **+28** | **+25** | **+25** | **+24** | **+20** | **+57** | **+30** | **+11** | -2 | **-46** | +3 |
| nicotina | +9 | +4 | +4 | -13 | **-11** | -2 | -2 | +2 | -0 | +9 | +6 |
| morfina | -7 | +7 | +7 | **-27** | **-43** | -12 | **-15** | -1 | -1 | **+46** | +0 |
| benzodiacepina | **-76** | **-67** | **-67** | **-91** | **-86** | **-66** | **-69** | **-22** | -0 | **+71** | -5 |
| ketamina | **-26** | **-20** | **-20** | **-29** | **-29** | **-26** | **-18** | -1 | -3 | **+48** | +5 |
| clonidina | -8 | -9 | -9 | -12 | **-39** | -14 | -3 | **-7** | -2 | **+44** | +3 |
| psilocibina | **+18** | +10 | +10 | +6 | +5 | +10 | +0 | -0 | -0 | -10 | +6 |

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

Se destruyen 450 neuronas dopaminérgicas (90 % de la SNc de ambos lados). Según el modelo clásico de los ganglios basales (`01-anatomia/04`), sin dopamina la vía directa (D1) pierde excitación y la indirecta (D2) se desinhibe: baja el pálido externo, sube el subtalámico y la salida inhibidora (GPi/SNr), y el tálamo motor queda frenado. La columna «±» es la variación propia de la red sana (máxima diferencia, en %, entre la medida de referencia y otras dos con distinto ruido de fondo): un cambio menor que eso no es interpretable.

| Lectura | sano | ± (%) | lesión del 90 % de la SNc | lesión + levodopa (dosis 4) | lesión + agonista D2 |
|---|---:|---:|---:|---:|---:|
| dopamina en el putamen (nivel) | 1.13 | 3.0 | 0.17 (-85 %) | 0.74 (-34 %) | 0.11 (-90 %) |
| estriado · vía directa (dMSN) | 1.20 | 7.3 | 0.24 (-80 %) | 0.87 (-28 %) | 0.26 (-79 %) |
| estriado · vía indirecta (iMSN) | 0.96 | 11.5 | 4.10 (+326 %) | 1.52 (+58 %) | 2.04 (+112 %) |
| globo pálido externo | 40.15 | 0.5 | 37.19 (-7 %) | 40.45 (+1 %) | 37.65 (-6 %) |
| núcleo subtalámico | 21.54 | 1.2 | 22.01 (+2 %) | 23.11 (+7 %) | 22.21 (+3 %) |
| salida: GPi y SNr | 60.28 | 0.2 | 63.18 (+5 %) | 60.61 (+1 %) | 63.16 (+5 %) |
| tálamo motor (VA/VL) | 10.42 | 4.3 | 8.32 (-20 %) | 11.92 (+14 %) | 8.54 (-18 %) |
| corteza motora · capa 5 | 4.42 | 2.0 | 4.28 (-3 %) | 5.00 (+13 %) | 4.25 (-4 %) |
| motoneuronas medulares | 3.44 | 8.2 | 3.19 (-8 %) | 3.68 (+7 %) | 3.62 (+5 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.84 | 2.8 | 0.75 (-10 %) | 0.86 (+2 %) | 0.85 (+1 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 11.0 → 17.5 (+6.6) | 7.7 → 11.1 (+3.3) | 11.1 → 19.1 (+8.1) | 7.8 → 13.9 (+6.1) |
| intralaminares derechos | 11.6 → 24.0 (+12.3) | 7.8 → 13.1 (+5.3) | 11.8 → 26.1 (+14.3) | 8.3 → 19.1 (+10.8) |
| sustancia gris periacueductal derecha | 5.1 → 11.3 (+6.2) | 6.4 → 9.3 (+2.9) | 4.4 → 12.2 (+7.8) | 4.7 → 10.6 (+5.8) |
| parabraquial derecho | 5.1 → 10.2 (+5.0) | 4.4 → 7.1 (+2.7) | 5.3 → 11.5 (+6.2) | 5.0 → 9.6 (+4.6) |
| locus coeruleus | 2.6 → 3.6 (+1.0) | 1.4 → 2.1 (+0.6) | 2.5 → 4.0 (+1.5) | 1.5 → 2.8 (+1.2) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.34 → 7.20 | 4.46 → 6.80 | 6.02 → 8.25 | 5.15 → 7.57 |
| accumbens · dMSN | 0.92 → 2.36 | 3.10 → 3.50 | 1.41 → 1.60 | 0.02 → 0.03 |
| accumbens · iMSN | 0.71 → 1.15 | 0.49 → 0.52 | 2.19 → 1.48 | 0.66 → 0.67 |
| dopamina en el accumbens (nivel) | 1.12 → 1.62 | 3.46 → 4.03 | 1.52 → 1.96 | 0.20 → 0.26 |
