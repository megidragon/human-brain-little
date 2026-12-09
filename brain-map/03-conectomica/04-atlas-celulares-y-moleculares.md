# Atlas celulares, moleculares y citoarquitectónicos del cerebro

> Última actualización: 2026-12-07

Los conectomas responden a "quién conecta con quién". Los atlas celulares y moleculares responden a "qué hay y dónde": tipos celulares, expresión génica y arquitectura laminar.

## Tabla comparativa

| Atlas | Año | Especie | Datos | Resolución / escala | Cifras clave |
|---|---|---|---|---|---|
| **Allen Human Brain Atlas** | 2010–2012 (*Nature* 2012) | Humano adulto | Microarrays (Agilent 8×60k personalizado) + MRI | ~900 subdivisiones por cerebro en el artículo de 2012 | Artículo de 2012: 2 donantes (24 y 39 años). Recurso completo: 6 donantes, 3.702 muestras, 58.692 sondas (~20.737 genes) |
| **BigBrain** | 2013 (*Science*) | Humano (65 años, mujer) | Histología con tinción de Merker | **20 µm isótropos** | 7.404 secciones; ~1 TB |
| **Julich-Brain** | 2020 (*Science*) | Humano | Citoarquitectura en cortes histológicos | Mapas probabilísticos 3D | ~250 áreas, cada una basada en 10 cerebros; >24.000 secciones; >25 años de trabajo |
| **BICCN – ratón** (Nature, dic 2023) | 2023 | Ratón | scRNA-seq, snATAC, MERFISH, metilación | Célula individual | >32 M de células en el paquete. Yao y otros: 34 clases, 338 subclases, 1.201 supertipos y **5.322 clusters** (~4 M de células scRNA-seq + 4,3 M MERFISH) |
| **BICCN/BICAN – humano** (Science, 13 oct 2023) | 2023 | Humano y primates | snRNA-seq, ATAC, espacial | Célula individual | Siletti y otros: >3 M de núcleos de ~100 disecciones de 3 donantes; 31 superclusters, **461 clusters y 3.313 subclusters**. Paquete de 21 artículos |
| **BICAN – desarrollo** (Nature, 5 nov 2025) | 2025 | Humano, ratón, macaco | Multiómica y linaje | Célula individual | 12 estudios en revistas del grupo Nature (9 en *Nature*). Por ejemplo, >770.000 células de corteza visual de ratón del desarrollo a la adultez |

---

## 1. Allen Human Brain Atlas (AHBA)

- Allen Institute for Brain Science, Seattle. Hawrylycz y otros, "An anatomically comprehensive atlas of the adult human brain transcriptome", *Nature* 489:391–399 (2012).
- **Diseño**: disección de ~900 subdivisiones neuroanatómicas precisas por cerebro, en coordenadas MNI con la MRI del donante. El recurso final abarca 6 donantes (2 hemisferios completos y 4 solo izquierdos), 3.702 muestras y 58.692 sondas.
- **Hallazgos**:
  - Gran similitud transcriptómica entre individuos.
  - La neocorteza es relativamente homogénea comparada con las estructuras subcorticales.
  - Módulos de coexpresión ligados a tipos celulares.
  - Gradientes rostrocaudales.
- **Impacto**: permitió la "transcriptómica de imagen" (relacionar mapas de MRI con expresión génica, por ejemplo con abagen). Es la base de muchos estudios sobre la organización génica de los conectomas (Richiardi y otros, *Science* 2015).
- Otros atlas Allen: Allen Mouse Brain Atlas (Lein y otros, *Nature* 2007, ISH de ~20.000 genes), BrainSpan (desarrollo humano) y Allen Brain Cell Atlas (ABC Atlas, 2023–).

## 2. BigBrain (Amunts y otros, *Science* 340:1472–1475, 2013)

- Cerebro de una mujer de 65 años, embebido en parafina y cortado en **7.404 secciones coronales de 20 µm**. Se tiñeron para cuerpos celulares (Merker), se digitalizaron y se reconstruyeron en 3D, con corrección de distorsiones.
- Es el **primer modelo 3D de un cerebro humano completo a resolución casi celular** (20 µm isótropos; ~1 TB).
- Colaboración del Forschungszentrum Jülich (K. Amunts, K. Zilles) y el Montreal Neurological Institute (A. Evans).
- Usos:
  - Superficies corticales de alta resolución y modelos laminares 3D (Wagstyl y otros, *PLoS Biol* 2020).
  - Gradientes microestructurales.
  - Referencia para EBRAINS y el atlas multinivel.
- Variante posterior: segmentaciones a 1 µm de regiones seleccionadas y BigBrain-Lab.

## 3. Julich-Brain (Amunts, Mohlberg, Bludau y Zilles, *Science* 369:988–992, 2020)

