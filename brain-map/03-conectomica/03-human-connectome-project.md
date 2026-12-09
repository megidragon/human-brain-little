# Human Connectome Project y conectómica macroscópica humana

> Última actualización: 2026-12-07

## 1. El Human Connectome Project (HCP, 2010–)

El NIH Blueprint for Neuroscience Research lanzó el HCP en 2009–2010 con ~40 M USD para mapear el conectoma macroscópico humano *in vivo* en adultos jóvenes sanos y abrir todos los datos. Lo componen dos consorcios:

| Consorcio | Instituciones | Objetivo | Equipamiento clave |
|---|---|---|---|
| **WU-Minn-Ox** | Washington University in St. Louis (D. Van Essen), Universidad de Minnesota (K. Uğurbil), Oxford (S. Smith) y otras | ~1.200 adultos jóvenes (22–35 años), incluidos gemelos monocigóticos y dicigóticos y sus hermanos | Siemens Skyra 3T personalizado (gradientes de 100 mT/m), 7T en Minnesota, MEG |
| **MGH-UCLA** | Massachusetts General Hospital (B. Rosen, V. Wedeen), UCLA | Construir el escáner **"Connectom"** de difusión de alto rendimiento | Gradientes de **300 mT/m** para dMRI de alta b |

### 1.1 Datos del HCP de adultos jóvenes (HCP-YA)

| Modalidad | Detalles |
|---|---|
| Participantes | ~1.200 (versión "S1200", 2017), con estructura familiar de gemelos |
| MRI estructural | T1w y T2w a 0,7 mm isótropos |
| fMRI en reposo | 4 × ~15 min, TR = 0,72 s (multibanda), 2 mm isótropos |
| fMRI de tarea | 7 dominios (memoria de trabajo, recompensa, motor, lenguaje, cognición social, relacional, emoción) |
| dMRI | 1,25 mm isótropos, 3 capas (b = 1000, 2000 y 3000 s/mm²), ~270 direcciones |
| 7T | Subconjunto de ~184 sujetos (reposo, tareas, retinotopía, películas, difusión) |
| MEG | Subconjunto (~95) |
| Comportamiento y genética | NIH Toolbox, cuestionarios, genotipado |

**Métodos destacados**
- **Pipelines mínimos de preprocesado** (Glasser y otros, *NeuroImage* 2013) y el formato **CIFTI "grayordinates"**, que combina superficie cortical y vóxeles subcorticales.
- **Adquisición multibanda** (simultaneous multi-slice), que redujo el TR por debajo de 1 s.
- **ICA-FIX** para limpiar el ruido de la fMRI.
- **MSMAll**: alineamiento multimodal de superficie.
- Plataforma de datos: ConnectomeDB / BALSA. Hoy en día también en el NIMH Data Archive y AWS.

### 1.2 Hallazgos principales

| Hallazgo | Referencia |
|---|---|
| **Parcelación multimodal HCP-MMP1.0**: **180 áreas por hemisferio** (97 nuevas y 83 ya conocidas), definidas con 210 sujetos. Un clasificador detecta las áreas en sujetos nuevos con un 96,6 % de acierto | Glasser y otros, *Nature* 536:171–178 (2016) |
| **"Huella" funcional individual (connectome fingerprinting)**: la conectividad funcional identifica a un individuo entre cientos con >90 % de precisión | Finn y otros, *Nat Neurosci* 2015 |
| Un eje positivo-negativo de covariación entre conectividad y comportamiento/estilo de vida | Smith y otros, *Nat Neurosci* 2015 |
| Gradientes de conectividad: un gradiente principal sensorial-transmodal (red por defecto en un extremo) | Margulies y otros, *PNAS* 2016 |
| Heredabilidad de la conectividad y de la morfometría gracias al diseño con gemelos | Varios |

## 2. HCP Lifespan y proyectos derivados

