# 04 · Estructuras subcorticales del prosencéfalo

> Ganglios basales, tálamo, hipotálamo, sistema límbico, claustro y prosencéfalo basal. Las conexiones se describen en el nivel macroscópico/de sistemas.

---

## 1. Ganglios basales

### 1.1 Componentes

| Estructura | Subdivisión | Notas |
|---|---|---|
| **Estriado** | **Dorsal**: núcleo caudado (cabeza, cuerpo, cola) + putamen; **ventral**: núcleo accumbens + tubérculo olfatorio | Principal núcleo de entrada. ~95 % son **neuronas espinosas medianas (NEM/MSN)** GABAérgicas; interneuronas colinérgicas (TANs) y GABAérgicas (PV, SOM/NPY). Organización en **estriosomas** (parches) y **matriz** |
| **Globo pálido** | **Externo (GPe)** e **interno (GPi)**; pálido ventral | GPi = principal núcleo de salida (con SNr) |
| **Núcleo subtalámico (NST)** | Diencefálico por origen | Único núcleo glutamatérgico (excitador) del circuito |
| **Sustancia negra** (mesencéfalo) | **Pars compacta (SNc)**: dopaminérgica; **pars reticulata (SNr)**: GABAérgica de salida | La SNc degenera en la enfermedad de Parkinson |
| Términos | **Lentiforme** = putamen + globo pálido; **cuerpo estriado** (clásico) = caudado + lentiforme | |

### 1.2 Circuitos paralelos cortico-ganglio basal-tálamo-corticales

Alexander, DeLong y Strick (1986) propusieron **circuitos paralelos funcionalmente segregados** [1]:

| Circuito | Corteza de origen | Estriado | Tálamo | Función |
|---|---|---|---|---|
| Motor | M1, AMS, premotora, S1 | Putamen | VL (VLo), VA | Movimiento |
| Oculomotor | FEF, CPF dl, parietal posterior | Cuerpo del caudado | VA, MD | Sacadas |
| Prefrontal dorsolateral | CPF dl | Cabeza dorsolateral del caudado | VA, MD | Funciones ejecutivas |
| Orbitofrontal lateral | COF lateral | Caudado ventromedial | VA, MD | Conducta social, inhibición |
| Límbico/cíngulo anterior | Cíngulo anterior, COF medial | Estriado ventral (accumbens) | MD | Motivación, recompensa |

La visión moderna añade **espirales** estriado–nigro–estriatales que conectan circuitos límbicos → asociativos → motores, e interacciones con cerebelo.

### 1.3 Vías directa, indirecta e hiperdirecta

```mermaid
graph LR
  CX[Corteza] -->|Glu +| STR[Estriado]
  CX -->|Glu + hiperdirecta| STN[NST]
  STR -->|"GABA − (D1, directa)"| GPi[GPi / SNr]
  STR -->|"GABA − (D2, indirecta)"| GPe[GPe]
  GPe -->|GABA −| STN
  STN -->|Glu +| GPi
  STN -->|Glu +| GPe
  GPi -->|GABA −| TH[Tálamo VA/VL]
  TH -->|Glu +| CX
  SNc[SNc dopamina] -->|D1 excita| STR
  SNc -->|D2 inhibe| STR
```

| Vía | Trayecto | Efecto neto sobre el tálamo/corteza |
|---|---|---|
| **Directa** | Corteza → NEM D1 (sustancia P, dinorfina) → GPi/SNr → tálamo | Desinhibe el tálamo → **facilita** el movimiento seleccionado |
| **Indirecta** | Corteza → NEM D2 (encefalina) → GPe → NST → GPi/SNr → tálamo | Aumenta la inhibición del tálamo → **suprime** movimientos competidores |
| **Hiperdirecta** | Corteza (motora, AMS, CPF inferior) → **NST** → GPi/SNr | Excitación rápida y amplia de la salida → **freno global** ("stop"), más rápida que la vía por el estriado [3] |

