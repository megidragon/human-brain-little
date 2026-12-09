# Reacción a los químicos · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.2 | 4.3 | 10.7 | 5.3 | 9.4 | 11.0 | 0.8 | 0.7 | 40.6 | 60.1 | 2.7 | 1.9 | 3.9 | 2.0 | 2.3 | 4.1 | 4.0 | 3.4 | 38.9 | 2.6 | 3.1 |
| *ruido (placebo, %)* | 5.0 | 1.4 | 4.0 | 6.4 | 5.2 | 2.2 | 13.7 | 14.7 | 0.6 | 0.2 | 14.4 | 9.6 | 8.6 | 5.0 | 3.7 | 4.2 | 4.9 | 6.9 | 1.1 | 16.7 | 7.1 |
| cocaina | +8 | **+15** | **+14** | +16 | **+30** | **+26** | **+163** | **-66** | +0 | -1 | +15 | **+93** | -10 | +1 | **-34** | -7 | -1 | -20 | -1 | +31 | -6 |
| anfetamina | **+41** | **+26** | **+41** | **+39** | **+80** | **+28** | **+390** | **-47** | +0 | **-4** | **+124** | **+235** | +15 | **+49** | -6 | **+29** | +11 | -11 | +2 | **+69** | -6 |
| isrs | **-36** | **-18** | **-30** | **-31** | **-37** | -2 | **-44** | -19 | -1 | -0 | **-76** | **-71** | -14 | **-52** | **-27** | **-33** | -13 | -7 | -2 | -11 | -3 |
| reserpina | **-82** | **-73** | **-76** | **-90** | **-85** | **-80** | **-99** | -28 | **+2** | **-3** | **-100** | **-100** | **+31** | **-74** | **-43** | **-17** | **-88** | **-29** | -3 | **-86** | **+49** |
| haloperidol | +4 | +3 | +4 | +3 | +3 | +2 | +26 | **+141** | -0 | +0 | -0 | +20 | **+41** | +2 | -1 | -1 | -0 | +1 | +1 | +6 | +2 |
| cafeina | **+49** | **+31** | **+42** | **+46** | **+81** | **+22** | **+150** | +1 | +2 | -2 | **+109** | **+168** | **+35** | **+52** | **+26** | **+51** | **+38** | +15 | +2 | **+55** | -5 |
| nicotina | -12 | **-17** | -5 | +5 | +12 | +0 | -26 | **-48** | +0 | +0 | -30 | -10 | +10 | -7 | -2 | -3 | -0 | +4 | +0 | -21 | +3 |
| morfina | **-30** | **-18** | **-28** | **-35** | **-43** | **-24** | **-77** | -35 | +0 | +1 | **-73** | **-57** | +1 | **-38** | **-48** | **-19** | **-26** | -5 | -2 | -32 | +7 |
| benzodiacepina | **-97** | **-92** | **-90** | **-99** | **-95** | **-69** | **-100** | **-92** | **-16** | **-22** | **-100** | **-100** | **-69** | **-86** | **-89** | **-54** | **-91** | **-54** | **-13** | **-86** | +19 |
| ketamina | **-25** | **-21** | **-27** | **-31** | **-38** | **-22** | **-52** | -11 | **-3** | -2 | **-75** | **-60** | -24 | **-39** | **-26** | **-17** | **-22** | -0 | -1 | -37 | -1 |
| clonidina | **-37** | **-26** | **-33** | **-38** | **-46** | **-12** | **-44** | -35 | -0 | -1 | **-51** | **-69** | -15 | **-20** | **-44** | **-25** | -7 | -13 | -1 | -38 | **-23** |
| psilocibina | **+19** | **+31** | **+18** | +10 | **+21** | **+27** | **+52** | +22 | +1 | +1 | -8 | **+62** | +15 | +10 | +11 | +2 | +0 | -2 | +3 | **+116** | +2 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 0.97 | 1.02 | 1.02 | 1.33 | 1.12 | 1.00 | 1.25 | 1.08 | 1.00 | 0.34 | 0.85 |
| *ruido (placebo, %)* | 6.4 | 6.3 | 6.3 | 3.9 | 4.2 | 4.3 | 3.1 | 4.1 | 2.1 | 9.7 | 4.8 |
| cocaina | **+171** | **+181** | **+181** | **+85** | **+63** | +5 | +5 | -10 | -1 | -14 | **-16** |
| anfetamina | **+457** | **+480** | **+480** | **+35** | **+85** | **+41** | **+13** | -7 | +0 | **-29** | +3 |
| isrs | -14 | -11 | -11 | **+53** | **-24** | **-40** | -9 | -6 | -3 | **+40** | -10 |
| reserpina | **-79** | **-82** | **-82** | **-96** | **-89** | **-21** | **-67** | **-13** | +6 | **+33** | -4 |
| haloperidol | **+43** | **+40** | **+40** | +3 | +1 | +2 | +3 | -1 | -1 | +4 | -5 |
| cafeina | **+36** | **+34** | **+34** | **+33** | **+24** | **+70** | **+37** | +11 | -2 | **-29** | +2 |
| nicotina | +16 | +9 | +9 | -9 | -6 | +0 | -1 | +1 | -0 | -9 | +3 |
| morfina | -3 | +10 | +10 | **-26** | **-44** | **-23** | **-16** | -4 | -0 | +9 | +4 |
| benzodiacepina | **-69** | **-67** | **-67** | **-93** | **-86** | **-63** | **-72** | **-29** | +1 | **+49** | **-22** |
| ketamina | **-25** | **-20** | **-20** | **-34** | **-28** | **-28** | **-20** | -3 | -2 | **+43** | -9 |
| clonidina | -13 | -11 | -11 | -9 | **-40** | **-24** | -1 | -9 | -1 | **+85** | -7 |
| psilocibina | +17 | +15 | +15 | +11 | +8 | +6 | +1 | -2 | -1 | -11 | +5 |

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
| dopamina en el putamen (nivel) | 1.00 | 2.3 | 0.16 (-84 %) | 0.70 (-30 %) | 0.10 (-90 %) |
| estriado · vía directa (dMSN) | 0.79 | 13.8 | 0.18 (-77 %) | 0.64 (-19 %) | 0.14 (-82 %) |
| estriado · vía indirecta (iMSN) | 0.63 | 48.5 | 3.96 (+525 %) | 1.20 (+90 %) | 1.40 (+121 %) |
| globo pálido externo | 40.76 | 1.1 | 37.46 (-8 %) | 41.06 (+1 %) | 38.68 (-5 %) |
| núcleo subtalámico | 20.37 | 1.1 | 21.19 (+4 %) | 22.56 (+11 %) | 21.29 (+5 %) |
| salida: GPi y SNr | 59.98 | 0.2 | 62.61 (+4 %) | 60.25 (+0 %) | 62.30 (+4 %) |
| tálamo motor (VA/VL) | 8.15 | 10.6 | 7.73 (-5 %) | 10.35 (+27 %) | 6.73 (-17 %) |
| corteza motora · capa 5 | 4.08 | 5.3 | 4.26 (+4 %) | 4.86 (+19 %) | 3.81 (-7 %) |
| motoneuronas medulares | 2.42 | 29.8 | 3.39 (+40 %) | 2.82 (+16 %) | 2.28 (-6 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.86 | 14.8 | 0.77 (-10 %) | 0.87 (+1 %) | 0.88 (+2 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 10.6 → 16.8 (+6.3) | 7.3 → 10.2 (+3.0) | 10.5 → 18.7 (+8.2) | 7.9 → 12.6 (+4.7) |
| intralaminares derechos | 10.8 → 22.4 (+11.6) | 6.2 → 12.0 (+5.8) | 9.4 → 25.6 (+16.1) | 7.5 → 17.3 (+9.7) |
| sustancia gris periacueductal derecha | 5.3 → 11.2 (+6.0) | 6.3 → 9.5 (+3.2) | 4.3 → 12.2 (+7.9) | 4.8 → 10.2 (+5.4) |
| parabraquial derecho | 5.1 → 10.4 (+5.3) | 4.3 → 7.1 (+2.8) | 5.4 → 11.7 (+6.3) | 4.9 → 9.6 (+4.7) |
| locus coeruleus | 2.5 → 3.5 (+1.0) | 1.3 → 1.8 (+0.5) | 2.4 → 3.7 (+1.3) | 1.8 → 2.4 (+0.6) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 4.09 → 6.34 | 3.70 → 6.23 | 5.94 → 8.38 | 4.65 → 7.32 |
| accumbens · dMSN | 1.00 → 1.32 | 2.52 → 3.42 | 1.56 → 2.07 | 0.01 → 0.07 |
| accumbens · iMSN | 0.90 → 0.62 | 0.38 → 0.58 | 2.49 → 2.04 | 0.51 → 0.84 |
| dopamina en el accumbens (nivel) | 1.06 → 1.47 | 3.17 → 3.73 | 1.45 → 1.96 | 0.18 → 0.26 |
