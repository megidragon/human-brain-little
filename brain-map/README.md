# Investigación: estructura del cerebro humano

Base de conocimiento en español sobre neuroanatomía, neurociencia celular, conectómica, organización funcional y neurología. Compilada a partir de papers, atlas y fuentes web (actualizada a **diciembre de 2026**). Cada archivo termina con su propia sección de **Referencias**.

## Índice

### 01 · Anatomía macroscópica
| Archivo | Contenido |
|---|---|
| [01-organizacion-general.md](01-anatomia/01-organizacion-general.md) | Divisiones del SNC, cifras clave, meninges, LCR, sistema glinfático, irrigación, BHE |
| [02-corteza-cerebral-lobulos.md](01-anatomia/02-corteza-cerebral-lobulos.md) | Lóbulos, surcos, circunvoluciones, áreas funcionales, homúnculo, lateralización |
| [03-areas-de-brodmann.md](01-anatomia/03-areas-de-brodmann.md) | Tabla de las 52 áreas de Brodmann, historia y limitaciones |
| [04-estructuras-subcorticales.md](01-anatomia/04-estructuras-subcorticales.md) | Ganglios basales, tálamo, hipotálamo, sistema límbico, claustro |
| [05-tronco-cerebelo.md](01-anatomia/05-tronco-cerebelo.md) | Tronco del encéfalo, 12 pares craneales, núcleos neuromoduladores, cerebelo |
| [06-sustancia-blanca-tractos.md](01-anatomia/06-sustancia-blanca-tractos.md) | Fibras de asociación, comisurales y de proyección; tractografía |

### 02 · Nivel celular
| Archivo | Contenido |
|---|---|
| [01-conteo-neuronas-y-glia.md](02-celular/01-conteo-neuronas-y-glia.md) | 86 mil millones de neuronas, mito glía 10:1, sinapsis, escalado en primates |
| [02-tipos-de-neuronas.md](02-celular/02-tipos-de-neuronas.md) | Morfologías, interneuronas, taxonomías transcriptómicas (BICCN 2023), Patch-seq |
| [03-glia.md](02-celular/03-glia.md) | Astrocitos, oligodendrocitos, OPC, microglía, ependimocitos |
| [04-sinapsis-y-neurotransmisores.md](02-celular/04-sinapsis-y-neurotransmisores.md) | Electrofisiología, sinapsis, tabla de neurotransmisores y receptores |
| [05-citoarquitectura-capas-corticales.md](02-celular/05-citoarquitectura-capas-corticales.md) | 6 capas, columnas, mielo/receptorarquitectura, rasgos humanos |
| [06-desarrollo-y-plasticidad.md](02-celular/06-desarrollo-y-plasticidad.md) | Neurodesarrollo, poda, mielinización, neurogénesis adulta, LTP/STDP |

### 03 · Conectómica y mapeos
| Archivo | Contenido |
|---|---|
| [01-que-es-la-conectomica.md](03-conectomica/01-que-es-la-conectomica.md) | Escalas, métodos (EM, expansión, dMRI), segmentación con IA, datos |
| [02-hitos-conectomas.md](03-conectomica/02-hitos-conectomas.md) | De *C. elegans* a FlyWire, H01, MICrONS, pez cebra y mosca macho completa (2026) |
| [03-human-connectome-project.md](03-conectomica/03-human-connectome-project.md) | HCP, HCP Lifespan, UK Biobank, teoría de grafos |
| [04-atlas-celulares-y-moleculares.md](03-conectomica/04-atlas-celulares-y-moleculares.md) | Allen, BigBrain, Julich-Brain, BICAN, Human Cell Atlas, EBRAINS |
| [05-papers-clave.md](03-conectomica/05-papers-clave.md) | 42 papers fundamentales con DOI y aporte |

### 04 · Organización funcional
| Archivo | Contenido |
|---|---|
| [01-parcelaciones-y-atlas.md](04-funcional/01-parcelaciones-y-atlas.md) | Comparativa de 12 parcelaciones (Glasser, Schaefer, Yeo…) y espacios estándar |
| [02-redes-cerebrales-intrinsecas.md](04-funcional/02-redes-cerebrales-intrinsecas.md) | Default mode, saliencia, frontoparietal…, gradientes corticales |
| [03-sistemas-funcionales.md](04-funcional/03-sistemas-funcionales.md) | Sensorial, motor, lenguaje, memoria, emoción, sueño, conciencia (IIT vs GNWT) |
| [04-tecnicas-de-neuroimagen-y-registro.md](04-funcional/04-tecnicas-de-neuroimagen-y-registro.md) | fMRI, EEG/MEG, Neuropixels, 11,7 T, interfaces cerebro-computadora |
| [05-atlas-julich-brain-ebrains.md](04-funcional/05-atlas-julich-brain-ebrains.md) | Julich-Brain v3.1 (EBRAINS): método, jerarquía, 207 regiones con centroides MNI y uso en el modelo 3D |
| [06-sueno.md](04-funcional/06-sueno.md) | Sueño: dos procesos e interruptores, NREM y REM, reactivación, consolidación, homeostasis sináptica, atonía y el sueño del recién nacido |

