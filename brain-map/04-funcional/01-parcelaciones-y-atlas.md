# Parcelaciones y atlas del cerebro humano

> Última revisión: 2026-12-07. Las cifras de número de regiones se tomaron de las publicaciones originales o de la documentación oficial (FreeSurfer, FSL, CBIG, TemplateFlow). Cuando una fuente no permitió confirmar un dato, se indica.

## 1. Qué es una parcelación y por qué hay tantas

Una **parcelación** divide la corteza (y a veces estructuras subcorticales y cerebelo) en regiones discretas que se asumen internamente homogéneas según algún criterio. Un **atlas** es la parcelación junto con un espacio de referencia (plantilla volumétrica o superficie) en el que está definida, a veces con mapas probabilísticos.

Los criterios de delimitación varían y generan atlas no equivalentes:

| Criterio | Qué mide | Ejemplos |
|---|---|---|
| Citoarquitectura / mieloarquitectura | Densidad, tamaño y laminación de neuronas o mielina en histología post mortem | Brodmann, Julich-Brain |
| Macroanatomía (giros y surcos) | Pliegues visibles en MRI T1 | AAL, Harvard-Oxford, Desikan-Killiany, Destrieux |
| Conectividad funcional en reposo (rs-fcMRI) | Correlaciones BOLD espontáneas | Yeo 7/17, Schaefer, Gordon, Power 264 |
| Conectividad estructural (tractografía) + funcional | Patrones de conexión de dMRI y fMRI | Brainnetome |
| Multimodal | Arquitectura (mielina T1w/T2w, grosor), función (tareas), conectividad y topografía (retinotopía) | Glasser HCP-MMP1.0 |

Dos propiedades conviene distinguir:
- **Granularidad**: número de parcelas (de ~7 redes a 1000 parcelas).
- **Tipo**: *duro* (cada vóxel/vértice pertenece a una región) vs. *probabilístico* (probabilidad de pertenencia, p. ej. Harvard-Oxford, Julich-Brain).

> Julich-Brain se describe con detalle (método, jerarquía y las 207 regiones de la versión 3.1 con sus centroides MNI) en [`05-atlas-julich-brain-ebrains.md`](05-atlas-julich-brain-ebrains.md).

## 2. Tabla comparativa de atlas

