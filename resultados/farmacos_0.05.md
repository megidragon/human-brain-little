# Reacción a los químicos · escala 0.05

Red de 400.204 neuronas. Cableado, aprendizaje y homeostasis congelados: se mide el efecto agudo.

## A) Matriz fármaco × sistema

Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el fármaco (dosis 1), se esperan 1.5 s y se miden 2.5 s. Las celdas son el cambio en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del placebo (fila «ruido»: cambio cuadrático medio de 6 simulaciones sin fármaco del mismo cerebro con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).

### Tasa de disparo de cada sistema (cambio en %)

| Fármaco | Pir. | L5 ET | PV | VIP | Tálamo | TRN | dMSN | iMSN | GPe | GPi/SNr | Hipoc. | Amíg. | N. DA | N. 5-HT | N. NA | N. ACh | N. HIS | N. ORX | Purk. | Moton. | Simp. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base (Hz)* | 2.9 | 3.6 | 9.0 | 4.1 | 5.1 | 6.8 | 0.8 | 1.0 | 40.3 | 60.0 | 1.3 | 1.5 | 4.9 | 0.7 | 1.3 | 4.0 | 2.0 | 3.1 | 39.3 | 2.0 | 3.0 |
| *ruido (placebo, %)* | 14.4 | 11.9 | 12.8 | 13.4 | 16.8 | 15.1 | 36.6 | 33.3 | 1.0 | 0.3 | 32.7 | 39.6 | 30.9 | 40.3 | 19.8 | 13.6 | 25.7 | 11.0 | 1.4 | 23.0 | 13.5 |
| cocaina | +30 | +34 | **+41** | **+53** | **+126** | **+96** | **+195** | -6 | -2 | -1 | **+146** | **+157** | -15 | **+143** | +23 | -1 | **+78** | -8 | +1 | +50 | -21 |
| anfetamina | +37 | +33 | **+45** | **+47** | **+145** | **+71** | **+314** | -10 | -1 | **-3** | **+297** | **+221** | -28 | **+217** | +10 | +19 | **+88** | +4 | +4 | +54 | -19 |
| isrs | -23 | -17 | -18 | -15 | -10 | +11 | -27 | -2 | -1 | -0 | -60 | -50 | -10 | -27 | -5 | -22 | +5 | -11 | -3 | +16 | -16 |
| levodopa | +5 | +1 | +5 | +3 | +19 | -3 | +84 | -6 | -1 | -1 | +9 | +25 | -22 | +30 | +0 | -0 | +12 | -1 | +1 | +27 | +6 |
| reserpina | **-51** | **-49** | **-50** | **-56** | **-65** | **-62** | -93 | **+131** | -2 | +1 | -48 | -85 | +3 | -33 | -31 | -12 | -76 | -23 | -2 | -17 | +26 |
| haloperidol | +1 | +1 | +1 | -1 | +6 | +2 | -25 | **+220** | **-3** | **+3** | +23 | -7 | -5 | +27 | +15 | -4 | +8 | -5 | -0 | +30 | -10 |
| agonista_d2 | -13 | -11 | -13 | -15 | -21 | -22 | -31 | -30 | -2 | **+2** | -48 | -40 | -26 | -3 | -26 | -7 | -15 | -8 | +0 | +8 | -2 |
| cafeina | **+60** | **+52** | **+67** | **+78** | **+250** | **+85** | **+142** | **+103** | -0 | -1 | **+399** | **+242** | -4 | **+300** | **+113** | **+79** | **+202** | **+39** | **+6** | +58 | -13 |
| nicotina | -9 | -16 | -3 | +10 | +22 | +2 | -39 | -14 | +0 | -0 | -12 | -0 | -7 | +0 | +8 | +3 | -2 | +6 | -0 | +4 | +7 |
| escopolamina | **-62** | **-57** | **-56** | **-66** | **-55** | +33 | -53 | -77 | +1 | **-2** | -86 | -85 | -10 | -13 | -26 | +4 | -12 | -3 | -4 | -27 | -2 |
| fisostigmina | **+44** | +32 | **+52** | **+75** | **+157** | +22 | +15 | **+141** | -2 | **+3** | **+280** | **+223** | +1 | **+140** | +51 | +3 | +54 | +3 | +3 | +25 | -9 |
| morfina | -35 | -32 | -34 | -38 | **-51** | -37 | -75 | -16 | -0 | +1 | -41 | -56 | -11 | -30 | -59 | -17 | -51 | -17 | -3 | -19 | +13 |
| naloxona | +5 | +2 | +5 | +7 | +15 | +5 | -5 | +22 | -0 | +0 | +40 | +8 | -16 | +20 | +18 | +5 | +8 | -1 | +2 | +35 | +1 |
| benzodiacepina | **-77** | **-72** | **-74** | **-85** | **-80** | -30 | -94 | -83 | **-14** | **-17** | -98 | -93 | -49 | -57 | **-64** | **-43** | -68 | **-37** | **-12** | -48 | +8 |
| alcohol | **-60** | **-57** | **-59** | **-68** | **-69** | -39 | -86 | -67 | **-8** | **-10** | -94 | -91 | -34 | -53 | -59 | -30 | -53 | **-33** | **-7** | -40 | +2 |
| ketamina | -18 | -21 | -19 | -21 | -30 | -24 | -45 | -19 | -2 | -0 | -80 | -46 | -19 | -13 | -18 | -15 | -20 | -13 | -2 | -3 | -14 |
| clonidina | -10 | -6 | -4 | -4 | +16 | +24 | -20 | +17 | -1 | -0 | +40 | -23 | -13 | +70 | +5 | -5 | +75 | +6 | -1 | +11 | -29 |
| propranolol | -24 | -22 | -19 | -22 | -17 | -12 | -33 | -10 | +0 | +0 | -33 | -47 | -12 | +13 | +5 | +1 | +3 | -4 | -2 | +9 | -4 |
| psilocibina | +27 | **+55** | +28 | +12 | +28 | **+64** | +41 | +82 | +1 | **+2** | +4 | +77 | -12 | +7 | +8 | -5 | -8 | -10 | **+5** | **+86** | +2 |
| antihistaminico | -21 | -21 | -23 | -23 | -34 | -31 | -24 | +1 | +0 | -0 | -41 | -27 | -16 | +3 | +3 | -9 | +7 | -1 | -1 | +6 | -11 |
| suvorexant | **-67** | **-62** | **-65** | **-75** | **-72** | -35 | -68 | -66 | +1 | -1 | -90 | -86 | -24 | -80 | **-67** | **-53** | **-97** | -24 | -3 | -21 | +14 |
| melatonina | -3 | -5 | -2 | -0 | +2 | +2 | -15 | +10 | -0 | -0 | -10 | -4 | -12 | +23 | -10 | -3 | -3 | -1 | -2 | +13 | +5 |

Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; Simp.: preganglionares simpáticas.