- La **dopamina** de la SNc excita (D1) la vía directa e inhibe (D2) la indirecta: ambos efectos favorecen el movimiento. Su pérdida → hiperactividad de la salida GPi/SNr → **hipocinesia** (Parkinson). La hiperactividad relativa de la vía directa o lesión del NST → **hipercinesias** (Huntington temprano: pérdida de NEM D2; hemibalismo por lesión del NST) — modelo "tasa" de Albin, Young & Penney (1989) y DeLong (1990) [2, 4].
- Modelo de **centro–periferia** de Nambu: la señal hiperdirecta inhibe primero ampliamente; la directa libera el programa seleccionado; la indirecta "recorta" el resto [3].
- **Limitaciones del modelo clásico:** colateralización de NEM D1 en GPe, poblaciones arkypallidales del GPe que proyectan al estriado, coactivación de ambas vías durante el movimiento, oscilaciones β patológicas en Parkinson. La estimulación cerebral profunda (ECP) del NST o del GPi es tratamiento establecido.

---

## 2. Tálamo

Masa diencefálica par (~3 cm anteroposterior), a ambos lados del III ventrículo, unidas a menudo por la adhesión intertalámica. La **lámina medular interna** (en Y) lo divide en grupos anterior, medial y lateral; el **núcleo reticular** (GABAérgico) lo envuelve lateralmente y no proyecta a la corteza.

### 2.1 Núcleos principales

| Grupo | Núcleo | Aferencias principales | Proyección cortical | Función |
|---|---|---|---|---|
| Anterior | **Anterior (AN)** | Cuerpos mamilares (tracto mamilotalámico), subículo | Cíngulo anterior/posterior, retrosplenial | Memoria (circuito de Papez); células de dirección de cabeza |
| Medial | **Mediodorsal (MD)** | Amígdala, pálido ventral, COF, CPF | Corteza prefrontal | Funciones ejecutivas, memoria de trabajo, emoción |
| Lateral – ventral | **Ventral anterior (VA)** | GPi, SNr | Premotora, AMS, CPF | Motor (ganglios basales) |
| | **Ventral lateral (VL)** | Cerebelo (núcleo dentado, vía tracto dentatotalámico) — VLp; GPi — VLa | M1, premotora | Motor; diana de ECP (Vim) en temblor esencial |
| | **Ventral posterolateral (VPL)** | Lemnisco medial, tracto espinotalámico | S1 (cuerpo) | Somatosensación del cuerpo |
| | **Ventral posteromedial (VPM)** | Lemnisco trigeminal; gusto (VPMpc) | S1 (cara); ínsula/opérculo (gusto) | Somatosensación facial, gusto |
| Lateral – dorsal | **Lateral dorsal (LD)**, **lateral posterior (LP)** | Colículo superior, corteza parietal | Parietal, cíngulo | Integración/atención |
| Posterior | **Pulvinar** | Colículo superior, corteza visual y asociativa | Parietal, temporal, occipital | Atención visual, sincronización cortico-cortical |
| Metatálamo | **Cuerpo geniculado lateral (CGL/LGN)** | Retina (tracto óptico); 6 capas (magno 1–2, parvo 3–6, konio interlaminar) | V1 (radiaciones ópticas) | Visión |
| | **Cuerpo geniculado medial (CGM/MGN)** | Colículo inferior (brazo) | A1 (radiaciones auditivas) | Audición |
| Intralaminares | **Centromediano (CM)**, parafascicular (Pf), centrolateral | Formación reticular, GP, cerebelo | Estriado y corteza difusa | Alerta, atención; CM-Pf → estriado |
| Línea media | Paraventricular, reuniens | Hipotálamo, tronco | Hipocampo, CPF, amígdala | Motivación, comunicación CPF–hipocampo |
| — | **Reticular (TRN)** | Colaterales tálamo-corticales y cortico-talámicas | Otros núcleos talámicos (no corteza) | Compuerta atencional, husos de sueño |

### 2.2 Principios funcionales

- **Relés de primer orden** (CGL, VPL/VPM, CGM): reciben "impulsores" (drivers) de vías ascendentes y los transmiten a corteza primaria.
- **Relés de orden superior** (pulvinar, MD, LP, POm): reciben impulsores de la **capa V cortical** y forman vías **transtalámicas** cortico-tálamo-corticales; constituyen la mayor parte del tálamo [5, 6].
- Modos de disparo **tónico** (transmisión) vs. **en ráfagas** (canales de Ca²⁺ tipo T; sueño de ondas lentas, alerta "despertador").
- Prácticamente toda la información que llega a la corteza (excepto la olfatoria) pasa por el tálamo.