| Atlas | Año / referencia | Base | Nº regiones | Espacio nativo | Cobertura | Notas clave |
|---|---|---|---|---|---|---|
| **Brodmann** | 1909, monografía *Vergleichende Lokalisationslehre der Großhirnrinde* | Citoarquitectura en cortes histológicos | Áreas numeradas 1–52 (la numeración abarca varias especies; el número de áreas humanas reportado varía en la literatura, p. ej. 43–48) | Dibujos esquemáticos 2D; no es un atlas 3D | Corteza | Muchas reproducciones de libros de texto son incorrectas; los "BA" en MNI suelen ser aproximaciones vía Talairach |
| **AAL / AAL2 / AAL3** | Tzourio-Mazoyer 2002; Rolls 2015 (AAL2); Rolls 2020 (AAL3) | Macroanatomía en un único sujeto (MNI single-subject, "Colin27") | AAL: 116 (90 cerebrales —incluidos núcleos grises— + 26 cerebelosas; algunos estudios agrupan distinto); AAL3: 166 etiquetas (número máximo de etiqueta 170) | MNI (volumen) | Corteza, subcórtex, cerebelo; AAL3 añade subdivisiones talámicas, accumbens, SN, VTA, núcleo rojo, locus coeruleus, rafe | Muy usado por simplicidad; basado en un solo cerebro; regiones grandes; los autores advierten cautela con núcleos diminutos de AAL3 |
| **Harvard-Oxford** | Distribuido con FSL (Harvard Center for Morphometric Analysis; Makris, Desikan, Frazier, Goldstein) | Segmentaciones manuales de T1 de varios sujetos registradas afinmente a MNI152 | 48 corticales + 21 subcorticales (versión actual de FSL) | MNI152 (volumen), probabilístico | Corteza + subcórtex | Disponible con umbrales (0/25/50 %) y versión lateralizada |
| **Desikan-Killiany (aparc)** | Desikan 2006, *NeuroImage* | Giros definidos entre fondos de surcos, trazado manual en 40 sujetos | 34 por hemisferio (68 total) | Superficie FreeSurfer (fsaverage / sujeto) | Corteza | Etiquetado automático con ICC medio 0,835 frente a manual; la variante DKT (Klein & Tourville 2012) armoniza reglas |
| **Destrieux (aparc.a2009s)** | Destrieux 2010, *NeuroImage* | Sulco-giral (cada vértice clasificado como surco o giro) con nomenclatura anatómica estándar | 74 por hemisferio (148 total) | Superficie FreeSurfer | Corteza | Mayor resolución anatómica que DK; separa surcos y giros |
| **Glasser HCP-MMP1.0** | Glasser 2016, *Nature* 536:171–178 | Multimodal: mielina (T1w/T2w), grosor, fMRI de tareas, rs-fMRI, topografía | **180 áreas por hemisferio** (360 total): 97 nuevas, 83 previamente descritas | Superficie fs_LR (CIFTI, HCP) | Corteza | Grupo de 210 adultos jóvenes del HCP; clasificador automático detectó el 96,6 % de las áreas en sujetos nuevos; requiere alineamiento MSMAll para rendimiento óptimo |
| **Schaefer 2018** | Schaefer 2018, *Cerebral Cortex* 28:3095–3114 | rs-fcMRI con gwMRF (combina gradientes locales + agrupamiento global) | 100, 200, …, 1000 parcelas (10 resoluciones) | fsaverage, fs_LR, MNI152 | Corteza | Cada parcela se asigna a las redes Yeo 7 o 17; parcelas más homogéneas que cuatro alternativas publicadas; muy usado en conectómica |
| **Gordon 2016** | Gordon et al., *Cerebral Cortex* 26(1):288–303 (online 2014) | Mapas de bordes de rs-FC (gradientes) | 333 parcelas corticales | Superficie (Conte69/fs_LR) y volumen | Corteza | Parcelas coinciden con áreas 17, 2, 3 y 4; asignadas a comunidades de redes |
| **Brainnetome (BN-246)** | Fan 2016, *Cerebral Cortex* 26:3508–3526 | Conectividad anatómica (tractografía dMRI) + caracterización funcional (rs-FC, metaanálisis BrainMap) | 246 = 210 corticales + 36 subcorticales | MNI (volumen) y superficie | Corteza + subcórtex | Incluye perfiles funcionales por subregión |
| **Julich-Brain** | Amunts 2020, *Science* 369:988–992 | Citoarquitectura en 10 cerebros post mortem por área, mapas probabilísticos 3D | ~250 áreas (corticales y núcleos subcorticales); versión en evolución dentro de EBRAINS | MNI Colin27, MNI152, BigBrain | Corteza + núcleos | Sucesor moderno de Brodmann; probabilístico; versiones actualizadas continuamente |
| **Yeo 7 / 17 redes** | Yeo 2011, *J Neurophysiol* 106:1125–1165 | Agrupamiento de rs-fcMRI en 1000 sujetos con alineamiento de superficie | 7 o 17 redes | fsaverage5, MNI152 (FreeSurfer) | Corteza | Redes: visual, somatomotora, atención dorsal, atención ventral (saliencia), límbica, control frontoparietal, default; ver archivo 02 |
| **Power 264** | Power 2011, *Neuron* 72:665–678 | Metaanálisis de tareas + rs-FC | 264 ROIs esféricas ("áreas putativas") | MNI/Talairach (volumen) | Corteza, subcórtex, cerebelo | Conjunto de nodos, no parcelación exhaustiva |

## 3. Espacios estándar