### Concentración de neuromoduladores y sincronía (cambio en %)

| Fármaco | DA estriado | DA accumbens | DA prefrontal | 5-HT corteza | NA corteza | ACh corteza | HIS | ORX | OPI | CV corteza | beta STN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *línea base* | 0.84 | 0.89 | 0.89 | 0.27 | 0.70 | 0.93 | 0.69 | 0.98 | 1.06 | 0.33 | 0.62 |
| *ruido (placebo, %)* | 26.3 | 28.7 | 28.7 | 91.5 | 14.7 | 18.3 | 21.2 | 6.6 | 8.5 | 22.7 | 10.2 |
| cocaina | **+126** | **+136** | **+136** | **+415** | **+201** | +2 | +56 | +1 | -1 | -21 | +1 |
| anfetamina | **+237** | **+265** | **+265** | +216 | **+127** | +16 | **+67** | +5 | +0 | -7 | -2 |
| isrs | -12 | -8 | -8 | +179 | -13 | -22 | +2 | -1 | -3 | +49 | -0 |
| levodopa | +57 | +62 | +62 | +1 | -3 | -4 | +7 | +5 | +1 | +15 | -1 |
| reserpina | **-84** | -84 | -84 | -81 | **-87** | -12 | -50 | -17 | +2 | **+68** | +0 |
| haloperidol | -6 | -3 | -3 | +5 | +9 | -9 | +3 | +0 | +0 | -2 | +5 |
| agonista_d2 | -28 | -27 | -27 | -15 | -29 | -8 | -11 | -3 | +0 | +14 | +23 |
| cafeina | -3 | -3 | -3 | **+358** | **+108** | **+68** | **+146** | **+26** | -1 | -31 | +9 |
| nicotina | -9 | -10 | -10 | +1 | -3 | +3 | -3 | +4 | +2 | +12 | +6 |
| escopolamina | -13 | -9 | -9 | +6 | -16 | -7 | -9 | +1 | +0 | **+90** | -8 |
| fisostigmina | +5 | -3 | -3 | +115 | +40 | **+236** | +43 | +4 | -1 | -33 | +11 |
| morfina | -11 | -12 | -12 | -13 | **-57** | -19 | -30 | -8 | +2 | +40 | -9 |
| naloxona | -6 | -23 | -23 | +15 | +9 | +7 | +7 | +2 | +1 | +5 | +16 |
| benzodiacepina | -47 | -47 | -47 | -76 | **-64** | -43 | -52 | **-24** | +1 | **+80** | -15 |
| alcohol | -34 | -37 | -37 | -62 | **-53** | -34 | -41 | -17 | -0 | **+81** | -1 |
| ketamina | -15 | -21 | -21 | -38 | -21 | -16 | -16 | -4 | -1 | +23 | +5 |
| clonidina | -14 | -11 | -11 | +141 | +1 | -11 | +49 | +6 | -0 | +12 | +11 |
| propranolol | -11 | -16 | -16 | -1 | -7 | -3 | -8 | +0 | +2 | +29 | -11 |
| psilocibina | -13 | -11 | -11 | +8 | -4 | -6 | -5 | -3 | -1 | +2 | -10 |
| antihistaminico | -16 | -16 | -16 | -30 | -9 | -17 | -8 | +2 | +0 | +51 | -3 |
| suvorexant | -15 | -31 | -31 | -67 | **-62** | -54 | **-71** | -12 | +1 | **+115** | -0 |
| melatonina | -12 | -12 | -12 | +30 | -3 | -0 | +6 | +4 | +1 | +3 | +8 |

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
| dopamina en el putamen (nivel) | 0.61 | 17.5 | 0.07 (-88 %) | 0.39 (-36 %) | 0.05 (-91 %) |
| estriado · vía directa (dMSN) | 0.54 | 36.2 | 0.08 (-84 %) | 0.47 (-13 %) | 0.16 (-70 %) |
| estriado · vía indirecta (iMSN) | 1.40 | 4.7 | 4.66 (+232 %) | 2.53 (+80 %) | 1.85 (+32 %) |
| globo pálido externo | 39.98 | 0.6 | 37.14 (-7 %) | 39.82 (-0 %) | 37.94 (-5 %) |
| núcleo subtalámico | 17.46 | 6.3 | 18.95 (+9 %) | 19.84 (+14 %) | 19.26 (+10 %) |
| salida: GPi y SNr | 59.90 | 0.5 | 62.75 (+5 %) | 60.45 (+1 %) | 61.86 (+3 %) |
| tálamo motor (VA/VL) | 5.57 | 17.6 | 4.02 (-28 %) | 6.65 (+19 %) | 5.47 (-2 %) |
| corteza motora · capa 5 | 3.16 | 11.9 | 3.13 (-1 %) | 3.89 (+23 %) | 3.59 (+14 %) |
| motoneuronas medulares | 2.27 | 3.6 | 2.14 (-6 %) | 2.45 (+8 %) | 2.72 (+20 %) |
| potencia beta del subtalámico (13-30 Hz, fracción) | 0.61 | 9.7 | 0.65 (+6 %) | 0.57 (-7 %) | 0.59 (-4 %) |

