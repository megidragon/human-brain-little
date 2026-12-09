# Técnicas de neuroimagen, registro neural e interfaces cerebro-computadora

> Última revisión: 2026-12-07. Las resoluciones son **órdenes de magnitud típicos** en uso humano (o animal cuando se indica); dependen del hardware, protocolo y análisis. Los datos de BCI provienen de publicaciones revisadas por pares salvo cuando se indica "comunicado de empresa".

## 1. Tabla comparativa general

| Técnica | Qué mide | Resolución espacial típica | Resolución temporal | Invasividad | Cobertura | Fortalezas | Limitaciones |
|---|---|---|---|---|---|---|---|
| **MRI estructural** (T1w, T2w, FLAIR) | Propiedades de relajación de protones del tejido | ~0,7–1 mm isotrópico a 3T; submilimétrico a 7T | No aplica (minutos por volumen) | No invasiva | Todo el cerebro | Morfometría (grosor cortical, volúmenes), mielina T1w/T2w | Contraindicaciones (implantes metálicos), coste |
| **fMRI BOLD** | Cambios de oxigenación sanguínea (acoplamiento neurovascular) | ~2–3 mm a 3T; ≤1 mm a 7T (resolución laminar/columnar posible) | TR ~0,5–2 s; respuesta hemodinámica pico ~4–6 s | No invasiva | Todo el cerebro | Mapas de actividad y conectividad de todo el cerebro | Medida indirecta y lenta; artefactos de movimiento y susceptibilidad (orbitofrontal, temporal inferior) |
| **dMRI** (DTI, HARDI, multi-shell) | Difusión del agua → orientación de fibras | ~1,25–2 mm | No aplica | No invasiva | Todo el cerebro | Tractografía, microestructura (FA, MD, NODDI) | Tractografía con falsos positivos/negativos; no da dirección ni sinapsis |
| **PET** | Distribución de radiotrazadores (FDG metabolismo, ¹⁵O-agua flujo, ligandos de receptores, amiloide, tau) | ~2–5 mm (sistemas de alta resolución ~1–2 mm) | Minutos | Mínimamente invasiva (radiación ionizante, vía IV) | Todo el cerebro | Neuroquímica molecular única (receptores, proteínas patológicas) | Radiación, ciclotrón, baja resolución temporal |
| **EEG** (cuero cabelludo) | Potenciales postsinápticos sumados de células piramidales | ~cm (problema inverso mal planteado) | ~ms | No invasiva | Corteza superficial, sesgo radial | Barata, portátil, temporal excelente; clínica (epilepsia, sueño) | Baja resolución espacial; artefactos musculares/oculares |
| **MEG** | Campos magnéticos de corrientes intracelulares | ~5–10 mm (fuentes corticales) | ~ms | No invasiva | Corteza, sesgo tangencial (surcos) | Mejor localización que EEG; OPM-MEG portátil emergente | Coste, blindaje magnético; SQUID requiere helio líquido |
| **ECoG** (electrocorticografía) | Potenciales de campo desde la superficie cortical (subdural/epidural) | ~mm–cm (micro-ECoG submilimétrico) | ~ms; incluye gamma alta (70–150 Hz) | Invasiva (craneotomía) | Superficie cortical bajo la rejilla | Alta SNR, gamma alta como proxy de actividad local; usada en BCI de habla | Solo pacientes clínicos (epilepsia) o ensayos; cobertura limitada |
| **sEEG** (estereo-EEG) | Potenciales de campo con electrodos profundos | ~mm | ~ms | Invasiva (trépanos) | Estructuras profundas (hipocampo, ínsula) y surcos | Acceso a profundidad, menos invasiva que rejillas | Muestreo disperso |
| **Electrodos intracorticales** (Utah, microhilos, Neuropixels) | Potenciales de acción de neuronas individuales y LFP | ~10–100 µm (unidad individual) | <1 ms | Altamente invasiva | Milímetros cúbicos | Única técnica humana con resolución de neurona individual | Gliosis, degradación de señal crónica, cobertura muy local |
| **fNIRS** | Oxi/desoxihemoglobina por absorción de luz infrarroja cercana | ~1–3 cm; profundidad ~1–2 cm | ~0,1 s (pero respuesta hemodinámica lenta) | No invasiva | Corteza superficial | Portátil, tolera movimiento, uso en bebés y entornos naturales | Solo corteza superficial; contaminación por circulación del cuero cabelludo |
| **Optogenética** (animal) | *Manipulación* (no medida) de neuronas genéticamente definidas con opsinas activadas por luz | Específica de tipo celular; volumen iluminado ~mm³ | ms | Invasiva (vector viral + fibra óptica) | Circuitos definidos | Causalidad con precisión de tipo celular y milisegundos | Esencialmente animal; ensayo humano restringido a retina (terapia optogenética para retinosis) |
| **MRI ultra-alto campo** (7T; 11,7T Iseult) | Igual que MRI/fMRI con más SNR | 7T: ~0,5 mm fMRI; 11,7T: estructural de 0,19 × 0,19 × 1 mm³ en ~5 min reportado | Como fMRI | No invasiva | Todo el cerebro | Resolución mesoescala (capas, columnas) | Inhomogeneidad de RF, SAR, mareos/vértigo, coste |

