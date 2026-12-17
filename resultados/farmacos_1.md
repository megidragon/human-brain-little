# Reacción a los químicos · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.4 | 4.3 | 11.9 | 6.3 | 11.1 | 11.9 | 1.4 | 1.3 | 39.7 | 60.2 | 4.5 | 2.9 | 4.4 | 2.1 | 2.5 | 4.5 | 3.9 | 3.0 | 40.3 | 4.0 | 2.7 |
| *ruido (placebo, %)* | 4.5 | 1.2 | 4.4 | 5.1 | 11.7 | 3.0 | 18.1 | 10.7 | 0.5 | 0.5 | 16.0 | 19.4 | 12.2 | 12.1 | 10.4 | 8.8 | 6.2 | 4.6 | 0.5 | 9.7 | 9.6 |
| cocaina | **+14** | **+17** | **+18** | **+20** | **+38** | **+27** | **+147** | **-49** | +0 | **-4** | +25 | **+87** | +3 | -0 | -21 | +3 | +1 | **-21** | -1 | **+35** | -10 |
| anfetamina | **+27** | **+21** | **+28** | **+20** | **+53** | **+20** | **+227** | **-59** | +1 | **-6** | **+80** | **+136** | +9 | +23 | -19 | +17 | +5 | -8 | +1 | **+36** | +7 |
| isrs | **-26** | **-11** | **-23** | **-17** | -33 | -1 | -32 | -4 | -1 | +1 | **-58** | **-65** | -13 | **-56** | -23 | **-29** | -14 | -8 | -1 | +3 | -4 |
| reserpina | **-60** | **-54** | **-59** | **-69** | **-76** | **-72** | **-88** | **+49** | +0 | +0 | **-90** | **-93** | +23 | **-79** | -20 | -15 | **-84** | **-19** | **-3** | **-66** | **+44** |
| haloperidol | +5 | +2 | +6 | +5 | +11 | +3 | +31 | **+90** | +0 | -1 | +31 | +28 | **+42** | +15 | +12 | +9 | +7 | -4 | -1 | +1 | +1 |
| cafeina | **+55** | **+38** | **+48** | **+46** | **+102** | **+27** | **+97** | -14 | **+3** | **-3** | **+103** | **+146** | +27 | **+49** | **+71** | **+80** | **+57** | **+40** | +1 | **+33** | -13 |
| nicotina | **-16** | **-17** | -8 | -2 | +10 | -1 | -23 | **-54** | +2 | -0 | -18 | -4 | +16 | -6 | -3 | +2 | +1 | +1 | **-2** | **-38** | -7 |
| morfina | -6 | **-7** | -6 | -5 | -7 | -7 | -38 | -7 | +0 | **+2** | +22 | +8 | +19 | +18 | -15 | +6 | +7 | -3 | **-3** | -17 | +5 |
| benzodiacepina | **-90** | **-78** | **-83** | **-95** | **-90** | **-63** | **-99** | **-91** | **-15** | **-21** | **-100** | **-100** | **-69** | **-88** | **-81** | **-38** | **-77** | **-29** | **-14** | **-89** | +18 |
| ketamina | **-27** | **-22** | **-27** | **-29** | **-37** | **-16** | **-63** | **-37** | -2 | -1 | **-60** | **-66** | -27 | **-37** | -23 | -20 | **-21** | -3 | **-3** | **-45** | -7 |
| clonidina | **-16** | **-13** | **-14** | -14 | -23 | -6 | -14 | -19 | +0 | -0 | -18 | -29 | -3 | -9 | -30 | -13 | -6 | **-16** | -1 | -26 | -25 |
| psilocibina | +10 | **+28** | +12 | +1 | +13 | **+21** | +22 | -13 | +2 | +1 | -20 | +31 | +14 | -8 | +1 | -1 | -3 | -3 | **+2** | **+55** | -1 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 1.10 | 1.12 | 1.12 | 1.39 | 1.26 | 1.17 | 1.26 | 1.00 | 0.98 | 0.36 | 0.78 |
| *ruido (placebo, %)* | 9.3 | 11.0 | 11.0 | 3.9 | 9.9 | 10.1 | 4.0 | 1.8 | 2.1 | 4.4 | 8.0 |
| cocaina | **+190** | **+207** | **+207** | **+84** | **+84** | +8 | -1 | **-10** | -0 | **-16** | +6 |
| anfetamina | **+419** | **+453** | **+453** | **+20** | **+69** | +20 | +3 | -4 | +2 | **-21** | **-55** |
| isrs | -15 | -13 | -13 | **+62** | -25 | **-38** | **-13** | -4 | -3 | **+43** | +6 |
| reserpina | **-81** | **-82** | **-82** | **-93** | **-85** | -20 | **-57** | -3 | +5 | **+159** | -16 |
| haloperidol | **+42** | **+38** | **+38** | +2 | +9 | +10 | +5 | -0 | -0 | -7 | +9 |
| cafeina | +25 | +27 | +27 | **+41** | **+66** | **+88** | **+44** | **+27** | +1 | **-44** | +10 |
| nicotina | +16 | +11 | +11 | -9 | -5 | +1 | -2 | +2 | +1 | -5 | +16 |
| morfina | +11 | +22 | +22 | -2 | -20 | +7 | -2 | +1 | +0 | **+16** | +1 |
| benzodiacepina | **-68** | **-68** | **-68** | **-83** | **-76** | **-51** | **-55** | **-12** | +1 | +5 | -6 |
| ketamina | -28 | -24 | -24 | **-21** | -20 | **-32** | **-18** | -2 | -2 | **+34** | +7 |
| clonidina | +0 | -1 | -1 | -4 | -25 | -6 | -1 | **-8** | -0 | **+26** | +10 |
| psilocibina | +16 | +12 | +12 | +5 | +3 | +1 | -0 | +0 | +0 | **-21** | -10 |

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
| dopamina en el putamen (nivel) | 1.11 | 11.9 | 0.16 (-85 %) | 0.71 (-37 %) | 0.10 (-91 %) |
| estriado · vía directa (dMSN) | 1.44 | 5.8 | 0.33 (-77 %) | 0.94 (-34 %) | 0.27 (-81 %) |
| estriado · vía indirecta (iMSN) | 1.31 | 17.5 | 4.80 (+266 %) | 1.76 (+34 %) | 2.22 (+69 %) |
| globo pálido externo | 39.68 | 0.7 | 36.15 (-9 %) | 40.08 (+1 %) | 37.25 (-6 %) |
| núcleo subtalámico | 22.18 | 1.8 | 21.97 (-1 %) | 22.97 (+4 %) | 21.70 (-2 %) |
| salida: GPi y SNr | 60.20 | 0.4 | 63.48 (+5 %) | 60.53 (+1 %) | 63.19 (+5 %) |
| tálamo motor (VA/VL) | 11.88 | 5.0 | 9.53 (-20 %) | 10.97 (-8 %) | 7.35 (-38 %) |
| corteza motora · capa 5 | 4.47 | 2.3 | 4.51 (+1 %) | 4.72 (+6 %) | 3.80 (-15 %) |
| motoneuronas medulares | 4.28 | 11.3 | 4.45 (+4 %) | 3.55 (-17 %) | 3.48 (-19 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.72 | 16.2 | 0.67 (-7 %) | 0.73 (+1 %) | 0.86 (+19 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 10.9 → 17.6 (+6.7) | 9.3 → 11.8 (+2.5) | 11.4 → 18.8 (+7.4) | 8.0 → 14.3 (+6.3) |
| intralaminares derechos | 11.7 → 23.9 (+12.2) | 9.3 → 14.3 (+5.0) | 11.1 → 25.3 (+14.2) | 8.4 → 19.4 (+11.1) |
| sustancia gris periacueductal derecha | 4.8 → 10.9 (+6.1) | 6.4 → 8.8 (+2.4) | 4.4 → 11.5 (+7.2) | 4.7 → 10.0 (+5.3) |
| parabraquial derecho | 5.1 → 9.9 (+4.9) | 4.6 → 6.7 (+2.1) | 5.2 → 11.0 (+5.8) | 4.8 → 9.2 (+4.4) |
| locus coeruleus | 2.3 → 3.6 (+1.4) | 2.0 → 2.5 (+0.5) | 2.6 → 3.7 (+1.1) | 1.5 → 3.0 (+1.4) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.32 → 6.85 | 4.08 → 6.35 | 5.89 → 8.45 | 4.65 → 7.36 |
| accumbens · dMSN | 1.61 → 2.11 | 4.27 → 3.72 | 1.75 → 2.29 | 0.03 → 0.01 |
| accumbens · iMSN | 1.61 → 1.39 | 1.23 → 0.89 | 2.99 → 2.69 | 1.24 → 0.73 |
| dopamina en el accumbens (nivel) | 1.10 → 1.51 | 3.26 → 3.74 | 1.45 → 1.88 | 0.18 → 0.25 |