| Espacio | Tipo | Origen | Uso típico | Advertencias |
|---|---|---|---|---|
| **Talairach** | Volumen | Talairach & Tournoux 1988; un único cerebro post mortem (hemisferio de una mujer de 60 años) | Coordenadas históricas, Talairach Daemon | No representativo; conversiones MNI↔Talairach (p. ej. Lancaster/icbm2tal) introducen errores sistemáticos |
| **MNI305 / MNI152** | Volumen | Promedio de 305 y 152 cerebros jóvenes del Montreal Neurological Institute (ICBM) | Estándar de facto en fMRI volumétrica (SPM, FSL) | Existen múltiples variantes: 6th generation (FSL), **ICBM 2009a/b/c no lineal** (asimétrico/simétrico, Fonov et al.); sus coordenadas difieren en milímetros |
| **fsaverage** | Superficie | Promedio de 40 sujetos de FreeSurfer, registro esférico basado en curvatura | Análisis corticales de superficie; mallas fsaverage (163 842 vértices/hemisferio), fsaverage6, fsaverage5 | Hemisferios no correspondientes vértice a vértice |
| **fs_LR** | Superficie | Van Essen 2012: versión híbrida de fsaverage con correspondencia geográfica izquierda-derecha | HCP (CIFTI "grayordinates"), Glasser; mallas 164k y 32k | Usado con registro MSMSulc/MSMAll |
| **BigBrain** | Volumen histológico 20 µm | Un cerebro seccionado y digitalizado (Amunts 2013) | Anclaje de Julich-Brain, análisis laminar | Un solo individuo |

**Herramientas de conversión**: TemplateFlow (repositorio de plantillas y atlas con nomenclatura BIDS), `neuromaps` (transformación entre fsaverage, fs_LR, MNI152 y CIVET), `nilearn.datasets` (descarga de AAL, Harvard-Oxford, Destrieux, Schaefer, Yeo, etc.).

## 4. Cómo elegir una parcelación

| Pregunta | Recomendación razonada |
|---|---|
| ¿Datos volumétricos (MNI) o de superficie? | Superficie → Glasser, Schaefer, DK/Destrieux; Volumen → Harvard-Oxford, AAL3, Brainnetome, Schaefer-MNI |
| ¿Hipótesis anatómica (p. ej. grosor cortical por giro)? | Desikan-Killiany o Destrieux (FreeSurfer genera estos por sujeto) |
| ¿Hipótesis citoarquitectónica (p. ej. BA44 vs BA45, subcampos del hipocampo, V1)? | Julich-Brain (mapas probabilísticos) |
| ¿Conectómica funcional / grafos? | Schaefer (200–400 suele equilibrar resolución y SNR), Gordon 333, Power 264, Glasser 360 |
| ¿Necesito subcórtex y cerebelo? | Brainnetome, AAL3, o combinar Schaefer + atlas subcortical (p. ej. Tian 2020) + cerebelo (SUIT) |
| ¿Resultados comparables con la literatura de redes? | Usar asignación a Yeo 7/17 (Schaefer la incluye) |
| ¿Datos HCP o de alta calidad multimodal? | Glasser HCP-MMP1.0 con alineamiento MSMAll |
| ¿Población no adulta-joven (niños, ancianos, patología)? | Considerar parcelaciones individualizadas o específicas de edad; los atlas de grupo pierden precisión |

**Principios generales**
1. **No existe una parcelación "correcta"**: la elección condiciona los resultados (número de nodos altera métricas de grafos). Repetir análisis con ≥2 parcelaciones/resoluciones es buena práctica.
2. **Variabilidad individual**: las fronteras funcionales varían entre personas; los enfoques de *precision functional mapping* y parcelaciones individuales (Gordon, Laumann, Kong et al.) muestran topografías idiosincráticas.
3. **Coherencia de espacio**: no mezclar coordenadas Talairach con atlas MNI sin transformación; documentar la versión exacta de la plantilla (p. ej. `MNI152NLin2009cAsym`).
4. **Etiquetas "Brodmann" en MNI**: son aproximaciones; para áreas citoarquitectónicas usar mapas probabilísticos de Julich-Brain.

## Referencias

