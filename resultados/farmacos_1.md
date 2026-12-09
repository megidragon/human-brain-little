# Reacción a los químicos · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.2 | 4.3 | 10.8 | 5.4 | 9.7 | 11.2 | 1.1 | 0.9 | 40.2 | 60.0 | 2.4 | 2.2 | 4.1 | 2.0 | 2.2 | 4.3 | 3.8 | 3.3 | 41.1 | 3.3 | 2.8 |
| *ruido (placebo, %)* | 4.1 | 2.4 | 3.4 | 5.2 | 5.4 | 3.7 | 8.6 | 13.0 | 0.4 | 0.3 | 9.0 | 11.1 | 9.1 | 10.2 | 10.5 | 4.3 | 3.6 | 6.5 | 0.6 | 13.5 | 7.6 |
| cocaina | +9 | **+14** | **+15** | **+18** | **+34** | **+27** | **+147** | **-56** | -0 | **-2** | **+31** | **+82** | +1 | -4 | -24 | -4 | -1 | **-21** | +0 | **+43** | -6 |
| anfetamina | **+28** | **+23** | **+32** | **+27** | **+56** | **+24** | **+260** | **-63** | +0 | **-4** | **+60** | **+151** | +10 | +20 | -17 | +10 | +5 | -10 | **+4** | **+58** | -5 |
| isrs | **-40** | **-23** | **-34** | **-34** | **-37** | +1 | **-41** | -23 | -1 | -0 | **-67** | **-65** | -14 | **-55** | -26 | **-37** | **-17** | -12 | **-3** | -7 | -4 |
| reserpina | **-89** | **-83** | **-83** | **-95** | **-89** | **-79** | **-100** | **-61** | **+3** | **-4** | **-97** | **-100** | +19 | **-84** | **-58** | **-30** | **-93** | **-32** | **-7** | **-100** | **+73** |
| haloperidol | +6 | +1 | +4 | +8 | +4 | +3 | **+29** | **+134** | -1 | -0 | +8 | +10 | **+43** | -5 | -2 | +0 | -2 | -1 | +1 | +27 | +11 |
| cafeina | **+41** | **+29** | **+36** | **+39** | **+65** | **+22** | **+85** | -20 | +2 | -2 | **+75** | **+106** | +25 | **+32** | +25 | **+38** | **+41** | **+23** | **+2** | **+53** | -3 |
| nicotina | **-19** | **-20** | **-11** | -3 | +8 | -1 | **-30** | **-52** | +1 | +0 | -18 | -21 | +11 | -12 | -5 | -4 | -1 | +3 | -1 | -34 | +12 |
| morfina | **-23** | **-17** | **-22** | **-25** | **-32** | **-15** | **-64** | -9 | -0 | **+3** | **-29** | **-41** | +4 | -27 | **-36** | **-14** | **-18** | -5 | -2 | -1 | **+26** |
| benzodiacepina | **-99** | **-96** | **-92** | **-100** | **-97** | **-62** | **-100** | **-89** | **-16** | **-22** | **-100** | **-100** | **-75** | **-91** | **-95** | **-64** | **-97** | **-63** | **-16** | **-100** | **+62** |
| ketamina | **-20** | **-22** | **-21** | **-23** | **-26** | **-15** | **-42** | -10 | **-2** | -1 | -5 | **-42** | -17 | -23 | -20 | **-13** | **-15** | -3 | -1 | -34 | -7 |
| clonidina | **-47** | **-35** | **-42** | **-46** | **-55** | -10 | **-49** | -16 | -1 | -0 | **-75** | **-79** | -21 | **-32** | **-52** | **-36** | **-13** | -10 | -1 | -26 | **-23** |
| psilocibina | **+14** | **+27** | **+16** | +7 | **+18** | **+26** | **+33** | +4 | +1 | +1 | -10 | **+47** | +14 | -2 | +2 | -1 | -1 | -1 | **+5** | **+98** | +3 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 1.05 | 1.13 | 1.13 | 1.39 | 1.12 | 1.05 | 1.23 | 1.07 | 1.02 | 0.35 | 0.87 |
| *ruido (placebo, %)* | 5.7 | 7.2 | 7.2 | 6.2 | 9.5 | 4.7 | 2.2 | 2.8 | 1.0 | 12.5 | 9.0 |
| cocaina | **+180** | **+178** | **+178** | **+90** | **+73** | +3 | +2 | **-10** | -1 | -9 | +2 |
| anfetamina | **+438** | **+434** | **+434** | **+38** | **+73** | **+25** | **+9** | -5 | +1 | -24 | +0 |
| isrs | -13 | -13 | -13 | **+59** | -20 | **-41** | **-9** | -7 | -3 | **+94** | -11 |
| reserpina | **-81** | **-83** | **-83** | **-96** | **-91** | **-37** | **-73** | **-15** | **+6** | **+58** | +2 |
| haloperidol | **+45** | **+38** | **+38** | +7 | +3 | +1 | +2 | -1 | -0 | +13 | -2 |
| cafeina | **+25** | +20 | +20 | **+38** | +22 | **+58** | **+35** | **+16** | -0 | -37 | +3 |
| nicotina | +12 | +8 | +8 | -10 | -7 | -5 | -4 | +2 | +0 | +3 | -3 |
| morfina | -3 | +11 | +11 | -15 | **-33** | **-16** | **-11** | -4 | -0 | **+59** | -10 |
| benzodiacepina | **-77** | **-70** | **-70** | **-94** | **-91** | **-74** | **-77** | **-32** | +1 | **+85** | **-31** |
| ketamina | **-19** | -12 | -12 | **-25** | -19 | **-19** | **-15** | -3 | -3 | **+44** | -24 |
| clonidina | **-18** | -17 | -17 | -3 | **-40** | **-36** | -4 | **-9** | -1 | **+115** | -15 |
| psilocibina | **+19** | +9 | +9 | +12 | +6 | +5 | +2 | -1 | -0 | -16 | -9 |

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
| dopamina en el putamen (nivel) | 1.06 | 6.5 | 0.16 (-85 %) | 0.68 (-36 %) | 0.10 (-91 %) |
| estriado · vía directa (dMSN) | 1.15 | 8.2 | 0.26 (-77 %) | 0.82 (-28 %) | 0.27 (-77 %) |
| estriado · vía indirecta (iMSN) | 0.94 | 18.3 | 4.22 (+350 %) | 1.50 (+60 %) | 2.00 (+113 %) |
| globo pálido externo | 40.13 | 0.6 | 37.00 (-8 %) | 40.41 (+1 %) | 37.71 (-6 %) |
| núcleo subtalámico | 21.06 | 2.8 | 21.64 (+3 %) | 22.67 (+8 %) | 21.96 (+4 %) |
| salida: GPi y SNr | 60.03 | 0.3 | 63.03 (+5 %) | 60.60 (+1 %) | 62.92 (+5 %) |
| tálamo motor (VA/VL) | 9.61 | 7.8 | 8.73 (-9 %) | 10.75 (+12 %) | 8.48 (-12 %) |
| corteza motora · capa 5 | 4.35 | 4.3 | 4.49 (+3 %) | 4.93 (+13 %) | 4.32 (-1 %) |
| motoneuronas medulares | 3.32 | 11.5 | 4.15 (+25 %) | 3.84 (+16 %) | 3.88 (+17 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.87 | 7.5 | 0.72 (-17 %) | 0.80 (-8 %) | 0.76 (-12 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 10.2 → 16.7 (+6.5) | 7.6 → 10.3 (+2.7) | 10.0 → 18.6 (+8.6) | 6.9 → 13.0 (+6.1) |
| intralaminares derechos | 9.2 → 21.0 (+11.8) | 6.9 → 10.6 (+3.6) | 9.2 → 23.7 (+14.6) | 6.2 → 16.5 (+10.3) |
| sustancia gris periacueductal derecha | 5.0 → 11.2 (+6.2) | 6.4 → 9.1 (+2.7) | 4.5 → 11.9 (+7.5) | 4.4 → 10.4 (+6.0) |
| parabraquial derecho | 5.1 → 10.3 (+5.2) | 4.3 → 6.7 (+2.3) | 5.3 → 11.5 (+6.2) | 4.9 → 9.6 (+4.7) |
| locus coeruleus | 2.1 → 3.3 (+1.2) | 1.4 → 1.8 (+0.5) | 2.1 → 3.7 (+1.6) | 1.3 → 2.3 (+1.0) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.19 → 6.83 | 4.02 → 6.21 | 5.80 → 7.90 | 4.57 → 7.24 |
| accumbens · dMSN | 1.02 → 1.67 | 2.56 → 3.05 | 1.43 → 1.34 | 0.00 → 0.02 |
| accumbens · iMSN | 0.77 → 0.76 | 0.27 → 0.30 | 2.02 → 1.12 | 0.11 → 0.25 |
| dopamina en el accumbens (nivel) | 1.10 → 1.58 | 3.32 → 3.89 | 1.51 → 1.96 | 0.18 → 0.26 |
