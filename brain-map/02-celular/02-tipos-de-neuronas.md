# 02 · Tipos de neuronas: de la morfología clásica a las taxonomías transcriptómicas

> Cómo se han clasificado las neuronas del cerebro humano: por forma (Cajal), por neurotransmisor y efecto (excitadoras/inhibidoras), por marcadores moleculares (PV, SST, VIP, Lamp5) y, desde ~2018, por perfiles de expresión génica de células individuales (snRNA-seq) integrados con electrofisiología y morfología (Patch-seq).

---

## 1. Anatomía básica de una neurona

| Compartimento | Función | Notas |
|---|---|---|
| **Soma** | Metabolismo, síntesis proteica, integración | Diámetro desde ~5 µm (granulares del cerebelo) hasta >50 µm (Betz, motoneuronas) |
| **Dendritas** | Reciben la mayoría de las sinapsis | En neuronas piramidales: dendrita apical (hacia la superficie pial) + dendritas basales; cubiertas de **espinas dendríticas** (sitio de la mayoría de las sinapsis excitadoras) |
| **Segmento inicial del axón (AIS)** | Zona de disparo del potencial de acción | Alta densidad de canales Na⁺ (Nav1.6); diana de las células en candelabro |
| **Axón** | Conducción del potencial de acción | Mielinizado o no; puede ser local (interneuronas) o de proyección (centímetros) |
| **Terminales presinápticos** | Liberación de neurotransmisor | Botones terminales y *en passant* |

Clasificación morfológica clásica por número de neuritas: **multipolares** (la mayoría en el SNC), **bipolares** (retina, epitelio olfatorio), **pseudounipolares** (ganglios de la raíz dorsal), **unipolares**.

---

## 2. Gran división funcional: excitadoras vs inhibidoras

| | **Excitadoras (glutamatérgicas)** | **Inhibidoras (GABAérgicas)** |
|---|---|---|
| Neurotransmisor | Glutamato | GABA (en médula/tronco también glicina) |
| En la corteza | Neuronas **piramidales** y **estrelladas espinosas** | **Interneuronas** (no espinosas o poco espinosas) |
| Proporción cortical | Mayoría | Minoría; en humanos la fracción de interneuronas es ~2,5 veces mayor que en ratón (Loomba et al. 2022) |
| Axón | Local y de **proyección** (otras áreas, tálamo, tronco, médula) | Mayoritariamente **local** |
| Origen embrionario (corteza) | Progenitores del **palio dorsal** (glía radial de la zona ventricular/subventricular) | **Eminencias ganglionares** del subpalio (MGE, CGE, y en parte POA), migran tangencialmente |

Fuera de la corteza hay neuronas de proyección GABAérgicas (p. ej. **neuronas espinosas medianas** del estriado, **células de Purkinje** del cerebelo, neuronas de la sustancia negra reticulada y del globo pálido).

---

## 3. Catálogo morfológico de tipos neuronales relevantes

| Tipo | Localización | Neurotransmisor | Rasgos distintivos |
|---|---|---|---|
| **Piramidal** | Corteza (capas 2–6), hipocampo (CA1–CA3), amígdala | Glutamato | Soma triangular, dendrita apical con penacho en capa 1, dendritas basales, espinas; axón de proyección. Es el tipo neuronal cortical más abundante |
| **Célula de Betz** | Capa 5 de la corteza motora primaria (área 4 de Brodmann) | Glutamato | Piramidales gigantes (de las mayores neuronas del SNC); axones en el tracto corticoespinal |
| **Estrellada espinosa** | Capa 4 de cortezas sensoriales primarias (p. ej. V1) | Glutamato | Sin dendrita apical prominente; recibe aferencias talámicas |
| **Granular del cerebelo** | Capa granular del cerebelo | Glutamato | Las neuronas más numerosas del encéfalo (gran parte de las ~69 × 10⁹ cerebelosas); 4–5 dendritas cortas; axón → fibras paralelas |
| **Granular del giro dentado** | Hipocampo | Glutamato | Fibras musgosas hacia CA3; población con posible neurogénesis adulta (ver archivo 06) |
| **Célula de Purkinje** | Cerebelo | GABA | Árbol dendrítico plano y enorme en abanico; recibe ~decenas de miles de fibras paralelas y una sola fibra trepadora; única salida de la corteza cerebelosa |
| **Neurona de von Economo (VEN)** | Corteza frontoinsular y cingulada anterior (capa 5) | (Proyección; considerada excitadora) | Soma fusiforme alargado, una dendrita apical y una basal. Presente en humanos y grandes simios (no en otros primates); descrita también en cetáceos y elefantes. Expresa los péptidos neuromedina B y GRP (Allman et al. 2010) |
| **En candelabro (*chandelier*, axo-axónica)** | Corteza, hipocampo | GABA | Terminales axónicos en "cartuchos" verticales que inervan exclusivamente el **segmento inicial del axón** de piramidales |
| **En cesta (*basket*)** | Corteza, hipocampo, cerebelo | GABA | Axón que rodea somas y dendritas proximales (inhibición perisomática). En corteza, mayoritariamente **PV⁺**, de disparo rápido |
| **De Martinotti** | Capas 2–6 de la corteza | GABA | **SST⁺**; axón ascendente hasta la capa 1, donde inhibe dendritas apicales distales de piramidales |
| **Neurogliaforme** | Corteza (sobre todo capa 1) | GABA | Árbol axonal muy denso y local; liberación volumétrica de GABA (GABA_B); marcador moderno **Lamp5** |
| **Bipolar / doble ramillete** | Corteza | GABA | Orientación vertical; muchas son **VIP⁺** |
| **Espinosa mediana (MSN)** | Estriado | GABA | ~95 % de las neuronas estriatales; vías directa (D1) e indirecta (D2) |
| **Neuronas en rosa mosqueta (*rosehip*)** | Capa 1 de la corteza humana | GABA | Descritas en humanos (Boldog et al. 2018); no se ha identificado un equivalente claro en ratón |