Sobre la última fila: Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.

## B2) Analgesia

Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa sobre la otra rama descendente.

| Lectura | sin fármaco | morfina | morfina + naloxona | clonidina |
|---|---|---|---|---|
| tálamo VPL derecho | 6.5 → 13.6 (+7.0) | 3.5 → 7.2 (+3.7) | 7.0 → 16.7 (+9.7) | 5.8 → 11.6 (+5.8) |
| intralaminares derechos | 6.9 → 17.4 (+10.5) | 3.7 → 8.4 (+4.7) | 7.3 → 21.2 (+13.9) | 7.2 → 13.5 (+6.4) |
| sustancia gris periacueductal derecha | 5.8 → 10.6 (+4.8) | 6.3 → 8.8 (+2.5) | 5.7 → 11.3 (+5.6) | 5.9 → 8.9 (+3.0) |
| parabraquial derecho | 4.5 → 9.4 (+5.0) | 3.6 → 6.5 (+2.9) | 4.8 → 10.9 (+6.2) | 4.8 → 8.5 (+3.7) |
| locus coeruleus | 1.8 → 2.1 (+0.4) | 0.9 → 0.8 (-0.0) | 2.2 → 2.7 (+0.4) | 1.8 → 1.8 (-0.1) |

## B3) Recompensa bajo fármacos

Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.

| Lectura | sin fármaco | cocaína | haloperidol | reserpina |
|---|---|---|---|---|
| ATV · neuronas de dopamina | 3.21 → 13.25 | 2.92 → 12.75 | 4.02 → 14.45 | 3.69 → 14.45 |
| accumbens · dMSN | 0.43 → 1.56 | 2.20 → 3.28 | 0.43 → 2.06 | 0.02 → 0.20 |
| accumbens · iMSN | 1.15 → 0.67 | 0.79 → 0.58 | 2.28 → 2.13 | 1.63 → 2.19 |
| dopamina en el accumbens (nivel) | 0.63 → 1.66 | 2.10 → 3.40 | 0.80 → 1.80 | 0.11 → 0.27 |
