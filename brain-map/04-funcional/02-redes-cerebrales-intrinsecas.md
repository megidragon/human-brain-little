# Redes cerebrales intrínsecas, gradientes y jerarquía cortical

> Última revisión: 2026-12-07.

## 1. Conceptos base

- **Conectividad funcional intrínseca (en reposo)**: correlación temporal de las fluctuaciones lentas (< ~0,1 Hz) de la señal BOLD entre regiones mientras el sujeto no realiza una tarea explícita. Regiones que co-fluctúan forman **redes intrínsecas** (*intrinsic connectivity networks*, ICN).
- **Métodos de identificación**: correlación con semilla (*seed-based*), análisis de componentes independientes (ICA), agrupamiento (*clustering*) como Yeo 2011, detección de comunidades sobre grafos (Power 2011), y técnicas de reducción de dimensionalidad que producen **gradientes** continuos (Margulies 2016).
- **Advertencia**: la conectividad funcional no implica conexión anatómica directa; refleja acoplamiento estadístico, sensible a movimiento de cabeza, respiración y preprocesado (p. ej. regresión de señal global).

## 2. Hitos históricos

| Año | Trabajo | Aporte |
|---|---|---|
| 2001 | **Raichle et al.**, *PNAS* — "A default mode of brain function" | Propone un estado basal organizado ("default mode") que se *suspende* durante conductas dirigidas a metas; basado en desactivaciones consistentes en tareas y en datos de PET (fracción de extracción de oxígeno) |
| 2002 | **Corbetta & Shulman**, *Nat Rev Neurosci* | Sistemas atencionales parcialmente segregados: **dorsal** (dirigido a metas, top-down) y **ventral** (estímulo-dirigido; actúa como "interruptor de circuito" del dorsal) |
| 2007 | **Seeley et al.**, *J Neurosci* | Disocia una red de **saliencia** (cíngulo anterior dorsal + corteza frontoinsular) de una red de **control ejecutivo** (frontal y parietal laterales); la ansiedad previa al escáner covariaba con la conectividad de saliencia y el rendimiento ejecutivo con la de control |
| 2011 | **Yeo et al.**, *J Neurophysiol* | Agrupamiento de rs-fcMRI en 1000 sujetos con alineamiento de superficie → parcelaciones de **7 y 17 redes**; redes locales en cortezas sensoriomotoras y redes distribuidas en cortezas de asociación |
| 2011 | **Power et al.**, *Neuron* | 264 áreas putativas (nodos) y estructura de comunidades del grafo cerebral, con subsistemas que coinciden con sistemas de tarea |
| 2016 | **Margulies et al.**, *PNAS* | Gradiente principal de conectividad: de cortezas sensoriales/motoras primarias a la **red por defecto** en el extremo opuesto, en humanos y macacos |

## 3. Catálogo de redes intrínsecas

Correspondencia aproximada entre nomenclaturas (Yeo 7 es la más usada como referencia):