---

## 4. Interneuronas corticales: los grandes grupos moleculares

Casi todas las interneuronas neocorticales pertenecen a tres poblaciones prácticamente no solapadas (Tremblay, Lee & Rudy 2016), que las taxonomías transcriptómicas subdividen en cinco/seis "subclases":

| Grupo / subclase | Origen | Morfologías típicas | Diana principal | Firma funcional |
|---|---|---|---|---|
| **PV (parvalbúmina, *Pvalb*)** | MGE | Cesta; **candelabro** (a menudo agrupadas aparte) | Soma y AIS de piramidales | Disparo rápido (*fast-spiking*), sin adaptación; generan **oscilaciones gamma**; inhibición *feed-forward* y *feedback* rápida |
| **SST (somatostatina, *Sst*)** | MGE | **Martinotti**, otras no-Martinotti | Dendritas distales (capa 1) | Disparo con adaptación; controlan la integración dendrítica |
| **VIP (*Vip*)** — grupo 5HT3aR | CGE | Bipolares, doble ramillete | **Otras interneuronas** (sobre todo SST) | **Desinhibición**: al inhibir SST liberan las dendritas de piramidales; reclutadas por estados conductuales (atención, locomoción) |
| **Lamp5** — grupo 5HT3aR | CGE | **Neurogliaformes**, células de capa 1 | Capa 1, inhibición lenta difusa | GABA_A lento + GABA_B |
| **Sncg** — grupo 5HT3aR | CGE | Diversas (muchas CCK⁺) | Variable | — |

Circuito canónico resumido: **VIP ⊣ SST ⊣ dendrita piramidal**, y **PV ⊣ soma/AIS piramidal**. En la corteza humana, Loomba et al. (2022, *Science*), mediante conectómica por microscopía electrónica, encontraron un aumento ~2,5× en la proporción de interneuronas respecto al ratón y una **red interneurona→interneurona ~10 veces más expandida**, debida sobre todo a tipos que inervan preferentemente otras interneuronas (p. ej. de morfología bipolar).

---

## 5. Taxonomías transcriptómicas modernas

### 5.1 Lógica

La secuenciación de ARN de **núcleo único (snRNA-seq)** permite medir la expresión de miles de genes en cientos de miles o millones de núcleos de tejido post mortem. Algoritmos de agrupamiento definen **tipos transcriptómicos** organizados jerárquicamente:

**Clase** (glutamatérgica / GABAérgica / no neuronal) → **Subclase** (p. ej. L2/3 IT, L5 ET, Pvalb, Sst, Vip, Lamp5…) → **Supertipo** → **Tipo / clúster**.

Nomenclatura típica de excitadoras corticales por **proyección**: **IT** (intratelencefálicas, proyectan a otras áreas corticales y estriado), **ET** (extratelencefálicas, p. ej. corticoespinales, equivalentes a las de Betz), **CT** (corticotalámicas, capa 6), **NP** (*near-projecting*), **L6b**.

### 5.2 Hitos