- Brodmann K. (1909). *Vergleichende Lokalisationslehre der Großhirnrinde*. Leipzig: Barth. Revisión: Zilles K., Amunts K. (2010). Centenary of Brodmann's map — conception and fate. *Nature Reviews Neuroscience* 11(2):139–145. https://doi.org/10.1038/nrn2776
- Tzourio-Mazoyer N. et al. (2002). Automated anatomical labeling of activations in SPM using a macroscopic anatomical parcellation of the MNI MRI single-subject brain. *NeuroImage* 15:273–289. https://doi.org/10.1006/nimg.2001.0978
- Rolls E.T., Huang C.C., Lin C.P., Feng J., Joliot M. (2020). Automated anatomical labelling atlas 3. *NeuroImage* 206:116189. https://doi.org/10.1016/j.neuroimage.2019.116189 ; página AAL (GIN-CNRS): https://www.gin.cnrs.fr/en/tools/aal/ ; https://oxcns.org/aal3.html
- FSL — Templates and Atlases (Harvard-Oxford: 48 corticales, 21 subcorticales). https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/Atlases
- Desikan R.S. et al. (2006). An automated labeling system for subdividing the human cerebral cortex on MRI scans into gyral based regions of interest. *NeuroImage* 31(3):968–980. https://doi.org/10.1016/j.neuroimage.2006.01.021
- Destrieux C., Fischl B., Dale A., Halgren E. (2010). Automatic parcellation of human cortical gyri and sulci using standard anatomical nomenclature. *NeuroImage* 53(1):1–15. https://doi.org/10.1016/j.neuroimage.2010.06.010
- FreeSurfer wiki — CorticalParcellation; DestrieuxAtlasChanges. https://surfer.nmr.mgh.harvard.edu/fswiki/CorticalParcellation
- Glasser M.F. et al. (2016). A multi-modal parcellation of human cerebral cortex. *Nature* 536(7615):171–178. https://doi.org/10.1038/nature18933
- Schaefer A. et al. (2018). Local-global parcellation of the human cerebral cortex from intrinsic functional connectivity MRI. *Cerebral Cortex* 28(9):3095–3114. https://doi.org/10.1093/cercor/bhx179
- Gordon E.M. et al. (2016; online 2014). Generation and evaluation of a cortical area parcellation from resting-state correlations. *Cerebral Cortex* 26(1):288–303. https://pmc.ncbi.nlm.nih.gov/articles/PMC4677978
- Fan L. et al. (2016). The Human Brainnetome Atlas: a new brain atlas based on connectional architecture. *Cerebral Cortex* 26(8):3508–3526. https://doi.org/10.1093/cercor/bhw157
- Amunts K., Mohlberg H., Bludau S., Zilles K. (2020). Julich-Brain: a 3D probabilistic atlas of the human brain's cytoarchitecture. *Science* 369(6506):988–992. https://doi.org/10.1126/science.abb4588 ; nota de prensa FZJ: https://fzj.de/en/news/archive/press-release/2020/2020-07-31-julich-brain-atlas_en
- Yeo B.T.T. et al. (2011). The organization of the human cerebral cortex estimated by intrinsic functional connectivity. *Journal of Neurophysiology* 106(3):1125–1165. https://doi.org/10.1152/jn.00338.2011
- Power J.D. et al. (2011). Functional network organization of the human brain. *Neuron* 72(4):665–678. https://doi.org/10.1016/j.neuron.2011.09.006
- Van Essen D.C., Glasser M.F., Dierker D.L., Harwell J., Coalson T. (2012). Parcellations and hemispheric asymmetries of human cerebral cortex analyzed on surface-based atlases. *Cerebral Cortex* 22(10):2241–2262. https://doi.org/10.1093/cercor/bhr291
- Fonov V. et al. (2011). Unbiased average age-appropriate atlases for pediatric studies. *NeuroImage* 54(1):313–327 (método de las plantillas ICBM 2009). https://pubmed.ncbi.nlm.nih.gov/20656036/ ; McGill BIC, ICBM152 nonlinear 2009: https://www.mcgill.ca/bic/icbm152-152-nonlinear-atlases-version-2009
- Talairach J., Tournoux P. (1988). *Co-planar Stereotaxic Atlas of the Human Brain*. Stuttgart: Thieme.
- TemplateFlow — Schaefer2018 en fsaverage. https://gin.g-node.org/templateflow/tpl-fsaverage
