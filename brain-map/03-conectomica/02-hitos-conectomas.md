# Hitos de la conectómica: cronología de conectomas parciales y completos

> Última actualización: 2026-12-07

## Tabla resumen

| Año | Conectoma | Organismo / región | Neuronas | Sinapsis / conexiones | Método | Datos / resolución | Publicación |
|---|---|---|---|---|---|---|---|
| 1986 | "The Mind of a Worm" | *C. elegans* hermafrodita | 302 | ~7.000 conexiones químicas + uniones gap (estimación clásica) | ssTEM manual | Micrografías en papel | White y otros, *Phil Trans R Soc B* 314 |
| 2019 | Conectomas de ambos sexos | *C. elegans* hermafrodita y macho | 302 (herm.) / 385 (macho) | Grafos de 460 y 579 nodos (incluye músculos y órganos); densidad de aristas 3,2 % y 2,4 % | ssEM (series combinadas) | — | Cook y otros, *Nature* 571:63–71 |
| 2015 | Saturated reconstruction | Neocorteza de ratón | Fragmento (~1.500 µm³ saturado) | — | ATUM-SEM | ~3×3×30 nm | Kasthuri y otros, *Cell* |
| 2018 | FAFB | Cerebro completo de mosca adulta (imagen) | — | — | ssTEM (TEMCA2) | 4×4×40 nm | Zheng y otros, *Cell* |
| 2020 | **Hemibrain** | Cerebro central de *Drosophila* (≈ mitad) | ~25.000 | ~20 millones de conexiones | FIB-SEM | 8×8×8 nm | Scheffer y otros, *eLife* |
| 2023 | **Larva de *Drosophila*** | Cerebro larvario completo | **3.016** | **548.000** | ssTEM | — | Winding y otros, *Science* (10 mar 2023) |
| 2023–24 | **MANC** | Cordón nervioso ventral, macho adulto | ~23.000 | ~10 M presinapsis, ~74 M densidades postsinápticas | FIB-SEM | 8 nm | Takemura y otros (bioRxiv 2023; *eLife* 2024) |
| 2024 | **H01** | 1 mm³ de corteza temporal humana | ~57.000 células (~16.000 neuronas) | ~150 millones | ATUM + SEM multihaz | ~4×4×33 nm; **1,4 PB** | Shapson-Coe y otros, *Science* (10 may 2024) |
| 2024 | **FlyWire** | Cerebro completo de *Drosophila* hembra adulta | **139.255** | ~50 millones (5×10⁷) | ssTEM (FAFB) + IA + corrección colectiva | 4×4×40 nm | Dorkenwald y otros, *Nature* 634 (oct 2024) |
| 2025 | **MICrONS** | ~1 mm³ de corteza visual de ratón (V1 + 3 áreas superiores) | >200.000 células (~84.000 neuronas) | ~523–524 millones | ssTEM + imagen funcional de calcio previa (~75.000 neuronas registradas) | ~1,6 PB | MICrONS Consortium, *Nature* 640 (9 abr 2025) |
| 2025 | **LICONN** | ~1×10⁶ µm³ de corteza de ratón | Denso | — | Expansión ~16× + luz | — | Tavakoli y otros, *Nature* 642 (may 2025) |
| 2025 | **PRISM** (E11 Bio) | Hipocampo de ratón | Piloto | Miles de contactos | ExM ~5× + barcodes proteicos | Vóxel ~35×35×80 nm | Preprint bioRxiv (sep 2025) |
| 2025 | **Fish-X** y recurso de Petkova y otros | Larva de pez cebra completa (cerebro + médula anterior) | 176.810 células (Fish-X); >180.000 somas (Petkova) | 25,25 M (Fish-X); ~30 M (Petkova) | ssEM + anotación molecular | ~0,058 mm³ | Preprints bioRxiv 2025 |
| 2026 | **Male CNS** | SNC completo de *Drosophila* macho (cerebro + lóbulos ópticos + cordón nervioso) | **>166.000** | ~125 millones de conexiones | EM + segmentación de Google + corrección en Janelia | — | *Cell* (3 sep 2026), doi 10.1016/j.cell.2026.08.015 |

---

## 1. *Caenorhabditis elegans*: el primer conectoma (1986, 2019)