- "Julich-Brain: a 3D probabilistic atlas of the human brain's cytoarchitecture".
- Es el **primer atlas 3D de la estructura microscópica que refleja la variabilidad individual**: cada área es un **mapa de probabilidad**. Combina el análisis de 10 cerebros post mortem por área, con delimitación observer-independent de bordes mediante perfiles de densidad celular.
- Cerca de **250 áreas** citoarquitectónicas. Se construyó a partir de más de 24.000 secciones digitalizadas durante más de 25 años de trabajo.
- Sus versiones posteriores (v2.9, v3.x) se publican en **EBRAINS** (siibra-explorer) y están vinculadas a BigBrain, MNI152 y Colin27.
- Representa la continuación moderna de los mapas de **Brodmann (1909)**, pero cuantitativa y probabilística.

## 4. BRAIN Initiative Cell Census / Atlas Network (BICCN → BICAN)

### 4.1 BICCN (2017–2022) y el paquete del ratón
- **BICCN** (BRAIN Initiative Cell Census Network) caracterizó primero la corteza motora primaria (paquete en *Nature*, octubre de 2021, con 17 artículos).
- En **diciembre de 2023** apareció en *Nature* el **primer atlas celular completo de un cerebro de mamífero (ratón)**. Integra caracterización transcriptómica, epigenómica y espacial de **más de 32 millones de células**:
  - Yao y otros, *Nature* 624:317–332: 5.322 clusters.
  - Zhang y otros (MERFISH): más del 99 % de los clusters (5.275) observados *in situ*.
  - Langlieb y otros (Slide-seq), Zu y otros y Qian y otros (epigenómica).

### 4.2 BICAN (2022–) y el paquete del cerebro humano (Science, 13 oct 2023)
- **BICAN** (BRAIN Initiative Cell Atlas Network) sucede al BICCN con el foco en el cerebro humano y de primates.
- Paquete de **21 artículos** en *Science*, *Science Advances* y *Science Translational Medicine*, entre ellos:
  - **Siletti y otros**, "Transcriptomic diversity of cell types across the adult human brain" (*Science* 382:eadd7046): >3 M de núcleos, ~100 regiones disecadas de 3 donantes, 461 clusters y 3.313 subclusters. Mostró gran diversidad de neuronas en el tronco encefálico y el mesencéfalo, mientras que la corteza tiene menos tipos, pero más regionalizados.
  - **Johansen y otros**: variación individual en ~400.000 núcleos de 75 donantes de neocorteza.
  - **Jorstad y otros**: comparaciones entre especies (humano y cuatro primates no humanos en el giro temporal medio) y entre áreas neocorticales.
  - Atlas de cromatina abierta (Li y otros), metilación (Tian y otros) y desarrollo (Braun y otros).

### 4.3 Atlas del desarrollo (Nature, 5 nov 2025)
- Paquete de **12 estudios** en revistas del grupo Nature (9 en *Nature*): "primeros borradores" de atlas del cerebro en desarrollo de humano, ratón y macaco.
- Principales trabajos:
  - Gao y otros: diversificación continua de tipos celulares en la corteza visual de ratón, con >770.000 células.
  - Keefe y otros: atlas de linaje de la corteza humana en desarrollo.
  - Corrigan y otros: interneuronas estriatales.
  - Zhang y otros: dinámica espacial del desarrollo y la neuroinflamación.
  - Perspectiva de Nowakowski y colegas.
- Mensajes clave:
  - Los tipos celulares emergen en **oleadas solapadas**, no en etapas fijas.
  - Algunos programas del desarrollo se **reactivan en la edad adulta o en la enfermedad**.

## 5. Human Cell Atlas (HCA)

- Consorcio internacional fundado en 2016 (A. Regev y S. Teichmann) para mapear todas las células humanas. Tiene una **Biological Network** de sistema nervioso.
- **Human Brain Cell Atlas v1.0** (HCA Data Portal): integra los datos de Siletti y otros (con ~30–31 superclusters según la fuente) y otros datos BICCN/BICAN. Es interoperable con la "Whole Human Brain taxonomy" del Allen Brain Cell Atlas.
- En 2024 apareció en *Nature* una colección del HCA (sobre todo de otros órganos). El cerebro avanza sobre todo vía BICAN.

## 6. EBRAINS y el Human Brain Project (HBP)

| Aspecto | Detalle |
|---|---|
| Periodo | 2013 – **30 sep 2023** (FET Flagship de la UE, 10 años; ~600 M EUR en total, según cifras publicadas por la UE) |
| Coordinación | EPFL (H. Markram, al inicio) → Forschungszentrum Jülich (K. Amunts, directora científica desde 2016) |
| Objetivo inicial | Simular el cerebro humano completo. **No se logró**, y el objetivo generó una carta abierta de más de 800 neurocientíficos en 2014 |
| Legado | **EBRAINS**: infraestructura digital permanente (atlas multinivel Julich-Brain/BigBrain, siibra, The Virtual Brain, NEST, Arbor, neuromórficos SpiNNaker y BrainScaleS, Knowledge Graph) |
| Sucesor | EBRAINS 2.0 (financiación de Horizon Europe 2024–2026) y su inclusión en la hoja de ruta ESFRI |