## 2. Detalles por técnica

### 2.1 MRI y fMRI
- **BOLD**: aumento local de flujo sanguíneo que sobrepasa el consumo de O₂ → menos desoxihemoglobina (paramagnética) → aumento de señal T2*. Refleja más la actividad sináptica/LFP que los potenciales de acción.
- **Diseños**: bloques, eventos, rs-fMRI (conectividad), naturalistas (películas).
- **dMRI**: el Human Connectome Project usó adquisición multi-shell; la tractografía probabilística es la base de atlas de conectividad (Brainnetome).

### 2.2 MRI ultra-alto campo
- **7T** obtuvo autorización clínica de la FDA en 2017 (Siemens Magnetom Terra) y permite fMRI de resolución laminar.
- **Iseult 11,7T (CEA NeuroSpin, Francia)**: el escáner de cuerpo entero más potente para humanos. Primeras imágenes ex vivo en 2021; autorización (ANSM y comité de ética, febrero de 2023) para escanear 20 voluntarios sanos de 18–40 años; **primeras imágenes in vivo publicadas en 2024**, con resolución estructural de 0,19 × 0,19 × 1 mm³ en ~5 minutos y detalle de la cinta cortical no visible a 7T. CEA comunicó en 2026 las primeras imágenes de fMRI (reposo y tarea) a 11,7T.

### 2.3 Electrodos intracorticales
| Dispositivo | Características verificadas | Uso humano |
|---|---|---|
| **Matriz de Utah** (Blackrock) | Matriz de silicio de 10 × 10 (96 electrodos activos), ~1,5 mm de longitud | Base de BrainGate desde 2004; BCIs de habla de Stanford (Willett 2023) y UC Davis (Card 2024, Wairagkar 2025: 256 microelectrodos en 4 matrices en giro precentral ventral) |
| **Neuropixels 1.0** (Jun et al. 2017) | Un vástago de 10 mm con **960 sitios** de registro y **384 canales** seleccionables, digitalización en la sonda; >700 neuronas registradas simultáneamente en ratón con dos sondas | — |
| **Neuropixels 2.0** (Steinmetz et al. 2021) | >5000 sitios, 384 canales simultáneos, 4 vástagos, miniaturizada para implantes crónicos; seguimiento de las mismas neuronas >2 meses (roedores) | — |
| **Neuropixels en humanos** | Paulk et al. 2022 (*Nat Neurosci*) registraron >200 unidades individuales bien aisladas en corteza humana durante cirugía; Chung et al. 2022 (*Neuron*) reportaron 596 unidades putativas en 8 pacientes | Registros agudos intraoperatorios (minutos); versión "NHP/humana" con vástago más largo en desarrollo |

### 2.4 Optogenética
Boyden, Zhang, Bamberg, Nagel y Deisseroth (2005) demostraron control de la actividad neuronal con precisión de milisegundos expresando **channelrhodopsin-2 (ChR2)** en neuronas de mamífero. Herramientas posteriores: halorrodopsina (NpHR) y arqueorrodopsina para inhibición, opsinas desplazadas al rojo, y combinaciones con imagen de calcio (GCaMP) y fotometría de fibra.

## 3. Interfaces cerebro-computadora (BCI) recientes

### 3.1 BCIs de habla (2023–2025): hitos revisados por pares

