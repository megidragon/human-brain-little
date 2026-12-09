# Reacción a los químicos · escala 0.05

Red de 400.148 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 3.3 | 4.3 | 10.9 | 5.6 | 9.0 | 10.9 | 0.9 | 1.1 | 40.2 | 60.1 | 3.3 | 2.3 | 4.2 | 2.2 | 2.4 | 4.4 | 3.6 | 3.4 | 40.7 | 2.9 | 2.2 |
| *ruido (placebo, %)* | 5.0 | 2.1 | 4.1 | 4.4 | 4.7 | 2.9 | 9.2 | 11.8 | 0.5 | 0.2 | 12.6 | 12.5 | 4.6 | 6.5 | 8.4 | 5.2 | 4.1 | 13.0 | 1.4 | 9.4 | 19.2 |
| cocaina | **+16** | **+20** | **+20** | **+23** | **+42** | **+34** | **+182** | -31 | -1 | -2 | **+53** | **+100** | -9 | +8 | **-29** | -2 | +6 | -8 | +1 | **+55** | -24 |
| anfetamina | **+26** | **+23** | **+28** | **+25** | **+55** | **+24** | **+312** | **-37** | -0 | **-3** | **+117** | **+148** | **-15** | **+29** | **-27** | +16 | +2 | -10 | +1 | **+51** | -13 |
| isrs | **-28** | **-14** | **-24** | **-20** | **-33** | +3 | **-43** | **-39** | -0 | -1 | **-45** | **-68** | -13 | **-55** | -25 | **-27** | **-14** | -9 | **-4** | +16 | +3 |
| reserpina | **-33** | **-36** | **-38** | **-46** | **-65** | **-73** | **-90** | **+130** | -1 | +1 | -27 | **-85** | **+20** | **-52** | -19 | +2 | **-71** | -18 | -4 | **-61** | +56 |
| haloperidol | +3 | +2 | +2 | +3 | +2 | +0 | +16 | **+138** | -2 | +1 | -1 | +9 | **+32** | +8 | +0 | +2 | -6 | -4 | -0 | +12 | +13 |
| cafeina | **+32** | **+28** | **+29** | **+27** | **+57** | **+15** | **+81** | +24 | +1 | -1 | **+108** | **+86** | +4 | **+37** | +4 | **+32** | **+36** | +13 | +1 | **+35** | -7 |
| nicotina | **-16** | **-16** | -8 | -1 | +11 | -1 | **-32** | **-47** | -0 | +0 | **-38** | -17 | +7 | -3 | -15 | -5 | -4 | +8 | -2 | -14 | +9 |
| morfina | -9 | -4 | -9 | -12 | **-18** | **-10** | **-72** | +2 | -0 | **+2** | -18 | -29 | -9 | **-26** | **-26** | -11 | -8 | -9 | -2 | -2 | +5 |
| benzodiacepina | **-51** | **-41** | **-53** | **-58** | **-59** | **-30** | **-92** | **-54** | **-15** | **-15** | **-77** | **-88** | **-50** | **-49** | **-44** | **-19** | **-13** | +9 | **-13** | **-55** | +23 |
| ketamina | **-17** | **-13** | **-18** | **-20** | **-33** | **-11** | **-49** | **-39** | **-2** | -1 | **-71** | **-49** | -6 | **-39** | -19 | **-19** | **-17** | -7 | -3 | -17 | +10 |
| clonidina | **-27** | **-20** | **-26** | **-28** | **-47** | **-14** | **-40** | **-38** | -0 | -1 | **-50** | **-68** | -8 | **-33** | **-49** | **-24** | -6 | -8 | -3 | -23 | -3 |
| psilocibina | **+15** | **+35** | **+16** | +5 | +14 | **+29** | **+28** | **+39** | +0 | +1 | -19 | **+51** | +3 | +0 | +4 | -4 | +0 | +3 | +2 | **+95** | -4 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 0.89 | 0.96 | 0.96 | 1.11 | 1.24 | 1.09 | 1.05 | 1.12 | 0.89 | 0.32 | 0.73 |
| *ruido (placebo, %)* | 7.8 | 5.7 | 5.7 | 14.8 | 10.3 | 9.6 | 2.8 | 3.3 | 11.9 | 8.9 | 9.1 |
| cocaina | **+156** | **+171** | **+171** | **+99** | **+86** | -2 | +8 | -7 | +1 | -8 | -21 |
| anfetamina | **+326** | **+346** | **+346** | +29 | **+70** | +17 | **+13** | -3 | +1 | -15 | +1 |
| isrs | -12 | -12 | -12 | **+76** | -22 | **-35** | -8 | -5 | -2 | **+45** | -13 |
| reserpina | **-79** | **-82** | **-82** | **-92** | **-86** | -7 | **-50** | -4 | +3 | +10 | **-34** |
| haloperidol | **+35** | **+19** | **+19** | +1 | -2 | +1 | +2 | -4 | -0 | +10 | -16 |
| cafeina | +5 | +3 | +3 | +26 | +4 | **+33** | **+36** | +10 | -1 | **-27** | -6 |
| nicotina | +14 | +6 | +6 | -2 | -13 | -6 | +2 | +3 | +1 | -9 | -24 |
| morfina | -12 | -0 | -0 | -9 | -22 | -17 | -1 | -4 | -1 | +18 | -4 |
| benzodiacepina | **-52** | **-48** | **-48** | -43 | **-41** | **-29** | **-13** | +5 | -0 | +14 | **-32** |
| ketamina | -11 | -1 | -1 | -16 | -15 | -25 | **-12** | -5 | -1 | +26 | -11 |
| clonidina | -6 | -8 | -8 | -10 | **-46** | -24 | -5 | -7 | -1 | **+37** | -3 |
| psilocibina | +1 | +4 | +4 | +7 | +3 | -4 | +5 | -0 | +0 | -2 | -7 |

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
| dopamina en el putamen (nivel) | 0.88 | 3.5 | 0.10 (-88 %) | 0.50 (-43 %) | 0.09 (-90 %) |
| estriado · vía directa (dMSN) | 0.83 | 5.7 | 0.14 (-83 %) | 0.51 (-39 %) | 0.13 (-84 %) |
| estriado · vía indirecta (iMSN) | 0.96 | 2.4 | 4.68 (+386 %) | 2.04 (+112 %) | 1.46 (+52 %) |
| globo pálido externo | 40.21 | 0.8 | 36.73 (-9 %) | 40.02 (-0 %) | 38.43 (-4 %) |
| núcleo subtalámico | 20.25 | 1.0 | 21.08 (+4 %) | 21.69 (+7 %) | 20.99 (+4 %) |
| salida: GPi y SNr | 60.30 | 0.3 | 62.87 (+4 %) | 60.46 (+0 %) | 62.04 (+3 %) |
| tálamo motor (VA/VL) | 7.86 | 4.0 | 6.98 (-11 %) | 8.63 (+10 %) | 6.31 (-20 %) |
| corteza motora · capa 5 | 4.12 | 3.5 | 4.17 (+1 %) | 4.79 (+16 %) | 3.95 (-4 %) |
| motoneuronas medulares | 2.90 | 9.1 | 3.31 (+14 %) | 3.47 (+20 %) | 2.80 (-4 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.72 | 8.1 | 0.62 (-13 %) | 0.64 (-11 %) | 0.64 (-11 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 9.6 → 18.5 (+8.9) | 7.3 → 12.0 (+4.7) | 9.5 → 20.3 (+10.8) | 7.3 → 15.2 (+7.9) |
| intralaminares derechos | 9.8 → 20.6 (+10.8) | 6.2 → 11.8 (+5.6) | 9.0 → 23.6 (+14.6) | 7.7 → 16.8 (+9.1) |
| sustancia gris periacueductal derecha | 4.8 → 10.5 (+5.7) | 5.7 → 8.9 (+3.2) | 4.8 → 11.6 (+6.8) | 4.6 → 9.4 (+4.8) |
| parabraquial derecho | 5.3 → 11.0 (+5.7) | 4.8 → 7.8 (+3.0) | 5.5 → 12.2 (+6.7) | 5.1 → 10.0 (+4.9) |
| locus coeruleus | 2.5 → 3.0 (+0.5) | 1.8 → 1.9 (+0.1) | 2.7 → 2.8 (+0.1) | 1.9 → 1.9 (+0.0) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 3.98 → 6.27 | 3.38 → 4.88 | 4.79 → 7.62 | 4.88 → 6.82 |
| accumbens · dMSN | 1.30 → 1.31 | 3.16 → 3.20 | 0.71 → 1.27 | 0.18 → 0.22 |
| accumbens · iMSN | 1.37 → 0.82 | 1.48 → 1.03 | 2.14 → 2.16 | 2.80 → 2.69 |
| dopamina en el accumbens (nivel) | 1.02 → 1.23 | 2.68 → 2.81 | 1.20 → 1.41 | 0.19 → 0.20 |
