# ¿Qué es la conectómica?

> Última actualización: 2026-12-07

La **conectómica** es el estudio sistemático del **conectoma**: el mapa completo de conexiones de un sistema nervioso. El término lo propusieron de forma independiente Olaf Sporns, Giulio Tononi y Rolf Kötter (PLoS Computational Biology, 2005) y Patric Hagmann (tesis doctoral, 2005). La idea central es que la función de un circuito neural depende de su "diagrama de cableado" y que este puede medirse, almacenarse como un grafo y analizarse cuantitativamente.

En 2025, *Nature Methods* eligió la **conectómica basada en microscopía electrónica** como su "Method of the Year 2025", citando sobre todo el conectoma completo de *Drosophila* (FlyWire) y el milímetro cúbico de corteza de ratón (MICrONS).

---

## 1. Escalas del conectoma

| Escala | Unidad (nodo) | Arista | Resolución típica | Técnica principal | Ejemplo |
|---|---|---|---|---|---|
| **Macro** | Región cerebral / parcela (~10²–10³ por cerebro) | Haces de sustancia blanca; correlaciones funcionales | 1–2 mm (MRI clínica); ~1 mm o menos (HCP 7T) | Tractografía por dMRI, fMRI en reposo | Human Connectome Project, UK Biobank |
| **Meso** | Tipo celular o población de neuronas | Proyecciones axonales entre áreas | 1–50 µm | Trazadores virales/anterógrados, MAPseq, microscopía de lámina de luz, fMOST | Allen Mouse Brain Connectivity Atlas (Oh et al. 2014) |
| **Micro** | Neurona individual | Sinapsis individual | ~4–40 nm por vóxel | Microscopía electrónica serial (ssEM, SBEM, FIB-SEM), microscopía de expansión | C. elegans, FlyWire, MICrONS, H01 |

Notas:
- El conectoma **macroscópico** es inferencial: la dMRI no ve axones, sino la difusión anisotrópica del agua; no indica dirección (aferente/eferente) ni distingue sinapsis.
- El conectoma **mesoscópico** da la dirección y la fuerza de las proyecciones, pero no qué neurona contacta con cuál.
- Solo el **microscópico** resuelve sinapsis individuales. Para mamíferos solo existen fragmentos (≤ ~1 mm³).

---

## 2. Métodos de adquisición

### 2.1 Microscopía electrónica en volumen (EM)

La EM es el "patrón oro" porque resuelve membranas, vesículas, densidades postsinápticas y los neuritos más finos (~50 nm).

| Método | Principio | Resolución típica (x·y·z) | Ventajas | Limitaciones | Usado en |
|---|---|---|---|---|---|
| **ssTEM / ssEM** (TEM de secciones seriadas) | Se cortan miles de secciones ultrafinas (~30–40 nm), se recogen en cinta o rejillas y se fotografían | ~4×4×30–40 nm | Rápido y paralelizable; reimaginable | Pérdidas y pliegues de secciones; alineamiento difícil | FAFB/FlyWire, MICrONS, H01 (este con SEM multihaz sobre cinta ATUM) |
| **ATUM + SEM multihaz** | Ultramicrotomo con cinta automática + SEM de 61–91 haces | ~4×4×30 nm | Muy alto rendimiento | Coste del equipo | H01 (Lichtman/Google), proyectos BRAIN CONNECTS |
| **SBEM** (Serial Block-Face EM, Denk & Horstmann 2004) | Un microtomo dentro del microscopio corta la cara del bloque y se escanea | ~10×10×25 nm | Alineamiento casi perfecto | Destructivo; z limitado por el corte | Retina, corteza (Kasthuri, Helmstaedter), larva de pez cebra |
| **FIB-SEM** | Un haz de iones focalizado (FIB) desbasta capas de pocos nm | ~8×8×8 nm (isótropo) | Resolución isotrópica, segmentación más fácil | Lento; volúmenes pequeños salvo con "partición" en losas | Hemibrain de Janelia (2020) |
| **Tomografía EM escalable** (Kuan et al., *Nature Methods* 2026) | Imágenes inclinadas de secciones gruesas | ~15 nm en 3D | ~50× menos imágenes y secciones ~20× más gruesas; revela sinapsis eléctricas (gap junctions) | Aún no automatizado a escala de cerebro | Cerebelo de ratón |

