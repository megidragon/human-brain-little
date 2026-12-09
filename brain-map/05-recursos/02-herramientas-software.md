# Herramientas de software para investigar el cerebro

> Última revisión: 2026-12-07. Casi todo lo listado es software libre/gratuito para uso académico; revisa la licencia de cada proyecto (algunas, como FreeSurfer o FSL, tienen condiciones específicas para uso comercial).

## 0. El estándar que conecta todo: BIDS

| Herramienta | URL | Qué es | Para qué sirve |
|---|---|---|---|
| **BIDS** (Brain Imaging Data Structure) | https://bids.neuroimaging.io | Estándar comunitario para organizar y nombrar datos de neuroimagen y neurofisiología (MRI, fMRI, dMRI, EEG, MEG, iEEG, PET, microscopía, etc.) con metadatos en JSON/TSV. Incluye el *BIDS Validator*. | Permite que tus datos funcionen directamente con las "BIDS Apps" (fMRIPrep, QSIPrep, MRIQC…) y que se puedan publicar en OpenNeuro. Es lo primero que conviene aprender. |

## 1. Neuroimagen por resonancia (MRI estructural, fMRI, difusión)

| Herramienta | URL | Descripción | Para qué sirve |
|---|---|---|---|
| **FreeSurfer** | https://surfer.nmr.mgh.harvard.edu | Suite del MGH/Harvard para reconstrucción de superficies corticales a partir de MRI T1. | Segmentación subcortical, espesor cortical, parcelaciones (Desikan-Killiany, Destrieux), registro esférico entre sujetos; herramientas recientes basadas en aprendizaje profundo (SynthSeg, SynthStrip). |
| **FSL** (FMRIB Software Library) | https://fsl.fmrib.ox.ac.uk | Biblioteca de Oxford (Wellcome Centre for Integrative Neuroimaging). | fMRI (FEAT, MELODIC/ICA), difusión (BET, eddy, TBSS, BEDPOSTX, probtrackx), registro (FLIRT/FNIRT), estadística no paramétrica (randomise). |
| **SPM** (Statistical Parametric Mapping) | https://www.fil.ion.ucl.ac.uk/spm/ | Paquete del FIL (UCL) en MATLAB (existe también versión compilada que no requiere licencia de MATLAB; consulta la web para las opciones de uso desde Python de las versiones recientes). | Modelo lineal general para fMRI/PET, VBM, DCM (*Dynamic Causal Modelling*), análisis M/EEG. Base teórica de buena parte de la estadística en neuroimagen. |
| **AFNI** | https://afni.nimh.nih.gov | Suite del NIMH (C, shell, Python). | Preprocesamiento y análisis de fMRI (afni_proc.py), análisis de grupo (3dLME, 3dMVM), control de calidad muy detallado, visualización interactiva. |
| **ANTs** (Advanced Normalization Tools) | https://github.com/ANTsX/ANTs | Biblioteca de registro de imágenes (SyN) y segmentación; interfaz Python **ANTsPy**. | Normalización espacial de alta precisión a plantillas (MNI), corrección de sesgo N4, espesor cortical. Usado internamente por fMRIPrep. |
| **fMRIPrep** | https://fmriprep.org | "BIDS App" (contenedor Docker/Apptainer) de NiPreps que combina FSL, ANTs, FreeSurfer y AFNI. | Preprocesamiento robusto y reproducible de fMRI (corrección de movimiento, distorsión, registro, confusores) con informe HTML de calidad. Estándar de facto. |
| **MRtrix3** | https://www.mrtrix.org | Software de imagen por difusión (C++/Python). | Deconvolución esférica restringida (CSD), tractografía probabilística, SIFT2, conectomas estructurales, análisis *fixel-based*. |
| **DSI Studio** | https://dsi-studio.labsolver.org | Programa gráfico multiplataforma para difusión. | Reconstrucción GQI/DTI/QSDR, tractografía determinista, atlas de tractos (HCP-1065), autotrack, tractografía de correlación. Muy accesible para empezar. |
| **Connectome Workbench** | https://www.humanconnectome.org/software/connectome-workbench | Visualizador (wb_view) y herramientas de línea de comandos (wb_command) del HCP. | Visualizar y manipular datos en formato CIFTI y superficies GIFTI (grayordinates); imprescindible para datos HCP y escenas de BALSA. |
| **nilearn** | https://nilearn.github.io | Biblioteca Python (sobre scikit-learn y nibabel). | Modelos GLM de fMRI, conectividad funcional, decodificación con aprendizaje automático, atlas y visualización de mapas cerebrales. Puerta de entrada ideal en Python. |

