# Bases de datos y datasets públicos en neurociencia

> Última revisión: 2026-12-07. Las condiciones de acceso cambian con frecuencia: confirma siempre la licencia y los términos de uso (DUA) en la web oficial antes de descargar o publicar resultados.

## Cómo leer esta tabla

- **Abierto**: descarga libre, sin registro o con registro simple (p. ej., CC0, CC-BY).
- **Registro + términos**: cuenta gratuita y aceptación de condiciones de uso.
- **Controlado**: solicitud formal, Data Use Agreement/Certification, aprobación institucional y a veces una tarifa.

## 1. Neuroimagen humana (MRI, fMRI, difusión, PET)

| Recurso | URL | Qué contiene | Licencia / acceso |
|---|---|---|---|
| **OpenNeuro** | https://openneuro.org | Repositorio de datasets en formato BIDS: MRI, fMRI, MEG, EEG, iEEG, PET. Miles de datasets de laboratorios de todo el mundo. | Abierto; los datasets públicos se publican bajo **CC0**. |
| **Human Connectome Project (HCP) / ConnectomeDB "powered by BALSA"** | https://www.humanconnectome.org · https://balsa.wustl.edu | HCP Young Adult (~1.100 adultos sanos, MRI estructural, fMRI en reposo y de tarea, difusión, MEG), además de proyectos Lifespan (Development, Aging) y Connectomes Related to Human Disease. **HCP-YA 2025 Release** (agosto de 2025): datos procesados de 1.071 sujetos y datos sin procesar de 1.113, con nueva corrección de sesgo de campo en fMRI. La ConnectomeDB original se dio de baja en septiembre de 2025; el acceso se hace ahora vía BALSA. BALSA aloja además mapas y escenas de Connectome Workbench de artículos publicados. | Registro + aceptación de *Open Access Data Use Terms*; datos "Restricted" (p. ej., edad exacta, familia, etnia) requieren solicitud aparte. No mezclar el Release 2025 con el antiguo S1200 (2017). |
| **UK Biobank** | https://www.ukbiobank.ac.uk | Cohorte de ~500.000 adultos del Reino Unido con genética, registros clínicos y estilo de vida. Proyecto de imagen (cerebro, corazón, cuerpo, hueso) que alcanzó **100.000 participantes escaneados en julio de 2025**; en marcha un segundo escaneo de seguimiento. | Controlado: registro institucional, solicitud de proyecto aprobada y tarifa de acceso; análisis en la plataforma en la nube (UKB-RAP). |
| **ABCD Study** (Adolescent Brain Cognitive Development) | https://abcdstudy.org · https://www.nbdc-datahub.org | ~11.880 niños estadounidenses reclutados con 9–10 años y seguidos longitudinalmente: MRI multimodal, cognición, salud mental, entorno, genética. Release 6.0 (con datos hasta el seguimiento de 6 años) y documentación del Release 7.0. | Controlado: Data Use Certification a través del **NIH Brain Development Cohorts (NBDC) Data Hub** (el NIMH Data Archive dejó de aceptar solicitudes nuevas de ABCD el 2 de junio de 2025). |
| **ADNI** (Alzheimer's Disease Neuroimaging Initiative) | https://adni.loni.usc.edu | Estudio longitudinal multicéntrico (desde 2004) en controles, deterioro cognitivo leve y Alzheimer: MRI, PET de amiloide y tau, LCR, biomarcadores plasmáticos, genética, evaluación clínica. | Controlado (gratuito): solicitud mediante el portal IDA de LONI y aceptación del Data Use Agreement; exige citar ADNI. |
| **ENIGMA Consortium** | https://enigma.ini.usc.edu | Consorcio internacional de genética de imagen con ~50 grupos de trabajo (depresión, esquizofrenia, TDAH, Parkinson, epilepsia, métodos EEG/MEG/MRS, etc.). Comparte **protocolos armonizados** y resultados de metaanálisis más que datos individuales. | Participación por grupos de trabajo; los datos crudos permanecen en los centros. Protocolos y algunos mapas de resumen públicos (p. ej., *ENIGMA Toolbox*). |
| **NeuroVault** | https://neurovault.org | Repositorio de mapas estadísticos sin umbral (fMRI, PET, VBM) y atlas parcelarios, con identificador permanente. | Abierto; los mapas se publican bajo **CC0**. |
| **Neurosynth** / **Neurosynth Compose** / **NiMARE** | https://neurosynth.org · https://compose.neurosynth.org · https://nimare.readthedocs.io | Neurosynth: metaanálisis automáticos a partir de coordenadas extraídas de miles de artículos de fMRI. Neurosynth Compose: plataforma web para metaanálisis curados y reproducibles (guía PRISMA) que ejecuta los modelos con NiMARE (publicada en *Imaging Neuroscience*, 2026). NiMARE: biblioteca Python de metaanálisis por coordenadas (ALE, MKDA, KDA) y por imágenes. | Abierto (datos y código abiertos; NiMARE con licencia MIT). |

## 2. Atlas, anatomía y transcriptómica

| Recurso | URL | Qué contiene | Licencia / acceso |
|---|---|---|---|
| **Allen Brain Map** (Allen Institute) | https://portal.brain-map.org | Atlas de expresión génica (ratón y humano), Allen Mouse Brain Connectivity Atlas, atlas de referencia CCFv3, Allen Cell Types Database (electrofisiología, morfología, modelos), taxonomías de tipos celulares por transcriptómica unicelular (BICCN/BICAN), Allen Brain Observatory (actividad en corteza visual). | Abierto con los *Terms of Use* del Allen Institute (uso libre con atribución). |
| **BigBrain** | https://bigbrainproject.org | Reconstrucción 3D a **20 µm** de un cerebro humano post mortem (7.404 secciones teñidas para cuerpos celulares; Amunts et al., *Science* 2013), con mapas citoarquitectónicos y capas corticales. Integrado en EBRAINS/siibra. | Abierto (descarga vía la web del proyecto y EBRAINS; consultar la licencia indicada para cada versión/derivado). |
| **EBRAINS Knowledge Graph** | https://search.kg.ebrains.eu · https://kg.ebrains.eu | Catálogo de metadatos (Proyecto, Dataset, Modelo, Software) del ecosistema europeo EBRAINS (herencia del Human Brain Project): Julich-Brain, atlas multiescala, electrofisiología, modelos. Filtros por modalidad y especie. | Mayoría abierta; datos humanos con información sensible requieren cuenta EBRAINS. Acceso programático con cuenta EBRAINS. |
| **CZ CELLxGENE Discover** | https://cellxgene.cziscience.com | Colección curada de datos de RNA-seq unicelular (scRNA-seq y snRNA-seq) de decenas de millones de células, incluidos atlas cerebrales humanos y de ratón; explorador web y API "Census" (Python/R). | Abierto; la mayoría de datasets bajo CC-BY 4.0. |
| **Human Protein Atlas – Brain** | https://www.proteinatlas.org/humanproteome/brain | Expresión de ARN y proteína por región cerebral en humano, cerdo y ratón; clasificación de genes enriquecidos por región y tipo celular. | Abierto (CC BY-SA 3.0). |

## 3. Conectómica de microscopía electrónica (EM)

| Recurso | URL | Qué contiene | Licencia / acceso |
|---|---|---|---|
| **FlyWire Codex** | https://codex.flywire.ai | Conectoma completo del cerebro de una *Drosophila* hembra adulta: **139.255 neuronas** y ~5×10⁷ sinapsis químicas (Dorkenwald et al., *Nature* 634, 2024), con anotación de tipos celulares (Schlegel et al., 2024). Búsqueda, visualización 3D y descarga. | Abierto (registro gratuito para algunas funciones); CC-BY 4.0. |
| **MICrONS Explorer** | https://www.microns-explorer.org | Milímetro cúbico de corteza visual de ratón con **imagen funcional (~76.000 neuronas registradas) + EM**: ~200.000 células (~84.000 neuronas) y ~524 millones de sinapsis; ~1,6 PB (MICrONS Consortium, *Nature* 640, 2025). Acceso mediante CAVE y Neuroglancer. | Abierto (CC-BY 4.0). |
| **H01** (Google Research + Lichtman Lab, Harvard) | https://h01-release.storage.googleapis.com/landing.html | Fragmento de ~1 mm³ de corteza temporal humana resecada en cirugía de epilepsia: ~57.000 células, ~150 millones de sinapsis, 1,4 PB (Shapson-Coe et al., *Science* 384, 2024). Primer dataset EM de más de un petabyte. | Abierto (CC-BY 4.0); navegable con Neuroglancer. |
| **BossDB** (Brain Observatory Storage Service & Database) | https://bossdb.org | Base de datos en la nube (AWS) para volúmenes 3D/4D de EM y tomografía de rayos X; aloja decenas de datasets (p. ej., MICrONS, conectomas de distintas especies). Acceso vía API `intern`. | Abierto (mayoría CC-BY 4.0). Cita: Hider et al., *Front. Neuroinform.* 2022. |

## 4. Neuronas individuales, electrofisiología y modelos

| Recurso | URL | Qué contiene | Licencia / acceso |
|---|---|---|---|
| **NeuroMorpho.Org** | https://neuromorpho.org | Mayor repositorio de reconstrucciones digitales 3D de morfología neuronal y glial (formato SWC) de múltiples especies y regiones; >200.000 reconstrucciones. | Abierto; descarga libre con cita de la publicación original. |
| **DANDI Archive** | https://dandiarchive.org | Archivo del BRAIN Initiative para neurofisiología celular: electrofisiología extracelular/intracelular, imagen óptica (calcio), comportamiento, en formato **NWB** (Neurodata Without Borders); también microscopía en formato OME-Zarr. | Abierto (CC0 o CC-BY 4.0, elegido por el depositante). Sin tarifa. |
| **NeuroElectro** | https://neuroelectro.org | Propiedades electrofisiológicas básicas (potencial de reposo, anchura del potencial de acción, resistencia de entrada, etc.) extraídas por minería de texto de la literatura y curadas a mano, para cientos de tipos neuronales (Tripathy et al., *Front. Neuroinform.* 2014). | Abierto (web, API REST y biblioteca Python). Proyecto de mantenimiento limitado: verificar actualización. |
| **ModelDB** (SenseLab, Yale) | https://modeldb.science | Repositorio de modelos computacionales publicados (NEURON, NEST, Brian, Python, MATLAB, etc.) con código ejecutable vinculado a su artículo. | Abierto; cada modelo conserva la licencia de sus autores. |

## Recomendaciones prácticas

1. **Empieza por datos abiertos y en BIDS/NWB** (OpenNeuro, DANDI): son los más fáciles de procesar con herramientas estándar (fMRIPrep, MNE-Python, pynwb).
2. **Para cohortes grandes** (UK Biobank, ABCD, ADNI, HCP-Restricted) planifica semanas para la aprobación y respeta las cláusulas de no reidentificación.
3. **Cita siempre** el dataset (DOI) y los artículos fundacionales; muchos repositorios lo exigen en sus términos.
4. **Conectómica EM**: aprende Neuroglancer y CAVE (ver `02-herramientas-software.md`) antes de intentar descargar volúmenes de petabytes.

## Referencias

- Dorkenwald S. et al. (2024). Neuronal wiring diagram of an adult brain. *Nature* 634:124–138. https://doi.org/10.1038/s41586-024-07558-y
- MICrONS Consortium (2025). Functional connectomics spanning multiple areas of mouse visual cortex. *Nature* 640:435–447. Nota de prensa NIH: https://www.nih.gov/news-events/news-releases/scientists-map-unprecedented-detail-connections-visual-perception-mouse-brain
- Shapson-Coe A. et al. (2024). A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution. *Science* 384:eadk4858. https://doi.org/10.1126/science.adk4858
- Amunts K. et al. (2013). BigBrain: an ultrahigh-resolution 3D human brain model. *Science* 340:1472–1475.
- Hider R. et al. (2022). The Brain Observatory Storage Service and Database (BossDB). *Front. Neuroinform.* 16:828787. https://www.frontiersin.org/articles/10.3389/fninf.2022.828787/full
- Tripathy S. J. et al. (2014). NeuroElectro: a window to the world's neuron electrophysiology data. *Front. Neuroinform.* 8:40. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4010726/
- Neurosynth Compose (2026). *Imaging Neuroscience* 4. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12849227/
- HCP Young Adult 2025 Release: https://www.humanconnectome.org/study/hcp-young-adult/document/hcp-young-adult-2025-release
- UK Biobank, hito de 100.000 escaneos: https://www.ukbiobank.ac.uk/discoveries-and-impact/major-achievements/the-worlds-largest-imaging-project-reaches-milestone-of-100000-scans/
- ABCD Data Release 6.0 / NBDC: https://abcdstudy.org/scientists/data-sharing-data-release-6/ · https://heal.nih.gov/news/news/nih-brain-development-cohorts-data-hub
- EBRAINS – Find data: https://www.ebrains.eu/data/find-data/find-data/
- ENIGMA Consortium: https://enigma.ini.usc.edu/