- **White, Southgate, Thomson y Brenner (1986)**, "The structure of the nervous system of the nematode *Caenorhabditis elegans*", *Philosophical Transactions of the Royal Society B* 314:1–340. Reconstrucción manual de las 302 neuronas del hermafrodita a partir de miles de micrografías ssTEM. El trabajo duró más de una década.
- **Varshney y otros (2011)** corrigieron y completaron el grafo de la parte somática.
- **Cook y otros (2019)**, *Nature* 571:63–71. Presentan conectomas "de animal completo" para ambos sexos, desde la entrada sensorial hasta los órganos efectores, con nuevos datos de la cabeza del macho. Hallazgos:
  - Hermafrodita: 460 nodos (302 neuronas, 132 músculos, 26 órganos no musculares).
  - Macho: 579 nodos (385 neuronas, 155 músculos, 39 órganos).
  - Grafos muy dispersos: el 3,2 % y el 2,4 % de las aristas posibles.
  - Dimorfismo sexual de conectividad incluso en neuronas compartidas por ambos sexos.
  - Limitación: ninguna serie EM cubre un animal entero, así que se combinaron series y se extrapoló en las regiones repetitivas.
- **Witvliet y otros (2021, *Nature*)**: 8 conectomas de *C. elegans* a lo largo del desarrollo. Mostraron un núcleo estable y una variabilidad individual considerable.

## 2. *Drosophila melanogaster*

### 2.1 Larva (Winding y otros, *Science* 2023)
- **3.016 neuronas y 548.000 sinapsis**: el primer conectoma completo del cerebro de un insecto.
- Análisis de la arquitectura: abundancia de conexiones axo-axónicas y dendro-dendríticas, circuitos recurrentes y una estructura jerárquica que recuerda a arquitecturas de aprendizaje automático (por ejemplo, conexiones residuales en el cuerpo de la seta).
- doi 10.1126/science.add9330.

### 2.2 Hemibrain (Janelia + Google, 2020)
- **~25.000 neuronas y ~20 millones de conexiones** en la región central de una hembra adulta.
- FIB-SEM a 8 nm isótropos. Segmentación con FFN (Google) y corrección en NeuTu.
- Datos abiertos en neuPrint. Scheffer y otros, *eLife* 9:e57443.

### 2.3 MANC (Male Adult Nerve Cord)
- **~23.000 neuronas**, ~10 millones de sitios presinápticos y ~74 millones de densidades postsinápticas.
- Primer cordón nervioso ventral completo (equivalente a la médula espinal). Takemura y otros, preprint 2023 / *eLife* 2024. Complementado por FANC (cordón nervioso de hembra, Azevedo y otros, *Nature* 2024).

### 2.4 FlyWire (Dorkenwald y otros, *Nature*, 2 oct 2024)
- Basado en el volumen FAFB (Zheng y otros, 2018).
- **139.255 neuronas y ~5×10⁷ sinapsis**, con el cerebro central y ambos lóbulos ópticos.
- Corrección comunitaria (laboratorios + ciudadanos) de ~33 años-persona.
- Paquete de 9 artículos en *Nature*, entre ellos:
  - Schlegel y otros: tipificación de ~8.400 tipos celulares y comparación con hemibrain. doi 10.1038/s41586-024-07686-5
  - Lin y otros: red de toda la mosca.
  - Shiu y otros: modelo computacional del cerebro completo que predice circuitos de alimentación.
  - Eckstein y otros, *Cell*: predicción de neurotransmisores.
- Liderado por Mala Murthy y Sebastian Seung (Princeton).

### 2.5 Male CNS (Janelia, 2026)
- Versión v1.0 publicada el 8 jun 2026. Publicación oficial en *Cell* el 3 sep 2026: "Sexual dimorphism in the complete Drosophila male central nervous system connectome" (doi 10.1016/j.cell.2026.08.015).
- **>166.000 neuronas** y unos **125 millones de conexiones sinápticas**, con cerebro central, lóbulos ópticos y cordón nervioso ventral en un mismo individuo. Es el primer SNC completo de un insecto adulto.
- Hallazgo: ~100 tipos de interneuronas específicas de macho forman una red muy entrelazada que coordina la mayoría de las conductas sexuales (cortejo, canto).
- Colaboran HHMI Janelia, MRC-LMB, la Universidad de Cambridge y Google Research. Hay artículos acompañantes en *Cell* sobre los sistemas visual y gustativo.
- Esta publicación ha desencadenado una oleada de trabajos de modelado en 2026 (por ejemplo, "Sensorimotor behavior from an untrained brain-and-nerve-cord connectome" y "How much of fly walking is written in the wiring?", ambos en arXiv).
- Un preprint de bioRxiv de 2026 sobre el conectoma completo de la mosca (~140.000 neuronas, >80 millones de sinapsis según su recuento) informa de que ~⅓ de las sinapsis entre neuronas polarizadas son "no canónicas" (por ejemplo, axo-axónicas).

## 3. Pez cebra larvario: hacia el primer vertebrado completo