| Estudio | Material | Resultado principal |
|---|---|---|
| **Tasic et al. 2018**, *Nature* | Ratón, V1 y corteza motora anterolateral | **133** tipos transcriptómicos; referencia para comparar especies |
| **Hodge et al. 2019**, *Nature* (Allen Institute) | Humano, **giro temporal medio (MTG)**, snRNA-seq | **75 tipos**: **45 inhibitorios, 24 excitadores, 6 no neuronales**. Arquitectura celular conservada con el ratón, pero con divergencias sustanciales en proporciones, distribución laminar, expresión génica (p. ej. de receptores de serotonina) y morfología |
| **Berg et al. 2021**, *Nature* | Humano, Patch-seq en tejido neuroquirúrgico | Diversificación de neuronas glutamatérgicas **supragranulares (L2/3)**: 5 tipos con correspondencia morfología–fisiología–transcriptoma; la expansión de las capas superiores humanas va acompañada de mayor diversidad celular |
| **Paquete BICCN, *Science* (13 oct 2023)** | Humano y primates no humanos | ~21 artículos (Science, Science Advances, Science Translational Medicine) del **BRAIN Initiative Cell Census Network**; >3.000 tipos celulares en el cerebro humano |
| **Siletti et al. 2023**, *Science* 382:eadd7046 | 3 donantes adultos, **>3 millones de núcleos**, ~100 disecciones de prosencéfalo, mesencéfalo y rombencéfalo | **31 superclústeres, 461 clústeres y 3.313 subclústeres**, organizados en gran medida según su **origen del desarrollo**. El **tronco encefálico y el hipotálamo** muestran mayor diversidad neuronal que la corteza cerebral |
| **Jorstad et al. 2023**, *Science* | MTG de humano, chimpancé, gorila, macaco y tití (>570.000 núcleos) | Tipos celulares del MTG **muy conservados** en ~40 millones de años de evolución primate; composición y posición compartidas entre grandes simios; solo **unos pocos cientos de genes** con patrón específicamente humano |
| **Johansen et al. 2023**, *Science* | Corteza humana, múltiples donantes | Variación interindividual en abundancia y expresión de tipos celulares |
| **Gabitto et al. 2024**, *Nat Neurosci* (SEA-AD) | MTG de 84 donantes con espectro de patología de Alzheimer | Atlas multimodal de referencia; pérdida temprana de OPC y posterior de neuronas excitadoras y subtipos inhibitorios Pvalb⁺ y Vip⁺ |

> Precisión sobre cifras: la prensa reportó "más de 3.000" o "3.300" tipos; la formulación técnica de Siletti et al. es **461 clústeres y 3.313 subclústeres**. Que un subclúster transcriptómico sea un "tipo celular" con identidad funcional propia es una cuestión abierta.

### 5.3 Qué aportan y qué no
- **Aportan**: un "censo" reproducible, marcadores genéticos para acceder a cada tipo (vectores virales, potenciadores específicos), homologías entre especies, mapas de vulnerabilidad en enfermedad.
- **Limitaciones**: snRNA-seq post mortem pierde ARN citoplasmático y dendrítico; el número de tipos depende de la profundidad de muestreo y de los umbrales estadísticos; los límites entre tipos pueden ser continuos (gradientes) más que discretos.

---

## 6. Patch-seq: uniendo forma, función y genes

**Patch-seq** = registro electrofisiológico de *patch-clamp* en célula completa + relleno con biocitina para reconstruir la morfología + aspiración del contenido citoplasmático para secuenciar su ARN. Así se asigna a cada neurona registrada su **tipo morfo-eléctrico-transcriptómico ("met-type")**.

- **Gouwens et al. 2020** (*Cell*): >4.200 registros Patch-seq de interneuronas GABAérgicas de corteza visual de ratón; la mayoría de los tipos transcriptómicos ocupan posiciones laminares específicas y tienen propiedades electrofisiológicas y morfológicas consistentes; definen **al menos 20 met-types** congruentes.
- En humanos se aplica a **tejido neuroquirúrgico** (resecciones por epilepsia o tumores), que permite registros en neuronas vivas (Berg et al. 2021; trabajos posteriores del Allen Institute sobre interneuronas humanas y de capa 1).
- Ha mostrado que los tipos transcriptómicos humanos y de ratón homólogos pueden **diferir en morfología y fisiología** (p. ej. dendritas mayores, propiedades de membrana distintas en L2/3 humanas).

---

## 7. Resumen

