# Reacción a los químicos · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.0 | 4.0 | 10.1 | 5.3 | 9.0 | 11.3 | 1.2 | 1.3 | 39.8 | 60.0 | 5.6 | 2.5 | 4.0 | 1.7 | 2.2 | 4.3 | 3.6 | 2.9 | 40.8 | 3.5 | 2.8 |
| *ruido (placebo, %)* | 5.9 | 3.5 | 5.4 | 5.8 | 9.1 | 5.7 | 10.5 | 10.2 | 0.3 | 0.3 | 16.7 | 17.7 | 3.4 | 15.5 | 10.5 | 7.7 | 7.3 | 17.9 | 1.1 | 7.7 | 18.4 |
| cocaina | +6 | **+11** | +10 | +13 | +18 | **+24** | **+120** | **-41** | -1 | **-2** | +14 | **+55** | **-14** | -13 | **-34** | -17 | -8 | -20 | -0 | **+34** | -18 |
| anfetamina | **+35** | **+28** | **+37** | **+34** | **+65** | **+26** | **+252** | -20 | -0 | **-5** | **+99** | **+167** | -10 | **+47** | -4 | +19 | +6 | -10 | +3 | **+36** | -15 |
| isrs | **-48** | **-33** | **-42** | **-42** | **-51** | +1 | **-65** | **-52** | -1 | +0 | **-79** | **-78** | **-22** | **-56** | **-42** | **-45** | **-25** | -7 | **-5** | -15 | -18 |
| levodopa | -2 | -1 | -1 | -4 | -2 | -3 | **+62** | **-32** | -0 | -2 | -8 | +9 | -10 | +6 | -7 | -3 | -8 | +6 | -1 | +1 | -21 |
| reserpina | **-50** | **-51** | **-54** | **-62** | **-77** | **-70** | **-95** | **+55** | -0 | +1 | **-82** | **-86** | **+16** | **-82** | **-33** | **-24** | **-83** | -28 | **-4** | **-81** | +26 |
| haloperidol | -1 | -1 | +1 | -0 | +7 | -0 | +11 | **+116** | -1 | +0 | +21 | +24 | **+25** | -3 | -6 | +5 | +1 | +0 | -1 | -5 | -2 |
| agonista_d2 | -4 | -4 | -3 | -4 | -6 | -0 | -23 | -18 | **-3** | **+3** | +0 | +0 | **-16** | -14 | +0 | -3 | -8 | -3 | -0 | -0 | -16 |
| cafeina | **+41** | **+32** | **+37** | **+36** | **+66** | +16 | **+86** | +29 | +1 | **-2** | **+98** | **+111** | **+14** | +31 | +21 | **+37** | **+32** | +16 | +2 | +21 | -21 |
| nicotina | -13 | **-19** | -7 | +2 | +12 | -1 | -28 | **-35** | +1 | -0 | -12 | +2 | +8 | -13 | -3 | +2 | -3 | +3 | +0 | **-34** | -4 |
| escopolamina | **-63** | **-53** | **-57** | **-65** | **-69** | +7 | **-76** | **-92** | +1 | -1 | **-93** | **-97** | **-11** | -27 | -24 | -23 | **-32** | -2 | **-6** | **-63** | -20 |
| fisostigmina | **+42** | **+26** | **+44** | **+61** | **+90** | +2 | +28 | **+112** | -2 | **+3** | **+139** | **+173** | +8 | +21 | +19 | +13 | +14 | +2 | +2 | **+25** | +4 |
| morfina | **-29** | **-22** | **-27** | **-32** | **-39** | **-19** | **-79** | **-34** | +0 | **+2** | -34 | **-62** | -0 | -38 | **-49** | -17 | **-30** | -9 | **-4** | **-25** | +4 |
| naloxona | +4 | +3 | +6 | +8 | +13 | +9 | +10 | +6 | -0 | +1 | +7 | +20 | +5 | +13 | +16 | +6 | +3 | +7 | +1 | -6 | -43 |
| benzodiacepina | **-72** | **-64** | **-70** | **-81** | **-82** | **-32** | **-97** | **-87** | **-14** | **-17** | **-97** | **-98** | **-48** | **-74** | **-58** | **-48** | **-64** | -25 | **-14** | **-85** | -5 |
| alcohol | **-65** | **-61** | **-65** | **-75** | **-78** | **-44** | **-94** | **-85** | **-8** | **-10** | **-96** | **-96** | **-43** | **-78** | **-60** | **-42** | **-66** | -25 | **-11** | **-83** | +4 |
| ketamina | **-30** | **-26** | **-31** | **-34** | **-46** | -17 | **-65** | **-52** | -1 | -1 | **-83** | **-71** | **-17** | -36 | -28 | **-32** | **-41** | -9 | -3 | **-38** | -16 |
| clonidina | -16 | -10 | -15 | -15 | **-29** | -3 | -25 | -23 | +1 | -0 | -24 | -28 | -9 | -17 | -28 | -16 | -7 | -16 | -0 | **-26** | -23 |
| propranolol | **-30** | **-23** | **-23** | **-23** | -25 | -7 | **-44** | **-40** | +1 | +0 | -27 | -52 | -5 | -19 | +3 | -2 | -11 | +6 | **-4** | **-29** | -15 |
| psilocibina | +14 | **+31** | **+17** | +8 | +18 | **+25** | +24 | **+34** | +2 | +1 | +34 | **+64** | +3 | +4 | -3 | +8 | +1 | +8 | +2 | **+65** | -12 |
| antihistaminico | **-35** | **-27** | **-35** | **-33** | **-50** | **-22** | **-47** | -29 | +0 | +0 | -15 | -51 | **-13** | -29 | -13 | -13 | -15 | +0 | -2 | **-34** | -2 |
| suvorexant | **-66** | **-63** | **-67** | **-77** | **-82** | **-49** | **-83** | **-82** | +2 | -1 | **-90** | **-86** | **-26** | **-91** | **-63** | **-59** | **-97** | -10 | **-5** | **-78** | +10 |
| melatonina | +1 | -0 | +1 | -0 | +4 | -1 | +11 | +12 | -0 | -0 | +16 | +15 | +4 | +1 | -1 | +4 | +1 | +9 | +0 | -10 | +1 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 0.99 | 0.88 | 0.88 | 1.16 | 1.14 | 1.01 | 1.14 | 0.94 | 0.86 | 0.32 | 0.50 |
| *ruido (placebo, %)* | 6.1 | 6.5 | 6.5 | 13.5 | 10.3 | 10.6 | 4.6 | 10.0 | 14.2 | 9.0 | 32.3 |
| cocaina | **+142** | **+164** | **+164** | **+81** | **+56** | -14 | -3 | -7 | -1 | +10 | +14 |
| anfetamina | **+290** | **+358** | **+358** | +33 | **+98** | +28 | +10 | +2 | +0 | -16 | +4 |
| isrs | **-21** | -17 | -17 | **+81** | **-32** | **-47** | -14 | -3 | -3 | **+68** | +36 |
| levodopa | **+69** | **+86** | **+86** | +4 | -10 | -2 | -4 | +0 | -1 | +26 | +28 |
| reserpina | **-83** | **-83** | **-83** | **-95** | **-87** | -22 | **-60** | -9 | +3 | **+54** | +10 |
| haloperidol | **+28** | **+32** | **+32** | +9 | -5 | +5 | +7 | +1 | +0 | +8 | +3 |
| agonista_d2 | **-22** | -7 | -7 | -0 | +1 | -6 | -5 | -1 | -1 | +19 | +18 |
| cafeina | +9 | +13 | +13 | +25 | +15 | **+48** | **+33** | +17 | -2 | -23 | +27 |
| nicotina | +1 | +10 | +10 | -11 | -10 | +1 | -6 | +1 | -1 | +22 | +26 |
| escopolamina | -17 | -3 | -3 | -14 | -23 | **-34** | **-23** | -0 | -0 | **+50** | +19 |
| fisostigmina | +5 | +11 | +11 | +13 | +27 | **+276** | +14 | +3 | +0 | **-41** | +50 |
| morfina | -15 | +6 | +6 | -11 | **-42** | -28 | -14 | -3 | -0 | +22 | +26 |
| naloxona | +4 | +1 | +1 | +19 | +22 | +9 | +6 | +6 | -3 | -0 | +27 |
| benzodiacepina | **-54** | **-43** | **-43** | **-67** | **-50** | **-51** | **-45** | -11 | -0 | **+65** | +18 |
| alcohol | **-47** | **-38** | **-38** | **-73** | **-57** | **-49** | **-45** | -13 | -0 | **+59** | +23 |
| ketamina | **-20** | -8 | -8 | -23 | -24 | **-34** | **-27** | -5 | -2 | **+49** | +21 |
| clonidina | -7 | -4 | -4 | +1 | -25 | -13 | +4 | -9 | -1 | +17 | +10 |
| propranolol | -10 | -2 | -2 | -4 | -4 | -2 | -12 | -0 | -0 | +19 | +16 |
| psilocibina | -3 | +13 | +13 | +19 | +2 | +5 | -0 | +2 | -0 | -3 | +30 |
| antihistaminico | -16 | -7 | -7 | -12 | -15 | -26 | -13 | +1 | +1 | **+47** | -4 |
| suvorexant | **-28** | **-28** | **-28** | **-87** | **-60** | **-65** | **-82** | -3 | +2 | **+123** | +41 |
| melatonina | -2 | +9 | +9 | -1 | +0 | +2 | +1 | +3 | -1 | +11 | +26 |