- 2017 (*Nature*): primer dataset ssEM de un cerebro larvario completo a 5,5 dpf (Hildebrand y otros), aún sin reconstrucción densa.
- 2022 (*Nature Methods*): recurso SBEM a 5 dpf.
- 2025: dos preprints de cerebro completo con anotación molecular:
  - **Fish-X**: larva de 6 dpf, 176.810 células y 25,25 M de sinapsis. Mapea las entradas a las neuronas noradrenérgicas del locus coeruleus.
  - **Petkova y otros (Harvard–Google)**: larva de 7 dpf, EM correlacionada con microscopía confocal, >180.000 somas, >40.000 neuronas con anotación molecular y ~30 M de sinapsis. Google lo describe como el primer dataset de cerebro completo de vertebrado con estructura y tipo molecular.
- **Fish Fire&Wire / "Fish2"** (Janelia + Harvard + Google): conectoma de ~140.000 neuronas de una larva de 6 dpf, alineado con imagen funcional de lámina de luz (ZAPBench). A finales de 2026 se encontraba en fase de corrección humana, con publicación por versiones.

## 4. Mamíferos: fragmentos milimétricos

### 4.1 MICrONS (Machine Intelligence from Cortical Networks), 9 abr 2025
- Consorcio del Allen Institute, Baylor College of Medicine y Princeton, financiado por IARPA.
- Volumen de ~1 mm³ de corteza visual de ratón (VISp + VISlm, VISrl, VISal), con todas las capas salvo los extremos de la capa 1.
- Antes de procesar el tejido se registró la actividad de ~75.000–76.000 neuronas mientras el ratón veía vídeos (imagen de calcio de dos fotones).
- ~25.000–28.000 secciones. **>200.000 células, ~84.000 neuronas, ~523 millones de sinapsis, ~4 km de axones y 1,6 PB de datos**.
- Paquete de ~10 artículos en *Nature* y *Nature Methods*. Artículo principal: "Functional connectomics spanning multiple areas of mouse visual cortex", *Nature* 640:435–447, doi 10.1038/s41586-025-08790-w.
- Hallazgos: reglas de conectividad entre tipos celulares, especificidad de las interneuronas inhibitorias (por ejemplo, la orientación hacia dianas concretas) y el principio "like-to-like" (neuronas con respuestas similares se conectan más).
- Representa ~1/1000 de un conectoma completo de ratón.

### 4.2 H01: corteza humana (Shapson-Coe y otros, *Science* 384, 10 may 2024)
- Tejido de 1 mm³ del lóbulo temporal de una paciente operada de epilepsia.
- **~57.000 células, ~230 mm de vasos sanguíneos, ~150 millones de sinapsis y 1,4 PB**: el primer dataset EM de más de un petabyte.
- Hallazgos: la glía supera a las neuronas ~2:1 (los oligodendrocitos son el tipo más abundante); las neuronas piramidales profundas se agrupan por la orientación de sus dendritas basales; y existen raros pares de axón-dendrita con hasta ~50 sinapsis (conexiones "fuertes" muy poco frecuentes).
- doi 10.1126/science.adk4858. Lichtman (Harvard) + Jain (Google).

### 4.3 Otros
- **Kasthuri y otros (2015, *Cell*)**: reconstrucción saturada de neocorteza de ratón.
- **Motta y otros (2019, *Science*)**: conectoma denso de la capa 4 de la corteza somatosensorial (Helmstaedter).
- **Kuan y otros (2026, *Nature Methods*)**: tomografía EM escalable que revela sinapsis eléctricas y protrusiones neurona-glía en el cerebelo de ratón.

## 5. Proyectos en curso hacia el conectoma de ratón y más allá

| Proyecto | Inicio | Objetivo | Financiación / estado |
|---|---|---|---|
| **NIH BRAIN CONNECTS** (BRAIN Initiative Connectivity Across Scales) | Sep 2023 | Herramientas para mapear la conectividad cerebral completa en ratón, humano y primate no humano | 11 subvenciones iniciales, ~150 M USD proyectados a 5 años. Centros: ~10 mm³ de hipocampo de ratón (Lichtman/Harvard); ~10 mm³ del bucle corteza-ganglios basales-tálamo con dos SEM de 91 haces (Allen); LINC (mesoescala humana); Center for Mesoscale Connectomics. Algunas partes se vieron afectadas por cambios en las prioridades de financiación del NIH en 2025 |
| **Conectoma completo de ratón** | — | ~500 mm³, ~70 millones de neuronas | Se estima que exigiría ~40–50 microscopios multihaz en paralelo y del orden de un exabyte de datos. A diciembre de 2026 **no existe** |
| **E11 Bio (PRISM)** | Hoja de ruta dic 2024 | Conectómica óptica con barcodes, como alternativa barata a la EM | Piloto en hipocampo (2025); datos abiertos en AWS |
| **Rayos X (Crick/ESRF)** | 2026 | < 20 nm en volúmenes de varios mm³ | En desarrollo |
| **Fish2 (pez cebra)** | ~2023– | Primer vertebrado completo con datos funcionales | Corrección en curso (2026) |