## 7. Blue Brain Project (EPFL, 2005–2024)

- Liderado por **Henry Markram** y financiado por el gobierno federal suizo (supervisión del ETH Board). Funcionó **de 2005 a finales de 2024**.
- Hitos:
  - Markram y otros, *Cell* 163:456–492 (2015): reconstrucción y simulación de un microcircuito neocortical de rata (~31.000 neuronas, ~37 millones de sinapsis, ~0,29 mm³).
  - Blue Brain Cell Atlas del ratón (Erö y otros, 2018).
  - Modelos de la corteza somatosensorial de rata a gran escala (~4 M de neuronas, preprints de 2022–2024).
- Legado: las herramientas abiertas (NEURON/CoreNEURON, BluePyOpt, Open Brain Platform) quedaron como plataforma abierta, con lanzamiento formal en 2025.
- Críticas: dependencia de reglas estadísticas de conectividad en lugar de conectomas medidos, y dificultades de validación.

## 8. Integración: hacia atlas multimodales

- **Patch-seq** (morfología + electrofisiología + transcriptoma en la misma célula; Gouwens y otros, *Cell* 2020) une los tipos moleculares con los morfológicos.
- **MICrONS + transcriptómica**: en 2025 se asignaron tipos moleculares a neuronas EM mediante la morfología.
- **ExM con barcodes** (PRISM, LICONN) y EM con anotación molecular (Fish-X): fusión directa de conectoma y tipos moleculares.
- **siibra / EBRAINS** y el **Allen Brain Cell Atlas** permiten navegar varias escalas en un mismo espacio de referencia.

---

## Referencias

- Hawrylycz MJ y otros (2012). An anatomically comprehensive atlas of the adult human brain transcriptome. *Nature* 489:391–399. https://doi.org/10.1038/nature11405
- Allen Brain Atlas API (plataforma de microarrays). https://community.brain-map.org/t/human-brain-atlas-api/2876
- Frontiers in Neuroscience (2015), reanálisis del AHBA (6 donantes, 3.702 muestras, 58.692 sondas). https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2015.00323/full
- Amunts K y otros (2013). BigBrain: an ultrahigh-resolution 3D human brain model. *Science* 340:1472–1475. https://pubmed.ncbi.nlm.nih.gov/23788795/ ; McGill BigBrain: https://www.mcgill.ca/ludmercentre/open-science/platforms-computational-resources/bigbrain-project ; Nature News: https://www.nature.com/articles/nature.2013.13245.pdf
- Amunts K y otros (2020). Julich-Brain: a 3D probabilistic atlas of the human brain's cytoarchitecture. *Science* 369:988–992. https://doi.org/10.1126/science.abb4588 ; nota de prensa FZJ: https://www.fz-juelich.de/en/news/archive/press-release/2020/2020-07-31-julich-brain-atlas_en
- Yao Z y otros (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. *Nature* 624:317–332. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10719114/
- BICCN: The first complete cell census and atlas of a mammalian brain (Nature collection). https://www.nature.com/articles/d42859-023-00069-2
- Siletti K y otros (2023). Transcriptomic diversity of cell types across the adult human brain. *Science* 382:eadd7046. https://doi.org/10.1126/science.add7046 ; taxonomía Allen: https://alleninstitute.github.io/abc_atlas_access/descriptions/WHB-taxonomy.html
- Axios (2023). New brain map reveals thousands of cell types. https://www.axios.com/2023/10/14/brain-cell-map
- Allen Institute (2025). Scientists complete first drafts of developing mammalian brain cell atlases. https://alleninstitute.org/news/scientists-complete-first-drafts-of-developing-mammalian-brain-cell-atlases ; Nature Asia: https://www.natureasia.com/en/info/press-releases/detail/9142
- Human Brain Cell Atlas v1.0 (HCA). https://data.humancellatlas.org/hca-bio-networks/nervous-system/atlases/brain-v1-0
- EurekAlert (2023). Human Brain Project completes its 10-year runtime. https://www.eurekalert.org/news-releases/1003109
- Scientific American. Scientists tried to re-create an entire human brain in a computer. What happened? https://www.scientificamerican.com/article/scientists-tried-to-re-create-an-entire-human-brain-in-a-computer-what-happened/
- Blue Brain Project (EPFL). https://bbp.epfl.ch/
- Markram H y otros (2015). Reconstruction and simulation of neocortical microcircuitry. *Cell* 163:456–492. https://doi.org/10.1016/j.cell.2015.09.029