Niveles: 1 = concentración tónica. «CV corteza»: coeficiente de variación de la tasa poblacional de la corteza en ventanas de 10 ms (sincronía). «beta STN»: fracción de la potencia del núcleo subtalámico entre 13 y 30 Hz. Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

### Qué hace cada fármaco en el modelo

| Fármaco | Mecanismo |
|---|---|
| cocaina | bloqueo de la recaptación de dopamina, noradrenalina y serotonina |
| anfetamina | liberación de catecolaminas y bloqueo de su recaptación |
| isrs | inhibidor selectivo de la recaptación de serotonina |
| levodopa | precursor de la dopamina: aumenta su síntesis |
| reserpina | vacía las vesículas de monoaminas |
| haloperidol | antagonista D2 (antipsicótico típico) |
| agonista_d2 | agonista D2 (tipo pramipexol) |
| cafeina | antagonista de los receptores de adenosina |
| nicotina | agonista nicotínico |
| escopolamina | antagonista muscarínico |
| fisostigmina | inhibidor de la acetilcolinesterasa |
| morfina | agonista opioide mu |
| naloxona | antagonista opioide |
| benzodiacepina | modulador positivo del receptor GABA_A |
| alcohol | potencia GABA_A y frena NMDA |
| ketamina | antagonista del receptor NMDA |
| clonidina | agonista alfa-2 |
| propranolol | antagonista beta |
| psilocibina | agonista 5-HT2A |
| antihistaminico | antagonista H1 (sedante) |
| suvorexant | antagonista de los receptores de orexina |
| melatonina | agonista de los receptores de melatonina |