### 2.2 Microscopía de expansión (ExM) y conectómica óptica

La **microscopía de expansión** (Chen, Tillberg y Boyden, *Science* 2015) ancla el tejido a un hidrogel hinchable y lo expande físicamente de 4× a 20×, de modo que un microscopio óptico alcanza resolución nanométrica efectiva. Su gran ventaja frente a la EM es que puede **multiplexar información molecular** (proteínas, barcodes).

| Proyecto | Año | Idea | Cifras |
|---|---|---|---|
| **LICONN** (Tavakoli, Danzl y otros, ISTA + Google; *Nature* 642, 2025) | 2025 | Hidrogel con expansión ~16× + segmentación con deep learning; primer conectoma denso solo con luz | ~1×10⁶ µm³ de corteza somatosensorial de ratón; trazado validado frente a EM en ~0,5 m de neuritas de hipocampo |
| **PRISM** (E11 Bio; Park, Sheridan y otros; preprint bioRxiv sep-2025, doi 10.1101/2025.09.26.678648) | 2025 | Barcodes proteicos combinatorios + ExM (~5×) + ML, con trazado "autocorregible" | Vóxel efectivo ~35×35×80 nm; diversidad de barcodes ~750× mayor que el multicolor clásico; hipocampo de ratón |

E11 Bio presenta PRISM como el camino hacia un conectoma óptico del cerebro completo del ratón, pero reconoce que falta mucho para escalarlo.

### 2.3 Tractografía por resonancia magnética de difusión (dMRI)

- La **DTI** (Basser y otros, 1994) modela la difusión con un tensor por vóxel. La **tractografía** (determinista o probabilística) sigue la dirección principal vóxel a vóxel.
- Hay modelos avanzados para resolver cruces de fibras, como HARDI, Q-ball, deconvolución esférica restringida (CSD) y NODDI.
- Problemas conocidos: falsos positivos, sesgo por la longitud de las fibras, dificultad con fibras que se cruzan o se "besan", y ausencia de direccionalidad. Las competiciones de validación (por ejemplo, el reto ISMRM 2015) mostraron que la mayoría de los algoritmos generan muchos haces inexistentes.
- El HCP elevó la calidad con gradientes de 100 mT/m (WU-Minn) y de 300 mT/m (escáner "Connectom" del MGH).

### 2.4 Trazadores virales y anterógrados/retrógrados

- **Trazadores clásicos**: BDA, PHA-L, toxina colérica B, Fluoro-Gold.
- **Virus**: AAV (anterógrado), rabia ΔG pseudotipada (trazado monosináptico retrógrado, Wickersham y otros, 2007), HSV y VSV.
- El **Allen Mouse Brain Connectivity Atlas** (Oh et al., *Nature* 2014) usó inyecciones de AAV-EGFP en cientos de sitios y microscopía serial de dos fotones (STPT) para construir un conectoma mesoscópico región a región del ratón.

### 2.5 Barcoding y secuenciación (MAPseq, BARseq)

- **MAPseq** (Kebschull, Zador y otros, *Neuron* 2016) infecta neuronas con un virus Sindbis que porta códigos de barras de ARN aleatorios. Luego se disecan las áreas diana y se secuencian. Cada barcode identifica una neurona, de modo que se obtienen **proyecciones de miles de neuronas individuales** en un solo experimento.
- **BARseq** añade secuenciación *in situ* para conservar la ubicación del soma y combinarla con la expresión génica.
- Ventaja: convierte la neuroanatomía en un problema de secuenciación (barato y escalable). Limitación: la resolución depende de la disección y no detecta sinapsis.

### 2.6 Otras técnicas emergentes

- **Tomografía de rayos X de sincrotrón (XNH)**: en 2026, el Francis Crick Institute (laboratorio de A. Schaefer) anunció un proyecto en el ESRF actualizado que busca resolución < 20 nm en volúmenes de varios mm³ de cerebro de ratón.
- **fMOST / microscopía de lámina de luz** con aclaramiento de tejido (CLARITY, iDISCO) para reconstruir morfologías completas de neuronas individuales (proyectomas de neurona única).