| Estudio | Paciente | Registro | Resultado clave |
|---|---|---|---|
| **Willett et al. 2023**, *Nature* (Stanford, BrainGate2) | ELA con disartria | 4 matrices Utah (corteza premotora ventral y área 44) | Decodificación de habla intentada a texto a **62 palabras/min**, 3,4× el récord previo; tasa de error 9,1 % con vocabulario de 50 palabras y 23,8 % con 125 000 palabras |
| **Metzger et al. 2023**, *Nature* (UCSF/Berkeley) | Anartria tras ictus de tronco, 18 años después de la lesión | ECoG de alta densidad de **253 canales** sobre corteza del habla | Texto a mediana de **78 palabras/min** con error de palabra mediano del 25 %; síntesis de voz y animación de un **avatar facial**; entrenamiento <2 semanas |
| **Card et al. 2024**, *NEJM* (UC Davis, BrainGate2) | Hombre de 45 años con ELA y disartria grave | 4 matrices (256 electrodos) en giro precentral | **99,6 %** de precisión el primer día con vocabulario de 50 palabras tras 30 min de calibración; 90,2 % con 125 000 palabras el segundo día; **97,5 %** de precisión sostenida durante 8,4 meses |
| **Littlejohn et al. 2025**, *Nat Neurosci* (UCSF/Berkeley) | Misma línea de trabajo que Metzger | ECoG | Síntesis de voz **en streaming** casi en tiempo real (frente al retraso de ~8 s por frase del sistema anterior) con precisión comparable |
| **Wairagkar et al. 2025**, *Nature* (UC Davis) | ELA con disartria grave | 256 microelectrodos en giro precentral ventral | Síntesis de **voz instantánea**; el participante moduló entonación y cantó melodías cortas; oyentes entendieron ~60 % de las palabras (frente a ~4 % sin BCI); los autores advierten que aún no es apto para conversación general |

**Nota de interpretación (tasas de error)**: las métricas no son directamente comparables (vocabulario, tipo de habla — intentada vs. silenciosa —, uso de modelo de lenguaje, población). El ritmo del habla natural conversacional es del orden de ~150 palabras/min.

### 3.2 Empresas y dispositivos

| Empresa / dispositivo | Tipo de acceso | Canales / diseño | Estado verificado (a dic. 2026) |
|---|---|---|---|
| **Neuralink — N1 ("Telepathy")** | Intracortical; inserción robótica de hilos de polímero | **1024 electrodos en 64 hilos** flexibles; inalámbrico, batería recargable inductivamente | Estudio PRIME (cuadriplejia): primer participante (N. Arbaugh) en enero de 2024 en Barrow Neurological Institute; tras la cirugía hubo **retracción de hilos** con pérdida de una gran fracción de electrodos funcionales (reportes de ~85 %), mitigada por recalibración; en el siguiente paciente los hilos se insertaron más profundo. En enero de 2026 la empresa reportó **21 participantes** en todo el mundo (comunicado de empresa). **Blindsight** (prótesis visual cortical): resultados en monos en 2025; a diciembre de 2026 no hay registro público de un primer implante humano. Sin aprobación FDA de comercialización |
| **Synchron — Stentrode** | **Endovascular**: stent-electrodo implantado vía vena yugular en el seno sagital superior, sobre corteza motora; sin craneotomía | 16 electrodos (resolución menor; señales tipo ECoG) | Estudio de viabilidad **COMMAND** (EE. UU.): 6 pacientes, 12 meses, **sin eventos adversos graves** relacionados con cerebro o vasculatura y despliegue correcto en todos (presentado en 2024); prepara ensayo pivotal. Agosto de 2025: control nativo de iPad mediante el protocolo **BCI HID** de Apple; la empresa reporta 10 pacientes implantados en EE. UU. y Australia |
| **Paradromics — Connexus** | Intracortical de alto número de canales, inalámbrico | Alto conteo de microelectrodos (orientado a habla) | Mayo de 2025: primera implantación **temporal** (~10 min) en un paciente durante cirugía de epilepsia (U. Michigan). Noviembre de 2025: **IDE de la FDA** para el estudio **Connect-One**. Junio de 2026: primer **implante crónico** (mujer con enfermedad de motoneurona y dificultad para hablar, U. Michigan); la empresa reporta comunicación en tiempo real por habla intentada (datos no revisados por pares aún) |
| **Blackrock Neurotech — Utah array** | Intracortical | 96 electrodos por matriz | Base de la mayoría de los estudios académicos (BrainGate, Stanford, UC Davis, Pittsburgh) |

### 3.3 Análisis comparativo y tendencias
1. **Compromiso invasividad–información**: endovascular (Synchron) < ECoG (UCSF) < intracortical (Utah, Neuralink, Paradromics) en invasividad, pero también en ancho de banda de información. El habla de alto rendimiento hasta ahora se ha logrado con ECoG de alta densidad y con matrices intracorticales múltiples.
2. **Decodificadores con IA**: redes recurrentes/transformer que decodifican fonemas, combinadas con modelos de lenguaje, explican gran parte del salto 2023–2025; la tendencia es hacia salida de **voz** (no solo texto) con baja latencia y prosodia.
3. **Estabilidad crónica**: degradación de señal, recalibración y longevidad del implante siguen siendo limitantes (ej. retracción de hilos de Neuralink); Card 2024 mostró precisión estable durante 8,4 meses.
4. **Regulación**: ningún BCI implantable para comunicación tiene aprobación de comercialización FDA a la fecha de revisión; los programas avanzan con IDE y estudios de viabilidad/pivotales.
5. **Ética y neuroderechos**: privacidad de datos neurales, consentimiento, abandono de dispositivos si las empresas cierran, y equidad de acceso.