- Clasificación **morfológica** (Cajal) → **neuroquímica** (glutamato/GABA; PV/SST/VIP/Lamp5) → **transcriptómica** (cientos a miles de tipos) → **multimodal** (Patch-seq, met-types).
- El cerebro humano adulto contiene, según la taxonomía de Siletti et al. 2023, **461 clústeres / 3.313 subclústeres** de células; la mayor diversidad neuronal se encuentra en estructuras subcorticales.
- Las especializaciones humanas son sobre todo **cuantitativas** (proporciones, tamaño, expresión de cientos de genes, conectividad entre interneuronas) más que la invención de tipos completamente nuevos; las neuronas de von Economo y las células *rosehip* son ejemplos de tipos con distribución filogenética restringida.

---

## Referencias

1. Tremblay R, Lee S, Rudy B (2016). GABAergic interneurons in the neocortex: from cellular properties to circuits. *Neuron* 91(2):260–292. DOI: 10.1016/j.neuron.2016.06.033. https://pmc.ncbi.nlm.nih.gov/articles/PMC4980915/
2. Tasic B, Yao Z, Graybuck LT, et al. (2018). Shared and distinct transcriptomic cell types across neocortical areas. *Nature* 563:72–78. DOI: 10.1038/s41586-018-0654-5.
3. Hodge RD, Bakken TE, Miller JA, et al. (2019). Conserved cell types with divergent features in human versus mouse cortex. *Nature* 573(7772):61–68. DOI: 10.1038/s41586-019-1506-7. https://pmc.ncbi.nlm.nih.gov/articles/PMC6919571/
4. Berg J, Sorensen SA, Ting JT, et al. (2021). Human neocortical expansion involves glutamatergic neuron diversification. *Nature* 598:151–158. DOI: 10.1038/s41586-021-03813-8. https://pmc.ncbi.nlm.nih.gov/articles/PMC8494638/
5. Siletti K, Hodge R, Mossi Albiach A, et al. (2023). Transcriptomic diversity of cell types across the adult human brain. *Science* 382(6667):eadd7046. DOI: 10.1126/science.add7046. Taxonomía: https://brain-map.org/our-research/cell-type-taxonomies/whole-human-brain-taxonomy ; https://alleninstitute.github.io/abc_atlas_access/descriptions/WHB-taxonomy.html
6. Jorstad NL, Song JHT, Exposito-Alonso D, et al. (2023). Comparative transcriptomics reveals human-specific cortical features. *Science* 382(6667):eade9516. DOI: 10.1126/science.ade9516. https://pmc.ncbi.nlm.nih.gov/articles/PMC10659116/
7. Johansen N, Somasundaram S, Travaglini KJ, et al. (2023). Interindividual variation in human cortical cell type abundance and expression. *Science* 382:eadf2359. DOI: 10.1126/science.adf2359.
8. Human Cell Atlas / BICCN. BICCN collection (paquete Science, octubre 2023). https://humancellatlas.org/biccn-collection ; nota de prensa AAAS/EurekAlert: https://www.eurekalert.org/news-releases/1004054
9. Gabitto MI, Travaglini KJ, Rachleff VM, et al. (2024). Integrated multimodal cell atlas of Alzheimer's disease. *Nature Neuroscience* 27(12):2366–2383. DOI: 10.1038/s41593-024-01774-5. https://pubmed.ncbi.nlm.nih.gov/39402379/
10. Gouwens NW, Sorensen SA, Baftizadeh F, et al. (2020). Integrated morphoelectric and transcriptomic classification of cortical GABAergic cells. *Cell* 183(4):935–953. DOI: 10.1016/j.cell.2020.09.057. https://pmc.ncbi.nlm.nih.gov/articles/PMC7781065/
11. Loomba S, Straehle J, Gangadharan V, et al. (2022). Connectomic comparison of mouse and human cortex. *Science* 377(6602):eabo0924. DOI: 10.1126/science.abo0924. https://pubmed.ncbi.nlm.nih.gov/35737810/
12. Allman JM, Tetreault NA, Hakeem AY, et al. (2010). The von Economo neurons in frontoinsular and anterior cingulate cortex in great apes and humans. *Brain Structure and Function* 214:495–517. DOI: 10.1007/s00429-010-0254-0. https://link.springer.com/article/10.1007/s00429-010-0254-0
13. Boldog E, Bakken TE, Hodge RD, et al. (2018). Transcriptomic and morphophysiological evidence for a specialized human cortical GABAergic cell type. *Nature Neuroscience* 21:1185–1195. DOI: 10.1038/s41593-018-0205-2.
14. Scientific American (2023). This is the largest map of the human brain ever made. https://www.scientificamerican.com/article/this-is-the-largest-map-of-the-human-brain-ever-made/