---

## 3. Segmentación con IA

Una vez adquiridas las imágenes, el cuello de botella es convertir terabytes o petabytes de vóxeles en neuronas y sinapsis.

| Etapa | Técnica | Notas |
|---|---|---|
| Alineamiento | Registro elástico, SEAMLeSS (redes convolucionales para alineamiento) | Crítico en ssEM por deformaciones y pliegues |
| Predicción de bordes o afinidades | U-Net 3D, redes de afinidad (Turaga, Seung) | Base de los pipelines de Princeton y Janelia |
| **Flood-Filling Networks (FFN)** | Red convolucional recurrente que "inunda" una neurona a la vez desde una semilla, refinando iterativamente la máscara | Januszewski y otros (Google + Max Planck), *Nature Methods* 2018. Mejoró la precisión ~10× ("un orden de magnitud") en datos SBEM de pinzón cebra. Usada en hemibrain, H01, FlyWire (en parte), MANC y Male CNS |
| Agregación | Aglomeración jerárquica de supervóxeles | Combina fragmentos |
| Detección de sinapsis | Redes convolucionales que detectan zonas activas y PSD y asignan pre/post | En FlyWire se combinó con el detector de Buhmann y otros (2021) |
| Predicción de neurotransmisor | Clasificadores de imágenes EM (Eckstein y otros, 2024) | Predice ACh, GABA, Glu, etc. solo a partir de la morfología ultraestructural |
| Tipificación celular | Embeddings morfológicos y de conectividad | Asignación de miles de tipos celulares |

---

## 4. Proofreading (corrección humana)

La segmentación automática comete dos tipos de error:
- **Splits** (falsos cortes): una neurona aparece dividida en fragmentos.
- **Merges** (falsas fusiones): dos neuronas aparecen unidas.

Herramientas: Neuroglancer (Google), CAVE (Connectome Annotation Versioning Engine, usada por FlyWire y MICrONS), NeuTu/neuPrint (Janelia), Eyewire (juego ciudadano).

- **FlyWire** reunió a una comunidad mundial de corrección (científicos y ciudadanos). Se estima que la corrección supuso ~33 años-persona de trabajo (Dorkenwald y otros, 2024).
- Proyecciones para el ratón: un análisis de hoja de ruta citado en el *State of Brain Emulation Report 2025* estimó que, con la tecnología actual, la corrección de un conectoma completo de ratón requeriría del orden de **0,3–1 millón de años-persona** y consumiría más del 97 % del presupuesto. Por eso la reducción de errores con IA es prioritaria. Es una proyección, no una medición.

---

## 5. Desafíos de datos: de petabytes a exabytes

| Muestra | Volumen | Datos brutos (aprox.) | Fuente |
|---|---|---|---|
| Cerebro de *Drosophila* adulta (FAFB) | < 0,1 mm³ | del orden de ~100 TB | Zheng y otros, 2018 (orden de magnitud) |
| H01 (corteza temporal humana) | ~1 mm³ | **1,4 PB** | Shapson-Coe y otros, 2024 |
| MICrONS (corteza visual de ratón) | ~1 mm³ | **~1,6 PB** | MICrONS Consortium, 2025 |
| Cerebro completo de ratón (~500 mm³) | ~500 mm³ | Del orden de **1 exabyte** (estimación de Google) | Blog de Google Research |
| Cerebro humano completo (~1,2×10⁶ mm³) | ~10⁶ mm³ | ~10⁶ veces H01, es decir, **del orden de 1 zettabyte** a la resolución de H01 (extrapolación aritmética, no publicada) | Google señala que H01 es "una millonésima" del volumen del cerebro |