| Red (nombre habitual) | Yeo 7 | Nodos principales | Funciones asociadas | Alteraciones clínicas asociadas (ejemplos de la literatura) |
|---|---|---|---|---|
| **Default mode (DMN)** | Default | Corteza prefrontal medial, cíngulo posterior/precúneo, lóbulo parietal inferior (giro angular), temporal lateral, formación hipocampal | Pensamiento autorreferencial, memoria autobiográfica, simulación prospectiva, cognición social (mentalización), divagación mental; desactivada en tareas externas exigentes | Depósito amiloide en Alzheimer coincide con nodos DMN; alteraciones en depresión y esquizofrenia |
| **Saliencia / cíngulo-opercular** | Ventral Attention (en Yeo 7 incluye saliencia) | Ínsula anterior (frontoinsular), cíngulo anterior dorsal, opérculo frontal; también amígdala, estriado ventral | Detección de estímulos relevantes (internos y externos), interocepción, conmutación entre DMN y control ejecutivo | Demencia frontotemporal variante conductual (Seeley) |
| **Control frontoparietal (ejecutiva)** | Frontoparietal (Control) | Corteza prefrontal dorsolateral, parietal posterior lateral (IPS/IPL), cíngulo medio | Memoria de trabajo, control flexible ("hub" adaptable), mantenimiento de reglas | Disfunción ejecutiva transdiagnóstica |
| **Atención dorsal (DAN)** | Dorsal Attention | Surco intraparietal / lóbulo parietal superior, campos oculares frontales (FEF), MT+ | Orientación voluntaria (top-down) de la atención espacial, mapas de prioridad | Contribuye a heminegligencia (junto con la ventral) |
| **Atención ventral (VAN)** | Ventral Attention | Unión temporoparietal (TPJ) y corteza frontal ventral, con lateralización derecha | Reorientación ante estímulos inesperados relevantes ("circuit breaker") | Lesiones TPJ derecha → negligencia espacial |
| **Somatomotora** | Somatomotor | Giros precentral y poscentral, área motora suplementaria, corteza auditiva (en Yeo 7 se agrupa aquí en parte) | Ejecución motora, procesamiento somatosensorial | — |
| **Visual** | Visual | Corteza occipital (V1–extrastriada) | Procesamiento visual | — |
| **Límbica** | Limbic | Corteza orbitofrontal, polo temporal | Valor, emoción; nota: en rs-fMRI estas regiones tienen baja SNR por artefactos de susceptibilidad, lo que limita su caracterización | — |
| **Lenguaje** | No separada en Yeo 7 (se reparte entre control/default) | Giro frontal inferior izquierdo, temporal superior/medio posterior izquierdo | Comprensión y producción lingüística; red lateralizada a la izquierda, bien definida con mapeo individual (localizadores de Fedorenko y otros) | Afasias |

Notas:
- **Yeo 17** subdivide estas redes (p. ej. tres subredes de control frontoparietal A/B/C; DMN en varias subredes; visual central/periférica; somatomotora A/B).
- En el esquema de Power 2011 y Gordon 2016 aparecen además redes **cíngulo-opercular**, **auditiva**, **memoria/recuperación**, **ventral attention** separada de **saliencia**, etc.
- **Mapeo individual de precisión** (*precision functional mapping*, datos de muchas horas por sujeto) muestra que la topografía de redes es idiosincrática y que algunas redes de grupo (p. ej. DMN) se dividen en redes paralelas e interdigitadas.

## 4. Gradientes corticales

**Idea**: en lugar de redes discretas, la organización se describe con ejes continuos obtenidos por *diffusion map embedding* (u otras técnicas de reducción de dimensionalidad) de la matriz de conectividad.

| Gradiente | Extremos | Interpretación |
|---|---|---|
| **Principal (G1)** — Margulies 2016 | Cortezas sensoriales/motoras primarias ↔ DMN | Eje **unimodal–transmodal**: la DMN es la región más alejada (en distancia geodésica y en "pasos" de conectividad) del input sensorial inmediato, lo que encaja con su papel en cognición no ligada a estímulos actuales |
| **Secundario (G2)** | Visual ↔ somatomotor/auditivo | Diferenciación entre modalidades sensoriales |

Propiedades destacadas (Margulies 2016 y trabajos posteriores):
- Las redes de Yeo se distribuyen en orden a lo largo de G1: somatomotora/visual → atención dorsal/ventral → límbica/control frontoparietal → default.
- La posición en G1 correlaciona con la distancia geodésica a las áreas primarias y se observa también en macacos.
- El gradiente principal se alinea con otros ejes macroscópicos (mielinización T1w/T2w, expresión génica, expansión cortical evolutiva), formando el llamado **eje sensorimotor–asociativo** (S-A axis).
- Herramientas: `BrainSpace` (Python/MATLAB), `neuromaps`.

## 5. Organización jerárquica (Mesulam)

Mesulam (1998, *Brain*) propuso una **jerarquía sináptica central** por la que la información sensorial adquiere progresivamente significado:

| Nivel | Tipo de corteza | Características | Ejemplos |
|---|---|---|---|
| 1 | **Primaria sensorial / motora** (idiotípica) | Específica de modalidad, mapas topográficos finos | V1, A1, S1, M1 |
| 2 | **Unimodal de asociación "upstream"** | Rasgos básicos (color, movimiento, forma, tono) | V4, MT |
| 3 | **Unimodal de asociación "downstream"** | Representaciones más complejas de una modalidad | Corteza temporal inferior (objetos, caras) |
| 4 | **Heteromodal** | Neuronas que responden a múltiples modalidades; integración | Prefrontal lateral, parietal posterior, temporal lateral |
| 5 | **Paralímbica** | Transición entre isocorteza y alocorteza | Orbitofrontal, ínsula, polo temporal, cíngulo, parahipocampal |
| 6 | **Límbica** | Alocorteza y núcleos | Hipocampo, amígdala, septum |

- Los niveles 4–6 se denominan colectivamente **transmodales**: no responden según la modalidad de entrada y actúan como "nodos de enlace" (*epicenters*) que vinculan representaciones distribuidas.
- El esquema no es estrictamente serial: hay conexiones recíprocas y paralelas.
- El **gradiente principal** de Margulies es, en gran medida, una operacionalización empírica de este eje unimodal→transmodal a partir de conectividad funcional.

## 6. Dinámica entre redes (síntesis)

| Fenómeno | Descripción |
|---|---|
| Anticorrelación DMN–redes de tarea | La DMN tiende a desactivarse cuando aumentan DAN/control; la magnitud de la anticorrelación depende del preprocesado (regresión de señal global) |
| Modelo de triple red (Menon) | Saliencia actúa como conmutador entre DMN y control frontoparietal; marco usado en psicopatología |
| Control frontoparietal como hub flexible | Cambia su patrón de conectividad según la tarea |
| Conectividad dinámica | Variaciones temporales de conectividad en escalas de segundos-minutos (ventanas deslizantes, estados ocultos); interpretación metodológicamente debatida |

## Referencias

- Raichle M.E., MacLeod A.M., Snyder A.Z., Powers W.J., Gusnard D.A., Shulman G.L. (2001). A default mode of brain function. *PNAS* 98(2):676–682. https://doi.org/10.1073/pnas.98.2.676
- Corbetta M., Shulman G.L. (2002). Control of goal-directed and stimulus-driven attention in the brain. *Nature Reviews Neuroscience* 3(3):201–215. https://doi.org/10.1038/nrn755
- Seeley W.W., Menon V., Schatzberg A.F., Keller J., Glover G.H., Kenna H., Reiss A.L., Greicius M.D. (2007). Dissociable intrinsic connectivity networks for salience processing and executive control. *Journal of Neuroscience* 27(9):2349–2356. https://doi.org/10.1523/JNEUROSCI.5587-06.2007
- Yeo B.T.T. et al. (2011). The organization of the human cerebral cortex estimated by intrinsic functional connectivity. *Journal of Neurophysiology* 106(3):1125–1165. https://doi.org/10.1152/jn.00338.2011 ; archivos: https://surfer.nmr.mgh.harvard.edu/fswiki/CorticalParcellation_Yeo2011
- Power J.D. et al. (2011). Functional network organization of the human brain. *Neuron* 72(4):665–678. https://doi.org/10.1016/j.neuron.2011.09.006
- Margulies D.S. et al. (2016). Situating the default-mode network along a principal gradient of macroscale cortical organization. *PNAS* 113(44):12574–12579. https://doi.org/10.1073/pnas.1608282113
- Mesulam M.M. (1998). From sensation to cognition. *Brain* 121(Pt 6):1013–1052. https://doi.org/10.1093/brain/121.6.1013
- Schaefer A. et al. (2018). Local-global parcellation of the human cerebral cortex from intrinsic functional connectivity MRI. *Cerebral Cortex* 28(9):3095–3114. https://doi.org/10.1093/cercor/bhx179
- Gordon E.M. et al. (2016). Generation and evaluation of a cortical area parcellation from resting-state correlations. *Cerebral Cortex* 26(1):288–303. https://pmc.ncbi.nlm.nih.gov/articles/PMC4677978