---

## 3. Hipotálamo

Pequeño (~4 g, <1 % del encéfalo; cifra de manual), bajo el surco hipotalámico, formando suelo y paredes inferiores del III ventrículo. Límites: lámina terminal/quiasma (anterior), cuerpos mamilares (posterior). Integra el **sistema nervioso autónomo**, el **sistema endocrino** (vía hipófisis) y conductas motivadas de supervivencia [7].

### 3.1 Organización

- **Zonas mediolaterales:** periventricular, medial, lateral (separadas por el fórnix).
- **Regiones rostrocaudales:** preóptica, supraóptica (anterior), tuberal (media), mamilar (posterior).

### 3.2 Núcleos y funciones

| Región | Núcleo | Función principal |
|---|---|---|
| Preóptica | **Preóptico medial (MPO)**, **preóptico mediano (MnPO)** | Termorregulación (sensores de calor), conducta sexual/parental; MnPO: sed y osmorregulación |
| | **Ventrolateral preóptico (VLPO)** | **Promoción del sueño** (GABA/galanina inhibe sistemas de alerta: "interruptor flip-flop") |
| | **Núcleos sexualmente dimórficos (INAH 1–4)** | Diferencias por sexo |
| Anterior/supraóptica | **Supraquiasmático (NSQ)** | **Reloj circadiano maestro**; aferencia retinohipotalámica (células ganglionares con melanopsina) |
| | **Supraóptico (SON)** y **paraventricular magnocelular (PVN)** | Síntesis de **vasopresina (ADH)** y **oxitocina** → neurohipófisis |
| | **Paraventricular parvocelular** | CRH (eje HPA, estrés), TRH; neuronas preautonómicas hacia tronco y médula |
| | Anterior | Termorregulación (disipación de calor) |
| Tuberal | **Arcuato (infundibular)** | Neuronas **AgRP/NPY** (orexigénicas) y **POMC/CART** (anorexigénicas) sensibles a leptina, insulina, grelina; GHRH, dopamina (inhibe prolactina), kisspeptina/GnRH |
| | **Ventromedial (VMH)** | Saciedad/glucosa, defensa y agresión (subdivisión ventrolateral), conducta sexual femenina |
| | **Dorsomedial (DMH)** | Ritmos circadianos de alimentación, termogénesis |
| | **Hipotálamo lateral (LH)** | Hambre, recompensa; neuronas de **orexina/hipocretina** (vigilia; su pérdida → **narcolepsia tipo 1**) y de **MCH** (sueño REM, balance energético) |
| | **Eminencia media** | Órgano circunventricular; liberación de hormonas hipofisiotrópicas al sistema porta hipofisario |
| Mamilar | **Cuerpos mamilares** | Memoria (circuito de Papez; lesión en síndrome de Wernicke-Korsakoff) |
| | **Tuberomamilar** | Única fuente de **histamina** cerebral → vigilia |
| | Hipotálamo posterior | Conservación/producción de calor, alerta |

**Hipófisis:** adenohipófisis (control por factores liberadores vía sistema porta) y neurohipófisis (axones del SON/PVN; tracto hipotálamo-hipofisario).

---

## 4. Sistema límbico

Concepto funcional (Broca 1878: lóbulo límbico; Papez 1937: circuito de la emoción; MacLean 1952: "sistema límbico"). Hoy se considera heterogéneo: incluye estructuras para memoria (hipocampo) y emoción (amígdala), y la noción de un sistema unitario para la emoción está cuestionada.

### 4.1 Circuito de Papez

```mermaid
graph LR
  HC[Hipocampo / subículo] -->|Fórnix| MB[Cuerpos mamilares]
  MB -->|Tracto mamilotalámico de Vicq d'Azyr| AN[Núcleo anterior del tálamo]
  AN -->|Radiaciones talámicas anteriores| CG[Giro del cíngulo]
  CG -->|Cíngulo - fascículo| PHG[Giro parahipocampal / entorrinal]
  PHG -->|Vía perforante| HC
```

