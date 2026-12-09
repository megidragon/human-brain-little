# Reacción a los químicos · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 2.8 | 4.0 | 9.7 | 5.2 | 7.3 | 11.2 | 0.8 | 0.8 | 40.2 | 60.6 | 2.4 | 2.0 | 3.7 | 1.8 | 2.2 | 3.6 | 2.6 | 2.7 | 39.9 | 3.2 | 2.3 |
| *ruido (placebo, %)* | 8.1 | 4.4 | 6.2 | 7.1 | 9.7 | 8.1 | 29.3 | 18.3 | 0.5 | 0.6 | 17.2 | 23.3 | 8.5 | 16.6 | 14.4 | 8.7 | 10.1 | 17.2 | 1.3 | 11.0 | 27.8 |
| cocaina | +15 | **+18** | **+19** | +20 | **+38** | **+26** | **+226** | -47 | -1 | **-3** | +3 | **+104** | -4 | +10 | -28 | -14 | +1 | -10 | -2 | **+57** | -27 |
| anfetamina | **+30** | **+25** | **+33** | **+25** | **+68** | +20 | **+362** | -43 | -1 | **-4** | **+90** | **+178** | -10 | +39 | -15 | +17 | +16 | -2 | +2 | **+34** | -20 |
| isrs | **-33** | **-19** | **-28** | **-27** | **-39** | +8 | -52 | -24 | -1 | -0 | **-66** | -66 | -20 | **-51** | -11 | **-39** | -15 | -7 | **-4** | +8 | -15 |
| levodopa | +6 | +5 | +7 | +3 | +18 | +7 | **+106** | -20 | -0 | -1 | +29 | +45 | -11 | +13 | +12 | +4 | +10 | +6 | -1 | +5 | -15 |
| reserpina | **-38** | **-44** | **-43** | **-53** | **-68** | **-70** | **-89** | **+149** | -0 | -0 | -47 | -60 | **+31** | **-65** | -28 | +0 | **-80** | -5 | -2 | **-80** | +52 |
| haloperidol | +4 | +1 | +3 | +2 | +7 | +0 | +24 | **+208** | **-2** | +0 | +25 | +22 | **+27** | +0 | +0 | +5 | +9 | +6 | -1 | +8 | -1 |
| agonista_d2 | +1 | +2 | +2 | -0 | +3 | +3 | -9 | -24 | **-2** | +1 | +8 | +8 | -9 | +0 | +11 | +3 | +6 | +9 | -1 | -4 | -7 |
| cafeina | **+47** | **+34** | **+41** | **+40** | **+79** | +20 | **+110** | +36 | -0 | **-2** | **+114** | **+125** | +10 | +37 | +23 | **+43** | **+61** | +26 | +1 | **+38** | -14 |
| nicotina | -13 | **-18** | -4 | +6 | +28 | +7 | -25 | -35 | +0 | -1 | +8 | +10 | +3 | +4 | +0 | -1 | +13 | +14 | -2 | -20 | -6 |
| escopolamina | **-48** | **-39** | **-41** | **-47** | **-50** | +20 | -25 | **-68** | +0 | -2 | **-73** | **-84** | -2 | -5 | +0 | -11 | -4 | +9 | -3 | **-34** | -17 |
| fisostigmina | **+40** | **+24** | **+41** | **+56** | **+86** | -1 | +25 | **+116** | -2 | +2 | **+139** | **+173** | +14 | +26 | +23 | +7 | +16 | +4 | +1 | +30 | -5 |
| morfina | **-25** | **-21** | **-25** | **-30** | **-39** | -21 | -77 | -17 | +0 | +1 | -28 | -49 | -13 | -24 | **-46** | -14 | -22 | -4 | **-5** | -21 | +4 |
| naloxona | +8 | +5 | +9 | +9 | +20 | +9 | +11 | +29 | -1 | -0 | +5 | +20 | -9 | +27 | +23 | +4 | +20 | +15 | +1 | -5 | -9 |
| benzodiacepina | **-62** | **-51** | **-60** | **-70** | **-70** | -19 | **-96** | -53 | **-15** | **-16** | **-81** | **-94** | **-59** | -34 | -28 | **-38** | **-30** | +4 | **-13** | **-72** | -11 |
| alcohol | **-42** | **-34** | **-42** | **-46** | **-52** | -14 | -84 | -54 | **-9** | **-9** | **-57** | **-72** | **-38** | -23 | -25 | -25 | -20 | -1 | **-9** | **-56** | -12 |
| ketamina | -9 | -10 | -11 | -14 | -15 | -3 | -41 | +7 | **-2** | -1 | +2 | -24 | -19 | -5 | +3 | -14 | -8 | +3 | -2 | -11 | -18 |
| clonidina | -10 | -10 | -12 | -12 | -26 | -2 | -13 | -2 | -0 | -0 | -24 | -27 | -10 | +9 | -17 | -17 | -5 | -11 | -1 | -8 | -27 |
| propranolol | **-32** | **-22** | **-23** | **-26** | -27 | -2 | -49 | -54 | +0 | -1 | **-55** | -64 | -4 | -1 | -3 | -13 | +4 | +4 | **-5** | -28 | -8 |
| psilocibina | +14 | **+31** | +16 | +5 | +20 | **+27** | +26 | +32 | +1 | +1 | -11 | +61 | -0 | +22 | +9 | -5 | +4 | +4 | +2 | **+71** | -16 |
| antihistaminico | -24 | **-20** | **-26** | **-21** | **-45** | -14 | -17 | -9 | -0 | -1 | -33 | -34 | -2 | -12 | -5 | -15 | -3 | +10 | -2 | -11 | -1 |
| suvorexant | **-62** | **-59** | **-61** | **-74** | **-75** | **-35** | -72 | **-70** | +1 | -1 | **-81** | **-84** | -20 | **-73** | **-52** | **-62** | **-95** | +0 | **-5** | **-64** | +14 |
| melatonina | -3 | -1 | -2 | -4 | +3 | +1 | +5 | +2 | -0 | -0 | -17 | +9 | -3 | +13 | +0 | -3 | +5 | +3 | -1 | -4 | -20 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 0.92 | 0.96 | 0.96 | 1.37 | 1.18 | 0.90 | 0.89 | 0.89 | 0.88 | 0.39 | 0.70 |
| *ruido (placebo, %)* | 9.2 | 6.3 | 6.3 | 22.1 | 12.7 | 11.6 | 4.7 | 7.6 | 13.3 | 14.9 | 14.2 |
| cocaina | **+183** | **+178** | **+178** | **+69** | **+67** | -3 | +5 | -4 | -0 | -32 | +0 |
| anfetamina | **+357** | **+381** | **+381** | +24 | **+58** | +20 | **+15** | +1 | +0 | -22 | -2 |
| isrs | -19 | -16 | -16 | **+67** | -15 | **-42** | -10 | -2 | -2 | +16 | -10 |
| levodopa | **+70** | **+80** | **+80** | +12 | +8 | -2 | +10 | +3 | -0 | -12 | +2 |
| reserpina | **-80** | **-81** | **-81** | **-95** | **-86** | -0 | **-51** | -3 | +2 | +14 | -16 |
| haloperidol | +24 | +13 | +13 | -2 | -2 | +2 | +11 | +5 | +0 | -9 | -3 |
| agonista_d2 | -15 | -12 | -12 | -1 | +4 | +1 | +7 | +3 | +0 | -23 | -3 |
| cafeina | +7 | +2 | +2 | +26 | +17 | **+54** | **+49** | +14 | +0 | -33 | +4 |
| nicotina | +2 | -4 | -4 | +0 | -1 | -2 | +13 | +7 | +0 | -10 | -6 |
| escopolamina | -8 | -4 | -4 | +1 | +0 | -18 | -4 | +7 | +1 | +8 | -17 |
| fisostigmina | +12 | +3 | +3 | +9 | +16 | **+246** | +11 | +1 | -0 | -42 | -3 |
| morfina | -17 | -6 | -6 | -24 | **-44** | -27 | -11 | -1 | +1 | +12 | -20 |
| naloxona | -4 | **-19** | **-19** | +9 | +24 | +7 | **+15** | +7 | -0 | -24 | -13 |
| benzodiacepina | **-61** | **-54** | **-54** | -47 | -30 | **-41** | **-25** | -3 | -0 | +10 | -17 |
| alcohol | **-41** | **-33** | **-33** | -24 | -23 | -26 | -13 | -1 | -0 | -1 | -19 |
| ketamina | -21 | -15 | -15 | -10 | +3 | -21 | -4 | +0 | -1 | +0 | -14 |
| clonidina | -6 | -9 | -9 | -10 | -17 | -12 | -0 | -2 | -0 | +25 | -20 |
| propranolol | -8 | -5 | -5 | +5 | -1 | -9 | +8 | +3 | +0 | -13 | -6 |
| psilocibina | -1 | -6 | -6 | +15 | +8 | -1 | +5 | +4 | +1 | -30 | -6 |
| antihistaminico | -5 | -5 | -5 | -14 | -5 | -19 | +1 | +5 | +0 | +38 | -13 |
| suvorexant | -16 | **-29** | **-29** | **-74** | **-49** | **-65** | **-75** | +1 | +1 | **+67** | -0 |
| melatonina | -3 | -5 | -5 | +8 | +0 | -5 | +3 | +2 | +0 | -17 | -16 |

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
| dopamina en el putamen (nivel) | 1.00 | 10.6 | 0.13 (-87 %) | 0.57 (-43 %) | 0.08 (-92 %) |
| estriado · vía directa (dMSN) | 0.93 | 13.4 | 0.16 (-83 %) | 0.66 (-29 %) | 0.17 (-82 %) |
| estriado · vía indirecta (iMSN) | 0.82 | 18.4 | 4.11 (+403 %) | 1.90 (+133 %) | 1.65 (+102 %) |
| globo pálido externo | 40.17 | 0.6 | 37.56 (-6 %) | 39.96 (-1 %) | 38.19 (-5 %) |
| núcleo subtalámico | 20.63 | 4.4 | 21.43 (+4 %) | 21.98 (+7 %) | 21.19 (+3 %) |
| salida: GPi y SNr | 60.39 | 0.4 | 62.69 (+4 %) | 60.66 (+0 %) | 62.60 (+4 %) |
| tálamo motor (VA/VL) | 7.48 | 7.7 | 6.77 (-9 %) | 8.57 (+15 %) | 6.47 (-14 %) |
| corteza motora · capa 5 | 3.97 | 6.8 | 3.82 (-4 %) | 4.73 (+19 %) | 3.84 (-3 %) |
| motoneuronas medulares | 3.16 | 7.4 | 2.76 (-13 %) | 3.35 (+6 %) | 2.62 (-17 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.70 | 25.6 | 0.56 (-19 %) | 0.68 (-2 %) | 0.59 (-15 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 8.4 → 15.6 (+7.2) | 6.1 → 9.6 (+3.5) | 8.4 → 16.8 (+8.4) | 5.7 → 11.2 (+5.5) |
| intralaminares derechos | 8.4 → 19.8 (+11.4) | 6.1 → 10.2 (+4.2) | 8.3 → 22.3 (+14.0) | 5.5 → 13.4 (+7.9) |
| sustancia gris periacueductal derecha | 5.0 → 10.7 (+5.6) | 6.0 → 9.0 (+3.0) | 4.4 → 11.6 (+7.2) | 4.6 → 9.7 (+5.1) |
| parabraquial derecho | 5.8 → 10.7 (+4.9) | 4.5 → 7.0 (+2.5) | 5.3 → 11.7 (+6.4) | 5.2 → 9.7 (+4.5) |
| locus coeruleus | 2.9 → 2.7 (-0.2) | 1.4 → 1.7 (+0.3) | 2.6 → 2.9 (+0.3) | 2.0 → 1.8 (-0.1) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.19 → 7.15 | 3.31 → 6.88 | 4.81 → 7.95 | 4.44 → 7.70 |
| accumbens · dMSN | 1.58 → 1.90 | 3.53 → 4.20 | 1.28 → 1.86 | 0.08 → 0.21 |
| accumbens · iMSN | 1.06 → 0.95 | 0.57 → 0.72 | 2.45 → 2.21 | 1.94 → 1.64 |
| dopamina en el accumbens (nivel) | 1.12 → 1.47 | 2.92 → 3.45 | 1.25 → 1.59 | 0.18 → 0.24 |