## 2. Electrofisiología no invasiva (EEG/MEG) e intracraneal

| Herramienta | URL | Descripción | Para qué sirve |
|---|---|---|---|
| **MNE-Python** | https://mne.tools | Biblioteca Python de referencia para M/EEG, iEEG y fNIRS. | Lectura de múltiples formatos, filtrado, ICA, épocas y potenciales evocados, tiempo-frecuencia, localización de fuentes (MNE, dSPM, beamformers), estadística por clusters, decodificación. Integración con BIDS (MNE-BIDS). |
| **EEGLAB** | https://sccn.ucsd.edu/eeglab/ | Toolbox de MATLAB (SCCN, UC San Diego). | Análisis EEG interactivo con fuerte énfasis en ICA; enorme ecosistema de plugins (ICLabel, clean_rawdata/ASR, LIMO). |
| **Brainstorm** | https://neuroimage.usc.edu/brainstorm/ | Aplicación MATLAB/Java con interfaz gráfica (versión compilada no requiere licencia de MATLAB). | M/EEG, iEEG/SEEG, localización de fuentes, conectividad; muy didáctico gracias a sus tutoriales. |

## 3. Simulación y modelado computacional

| Herramienta | URL | Descripción | Para qué sirve |
|---|---|---|---|
| **NEURON** | https://www.neuron.yale.edu | Simulador (Yale/Duke) de neuronas multicompartimentales con interfaz Python y lenguaje NMODL. | Modelos biofísicos detallados (canales iónicos, dendritas, sinapsis) y redes; muchos modelos de ModelDB usan NEURON. |
| **Brian2** | https://briansimulator.org | Simulador de redes de neuronas de impulsos (*spiking*) en Python. | Escribir ecuaciones del modelo directamente en notación matemática; ideal para docencia y prototipado rápido. |
| **NEST** | https://www.nest-simulator.org | Simulador de redes *spiking* a gran escala (NEST Initiative; integrado en EBRAINS). | Redes de millones de neuronas puntuales en clústeres/supercomputadores (MPI). |

## 4. Conectómica y visualización de grandes volúmenes

| Herramienta | URL | Descripción | Para qué sirve |
|---|---|---|---|
| **Neuroglancer** | https://github.com/google/neuroglancer | Visor web WebGL de Google para volúmenes 3D a escala de petabytes. | Navegar datasets EM (H01, MICrONS, FlyWire) y segmentaciones; mallas 3D y anotaciones. |
| **CAVE** (Connectome Annotation Versioning Engine) | https://github.com/CAVEconnectome · cliente: https://caveconnectome.github.io/CAVEclient/ | Infraestructura para segmentaciones editables y versionadas con tablas de sinapsis y anotaciones; cliente Python **CAVEclient**. | Consultar sinapsis, tipos celulares y versiones del conectoma de MICrONS, FlyWire y otros proyectos. |
| **neuPrint** | https://neuprint.janelia.org | Base de datos de grafos (Neo4j) y web de Janelia para conectomas de *Drosophila* (hemibrain, MANC, etc.); cliente **neuprint-python**. | Buscar neuronas por tipo, consultar conectividad entrante/saliente y descargar esqueletos. |
| **napari** | https://napari.org | Visor de imágenes multidimensionales en Python con sistema de plugins. | Explorar y anotar microscopía (confocal, light-sheet, EM), segmentaciones y datos de calcio; se integra con NumPy, dask y zarr. |