## Referencias

- Glasser M.F. et al. (2016). A multi-modal parcellation of human cerebral cortex. *Nature* 536:171–178. https://doi.org/10.1038/nature18933 (ejemplo de uso multimodal de MRI HCP).
- CEA (2024). World premiere: living brain imaged with unrivaled clarity thanks to world's most powerful MRI machine. https://www.cea.fr/english/Pages/News/world-premiere-living-brain-imaged-with-unrivaled-clarity-thanks-to-world-most-powerful-MRI-machine.aspx
- Mauconduit F., Gras V., Amadon A., …, Vignaud A., Boulant N. (2024). Opening new horizons with the first human brain in vivo experiments at 11.7T. ISMRM 2024, abstract 0523. https://archive.ismrm.org/2024/0523.html
- CEA Joliot (2026). A new milestone for ISEULT: first functional MRI images at 11.7 Tesla. https://www.cea.fr/drf/joliot/en/Pages/news/Science/2026/ISEULT-images-IRMf-11,7T.aspx
- Jun J.J. et al. (2017). Fully integrated silicon probes for high-density recording of neural activity. *Nature* 551(7679):232–236. https://doi.org/10.1038/nature24636
- Steinmetz N.A. et al. (2021). Neuropixels 2.0: a miniaturized high-density probe for stable, long-term brain recordings. *Science* 372(6539):eabf4588. https://doi.org/10.1126/science.abf4588
- Paulk A.C. et al. (2022). Large-scale neural recordings with single neuron resolution using Neuropixels probes in human cortex. *Nature Neuroscience* 25(2):252–263. https://doi.org/10.1038/s41593-021-00997-0
- Chung J.E. et al. (2022). Registros de unidades individuales de alta densidad en corteza humana con Neuropixels. *Neuron* (2022). PDF del laboratorio Chang (UCSF): https://changlab.ucsf.edu/s/1-s20-S0896627322004482-main.pdf
- Boyden E.S., Zhang F., Bamberg E., Nagel G., Deisseroth K. (2005). Millisecond-timescale, genetically targeted optical control of neural activity. *Nature Neuroscience* 8:1263–1268. https://doi.org/10.1038/nn1525
- Willett F.R. et al. (2023). A high-performance speech neuroprosthesis. *Nature* 620:1031–1036. https://doi.org/10.1038/s41586-023-06377-x
- Metzger S.L. et al. (2023). A high-performance neuroprosthesis for speech decoding and avatar control. *Nature* 620:1037–1046. https://doi.org/10.1038/s41586-023-06443-4
- Card N.S. et al. (2024). An accurate and rapidly calibrating speech neuroprosthesis. *New England Journal of Medicine* 391(7):609–618. https://doi.org/10.1056/NEJMoa2314132
- Littlejohn K.T. et al. (2025). A streaming brain-to-voice neuroprosthesis to restore naturalistic communication. *Nature Neuroscience* 28(4):902–912. https://doi.org/10.1038/s41593-025-01905-6
- Wairagkar M. et al. (2025). An instantaneous voice-synthesis neuroprosthesis. *Nature* 644(8075):145–152. https://doi.org/10.1038/s41586-025-09127-3
- Neuralink (2024). PRIME Study Progress Update. https://neuralink.com/blog/prime-study-progress-update
- Popular Science (2024). 85% of Neuralink implant wires are already detached, says patient. https://www.popsci.com/health/neuralink-wire-detachment/
- Teslanorth (2026-01-28). From paralysis to neuroscience: how 21 people are using Neuralink in 2026. https://teslanorth.com/2026/01/28/from-paralysis-to-neuroscience-how-21-people-are-using-neuralink-in-2026
- MassDevice (2024). Synchron COMMAND study results. https://www.massdevice.com/synchron-command-study-results-stentrode-bci-implant/
- MacRumors (2025-08-04). Watch brain-controlled iPad in action for the first time. https://www.macrumors.com/2025/08/04/watch-brain-controlled-ipad/ ; Fierce Biotech: https://www.fiercebiotech.com/medtech/synchron-links-brain-computer-interface-ipad-through-new-apple-protocol
- Michigan Medicine (2026). University of Michigan implants first human with Paradromics wireless brain-computer interface. https://www.michiganmedicine.org/news-release/university-michigan-implants-first-human-paradromics-wireless-brain-computer-interface-designed ; Business Wire (2026-06-17): https://www.businesswire.com/news/home/20260617963732/en/
