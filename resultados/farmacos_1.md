# Reacción a los químicos · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.4 | 4.4 | 12.0 | 6.4 | 10.6 | 11.9 | 1.3 | 1.0 | 40.1 | 60.3 | 3.7 | 2.7 | 4.5 | 2.1 | 2.4 | 4.3 | 4.1 | 3.0 | 40.1 | 3.5 | 2.9 |
| *ruido (placebo, %)* | 6.0 | 2.3 | 4.3 | 6.0 | 8.4 | 2.1 | 10.8 | 30.1 | 1.3 | 0.6 | 17.8 | 12.4 | 7.3 | 9.6 | 6.9 | 6.4 | 4.0 | 2.8 | 1.8 | 17.1 | 12.5 |
| cocaina | +15 | **+14** | **+18** | **+19** | **+36** | **+24** | **+145** | -49 | -0 | **-3** | +22 | **+76** | -5 | +5 | **-32** | -3 | -5 | **-22** | +1 | +50 | -14 |
| anfetamina | **+29** | **+21** | **+30** | **+22** | **+60** | **+22** | **+251** | -60 | +0 | **-5** | **+68** | **+143** | -1 | +25 | -15 | +17 | +5 | **-11** | +3 | +38 | -19 |
| isrs | **-18** | **-11** | **-19** | -9 | **-29** | +3 | -15 | +58 | -4 | +1 | **-73** | **-62** | -19 | **-48** | -20 | **-35** | **-13** | **-13** | +2 | +45 | -10 |
| reserpina | **-48** | **-45** | **-51** | **-60** | **-73** | **-72** | **-86** | **+154** | -3 | +1 | **-93** | **-88** | +19 | **-73** | -8 | -7 | **-76** | **-11** | -1 | -48 | +29 |
| haloperidol | +5 | -1 | +3 | +4 | +6 | +2 | +23 | **+165** | -3 | +0 | -6 | +14 | **+27** | +1 | +3 | -1 | +1 | -3 | +2 | +25 | -18 |
| cafeina | **+38** | **+25** | **+30** | **+29** | **+59** | **+15** | **+88** | +5 | +1 | **-2** | **+65** | **+89** | +15 | **+36** | +20 | **+42** | **+34** | **+22** | +2 | +36 | -7 |
| nicotina | -15 | **-18** | -8 | +0 | +12 | +0 | -26 | -47 | +1 | +0 | -16 | -13 | +4 | -9 | -10 | -3 | +0 | +1 | -1 | -26 | -14 |
| morfina | -16 | **-11** | **-16** | -17 | **-26** | **-13** | **-69** | -8 | -0 | **+3** | -25 | **-42** | -4 | -12 | **-34** | -9 | -6 | +1 | -1 | -19 | -0 |
| benzodiacepina | **-86** | **-73** | **-79** | **-93** | **-87** | **-59** | **-99** | -84 | **-16** | **-20** | **-100** | **-100** | **-69** | **-77** | **-73** | **-37** | **-64** | **-20** | **-14** | **-86** | +5 |
| ketamina | **-25** | **-21** | **-27** | **-28** | **-37** | **-16** | **-57** | -3 | -3 | -1 | **-66** | **-62** | **-29** | **-35** | **-26** | -19 | **-17** | -1 | -1 | -30 | -11 |
| clonidina | -16 | **-14** | **-18** | -16 | **-33** | **-9** | -16 | +14 | -1 | -0 | -10 | **-45** | -11 | -15 | **-32** | -14 | -3 | **-10** | +0 | -14 | -27 |
| psilocibina | +13 | **+24** | +13 | +4 | +15 | **+22** | +26 | +36 | +0 | +1 | -12 | +32 | +1 | +2 | +11 | -0 | +0 | -2 | +4 | **+87** | -12 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 1.12 | 1.14 | 1.14 | 1.58 | 1.25 | 1.13 | 1.33 | 1.03 | 0.99 | 0.33 | 0.76 |
| *ruido (placebo, %)* | 6.8 | 9.7 | 9.7 | 2.2 | 4.5 | 6.5 | 2.9 | 1.2 | 1.4 | 12.4 | 12.7 |
| cocaina | **+168** | **+173** | **+173** | **+74** | **+70** | +2 | -1 | **-11** | -1 | -13 | +13 |
| anfetamina | **+405** | **+407** | **+407** | **+22** | **+72** | **+25** | +7 | **-4** | +1 | -34 | +17 |
| isrs | -18 | -19 | -19 | **+66** | **-22** | **-41** | **-10** | **-6** | -3 | **+65** | +11 |
| reserpina | **-81** | **-83** | **-83** | **-94** | **-84** | -13 | **-54** | -1 | **+5** | **+91** | -16 |
| haloperidol | **+30** | +26 | +26 | +5 | +4 | -1 | +1 | -0 | -0 | -1 | -0 |
| cafeina | +13 | +11 | +11 | **+17** | +11 | **+51** | **+26** | **+14** | -1 | -30 | +18 |
| nicotina | +8 | +4 | +4 | -5 | -7 | -4 | +1 | +2 | -0 | +0 | +15 |
| morfina | -11 | +0 | +0 | -6 | **-34** | **-20** | -7 | +1 | -0 | +27 | -1 |
| benzodiacepina | **-70** | **-68** | **-68** | **-79** | **-71** | **-51** | **-49** | **-11** | +1 | +22 | -7 |
| ketamina | **-32** | -27 | -27 | **-21** | **-26** | **-35** | **-17** | -3 | -2 | **+58** | +8 |
| clonidina | -12 | -14 | -14 | **-12** | **-36** | -17 | -5 | **-7** | -1 | **+55** | +8 |
| psilocibina | -1 | -1 | -1 | +6 | +5 | -1 | -1 | -1 | -0 | -8 | +13 |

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
| dopamina en el putamen (nivel) | 1.05 | 5.1 | 0.16 (-85 %) | 0.67 (-37 %) | 0.10 (-91 %) |
| estriado · vía directa (dMSN) | 1.29 | 11.3 | 0.26 (-80 %) | 0.81 (-37 %) | 0.27 (-79 %) |
| estriado · vía indirecta (iMSN) | 1.39 | 24.9 | 4.53 (+226 %) | 1.78 (+28 %) | 2.40 (+73 %) |
| globo pálido externo | 39.48 | 1.3 | 36.55 (-7 %) | 39.95 (+1 %) | 37.04 (-6 %) |
| núcleo subtalámico | 21.85 | 1.9 | 22.17 (+1 %) | 22.80 (+4 %) | 22.34 (+2 %) |
| salida: GPi y SNr | 60.57 | 0.3 | 63.50 (+5 %) | 60.92 (+1 %) | 63.44 (+5 %) |
| tálamo motor (VA/VL) | 11.06 | 7.2 | 8.69 (-21 %) | 10.26 (-7 %) | 8.22 (-26 %) |
| corteza motora · capa 5 | 4.55 | 6.3 | 4.28 (-6 %) | 4.72 (+4 %) | 4.16 (-9 %) |
| motoneuronas medulares | 4.13 | 15.9 | 3.74 (-10 %) | 3.30 (-20 %) | 3.75 (-9 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.81 | 10.7 | 0.72 (-12 %) | 0.78 (-3 %) | 0.72 (-12 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 10.5 → 18.2 (+7.7) | 8.3 → 11.5 (+3.2) | 10.5 → 19.6 (+9.1) | 7.2 → 14.3 (+7.1) |
| intralaminares derechos | 9.3 → 23.4 (+14.1) | 6.8 → 13.2 (+6.4) | 9.2 → 26.7 (+17.5) | 6.4 → 19.3 (+12.9) |
| sustancia gris periacueductal derecha | 4.7 → 11.0 (+6.3) | 5.9 → 9.1 (+3.1) | 4.2 → 11.9 (+7.6) | 4.6 → 10.3 (+5.7) |
| parabraquial derecho | 5.3 → 10.2 (+4.9) | 4.7 → 7.3 (+2.6) | 5.5 → 11.4 (+5.9) | 5.1 → 9.7 (+4.6) |
| locus coeruleus | 2.3 → 3.6 (+1.3) | 1.7 → 2.3 (+0.6) | 2.5 → 4.1 (+1.6) | 1.5 → 2.9 (+1.3) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.14 → 7.12 | 3.75 → 6.42 | 5.59 → 7.82 | 4.83 → 7.38 |
| accumbens · dMSN | 1.08 → 2.18 | 3.10 → 3.15 | 1.38 → 1.27 | 0.03 → 0.04 |
| accumbens · iMSN | 1.04 → 1.25 | 0.65 → 0.51 | 2.27 → 1.31 | 1.11 → 0.99 |
| dopamina en el accumbens (nivel) | 1.00 → 1.56 | 3.09 → 3.63 | 1.43 → 1.81 | 0.18 → 0.25 |