Hoy se interpreta principalmente como un circuito de **memoria episódica y navegación**, más que de emoción.

### 4.2 Formación hipocampal

- **Componentes:** giro dentado (GD), **cuerno de Ammon** (CA1–CA4; CA4 = hilio), **subículo** (con pre- y parasubículo); conectado con la **corteza entorrinal**.
- **Anatomía macroscópica:** en el suelo del asta temporal del ventrículo lateral; cabeza (pes hippocampi, con digitaciones), cuerpo y cola. La **fimbria** → pilares del **fórnix** → cuerpo → columnas → cuerpos mamilares (fórnix poscomisural) y septum/prosencéfalo basal (precomisural).
- **Circuito trisináptico:** corteza entorrinal (capa II) → vía perforante → **GD** (células granulares) → fibras musgosas → **CA3** (con colaterales recurrentes; completado de patrones) → colaterales de Schaffer → **CA1** → subículo → entorrinal (capas V/VI) / fórnix. Vía directa capa III → CA1 (temporoamónica).
- **Funciones:** consolidación de memoria declarativa (episódica) — caso H.M. (resección temporal medial bilateral, 1953); **células de lugar** (O'Keefe), y en la entorrinal **células de rejilla** (Moser); separación (GD) y completado (CA3) de patrones. Neurogénesis adulta en GD en humanos: controvertida.
- **Vulnerabilidad:** CA1 (sector de Sommer) a hipoxia; esclerosis hipocampal en epilepsia temporal; atrofia temprana en Alzheimer.

### 4.3 Amígdala

Complejo nuclear en el polo anterior del lóbulo temporal medial, anterosuperior a la cabeza del hipocampo y al asta temporal.

| Grupo | Núcleos | Papel |
|---|---|---|
| **Basolateral (BLA)** | Lateral, basal, basal accesorio | Entrada sensorial (tálamo, corteza); aprendizaje asociativo (condicionamiento del miedo), valor |
| **Centromedial** | Central (CeA), medial | Salida hacia hipotálamo y tronco: respuestas autonómicas, endocrinas, conductuales (congelación) |
| **Cortical/superficial** | Cortical, núcleo del tracto olfatorio lateral | Olfacción, feromonas (en roedores) |
| Masas intercaladas | Células GABAérgicas | Extinción |

- **Eferencias:** **estría terminal** (→ núcleo del lecho de la estría terminal [BNST, "amígdala extendida"], hipotálamo) y **vía amigdalófuga ventral** (→ hipotálamo, tálamo MD, tronco).
- **Funciones:** detección de saliencia/amenaza, aprendizaje emocional, modulación de la consolidación de memoria (con hipocampo), reconocimiento de expresiones de miedo; recompensa. Lesión bilateral: síndrome de **Klüver-Bucy** (en monos); paciente S.M. (Urbach-Wiethe) con ausencia de miedo.

### 4.4 Corteza del cíngulo y fórnix

- **Cíngulo anterior (CCA)**: subgenual (25), pregenual (24, 32) — emoción y autonómica; **dorsal/medio (MCC)** — control, conflicto, dolor, red de saliencia.
- **Cíngulo posterior (23, 31) y retrosplenial (26, 29, 30)** — red por defecto, memoria, orientación espacial.
- **Fascículo del cíngulo**: haz de asociación en la sustancia blanca del giro del cíngulo (ver `06-...`).
- **Fórnix**: principal eferencia del hipocampo; ~1,2 millones de fibras por lado (cifra de manual; véanse Nieuwenhuys et al.) [9]. Su lesión bilateral (p. ej., quirúrgica en tumores del III ventrículo) causa amnesia.

### 4.5 Otras estructuras relacionadas

Septum (núcleos septales), núcleo accumbens, habénula (epitálamo; codificación de "recompensa negativa", proyecta vía fascículo retroflejo al núcleo interpeduncular y regula VTA/rafe), núcleos talámicos anteriores y MD, ínsula y COF.

---

## 5. Claustro

- Lámina delgada e irregular de sustancia gris entre la **cápsula externa** (medial, junto al putamen) y la **cápsula extrema** (lateral, junto a la ínsula) [8].
- Tiene **conexiones recíprocas con prácticamente toda la corteza** y con estructuras subcorticales; densidad de conexión muy alta por volumen.
- **Funciones propuestas:** Crick y Koch (2005) lo propusieron como un "director de orquesta" que integraría información perceptiva, cognitiva y motora para generar percepciones conscientes unificadas [8] — hipótesis especulativa. Trabajos posteriores en roedores sugieren papeles en atención, control de la actividad cortical (inhibición de proyección amplia por interneuronas corticales), saliencia y ondas lentas del sueño.

---

## 6. Prosencéfalo basal

Conjunto de estructuras ventrales y mediales al estriado, por debajo de la comisura anterior:

| Estructura | Neurotransmisor | Proyección/función |
|---|---|---|
| **Núcleo basal de Meynert (Ch4)** | Acetilcolina | Toda la neocorteza y amígdala; atención, plasticidad; degeneración temprana en Alzheimer y demencia con cuerpos de Lewy (base de los inhibidores de colinesterasa) |
| **Septum medial (Ch1)** y **banda diagonal de Broca** vertical (Ch2) y horizontal (Ch3) | ACh y GABA | Hipocampo (vía fórnix): **ritmo theta**; bulbo olfatorio (Ch3) |
| **Sustancia innominada**, pálido ventral | GABA, ACh | Recompensa, motivación |
| **Núcleo del lecho de la estría terminal (BNST)** | GABA, neuropéptidos | Ansiedad sostenida, estrés ("amígdala extendida") |
| **Núcleo accumbens** (estriado ventral) | GABA (MSN) | Motivación, recompensa (recibe dopamina del VTA) |
| **Islas de Calleja**, tubérculo olfatorio | — | Olfacción/recompensa |

Nomenclatura Ch1–Ch6 de Mesulam para los grupos colinérgicos (Ch5–Ch6 = pedunculopontino y laterodorsal tegmental, en el tronco).

---

## Referencias

1. Alexander GE, DeLong MR, Strick PL (1986). Parallel organization of functionally segregated circuits linking basal ganglia and cortex. *Annual Review of Neuroscience* 9:357–381. DOI: 10.1146/annurev.ne.09.030186.002041
2. DeLong MR (1990). Primate models of movement disorders of basal ganglia origin. *Trends in Neurosciences* 13(7):281–285. DOI: 10.1016/0166-2236(90)90110-V
3. Nambu A, Tokuno H, Takada M (2002). Functional significance of the cortico–subthalamo–pallidal "hyperdirect" pathway. *Neuroscience Research* 43(2):111–117.
4. Albin RL, Young AB, Penney JB (1989). The functional anatomy of basal ganglia disorders. *Trends in Neurosciences* 12(10):366–375.
5. Usrey WM, Sherman SM (2019). Corticofugal circuits: communication lines from the cortex to the rest of the brain. *Journal of Comparative Neurology* 527(3):640–650. DOI: 10.1002/cne.24423
6. Sherman SM (2007). The thalamus is more than just a relay. *Current Opinion in Neurobiology* 17(4):417–422. Copia: https://confluence.cornell.edu/download/attachments/89461995/Sherman%202007,%20Thalamus%20is%20more%20than%20just%20a%20relay.pdf
7. Saper CB, Lowell BB (2014). The hypothalamus. *Current Biology* 24(23):R1111–R1116. DOI: 10.1016/j.cub.2014.10.023
8. Crick FC, Koch C (2005). What is the function of the claustrum? *Philosophical Transactions of the Royal Society B* 360(1458):1271–1279. DOI: 10.1098/rstb.2005.1661
9. Nieuwenhuys R, Voogd J, van Huijzen C. *The Human Central Nervous System*, 4.ª ed. Springer, 2008.
10. Kandel ER, Koester JD, Mack SH, Siegelbaum SA (eds.). *Principles of Neural Science*, 6.ª ed. McGraw-Hill, 2021 (ganglios basales, hipotálamo, memoria).
11. Papez JW (1937). A proposed mechanism of emotion. *Archives of Neurology and Psychiatry* 38(4):725–743.