| Proyecto | Población | Tamaño objetivo | Notas |
|---|---|---|---|
| **HCP-Development (HCP-D)** | 5–21 años | **1.300+** | Protocolo armonizado a 3T (Harms y otros, *NeuroImage* 2018); subconjunto longitudinal |
| **HCP-Aging (HCP-A)** | 36–100+ años | 1.200+ (objetivo actual **1.500+**) | La versión Lifespan 2.0 incluyó 725 participantes de HCP-A. Continúa como **AABC** (Aging Adult Brain Connectome) |
| **Lifespan Baby Connectome Project (BCP)** | 0–5 años | ~500 | UNC/UMN |
| **Developing Human Connectome Project (dHCP)** | Fetos y neonatos (Reino Unido, King's College / Imperial / Oxford) | Cientos de neonatos y fetos | MRI fetal y neonatal |
| **Connectomes Related to Human Disease (CRHD)** | Ansiedad, depresión, psicosis temprana, Alzheimer, epilepsia, etc. | Más de una decena de estudios | Protocolos "HCP-style" |
| **ABCD Study** (relacionado) | ~11.800 niños de 9–10 años seguidos 10 años | — | Protocolo de imagen derivado del HCP |

## 3. UK Biobank Imaging

- Cohorte de ~500.000 participantes de 40 a 69 años en el reclutamiento (2006–2010). La extensión de imagen comenzó en 2014.
- **En julio de 2025 se completó el objetivo de 100.000 participantes con imagen** (cerebro, corazón, abdomen, huesos y articulaciones). Fueron 11 años, ~5 h por visita, más de 60 M GBP y más de **mil millones de imágenes**. Hay más de 1.300 artículos revisados por pares que usan estos datos.
- Fase de **re-imagen**: hasta 60.000 participantes (unos 13.000 ya tenían una segunda visita).
- Protocolo cerebral (~35 min a 3T, Siemens Skyra):
  - T1, T2-FLAIR, susceptibilidad (SWI)
  - dMRI multicapa (b = 1000 y 2000)
  - fMRI en reposo y fMRI de tarea (caras/formas de Hariri)
- Pipeline automatizado con miles de **IDPs** (imaging-derived phenotypes). Miller y otros, *Nat Neurosci* 2016; Alfaro-Almagro y otros, *NeuroImage* 2018.
- Aplicaciones: GWAS de fenotipos de imagen (Elliott y otros, *Nature* 2018), "edad cerebral" y efectos de la COVID-19 en el cerebro (Douaud y otros, *Nature* 2022).

## 4. Teoría de grafos del conectoma macroscópico

### 4.1 Fundamentos

| Concepto | Definición | Referencia clave |
|---|---|---|
| **Small-world** | Alto clustering y baja longitud de camino característica | Watts & Strogatz, *Nature* 1998; aplicado al cerebro por Sporns, Bassett, Bullmore |
| **Hubs** | Nodos de alto grado o alta centralidad: precúneo, cíngulo posterior, corteza parietal superior, frontal superior, ínsula | Hagmann y otros, *PLoS Biol* 2008 |
| **Rich club** | Los hubs se conectan entre sí más de lo esperado por azar, formando un núcleo integrador costoso | van den Heuvel & Sporns, *J Neurosci* 2011 |
| **Modularidad** | Comunidades densamente conectadas internamente (visual, somatomotora, por defecto, etc.) | Bullmore & Sporns, *Nat Rev Neurosci* 2009 |
| **Coste de cableado** | El cerebro minimiza la longitud de conexiones, pero no del todo: conserva atajos caros que favorecen la eficiencia | Bullmore & Sporns, *Nat Rev Neurosci* 2012 |
| **Redes de reposo** | 7 y 17 redes funcionales a partir de 1.000 sujetos | Yeo y otros, *J Neurophysiol* 2011 |

### 4.2 Hagmann y otros (2008)
- "Mapping the structural core of human cerebral cortex", *PLoS Biology* 6(7):e159.
- Usó DSI (diffusion spectrum imaging) en 5 sujetos, con 998 regiones de interés.
- Identificó un **núcleo estructural** posteromedial (precúneo, cíngulo posterior, istmo) que coincide con la red por defecto. La conectividad estructural predice parcialmente la funcional.

### 4.3 Sporns y la conectómica en red
- Sporns, Tononi y Kötter (2005) propusieron el término "conectoma".
- Libros: *Networks of the Brain* (MIT Press, 2010) y *Discovering the Human Connectome* (2012).
- Herramienta: **Brain Connectivity Toolbox** (Rubinov & Sporns, *NeuroImage* 2010).

### 4.4 Limitaciones
- La tractografía produce muchos falsos positivos (Maier-Hein y otros, *Nat Commun* 2017). Las métricas dependen de la parcelación, el umbral y el algoritmo.
- La conectividad funcional (correlación BOLD) no es causal ni anatómica.
- Las comparaciones con trazadores en macacos muestran una concordancia moderada.

## 5. Tendencias 2024–2026

- **Escáneres Connectom 2.0** (MGH, gradientes de ~500 mT/m) para microestructura *in vivo* (diámetro axonal).
- **BRAIN CONNECTS – LINC** (Linking Imaging to Neural Connectivity): combina dMRI *ex vivo* de cerebros humanos, OCT polarizada y trazadores en macacos para validar la tractografía a escala mesoscópica.
- **Big data poblacional**: UK Biobank (100.000 completados en 2025), ABCD y HCP Lifespan permiten modelos normativos del desarrollo y del envejecimiento (por ejemplo, las "brain charts" de Bethlehem y otros, *Nature* 2022, con >100.000 escáneres).

---

## Referencias

- Van Essen DC y otros (2013). The WU-Minn Human Connectome Project: an overview. *NeuroImage* 80:62–79. https://doi.org/10.1016/j.neuroimage.2013.05.041
- Glasser MF y otros (2016). A multi-modal parcellation of human cerebral cortex. *Nature* 536:171–178. https://doi.org/10.1038/nature18933 ; https://pubmed.ncbi.nlm.nih.gov/27437579/
- Harms MP y otros (2018). Extending the Human Connectome Project across ages: imaging protocols for the Lifespan Development and Aging projects. *NeuroImage*. https://pubmed.ncbi.nlm.nih.gov/30261308/
- HCP Aging: https://humanconnectome.org/study/hcp-lifespan-aging ; HCP Development: https://humanconnectome.org/study/hcp-lifespan-development/page/recruitment
- UK Biobank (2025). The world's largest imaging project reaches milestone of 100,000 scans. https://www.ukbiobank.ac.uk/discoveries-and-impact/major-achievements/the-worlds-largest-imaging-project-reaches-milestone-of-100000-scans/
- BHF (2025). Record-breaking human imaging project crosses the finish line. https://www.bhf.org.uk/what-we-do/news-from-the-bhf/news-archive/2025/july/record-breaking-human-imaging-project-crosses-the-finish-line
- Miller KL y otros (2016). Multimodal population brain imaging in the UK Biobank prospective epidemiological study. *Nat Neurosci*. https://doi.org/10.1038/nn.4393
- Hagmann P y otros (2008). Mapping the structural core of human cerebral cortex. *PLoS Biol*. https://doi.org/10.1371/journal.pbio.0060159
- Sporns O, Tononi G, Kötter R (2005). The human connectome. *PLoS Comput Biol*. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1239902/
- van den Heuvel MP, Sporns O (2011). Rich-club organization of the human connectome. *J Neurosci*. https://doi.org/10.1523/JNEUROSCI.3539-11.2011
- Bullmore E, Sporns O (2009). Complex brain networks. *Nat Rev Neurosci*. https://doi.org/10.1038/nrn2575
- Watts DJ, Strogatz SH (1998). Collective dynamics of 'small-world' networks. *Nature*. https://doi.org/10.1038/30918
- Wikipedia, Human Connectome Project (consultado para la cronología). https://en.wikipedia.org/wiki/Human_Connectome_Project