## B1) Lesión de la sustancia negra compacta (parkinsonismo)

Se destruyen 22 neuronas dopaminérgicas (90 % de la SNc de ambos lados). Según el modelo clásico de los ganglios basales (`01-anatomia/04`), sin dopamina la vía directa (D1) pierde excitación y la indirecta (D2) se desinhibe: baja el pálido externo, sube el subtalámico y la salida inhibidora (GPi/SNr), y el tálamo motor queda frenado. La columna «±» es la variación propia de la red sana (máxima diferencia, en %, entre la medida de referencia y otras dos con distinto ruido de fondo): un cambio menor que eso no es interpretable.

| Lectura | sano | ± (%) | lesión del 90 % de la SNc | lesión + levodopa (dosis 4) | lesión + agonista D2 |
|---|---:|---:|---:|---:|---:|
| dopamina en el putamen (nivel) | 0.98 | 2.5 | 0.14 (-86 %) | 0.55 (-44 %) | 0.08 (-92 %) |
| estriado · vía directa (dMSN) | 1.08 | 8.6 | 0.21 (-81 %) | 0.79 (-26 %) | 0.16 (-85 %) |
| estriado · vía indirecta (iMSN) | 1.13 | 11.0 | 4.41 (+292 %) | 2.51 (+123 %) | 1.75 (+55 %) |
| globo pálido externo | 39.66 | 0.3 | 36.98 (-7 %) | 39.26 (-1 %) | 37.90 (-4 %) |
| núcleo subtalámico | 20.30 | 0.9 | 21.00 (+3 %) | 22.13 (+9 %) | 20.71 (+2 %) |
| salida: GPi y SNr | 59.90 | 0.0 | 62.44 (+4 %) | 60.40 (+1 %) | 62.21 (+4 %) |
| tálamo motor (VA/VL) | 8.46 | 1.7 | 7.34 (-13 %) | 9.50 (+12 %) | 6.32 (-25 %) |
| corteza motora · capa 5 | 4.08 | 1.0 | 4.11 (+1 %) | 4.90 (+20 %) | 3.70 (-9 %) |
| motoneuronas medulares | 3.29 | 9.7 | 3.37 (+2 %) | 3.83 (+16 %) | 2.62 (-21 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.54 | 27.1 | 0.67 (+25 %) | 0.62 (+16 %) | 0.58 (+8 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 9.3 → 17.1 (+7.8) | 6.8 → 11.5 (+4.7) | 9.6 → 19.4 (+9.8) | 7.2 → 15.0 (+7.8) |
| intralaminares derechos | 9.0 → 20.2 (+11.2) | 7.0 → 11.2 (+4.2) | 9.3 → 23.4 (+14.0) | 7.4 → 17.1 (+9.7) |
| sustancia gris periacueductal derecha | 4.8 → 10.3 (+5.6) | 5.9 → 7.9 (+2.0) | 4.9 → 11.4 (+6.5) | 4.3 → 9.5 (+5.2) |
| parabraquial derecho | 4.8 → 10.5 (+5.6) | 4.3 → 6.7 (+2.3) | 5.0 → 12.4 (+7.4) | 4.7 → 10.2 (+5.5) |
| locus coeruleus | 1.9 → 2.6 (+0.6) | 1.9 → 2.1 (+0.2) | 2.8 → 3.2 (+0.4) | 1.7 → 2.9 (+1.2) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 3.81 → 5.82 | 3.69 → 5.33 | 4.92 → 7.08 | 5.10 → 6.57 |
| accumbens · dMSN | 1.86 → 2.73 | 4.74 → 4.19 | 2.20 → 2.57 | 0.23 → 0.27 |
| accumbens · iMSN | 2.33 → 2.44 | 2.15 → 1.39 | 3.74 → 3.83 | 2.48 → 2.54 |
| dopamina en el accumbens (nivel) | 0.93 → 1.24 | 2.82 → 3.14 | 1.27 → 1.43 | 0.17 → 0.21 |