## 6. Comparación de escala

| Sistema | Neuronas | Sinapsis | Fracción mapeada a nivel sináptico (dic 2026) |
|---|---|---|---|
| *C. elegans* | 302 | ~7.000 | 100 % |
| Larva de *Drosophila* | 3.016 | 548.000 | 100 % del cerebro |
| *Drosophila* adulta (SNC) | ~166.000 (macho) | ~1,25×10⁸ | 100 % |
| Larva de pez cebra | ~1,4–1,8×10⁵ células | ~2,5–3×10⁷ | Borradores completos (preprints) |
| Ratón | ~7×10⁷ | ~10¹¹ | ~0,1–0,2 % (≈1 mm³ de ~500 mm³) |
| Humano | ~8,6×10¹⁰ | ~10¹⁴–10¹⁵ | ~1 millonésima (H01) |

---

## Referencias

- White JG y otros (1986). *Phil Trans R Soc Lond B* 314:1–340. https://doi.org/10.1098/rstb.1986.0056
- Cook SJ y otros (2019). Whole-animal connectomes of both *Caenorhabditis elegans* sexes. *Nature* 571:63–71. https://doi.org/10.1038/s41586-019-1352-7 ; https://openworm.org/ConnectomeToolbox/Cook_2019/
- Winding M y otros (2023). The connectome of an insect brain. *Science*. https://doi.org/10.1126/science.add9330 ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7614541/
- Scheffer LK y otros (2020). A connectome and analysis of the adult *Drosophila* central brain. *eLife*. https://elifesciences.org/articles/57443
- Janelia MANC: https://www.janelia.org/manc-connectome ; https://elifesciences.org/reviewed-preprints/97769
- Dorkenwald S y otros (2024). Neuronal wiring diagram of an adult brain. *Nature* 634:124–138. https://doi.org/10.1038/s41586-024-07558-y ; NIH: https://www.nih.gov/news-events/nih-research-matters/complete-wiring-map-adult-fruit-fly-brain
- Schlegel P y otros (2024). *Nature*. https://doi.org/10.1038/s41586-024-07686-5
- Janelia FlyEM Male CNS: https://www.janelia.org/project-team/flyem/male-cns-connectome
- Google Research (2026-09-03). A connectomics milestone: mapping the complete male fruit fly brain. https://research.google/blog/a-connectomics-milestone-mapping-the-complete-male-fruit-fly-brain/
- EurekAlert / Phys.org (2026). Completing the connectome. https://phys.org/news/2026-09-connectome-pursuing-fly-brain-rewired.html
- bioRxiv (2026). Organizational principles governing synapse types in a whole-brain connectome. https://www.biorxiv.org/content/10.64898/2026.06.23.733969v1.full
- MICrONS Consortium (2025). Functional connectomics spanning multiple areas of mouse visual cortex. *Nature* 640:435–447. https://doi.org/10.1038/s41586-025-08790-w
- NIH (2025). Scientists map unprecedented detail of connections and visual perception in the mouse brain. https://www.nih.gov/news-events/news-releases/scientists-map-unprecedented-detail-connections-visual-perception-mouse-brain
- BRAIN Director blog. https://braininitiative.nih.gov/news-events/blog/brain-director-how-cubic-millimeter-brain-can-change-neuroscience
- Princeton (2025). https://www.princeton.edu/news/2025/04/09/first-time-scientists-map-half-billion-connections-allow-mice-see
- Shapson-Coe A y otros (2024). A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution. *Science*. https://doi.org/10.1126/science.adk4858 ; NIH: https://www.nih.gov/news-events/nih-research-matters/study-reveals-unseen-details-human-brain-structure
- Fish-X preprint: https://www.biorxiv.org/content/10.1101/2025.06.12.659365.full.pdf
- Petkova y otros, recurso conectómico de pez cebra: https://research.google/pubs/a-connectomic-resource-for-neural-cataloguing-and-circuit-dissection-of-the-larval-zebrafish-brain/
- Janelia Fish Fire&Wire: https://www.janelia.org/fish-firewire
- NIH BRAIN CONNECTS: https://www.ninds.nih.gov/news-events/news/highlights-announcements/nih-brain-initiative-launches-projects-develop-innovative-technologies-map-brain-incredible-detail
- Allen Institute Connectomics: https://alleninstitute.org/brain-science/connectomics
- E11 Bio PRISM: https://e11.bio/blog/prism
- Kuan y otros (2026), *Nature Methods*: https://medicalxpress.com/news/2026-11-view-brain-wiring.html
- Frontiers in Neuroscience (2026), revisión. https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2026.1911198/full