Otros desafíos:
1. **Almacenamiento y cómputo**: hacen falta formatos fragmentados en la nube (Neuroglancer precomputed, Zarr/N5, CloudVolume) y compresión agresiva. Google ha explorado la compresión con redes neuronales.
2. **Tiempo de imagen**: con un SEM de 91 haces, 1 mm³ requiere meses. Se ha estimado que un cerebro de ratón en ~5 años exigiría ~40–50 microscopios multihaz en paralelo.
3. **Preparación de muestras**: tinción homogénea de cerebros enteros (protocolos tipo BROPA o "whole-brain staining", Song y otros) y corte sin pérdidas de >10⁵ secciones.
4. **Variabilidad individual**: un solo conectoma es n = 1. La comparación FlyWire frente a hemibrain (Schlegel y otros, *Nature* 2024) permitió por primera vez medir la variabilidad entre individuos y hemisferios. Los tipos celulares y las conexiones fuertes son en gran parte reproducibles, pero las conexiones débiles varían bastante. En 2026, un análisis del compás de la mosca concluyó que las diferencias de reconstrucción pueden rivalizar con las diferencias individuales.
5. **Información que falta en la EM**: neuromoduladores, sinapsis eléctricas (gap junctions, difíciles de ver en EM estándar), pesos sinápticos funcionales y estados de plasticidad. Por eso cobran importancia los enfoques multimodales (EM + calcio + transcriptómica, ExM con barcodes).

---

## 6. Por qué importa

- **Restricciones para modelos**: los modelos de mosca "constreñidos por el conectoma" predicen la actividad neuronal (por ejemplo, Lappalainen y otros, *Nature* 2024, sobre el sistema visual de *Drosophila*).
- **Neurología y psiquiatría**: los conectomas macroscópicos se alteran en la esquizofrenia, el autismo y el Alzheimer (hipótesis de "disconectividad"). Los conectomas microscópicos de tejido humano quirúrgico (H01) permiten estudiar la ultraestructura humana real.
- **IA inspirada en el cerebro (NeuroAI)** y emulación cerebral.

---

## Referencias

- Sporns O, Tononi G, Kötter R (2005). The human connectome: a structural description of the human brain. *PLoS Comput Biol*. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1239902/
- Nature Methods (2025). Method of the Year 2025: electron microscopy-based connectomics. https://www.nature.com/articles/s41592-025-02988-6
- Januszewski M y otros (2018). High-precision automated reconstruction of neurons with flood-filling networks. *Nat Methods*. https://doi.org/10.1038/s41592-018-0049-4 ; blog: https://research.google/blog/improving-connectomics-by-an-order-of-magnitude/
- Google Research (2021). A Browsable Petascale Reconstruction of the Human Cortex. https://research.google/blog/a-browsable-petascale-reconstruction-of-the-human-cortex/
- Tavakoli MR y otros (2025). Light-microscopy-based connectomic reconstruction of mammalian brain tissue. *Nature* 642:398–410. https://doi.org/10.1038/s41586-025-08985-1 ; https://research.google/blog/a-new-light-on-neural-connections/
- E11 Bio (2025). PRISM. https://e11.bio/blog/prism ; preprint https://doi.org/10.1101/2025.09.26.678648
- Kuan AT y otros (2026). Scalable electron tomography for connectomics. *Nat Methods*. https://doi.org/10.1038/s41592-026-03345-x ; nota de prensa: https://medicalxpress.com/news/2026-11-view-brain-wiring.html
- Francis Crick Institute (2026-03-18). Can X-rays reveal how the brain is wired? https://www.crick.ac.uk/news/2026-03-18_can-x-rays-reveal-how-the-brain-is-wired
- State of Brain Emulation Report 2025. https://arxiv.org/abs/2510.15745
- Kebschull JM y otros (2016). High-throughput mapping of single-neuron projections by sequencing of barcoded RNA. *Neuron*. https://doi.org/10.1016/j.neuron.2016.07.036
- Chen F, Tillberg PW, Boyden ES (2015). Expansion microscopy. *Science*. https://doi.org/10.1126/science.1260088
- Oh SW y otros (2014). A mesoscale connectome of the mouse brain. *Nature*. https://doi.org/10.1038/nature13186
- Dorkenwald S y otros (2024). Neuronal wiring diagram of an adult brain. *Nature* 634:124–138. https://doi.org/10.1038/s41586-024-07558-y
- BRAIN CONNECTS, proyecto UM1 Lichtman (EM). https://www.brain-connects.org/projects/um1-lichtman-em
- "Reconstruction differences rival individual differences in the fly compass connectome…" (arXiv, 2026). https://arxiv.org/pdf/2610.29205