### 05 · Recursos y clínica
| Archivo | Contenido |
|---|---|
| [01-bases-de-datos-y-datasets.md](05-recursos/01-bases-de-datos-y-datasets.md) | 21 bases de datos públicas con URL y acceso |
| [02-herramientas-software.md](05-recursos/02-herramientas-software.md) | FreeSurfer, FSL, MNE, nilearn, NEURON… y ruta para empezar en Python |
| [03-libros-cursos-y-revistas.md](05-recursos/03-libros-cursos-y-revistas.md) | Libros de texto, cursos gratuitos, revistas, sociedades |
| [04-neurologia-clinica-basica.md](05-recursos/04-neurologia-clinica-basica.md) | Síndromes vasculares, afasias, epilepsia, neurodegeneración, novedades 2023–2026 |
| [05-glosario.md](05-recursos/05-glosario.md) | 95 términos (español / inglés) |

## Atlas 3D interactivo

La carpeta [`web/`](web/index.html) contiene un atlas interactivo del encéfalo construido a partir de esta base de conocimiento: un modelo 3D translúcido que se genera en el navegador, con fichas para más de 330 estructuras, áreas, tractos y sistemas.

**Cómo abrirlo.** Abre `index.html` (o `web/index.html`) en un navegador moderno. Funciona **sin conexión**: three.js, OrbitControls y three-mesh-bvh están copiados en [`web/vendor/`](web/vendor/README.md) (licencia MIT). También puede servirse en local:

```
python -m http.server 8765
```

y entrar en <http://localhost:8765/web/>.

**Vistas** (teclas `1`–`9` y `0`): lóbulos · áreas funcionales · Brodmann · Julich-Brain (137 áreas citoarquitectónicas de EBRAINS) · redes en reposo · estructuras profundas · tractos de sustancia blanca · neuronas · neuroquímica · irrigación.

**Funciones**: clic para seleccionar, acercar y abrir la ficha (descripción, funciones, conexiones, clínica, datos y fuente); buscador; explorador en árbol y control de capas y transparencia; planos de corte con sección coloreada; separación de piezas; ocultar hemisferios; etiquetas; recorrido guiado; quiz; sección «Datos y glosario» (cifras, conectomas, tipos celulares, capas, neurotransmisores, técnicas, circuitos, cronología, tabla del atlas Julich-Brain y glosario); enlaces directos por URL y captura de imagen.

**Fidelidad y límites.** La geometría es procedimental y esquemática: está calibrada con los centroides de Julich-Brain v3.1 en el espacio MNI152 (desajuste medio ≈ 9 mm), pero no es una reconstrucción de resonancia ni un atlas individual. Los límites de las áreas son aproximados, las áreas de Julich-Brain se sitúan por su centroide (no por su mapa probabilístico) y los territorios vasculares son los clásicos de los libros de texto. No debe usarse con fines clínicos. Detalles en [04-funcional/05-atlas-julich-brain-ebrains.md](04-funcional/05-atlas-julich-brain-ebrains.md).

## Ruta de lectura sugerida
1. `01-anatomia/01` → `02` → `04` (mapa general)
2. `02-celular/01` → `02` → `05` (de qué está hecho)
3. `04-funcional/01` → `02` (cómo se organiza funcionalmente)
4. `03-conectomica/02` → `05` (frontera actual de la investigación)
5. `05-recursos/01` y `02` para empezar a trabajar con datos reales

## Advertencias sobre verificación
- Las cifras y citas se tomaron de búsquedas web; en varios casos solo se pudo leer el resumen y no el texto completo (PubMed/PMC bloquearon accesos automáticos).
- Algunos **DOI, páginas y listas de autores provienen de memoria** y conviene verificarlos antes de citarlos formalmente; los archivos lo indican donde aplica (p. ej. `03-conectomica/05-papers-clave.md` marca con ✔ los DOI verificados).
- Los resultados basados en **preprints** (pez cebra completo, PRISM, varios de 2026) y en **comunicados de empresas** (Neuralink, Paradromics) están señalados como tales.
- La estimación "~1 zettabyte para un conectoma humano completo" es una extrapolación a partir de H01, no una cifra publicada.