## 5. Ruta sugerida para empezar con Python

1. **Fundamentos (2–4 semanas)**: Python + NumPy, pandas, Matplotlib, Jupyter. Instala un entorno con `conda`/`mamba` o `uv`.
2. **Formatos y estándar**: aprende **BIDS** (especificación + validador) y `nibabel` (leer NIfTI/GIFTI/CIFTI). Descarga un dataset pequeño de **OpenNeuro** (p. ej., con `openneuro-py` o DataLad).
3. **Neuroimagen funcional**: tutoriales de **nilearn** (visualización, GLM de primer y segundo nivel, conectividad con atlas). Después, ejecuta **fMRIPrep** en Docker/Apptainer sobre tu dataset BIDS y analiza sus salidas con nilearn.
4. **M/EEG**: tutoriales oficiales de **MNE-Python** usando su dataset de ejemplo (`mne.datasets.sample`), y luego un dataset EEG de OpenNeuro con MNE-BIDS.
5. **Neurofisiología celular**: `pynwb` + `dandi` para descargar sesiones de **DANDI**; análisis de spikes/calcio.
6. **Modelado**: material de **Neuromatch Academy** (Computational Neuroscience) y simulaciones en **Brian2**; pasa a **NEURON** (interfaz Python) para modelos con morfología.
7. **Conectómica**: `CAVEclient` para MICrONS/FlyWire, `neuprint-python` para hemibrain, y **Neuroglancer** para visualizar.
8. **Buenas prácticas**: control de versiones (git), contenedores, DataLad para versionar datos, y semillas aleatorias/registro de versiones para reproducibilidad.

## Referencias

- Gorgolewski K. J. et al. (2016). The brain imaging data structure, a format for organizing and describing outputs of neuroimaging experiments. *Scientific Data* 3:160044.
- Esteban O. et al. (2019). fMRIPrep: a robust preprocessing pipeline for functional MRI. *Nature Methods* 16:111–116.
- Fischl B. (2012). FreeSurfer. *NeuroImage* 62:774–781.
- Jenkinson M. et al. (2012). FSL. *NeuroImage* 62:782–790.
- Cox R. W. (1996). AFNI: software for analysis and visualization of functional magnetic resonance neuroimages. *Computers and Biomedical Research* 29:162–173.
- Avants B. B. et al. (2008). Symmetric diffeomorphic image registration with cross-correlation. *Medical Image Analysis* 12:26–41.
- Tournier J.-D. et al. (2019). MRtrix3: A fast, flexible and open software framework for medical image processing and visualisation. *NeuroImage* 202:116137.
- Abraham A. et al. (2014). Machine learning for neuroimaging with scikit-learn. *Front. Neuroinform.* 8:14 (origen de nilearn).
- Gramfort A. et al. (2013). MEG and EEG data analysis with MNE-Python. *Front. Neurosci.* 7:267.
- Delorme A., Makeig S. (2004). EEGLAB. *J. Neurosci. Methods* 134:9–21.
- Tadel F. et al. (2011). Brainstorm: a user-friendly application for MEG/EEG analysis. *Comput. Intell. Neurosci.* 2011:879716.
- Hines M. L., Carnevale N. T. (1997). The NEURON simulation environment. *Neural Computation* 9:1179–1209.
- Stimberg M., Brette R., Goodman D. F. M. (2019). Brian 2, an intuitive and efficient neural simulator. *eLife* 8:e47314.
- Gewaltig M.-O., Diesmann M. (2007). NEST (NEural Simulation Tool). *Scholarpedia* 2(4):1430.
- Plaza S. M. et al. (2022). neuPrint: an open access tool for EM connectomics. *Front. Neuroinform.* 16:896292.
- Sitios oficiales enlazados en cada tabla (consultados en diciembre de 2026).
