window.BRAIN_INFO = window.BRAIN_INFO || {};
Object.assign(window.BRAIN_INFO, {
  "cortex": {
    en: "Cerebral cortex",
    short: "Manto de sustancia gris de los hemisferios: ~973 cm² por hemisferio, espesor medio ~2,5 mm y ~16 mil millones de neuronas.",
    description: "La corteza cerebral es la capa de sustancia gris que recubre los hemisferios. Cerca del 90 % de su superficie es neocorteza (isocorteza) de seis capas; el resto es alocorteza de tres capas (arquicorteza del hipocampo y paleocorteza olfatoria) con zonas de transición (cíngulo, parahipocampal, ínsula agranular, entorrinal). Mide unos 973 cm² por hemisferio (≈1.950 cm² en total) y su espesor medio es de ~2,5 mm (rango ~1–4,5 mm), más gruesa en corteza motora y temporal anterior y más delgada en V1 y S1. Aproximadamente dos tercios de su superficie quedan ocultos dentro de los surcos. Aloja unos 16 mil millones de neuronas, ~19 % del total encefálico, aunque constituye la mayor parte de la masa del encéfalo.",
    functions: [
      "Procesamiento sensorial primario y de asociación (visión, audición, somatosensación, gusto)",
      "Control motor voluntario y planificación del movimiento",
      "Lenguaje, memoria, atención y funciones ejecutivas",
      "Integración multimodal en cortezas heteromodales y paralímbicas",
      "Valoración emocional y regulación autonómica a través de cortezas paralímbicas"
    ],
    connections: [
      "Jerarquía de Mesulam: primaria, asociación unimodal, heteromodal, paralímbica y límbica",
      "Tractos de asociación (arqueado, SLF, ILF, IFOF, uncinado, cíngulo) conectan áreas de un mismo hemisferio",
      "El cuerpo calloso conecta ambos hemisferios",
      "Fibras de proyección (corona radiada, cápsula interna) enlazan corteza, tálamo y médula",
      "Las redes funcionales a gran escala atraviesan varios lóbulos"
    ],
    clinical: [
      "Las lesiones focales producen síndromes según lóbulo y hemisferio (afasias, negligencia, agnosias, apraxias)",
      "Infartos de ACA, ACM y ACP siguen territorios corticales definidos",
      "La pérdida de neuronas neocorticales entre los 20 y los 90 años es < 10 % de media",
      "Alzheimer: la patología tau progresa de entorrinal e hipocampo al neocórtex asociativo (estadios de Braak)"
    ],
    facts: [
      { k: "Superficie", v: "~973 cm² por hemisferio (≈1.950 cm² total)" },
      { k: "Espesor medio", v: "~2,5 mm (rango ~1–4,5 mm)" },
      { k: "Neuronas corticales", v: "~16 × 10⁹ (~19 % del total)" },
      { k: "Neocorteza", v: "~90 % de la superficie, 6 capas" },
      { k: "Superficie oculta en surcos", v: "~2/3" },
      { k: "Parcelación HCP-MMP1.0", v: "180 áreas por hemisferio" }
    ],
    related: ["frontal", "parietal", "temporal", "occipital", "networks", "corpus_callosum"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/01-organizacion-general.md; 02-celular/01-conteo-neuronas-y-glia.md"
  },
  "frontal": {
    en: "Frontal lobe",
    short: "Lóbulo anterior al surco central: motor (BA 4/6), lenguaje de producción (Broca), prefrontal ejecutivo, orbitofrontal y campos oculares.",
    description: "El lóbulo frontal se extiende por delante del surco central y por encima del surco lateral. Incluye el giro precentral (M1), los giros frontales superior, medio e inferior (este con pars opercularis, triangularis y orbitalis), los giros orbitarios y recto, y el lóbulo paracentral. Reúne la corteza motora y premotora, el área de Broca y la corteza prefrontal. Su cara lateral depende de la ACM y su cara medial de la ACA.",
    functions: [
      "Ejecución, planificación y secuenciación motora (M1, premotora, AMS)",
      "Sacadas voluntarias y atención visuoespacial (campos oculares frontales)",
      "Producción del habla, sintaxis y selección léxica (área de Broca)",
      "Memoria de trabajo, control cognitivo y planificación (CPF dorsolateral)",
      "Valoración de recompensa, regulación emocional y toma de decisiones (orbitofrontal y ventromedial)",
      "Metacognición y cognición prospectiva (polo frontal)"
    ],
    connections: [
      "Corticoespinal desde M1 y premotora hacia la médula",
      "Bucles córtico-estriado-tálamo-corticales con ganglios basales y tálamo mediodorsal",
      "Arqueado y SLF con parietal y temporal; uncinado con el temporal anterior",
      "Red frontoparietal de control, red de saliencia (cíngulo y frontoínsula) y red por defecto (prefrontal medial)"
    ],
    clinical: [
      "ACM: hemiparesia faciobraquial contralateral; afasia de Broca (dominante)",
      "ACA: paresia crural, abulia, incontinencia, mutismo acinético si es bilateral",
      "Síndrome disejecutivo (dorsolateral), desinhibición (orbitofrontal/ventromedial), apático-abúlico (cíngulo anterior)",
      "Demencia frontotemporal variante conductual, traumatismo, tumores e hidrocefalia como causas frecuentes",
      "Epilepsia frontal: crisis breves, nocturnas, hipercinéticas, con poca confusión posictal"
    ],
    facts: [
      { k: "Límite posterior", v: "Surco central (separa M1 de S1)" },
      { k: "Áreas de Brodmann", v: "4, 6, 8, 9, 10, 11, 44, 45, 46, 47 (y 24/32 del cíngulo anterior)" },
      { k: "Irrigación", v: "ACM (cara lateral) y ACA (cara medial)" },
      { k: "Redes funcionales", v: "Somatomotora, frontoparietal, saliencia, por defecto, límbica" },
      { k: "Lateralización", v: "Lenguaje (Broca) en el hemisferio izquierdo en la mayoría" }
    ],
    related: ["m1", "premotor", "broca", "dlpfc", "ofc", "cst"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "parietal": {
    en: "Parietal lobe",
    short: "Lóbulo posterior al surco central: somatosensación (S1), integración visuomotora, atención espacial, praxis y lectura/cálculo.",
    description: "El lóbulo parietal incluye el giro postcentral (S1), el lóbulo parietal superior (LPS), el lóbulo parietal inferior (giro supramarginal BA 40 y giro angular BA 39), separados por el surco intraparietal, y el precúneo medial. Integra información somatosensitiva, visual y espacial para guiar la acción y la atención. Su lateralización es marcada: el hemisferio izquierdo domina praxis y cálculo y el derecho la atención espacial. Está irrigado por la ACM en su cara lateral y por la ACA en su cara medial.",
    functions: [
      "Somatosensación somatotópica (S1, BA 3a, 3b, 1, 2)",
      "Integración visuomotora: alcance y prensión (LPS e IPS)",
      "Atención espacial y mapas de prioridad",
      "Fonología y praxias (giro supramarginal izquierdo)",
      "Lectura, semántica y cálculo (giro angular)",
      "Imaginería y memoria episódica autobiográfica (precúneo)"
    ],
    connections: [
      "Vía visual dorsal occípito-parietal (visión para la acción)",
      "Columna dorsal-lemnisco medial y espinotalámica llegan a S1 vía VPL",
      "SLF y arqueado con el frontal",
      "Red de atención dorsal (IPS/LPS), ventral (TPJ derecha), frontoparietal y por defecto (angular y precúneo)"
    ],
    clinical: [
      "Síndrome de Gerstmann (lesión angular izquierda): agrafia, acalculia, agnosia digital, desorientación derecha-izquierda",
      "Heminegligencia tras lesión derecha (lóbulo parietal inferior y unión temporoparietal), con anosognosia",
      "Apraxia ideomotora por lesión parietal o frontal izquierda",
      "Ataxia óptica y síndrome de Bálint por lesión de la corriente dorsal",
      "Epilepsia parietal: síntomas sensitivos y alteración del esquema corporal"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "3, 1, 2, 5, 7, 39, 40, 43" },
      { k: "Irrigación", v: "ACM (cara lateral) y ACA (cara medial)" },
      { k: "Límite posterior medial", v: "Surco parietooccipital (precúneo/cúneo)" },
      { k: "Lateralización", v: "Praxis izquierda; atención espacial derecha" }
    ],
    related: ["s1", "spl", "smg", "angular", "precuneus", "net_dorsal_attention"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "temporal": {
    en: "Temporal lobe",
    short: "Lóbulo bajo la cisura de Silvio: audición, comprensión del lenguaje, reconocimiento visual de objetos, semántica y memoria declarativa.",
    description: "El lóbulo temporal se sitúa bajo el surco lateral e incluye los giros temporales superior, medio e inferior, los giros transversos de Heschl, el plano temporal, el fusiforme, el giro parahipocampal, el uncus y el polo temporal. Alberga la corteza auditiva primaria, el área de Wernicke, la vía visual ventral y el lóbulo temporal medial con el hipocampo. El modelo de doble vía del lenguaje asigna a la vía ventral temporal bilateral la comprensión. Su cara lateral depende de la ACM y su cara inferomedial de la ACP.",
    functions: [
      "Audición: tonotopía y procesamiento auditivo (A1, BA 41/42)",
      "Comprensión del habla (área de Wernicke, vía ventral del lenguaje)",
      "Reconocimiento de objetos, caras y palabras escritas (BA 20 y 37; FFA y VWFA)",
      "Voz, movimiento biológico y cognición social (surco temporal superior)",
      "Conocimiento semántico (polo temporal, BA 38)",
      "Memoria declarativa (lóbulo temporal medial)"
    ],
    connections: [
      "Arqueado y SLF (vía dorsal) con frontal inferior; IFOF y uncinado (vía ventral)",
      "ILF con el occipital (vía visual ventral)",
      "Cingulum y fórnix con la formación hipocampal",
      "Radiación auditiva desde el geniculado medial hacia A1"
    ],
    clinical: [
      "Afasia de Wernicke por lesión del giro temporal superior posterior izquierdo (división inferior de la ACM)",
      "Prosopagnosia, alexia pura y agnosia visual por lesión de BA 37 y 20",
      "Amnesia anterógrada por lesión temporal medial bilateral (caso H.M.)",
      "Demencia semántica por afectación del polo temporal",
      "Epilepsia temporal mesial: aura epigástrica, déjà vu, automatismos oroalimentarios; frecuente esclerosis del hipocampo"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "20, 21, 22, 28, 34, 35, 36, 37, 38, 41, 42" },
      { k: "Irrigación", v: "ACM (cara lateral) y ACP (cara inferomedial, hipocampo)" },
      { k: "Asimetría", v: "Plano temporal mayor a la izquierda en la mayoría" },
      { k: "Modelo del lenguaje", v: "Vía ventral bilateral; vía dorsal izquierda (Hickok y Poeppel)" }
    ],
    related: ["a1", "wernicke", "fusiform", "temporal_pole", "hippocampus", "arcuate"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "occipital": {
    en: "Occipital lobe",
    short: "Lóbulo posterior de la corteza visual: V1 (BA 17) en el surco calcarino, V2, V3, V4, V5/MT y el origen de las vías dorsal y ventral.",
    description: "El lóbulo occipital comprende el cúneo, el giro lingual, los giros occipitales laterales, el surco calcarino y el polo occipital. Contiene la corteza visual primaria y las áreas extraestriadas que alimentan la corriente dorsal (dónde/cómo) y la ventral (qué). Está separado del parietal por el surco parietooccipital en la cara medial. Su irrigación principal es la ACP.",
    functions: [
      "Retinotopía del hemicampo contralateral (V1)",
      "Contornos ilusorios y figura-fondo (V2, V3)",
      "Color y forma (V4)",
      "Movimiento (V5/MT)",
      "Forma de objetos (complejo occipital lateral)"
    ],
    connections: [
      "Radiación óptica desde el geniculado lateral hacia V1",
      "Corriente dorsal occípito-parietal y corriente ventral occípito-temporal",
      "ILF, IFOF y fascículo occipital vertical con temporal, frontal y parietal",
      "Red visual intrínseca"
    ],
    clinical: [
      "Hemianopsia homónima contralateral con respeto macular (ACP)",
      "Ceguera cortical bilateral; síndrome de Anton si hay anosognosia",
      "Acromatopsia (V4) y acinetopsia (V5/MT)",
      "Alexia sin agrafia (lesión occipital izquierda más esplenio del cuerpo calloso)",
      "Epilepsia occipital: luces, colores, destellos, amaurosis"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "17, 18, 19" },
      { k: "Irrigación", v: "ACP" },
      { k: "Red funcional", v: "Visual" },
      { k: "Estría de Gennari", v: "Visible a simple vista en V1" }
    ],
    related: ["v1", "v2v3", "v4", "v5mt", "optic_radiation", "net_visual"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "limbic": {
    en: "Limbic lobe",
    short: "Anillo cortical medial (le grand lobe limbique de Broca): giro del cíngulo, retrosplenial, parahipocampal y formación hipocampal.",
    description: "El lóbulo límbico, descrito por Broca en 1878, es un anillo medial que rodea el hilio hemisférico. Incluye el giro del cíngulo (anterior BA 24, 32, 33; posterior BA 23, 31), el istmo, la corteza retrosplenial (BA 26, 29, 30), el giro parahipocampal con la corteza entorrinal y perirrinal, el uncus y la formación hipocampal. Es corteza de transición (paralímbica) entre la isocorteza y la alocorteza. El concepto de sistema límbico como entidad única se considera hoy demasiado amplio y se prefieren circuitos específicos.",
    functions: [
      "Memoria declarativa y navegación (formación hipocampal, retrosplenial)",
      "Monitorización de conflicto y dolor afectivo (cíngulo anterior)",
      "Red por defecto y memoria autobiográfica (cíngulo posterior)",
      "Interfaz neocorteza-hipocampo (entorrinal)",
      "Regulación emocional y autonómica"
    ],
    connections: [
      "Cingulum, tracto de asociación que recorre el giro del cíngulo",
      "Fórnix desde el hipocampo hacia cuerpos mamilares y septum",
      "Circuito de Papez: hipocampo, fórnix, cuerpos mamilares, núcleo anterior del tálamo y cíngulo",
      "Red por defecto y red límbica"
    ],
    clinical: [
      "Alzheimer: primeros ovillos en entorrinal (Braak I-II) y progresión por estructuras límbicas (III-IV)",
      "Amnesia anterógrada por lesión temporal medial bilateral",
      "Mutismo acinético y abulia por lesión cingulada anterior bilateral",
      "Epilepsia temporal mesial con esclerosis del hipocampo"
    ],
    facts: [
      { k: "Descripción", v: "Broca, 1878" },
      { k: "Áreas de Brodmann", v: "23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36" },
      { k: "Tipo cortical", v: "Mesocorteza y periallocorteza (transición)" },
      { k: "Nivel de Mesulam", v: "Paralímbico y límbico" }
    ],
    related: ["acc", "pcc", "retrosplenial", "entorhinal", "limbic_system", "cingulum"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "insula": {
    en: "Insula",
    short: "Lóbulo insular oculto bajo los opérculos: interocepción, gusto, saliencia y control autonómico, con gradiente agranular a granular.",
    description: "La ínsula queda oculta bajo los opérculos frontal, parietal y temporal, rodeada por el surco circular. Tiene giros cortos anteriores (normalmente 3) y largos posteriores (2), separados por el surco central de la ínsula, y el limen insular. Su citoarquitectura es un gradiente: agranular anteroventral, disgranular y granular posterior. La parte posterior procesa interocepción primaria y gusto, y la anterior conciencia interoceptiva y saliencia. Depende de la ACM.",
    functions: [
      "Interocepción primaria: temperatura, dolor y sensaciones viscerales (posterior)",
      "Corteza gustativa primaria junto con el opérculo frontal",
      "Conciencia interoceptiva, asco y empatía (anterior)",
      "Saliencia, como nodo de la red de saliencia con el cíngulo anterior dorsal",
      "Control autonómico"
    ],
    connections: [
      "Espinotalámica y VMpo del tálamo hacia la ínsula posterior",
      "VPM del tálamo (porción parvocelular) para el gusto",
      "Cíngulo anterior dorsal y amígdala dentro de la red de saliencia",
      "Orbitofrontal para el valor hedónico del gusto"
    ],
    clinical: [
      "Epilepsia insular u opercular: sensaciones laríngeas, de constricción, salivación y síntomas viscerales; puede simular epilepsia temporal o frontal",
      "Participa en la matriz del dolor con S1/S2 y cíngulo anterior",
      "Alteración de la red de saliencia en demencia frontotemporal variante conductual",
      "Infartos de ACM afectan la ínsula"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "13–16 y 52 (parainsular)" },
      { k: "Irrigación", v: "ACM" },
      { k: "Giros", v: "Cortos anteriores (normalmente 3) y largos posteriores (2)" },
      { k: "Red funcional", v: "Saliencia (cíngulo-opercular)" }
    ],
    related: ["insula_ant", "insula_post", "ba_insula", "net_salience", "art_mca", "claustrum"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/01-organizacion-general.md"
  },
  "m1": {
    en: "Primary motor cortex (M1)",
    short: "Giro precentral (BA 4): corteza agranular con células de Betz y homúnculo motor; origen de una parte del tracto corticoespinal.",
    description: "La corteza motora primaria ocupa el giro precentral y la pared anterior del surco central (BA 4), con extensión al lóbulo paracentral anterior. Es corteza agranular, con células de Betz en la capa V. Tiene somatotopía: pie y pierna en la cara medial, tronco y brazo en la convexidad, mano y dedos en la zona lateral media (knob de la mano) y cara y lengua en la zona inferior. Codifica fuerza y dirección del movimiento.",
    functions: [
      "Ejecución motora voluntaria",
      "Codificación de fuerza y dirección del movimiento",
      "Somatotopía motora con representaciones solapadas",
      "Origen de una parte del tracto corticoespinal"
    ],
    connections: [
      "Tracto corticoespinal con decusación piramidal en el bulbo",
      "Corona radiada y cápsula interna",
      "Premotora, AMS y S1 (al otro lado del surco central)",
      "Bucles con ganglios basales y cerebelo"
    ],
    clinical: [
      "Paresia contralateral, espasticidad y signo de Babinski",
      "Hemiparesia faciobraquial (ACM) o crural (ACA, lóbulo paracentral)",
      "Crisis focales con marcha jacksoniana y paresia posictal de Todd",
      "ELA afecta las motoneuronas superiores corticales"
    ],
    facts: [
      { k: "Área de Brodmann", v: "4" },
      { k: "Lóbulo", v: "Frontal (giro precentral)" },
      { k: "Irrigación", v: "ACM (cara lateral) y ACA (pierna, lóbulo paracentral)" },
      { k: "Red funcional", v: "Somatomotora" },
      { k: "Citoarquitectura", v: "Agranular, células de Betz en capa V" }
    ],
    related: ["ba4", "s1", "cst", "premotor", "net_somatomotor", "internal_capsule"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "premotor": {
    en: "Premotor cortex (PMd/PMv)",
    short: "Parte lateral de BA 6: selección y planificación de movimientos guiados sensorialmente; PMv con neuronas espejo descritas en macaco.",
    description: "La corteza premotora corresponde a la porción lateral del área 6 de Brodmann, por delante de M1, y se divide en PMd y PMv. Es corteza agranular. Selecciona y planifica movimientos guiados por información externa, en contraste con el AMS que se asocia a movimientos generados internamente.",
    functions: [
      "Selección de movimientos guiados sensorialmente",
      "Planificación y secuenciación motora",
      "Neuronas espejo en PMv (descritas en macaco, F5)",
      "Participación en la integración sensoriomotora del lenguaje (frontal posterior)"
    ],
    connections: [
      "Parietal posterior (corriente visual dorsal) para alcance y agarre",
      "M1 y tracto corticoespinal",
      "Ganglios basales y tálamo (VA/VL)",
      "Fascículo frontal oblicuo y SLF"
    ],
    clinical: [
      "Apraxias por lesión premotora",
      "Reflejos de liberación frontal y paresia en lesiones motoras y premotoras",
      "Lesión de BA 6 produce hemiparesia contralateral y apraxia"
    ],
    facts: [
      { k: "Área de Brodmann", v: "6 (lateral)" },
      { k: "Lóbulo", v: "Frontal" },
      { k: "Irrigación", v: "ACM" },
      { k: "Citoarquitectura", v: "Agranular" },
      { k: "Red funcional", v: "Somatomotora" }
    ],
    related: ["ba6", "m1", "sma", "fef", "slf2", "fat"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "sma": {
    en: "Supplementary motor area and pre-SMA",
    short: "Parte medial de BA 6: secuencias motoras generadas internamente, iniciación del movimiento y cambio de tarea (pre-SMA).",
    description: "El área motora suplementaria (AMS) y la pre-AMS ocupan la porción medial del área 6 de Brodmann, en la cara medial del lóbulo frontal. La AMS interviene en secuencias generadas internamente y en la iniciación del movimiento, mientras que la pre-AMS participa en el cambio de tarea. Pertenece al territorio de la ACA.",
    functions: [
      "Secuencias motoras generadas internamente",
      "Iniciación del movimiento",
      "Cambio de tarea (pre-SMA)",
      "Planificación y selección motora"
    ],
    connections: [
      "M1 y tracto corticoespinal",
      "Bucle motor con ganglios basales y tálamo",
      "Red somatomotora; zona fronteriza ACA-ACM"
    ],
    clinical: [
      "Lesión de BA 6 medial: acinesia y mano ajena",
      "Mutismo acinético por lesión bilateral",
      "Afasia transcortical motora (territorio ACA o frontera ACA-ACM)",
      "Crisis con postura de esgrimista"
    ],
    facts: [
      { k: "Área de Brodmann", v: "6 (medial)" },
      { k: "Lóbulo", v: "Frontal (cara medial)" },
      { k: "Irrigación", v: "ACA" },
      { k: "Red funcional", v: "Somatomotora" }
    ],
    related: ["ba6", "premotor", "m1", "art_aca", "net_somatomotor"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "fef": {
    en: "Frontal eye fields (FEF)",
    short: "BA 8 / unión precentral-frontal superior: sacadas voluntarias y atención visuoespacial; nodo de la red de atención dorsal.",
    description: "Los campos oculares frontales se localizan en el área 8 de Brodmann y en la unión entre el giro precentral y el frontal superior. Controlan las sacadas voluntarias y participan en la atención visuoespacial. Son un nodo de la red de atención dorsal, junto con el surco intraparietal y MT+.",
    functions: [
      "Sacadas oculares voluntarias",
      "Atención visuoespacial",
      "Orientación voluntaria de la atención (top-down)"
    ],
    connections: [
      "Red de atención dorsal con IPS/LPS y MT+",
      "Colículo superior (orientación ocular)",
      "SLF y corteza parietal posterior"
    ],
    clinical: [
      "Desviación conjugada de la mirada hacia el lado de la lesión en lesión aguda destructiva",
      "Contribuye a la heminegligencia con lesión del campo ocular frontal derecho"
    ],
    facts: [
      { k: "Área de Brodmann", v: "8" },
      { k: "Lóbulo", v: "Frontal" },
      { k: "Irrigación", v: "ACM" },
      { k: "Red funcional", v: "Atención dorsal" }
    ],
    related: ["ba8", "net_dorsal_attention", "superior_colliculus", "spl", "slf2"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/02-redes-cerebrales-intrinsecas.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "broca": {
    en: "Broca's area",
    short: "Giro frontal inferior izquierdo (BA 44/45): producción del habla, sintaxis y selección léxica; su lesión causa afasia no fluente.",
    description: "El área de Broca se ubica en el giro frontal inferior, en la pars opercularis (BA 44) y la pars triangularis (BA 45). BA 44 se asocia a fonología, articulación y sintaxis, y BA 45 a semántica y selección léxica. Tremblay y Dick (2016) sostienen que no existe una definición anatómica consensuada de Broca y proponen términos anatómicos precisos. Pertenece a la vía dorsal del lenguaje, fuertemente lateralizada a la izquierda.",
    functions: [
      "Producción del habla y articulación",
      "Sintaxis",
      "Selección léxica y semántica (BA 45)",
      "Integración sensoriomotora en la corriente dorsal del lenguaje"
    ],
    connections: [
      "Fascículo arqueado con el área de Wernicke y el temporal posterior",
      "Área Spt y premotora dentro de la corriente dorsal",
      "Red de lenguaje izquierda",
      "SLF III y fascículo frontal oblicuo"
    ],
    clinical: [
      "Afasia de Broca: habla no fluente y telegráfica, comprensión relativamente preservada, repetición alterada",
      "La afasia de Broca persistente requiere lesión más extensa (sustancia blanca e ínsula)",
      "Hemiparesia faciobraquial derecha frecuente",
      "División superior de la ACM izquierda"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "44 (pars opercularis) y 45 (pars triangularis)" },
      { k: "Lóbulo", v: "Frontal (giro frontal inferior)" },
      { k: "Irrigación", v: "ACM (división superior)" },
      { k: "Red funcional", v: "Lenguaje" },
      { k: "Lateralización", v: "Izquierda en la mayoría" }
    ],
    related: ["ba44", "ba45", "arcuate", "wernicke", "net_language", "art_mca"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "dlpfc": {
    en: "Dorsolateral prefrontal cortex (dlPFC)",
    short: "BA 9/46 en el giro frontal medio: memoria de trabajo, control cognitivo y planificación; nodo de la red frontoparietal.",
    description: "La corteza prefrontal dorsolateral ocupa el giro frontal medio (BA 9 y 46). Es el sustrato principal de la memoria de trabajo y del control ejecutivo. Forma parte de la red frontoparietal de control, que actúa como hub flexible.",
    functions: [
      "Memoria de trabajo",
      "Control cognitivo y mantenimiento de reglas",
      "Planificación",
      "Flexibilidad cognitiva y fluencia verbal"
    ],
    connections: [
      "Red frontoparietal con parietal posterior (IPS/IPL)",
      "Bucles con ganglios basales y tálamo mediodorsal",
      "SLF con la corteza parietal",
      "Red de saliencia como conmutador entre red por defecto y control"
    ],
    clinical: [
      "Síndrome disejecutivo: fallo de planificación, perseveración en el test de Wisconsin",
      "Reducción de la fluencia verbal y de la generación de estrategias",
      "Disfunción ejecutiva transdiagnóstica"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "9 y 46" },
      { k: "Lóbulo", v: "Frontal (giro frontal medio)" },
      { k: "Irrigación", v: "ACM" },
      { k: "Red funcional", v: "Control frontoparietal" }
    ],
    related: ["ba9", "ba46", "net_frontoparietal", "dmpfc", "frontopolar", "th_md"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "dmpfc": {
    en: "Dorsomedial prefrontal cortex (dmPFC)",
    short: "Porción medial de BA 9 en la cara medial frontal: nodo de la red por defecto vinculado a cognición social y autorreferencia.",
    description: "La corteza prefrontal dorsomedial corresponde a la porción medial del área 9 de Brodmann. Los markdowns la incluyen entre los nodos de la corteza prefrontal medial de la red por defecto. Es una región de baja información específica en los documentos; se describe a través del papel de la red por defecto. Se irriga por la ACA.",
    functions: [
      "Pensamiento autorreferencial",
      "Cognición social y mentalización",
      "Simulación prospectiva",
      "Divagación mental dentro de la red por defecto"
    ],
    connections: [
      "Red por defecto con cíngulo posterior y precúneo, giro angular y temporal lateral",
      "Red de saliencia como conmutador con el control frontoparietal",
      "Dorsolateral y cíngulo anterior"
    ],
    clinical: [
      "Alteraciones de la red por defecto en depresión y esquizofrenia",
      "Depósito de amiloide en Alzheimer coincide con nodos de la red por defecto",
      "Lesiones ACA: abulia y apatía"
    ],
    facts: [
      { k: "Área de Brodmann", v: "9 (medial)" },
      { k: "Lóbulo", v: "Frontal (cara medial)" },
      { k: "Irrigación", v: "ACA" },
      { k: "Red funcional", v: "Por defecto" }
    ],
    related: ["ba9", "net_default", "vmpfc", "pcc", "art_aca"],
    source: "01-anatomia/03-areas-de-brodmann.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "vlpfc": {
    en: "Ventrolateral prefrontal cortex (vlPFC)",
    short: "Pars orbitalis del giro frontal inferior (BA 47, a menudo 47/12): procesamiento semántico y control inhibitorio.",
    description: "La corteza prefrontal ventrolateral ocupa el giro frontal inferior, con la pars orbitalis (BA 47, a menudo descrita como 47/12). En el hemisferio derecho se asocia con recuperación controlada e inhibición. Colinda con el área de Broca (BA 44/45), con la que comparte el giro frontal inferior.",
    functions: [
      "Procesamiento semántico",
      "Control inhibitorio",
      "Recuperación controlada (giro frontal inferior derecho)"
    ],
    connections: [
      "Fascículo uncinado con el temporal anterior",
      "Red de lenguaje izquierda (giro frontal inferior)",
      "Red frontoparietal de control"
    ],
    clinical: [
      "Lesiones de 11/47/10: desinhibición y alteración de la toma de decisiones (tarea de Iowa)",
      "Contribuye al síndrome disejecutivo"
    ],
    facts: [
      { k: "Área de Brodmann", v: "47 (a menudo 47/12)" },
      { k: "Lóbulo", v: "Frontal (giro frontal inferior)" },
      { k: "Irrigación", v: "ACM" },
      { k: "Función derecha", v: "Inhibición y recuperación controlada" }
    ],
    related: ["ba47", "broca", "uncinate", "ofc", "net_frontoparietal"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "ofc": {
    en: "Orbitofrontal cortex (OFC)",
    short: "BA 11 (y partes de 10, 13, 14, 47/12): valor de recompensa, aprendizaje por inversión y decisión; su lesión causa desinhibición.",
    description: "La corteza orbitofrontal abarca los giros orbitarios y el giro recto, con BA 11 y, según la nomenclatura de Öngür y Price, 47/12 y partes de 10, 13 y 14. Valora la recompensa y el valor hedónico, e integra olfato y gusto en sabor. Es corteza paralímbica. Forma parte de la red límbica, aunque su caracterización por rs-fMRI es limitada por artefactos de susceptibilidad.",
    functions: [
      "Valor de recompensa",
      "Aprendizaje por inversión",
      "Toma de decisiones",
      "Valor hedónico del gusto e integración olfato-gusto"
    ],
    connections: [
      "Corteza olfatoria y piriforme, vía directa y vía tálamo mediodorsal",
      "Corteza gustativa (ínsula anterior y opérculo frontal)",
      "Amígdala y estriado ventral",
      "Red límbica"
    ],
    clinical: [
      "Desinhibición social, impulsividad y labilidad emocional (caso de Phineas Gage)",
      "Alteración de la tarea de Iowa",
      "Demencia frontotemporal variante conductual"
    ],
    facts: [
      { k: "Área de Brodmann", v: "11 (más 47/12, partes de 10, 13, 14)" },
      { k: "Lóbulo", v: "Frontal (cara orbitaria)" },
      { k: "Nivel de Mesulam", v: "Paralímbico" },
      { k: "Red funcional", v: "Límbica" }
    ],
    related: ["ba11", "vmpfc", "net_limbic", "cn1", "amygdala", "uncinate"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "vmpfc": {
    en: "Ventromedial prefrontal cortex (vmPFC)",
    short: "BA 10m/11m, con área subgenual 25: valoración, regulación emocional y autonómica; BA 25 es diana de ECP en depresión.",
    description: "La corteza prefrontal ventromedial incluye BA 10m y 11m, y se relaciona con las áreas subgenual 25 y 32. Interviene en la valoración, la regulación emocional y la regulación autonómica. Es nodo de la red por defecto. El área 25 es diana de estimulación cerebral profunda en depresión resistente.",
    functions: [
      "Valoración",
      "Regulación emocional",
      "Regulación autonómica",
      "Toma de decisiones (hipótesis del marcador somático)"
    ],
    connections: [
      "Amígdala, hipotálamo y sustancia gris periacueductal",
      "Red por defecto",
      "Orbitofrontal y cíngulo anterior subgenual"
    ],
    clinical: [
      "Desinhibición y alteración de la toma de decisiones (Phineas Gage, tarea de Iowa)",
      "BA 25: diana de ECP en depresión resistente",
      "Alteraciones de la red por defecto en depresión"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "10m, 11m (y 25, 32)" },
      { k: "Lóbulo", v: "Frontal (cara medial y orbitaria)" },
      { k: "Irrigación", v: "ACA" },
      { k: "Red funcional", v: "Por defecto" }
    ],
    related: ["ba25", "ba11", "ofc", "acc", "net_default", "amygdala"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "frontopolar": {
    en: "Frontopolar cortex",
    short: "Polo frontal (BA 10): metacognición, cognición prospectiva, exploración y multitarea; extremo rostral del control prefrontal.",
    description: "El polo frontal corresponde al área 10 de Brodmann. Se le atribuyen la metacognición, la cognición prospectiva, la exploración y la multitarea. En la organización rostrocaudal propuesta del prefrontal lateral, las regiones más anteriores, como el frontopolar, se asocian con control más abstracto y temporalmente extendido.",
    functions: [
      "Metacognición",
      "Cognición prospectiva",
      "Exploración",
      "Multitarea",
      "Control abstracto y temporalmente extendido"
    ],
    connections: [
      "Prefrontal dorsolateral y red frontoparietal",
      "Prefrontal medial y red por defecto",
      "Orbitofrontal"
    ],
    clinical: [
      "Lesiones de 11/47/10: desinhibición y alteración de la toma de decisiones",
      "Síndrome disejecutivo en lesiones prefrontales"
    ],
    facts: [
      { k: "Área de Brodmann", v: "10" },
      { k: "Lóbulo", v: "Frontal (polo)" },
      { k: "Irrigación", v: "ACA y ACM" },
      { k: "Organización", v: "Extremo rostral del gradiente de control prefrontal" }
    ],
    related: ["ba10", "dlpfc", "vmpfc", "net_frontoparietal"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 04-funcional/03-sistemas-funcionales.md"
  },
  "acc": {
    en: "Anterior cingulate cortex (ACC)",
    short: "Cíngulo anterior (BA 24/32/33/25): monitorización de conflicto, dolor afectivo, motivación y control autonómico; nodo de saliencia.",
    description: "La corteza cingulada anterior comprende las áreas 24, 32, 33 y 25 (subgenual), y pertenece al lóbulo límbico aunque se le suele describir con el frontal. BA 24 se asocia a motivación, dolor afectivo y control autonómico, BA 32 a control cognitivo y detección de error o conflicto, y BA 25 a regulación afectiva. Forma parte de la red de saliencia con la ínsula anterior. Es territorio de la ACA.",
    functions: [
      "Monitorización de conflicto y error",
      "Componente afectivo del dolor",
      "Motivación y esfuerzo",
      "Control autonómico y regulación emocional",
      "Conmutación entre red por defecto y control ejecutivo"
    ],
    connections: [
      "Cingulum",
      "Ínsula anterior (red de saliencia), amígdala y estriado ventral",
      "Prefrontal dorsolateral (control frontoparietal)",
      "Espinotalámica, vía de la matriz del dolor"
    ],
    clinical: [
      "Síndrome apático-abúlico con mutismo acinético en casos extremos",
      "Infarto de ACA: abulia, reflejos de prensión",
      "BA 25: diana de ECP en depresión resistente",
      "Red de saliencia alterada en demencia frontotemporal conductual"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "24, 32, 33 y 25" },
      { k: "Lóbulo", v: "Límbico (cara medial)" },
      { k: "Irrigación", v: "ACA" },
      { k: "Red funcional", v: "Saliencia (cíngulo-opercular)" }
    ],
    related: ["ba24", "ba32", "ba25", "net_salience", "cingulum", "insula_ant"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "pcc": {
    en: "Posterior cingulate cortex (PCC)",
    short: "Cíngulo posterior (BA 23/31): hub de la red por defecto; memoria autobiográfica, evaluación y atención interna.",
    description: "La corteza cingulada posterior abarca las áreas 23 (ventral) y 31 (dorsal). Es un nodo central de la red por defecto, con el precúneo. Se asocia a la memoria autobiográfica, la evaluación y la atención interna. Se sitúa en la cara medial del lóbulo límbico.",
    functions: [
      "Memoria autobiográfica",
      "Atención interna",
      "Evaluación",
      "Nodo de la red por defecto"
    ],
    connections: [
      "Red por defecto con prefrontal medial, precúneo, giro angular y formación hipocampal",
      "Cingulum",
      "Retrosplenial adyacente"
    ],
    clinical: [
      "Depósito de amiloide en Alzheimer coincide con nodos de la red por defecto",
      "Alteraciones de la red por defecto en depresión y esquizofrenia"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "23 y 31" },
      { k: "Lóbulo", v: "Límbico (cara medial)" },
      { k: "Red funcional", v: "Por defecto" },
      { k: "Nivel de Mesulam", v: "Paralímbico" }
    ],
    related: ["ba23", "ba31", "precuneus", "net_default", "retrosplenial", "cingulum"],
    source: "01-anatomia/03-areas-de-brodmann.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "retrosplenial": {
    en: "Retrosplenial cortex",
    short: "BA 26/29/30 alrededor del esplenio del cuerpo calloso: memoria espacial y episódica y navegación.",
    description: "La corteza retrosplenial rodea el esplenio del cuerpo calloso. Incluye el área ectoesplenial (26), la retrosplenial granular (29) y la agranular (30). Se asocia a memoria espacial y episódica y a navegación. Forma parte del lóbulo límbico y es corteza paralímbica. Como región escasamente descrita en los documentos, su ficha es breve.",
    functions: [
      "Memoria espacial",
      "Memoria episódica",
      "Navegación"
    ],
    connections: [
      "Formación hipocampal y parahipocampal",
      "Cingulum",
      "Cíngulo posterior y precúneo (red por defecto)"
    ],
    clinical: [
      "Participa en el sustrato de la amnesia y la desorientación espacial dentro de las redes de memoria",
      "Su territorio (esplenio) corresponde a la ACP, cuya oclusión produce alteraciones de memoria"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "26 (ectoesplenial), 29 (granular), 30 (agranular)" },
      { k: "Lóbulo", v: "Límbico" },
      { k: "Irrigación", v: "ACP (región del esplenio)" }
    ],
    related: ["ba29", "pcc", "hippocampus", "cingulum", "corpus_callosum"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "entorhinal": {
    en: "Entorhinal cortex and uncus",
    short: "BA 28/34 en el giro parahipocampal anterior: interfaz neocorteza-hipocampo y primer sitio de ovillos en el Alzheimer.",
    description: "La corteza entorrinal incluye BA 28 (entorrinal ventral, giro parahipocampal anterior) y BA 34 (entorrinal dorsal, uncus). Es la interfaz entre la neocorteza y el hipocampo, con células de rejilla, y es corteza de transición. También se vincula con olfacción y memoria. Es la primera región donde aparecen ovillos neurofibrilares de tau en el Alzheimer.",
    functions: [
      "Interfaz neocorteza-hipocampo",
      "Células de rejilla (navegación)",
      "Olfacción y memoria (BA 34)",
      "Memoria declarativa"
    ],
    connections: [
      "Formación hipocampal",
      "Corteza olfatoria, piriforme y bulbo olfatorio",
      "Parahipocampal y perirrinal",
      "Fórnix y cingulum en el circuito de memoria"
    ],
    clinical: [
      "Primer lugar de ovillos en Alzheimer (estadios de Braak I-II, transentorrinal)",
      "Amnesia anterógrada junto con el hipocampo",
      "Resección bilateral del lóbulo temporal medial en el caso H.M."
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "28 (ventral) y 34 (dorsal, uncus)" },
      { k: "Lóbulo", v: "Temporal medial / límbico" },
      { k: "Irrigación", v: "ACP" },
      { k: "Estadios de Braak", v: "I–II" }
    ],
    related: ["ba28", "hippocampus", "parahippocampal", "cn1", "fornix"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "parahippocampal": {
    en: "Parahippocampal gyrus (perirhinal and parahippocampal cortex)",
    short: "BA 35/36 del giro parahipocampal: memoria de objetos y familiaridad (perirrinal) y memoria contextual y espacial; incluye el área de lugares.",
    description: "El giro parahipocampal contiene la corteza perirrinal (BA 35 en el surco rinal) y la corteza parahipocampal o ectorrinal posterior (BA 36). La perirrinal participa en la memoria de objetos y la familiaridad, y la parahipocampal en la memoria contextual y espacial. En esta región se ubica el área parahipocampal de lugares (PPA). Se separa del giro fusiforme por el surco colateral.",
    functions: [
      "Memoria de objetos y familiaridad (perirrinal)",
      "Memoria contextual y espacial (parahipocampal)",
      "Procesamiento de escenas y lugares (PPA)",
      "Memoria declarativa con hipocampo y entorrinal"
    ],
    connections: [
      "Formación hipocampal",
      "Entorrinal",
      "Vía visual ventral (fusiforme y temporal inferior)",
      "Cingulum"
    ],
    clinical: [
      "Amnesia anterógrada junto con el hipocampo",
      "Afectación en estadios de Braak I-IV del Alzheimer (transentorrinal y límbico)",
      "Resección en el caso H.M."
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "35 (perirrinal) y 36 (parahipocampal)" },
      { k: "Lóbulo", v: "Temporal medial / límbico" },
      { k: "Irrigación", v: "ACP" },
      { k: "Límite", v: "Surco colateral, separa del fusiforme" }
    ],
    related: ["ba36", "entorhinal", "hippocampus", "fusiform", "cingulum"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "s1": {
    en: "Primary somatosensory cortex (S1)",
    short: "Giro postcentral (BA 3a, 3b, 1, 2): somatosensación somatotópica con magnificación de mano y cara.",
    description: "La corteza somatosensorial primaria ocupa el giro postcentral. El área 3a procesa propiocepción muscular, la 3b tacto cutáneo (la S1 propiamente dicha), la 1 textura y la 2 forma y tamaño. Tiene un mapa somatotópico (homúnculo de Penfield) con magnificación cortical proporcional a la densidad de inervación. Recibe la columna dorsal-lemnisco medial y la vía espinotalámica a través del tálamo.",
    functions: [
      "Tacto fino y vibración",
      "Propiocepción",
      "Textura y forma de objetos",
      "Somatotopía con magnificación de mano y cara"
    ],
    connections: [
      "Núcleo VPL del tálamo (cuerpo) y VPM (cara)",
      "Columna dorsal-lemnisco medial y vía espinotalámica",
      "M1 al otro lado del surco central",
      "Corteza parietal posterior y S2"
    ],
    clinical: [
      "Hipoestesia contralateral, de predominio faciobraquial en ACM y crural en ACA",
      "Dolor central talámico (Dejerine-Roussy) por lesión talámica",
      "Crisis sensitivas parietales con propagación jacksoniana"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "3a, 3b, 1 y 2" },
      { k: "Lóbulo", v: "Parietal (giro postcentral)" },
      { k: "Irrigación", v: "ACM (cara, brazo) y ACA (pierna)" },
      { k: "Red funcional", v: "Somatomotora" },
      { k: "Citoarquitectura", v: "Koniocorteza en área 3b; espesor más delgado" }
    ],
    related: ["ba3", "m1", "th_vp", "operculum", "net_somatomotor"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "operculum": {
    en: "Subcentral operculum (S2 and gustatory cortex)",
    short: "Opérculo subcentral (BA 43, 40 opercular): S2, integración somatosensitiva bilateral, dolor y corteza gustativa primaria.",
    description: "El opérculo subcentral, con BA 43 y la parte opercular de BA 40, aloja la corteza somatosensorial secundaria (S2) o opérculo parietal. Integra somatosensación bilateral y dolor. BA 43 incluye la corteza gustativa primaria, junto con la ínsula y el opérculo frontal, y la somatosensación oral.",
    functions: [
      "Integración somatosensitiva bilateral (S2)",
      "Procesamiento del dolor",
      "Corteza gustativa primaria (BA 43)",
      "Somatosensación oral"
    ],
    connections: [
      "VPL y núcleos intralaminares por la vía espinotalámica",
      "VPM parvocelular por el gusto",
      "Ínsula, S1 y cíngulo anterior en la matriz del dolor"
    ],
    clinical: [
      "Epilepsia insular u opercular: sensaciones laríngeas, salivación y síntomas viscerales",
      "Participa en la matriz del dolor"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "43 y 40 (opercular)" },
      { k: "Lóbulo", v: "Parietal y frontal (opérculo)" },
      { k: "Irrigación", v: "ACM" },
      { k: "Función gustativa", v: "Corteza gustativa primaria, junto a ínsula y opérculo frontal" }
    ],
    related: ["ba43", "s1", "insula_post", "th_vp", "cn7"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "spl": {
    en: "Superior parietal lobule and intraparietal sulcus",
    short: "Lóbulo parietal superior e IPS (BA 5/7): integración visuomotora, alcance y prensión, atención espacial; nodo de la red dorsal.",
    description: "El lóbulo parietal superior y el surco intraparietal corresponden a BA 5 y 7, con áreas AIP, LIP, MIP y VIP en homología con el macaco. Integran información visual y propioceptiva para el alcance y la prensión y crean mapas de prioridad espacial. Pertenecen a la corriente visual dorsal y a la red de atención dorsal. Forman también parte de la red frontoparietal.",
    functions: [
      "Integración visuomotora: alcance y prensión",
      "Atención espacial",
      "Mapas de prioridad",
      "Asociación somatosensitiva (BA 5)"
    ],
    connections: [
      "Corriente visual dorsal desde V1, V2 y V3/V5",
      "Campos oculares frontales y premotora (SLF)",
      "Red de atención dorsal y control frontoparietal"
    ],
    clinical: [
      "Ataxia óptica y síndrome de Bálint por lesión de la corriente dorsal",
      "Apraxia por lesión parietal",
      "Contribuye a la heminegligencia"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "5 y 7" },
      { k: "Lóbulo", v: "Parietal" },
      { k: "Irrigación", v: "ACM y ACA" },
      { k: "Red funcional", v: "Atención dorsal" }
    ],
    related: ["ba5", "ba7", "fef", "net_dorsal_attention", "slf2", "precuneus"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "precuneus": {
    en: "Precuneus",
    short: "Precúneo (BA 7 medial): imaginería, memoria episódica autobiográfica y nodo de la red por defecto.",
    description: "El precúneo es la porción medial del lóbulo parietal, separada del cúneo por el surco parietooccipital. Corresponde a BA 7 medial. Participa en la imaginería y en la memoria episódica autobiográfica y es un nodo de la red por defecto junto con el cíngulo posterior. Pertenece al territorio de la ACA.",
    functions: [
      "Imaginería",
      "Memoria episódica autobiográfica",
      "Integración visuomotora y atención espacial (BA 7)",
      "Nodo de la red por defecto"
    ],
    connections: [
      "Red por defecto con cíngulo posterior, prefrontal medial y giro angular",
      "Cingulum",
      "Parietal superior"
    ],
    clinical: [
      "Depósito de amiloide en Alzheimer coincide con nodos de la red por defecto",
      "Alteraciones de la red por defecto en depresión y esquizofrenia"
    ],
    facts: [
      { k: "Área de Brodmann", v: "7 (medial)" },
      { k: "Lóbulo", v: "Parietal (cara medial)" },
      { k: "Irrigación", v: "ACA (hasta el surco parietooccipital)" },
      { k: "Red funcional", v: "Por defecto" }
    ],
    related: ["ba7", "pcc", "net_default", "angular", "spl"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/02-redes-cerebrales-intrinsecas.md; 01-anatomia/01-organizacion-general.md"
  },
  "smg": {
    en: "Supramarginal gyrus",
    short: "Giro supramarginal (BA 40): fonología y praxias (izq.), empatía y distinción yo-otro (der.); su lesión puede causar afasia de conducción.",
    description: "El giro supramarginal forma, con el giro angular, el lóbulo parietal inferior (BA 40). En el hemisferio izquierdo participa en fonología y praxias, y en el derecho en empatía y distinción yo-otro. Algunos autores lo incluyen en una área de Wernicke ampliada. La región se vincula con el área Spt de la vía dorsal del lenguaje.",
    functions: [
      "Fonología",
      "Praxias (izquierda)",
      "Empatía y distinción yo-otro (derecha)",
      "Atención"
    ],
    connections: [
      "Fascículo arqueado con el área de Broca",
      "Área Spt dentro de la corriente dorsal del lenguaje",
      "SLF III con el frontal inferior"
    ],
    clinical: [
      "Afasia de conducción: fluente con parafasias fonémicas, comprensión preservada y repetición muy alterada",
      "Apraxia ideomotora y síndrome de Gerstmann (39/40 izquierdo)",
      "Heminegligencia y anosognosia (39/40 derecho)"
    ],
    facts: [
      { k: "Área de Brodmann", v: "40" },
      { k: "Lóbulo", v: "Parietal inferior" },
      { k: "Irrigación", v: "ACM (división inferior)" },
      { k: "Lateralización", v: "Fonología y praxias izquierda; empatía derecha" }
    ],
    related: ["ba40", "angular", "arcuate", "wernicke", "slf3"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "angular": {
    en: "Angular gyrus",
    short: "Giro angular (BA 39): lectura, semántica y cálculo; nodo de la red por defecto; su lesión izquierda causa síndrome de Gerstmann.",
    description: "El giro angular forma, con el supramarginal, el lóbulo parietal inferior (BA 39). Participa en lectura, semántica y cálculo, y es nodo de la red por defecto. La lesión izquierda provoca el síndrome de Gerstmann. Se ubica en la vecindad de la unión temporo-parieto-occipital, zona frontera ACM-ACP.",
    functions: [
      "Lectura",
      "Semántica",
      "Cálculo",
      "Nodo de la red por defecto"
    ],
    connections: [
      "Red por defecto con cíngulo posterior, precúneo y prefrontal medial",
      "Fascículo arqueado y SLF",
      "Temporal posterior y occipital"
    ],
    clinical: [
      "Síndrome de Gerstmann: agrafia, acalculia, agnosia digital, desorientación derecha-izquierda",
      "Alexia con agrafia (39/40 izquierdo)",
      "Afasia transcortical sensitiva en la frontera ACM-ACP",
      "Heminegligencia y anosognosia con lesión derecha (39/40)"
    ],
    facts: [
      { k: "Área de Brodmann", v: "39" },
      { k: "Lóbulo", v: "Parietal inferior" },
      { k: "Irrigación", v: "ACM (división inferior)" },
      { k: "Red funcional", v: "Por defecto" }
    ],
    related: ["ba39", "smg", "net_default", "precuneus", "arcuate", "watershed"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "a1": {
    en: "Primary auditory cortex (A1)",
    short: "Giro transverso de Heschl (BA 41/42): tonotopía y procesamiento auditivo básico; recibe del geniculado medial.",
    description: "La corteza auditiva primaria está en el giro transverso de Heschl, en el plano supratemporal. BA 41 corresponde a A1 y BA 42 al cinturón o auditiva secundaria. Es tonotópica y koniocorteza, con capa IV muy desarrollada. Recibe la radiación auditiva desde el núcleo geniculado medial del tálamo y proyecta al cinturón, paracinturón y giro temporal superior.",
    functions: [
      "Tonotopía",
      "Procesamiento auditivo básico",
      "Análisis espectrotemporal temprano (bilateral)",
      "Inicio de las corrientes auditivas ventral y dorsal"
    ],
    connections: [
      "Vía auditiva: cóclea, núcleos cocleares, complejo olivar superior, lemnisco lateral, colículo inferior, geniculado medial y A1",
      "Cinturón, paracinturón y giro temporal superior",
      "Corrientes ventral y dorsal del lenguaje"
    ],
    clinical: [
      "Lesiones bilaterales afectan la audición cortical",
      "Sesgo derecho de la corteza auditiva para tono y melodía",
      "Plano temporal posterior a Heschl, mayor a la izquierda"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "41 (A1) y 42 (cinturón)" },
      { k: "Lóbulo", v: "Temporal (giro de Heschl)" },
      { k: "Irrigación", v: "ACM" },
      { k: "Citoarquitectura", v: "Koniocorteza" },
      { k: "Relevo talámico", v: "Geniculado medial" }
    ],
    related: ["ba41", "th_mgn", "stg", "inferior_colliculus", "cn8"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "stg": {
    en: "Superior temporal gyrus",
    short: "Giro temporal superior (BA 22): asociación auditiva, análisis espectrotemporal del habla; su porción posterior es el área de Wernicke.",
    description: "El giro temporal superior corresponde a BA 22. Es corteza de asociación auditiva y, en el modelo de doble vía, su porción dorsal bilateral realiza el análisis espectrotemporal temprano. Su porción posterior forma parte del área de Wernicke. Se continúa con el surco temporal superior, con la red fonológica.",
    functions: [
      "Asociación auditiva",
      "Análisis espectrotemporal del habla (bilateral)",
      "Comprensión del habla en su porción posterior"
    ],
    connections: [
      "A1 y cinturón auditivo",
      "Surco temporal superior",
      "Arqueado y SLF hacia el frontal inferior",
      "Red de lenguaje"
    ],
    clinical: [
      "Afasia de Wernicke por lesión de su porción posterior izquierda",
      "ACM, división inferior"
    ],
    facts: [
      { k: "Área de Brodmann", v: "22" },
      { k: "Lóbulo", v: "Temporal" },
      { k: "Irrigación", v: "ACM (división inferior)" },
      { k: "Red funcional", v: "Lenguaje" }
    ],
    related: ["ba22", "wernicke", "a1", "mtg", "net_language"],
    source: "01-anatomia/03-areas-de-brodmann.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "wernicke": {
    en: "Wernicke's area",
    short: "Porción posterior del giro temporal superior (BA 22 post.): comprensión del habla; su lesión izquierda causa afasia fluente con mala comprensión.",
    description: "El área de Wernicke se identifica con la porción posterior del giro temporal superior (BA 22 posterior), a veces incluyendo el plano temporal y BA 39/40. No hay una definición anatómica consensuada. Es clave para la comprensión del habla. En el modelo clásico se une al área de Broca mediante el fascículo arqueado.",
    functions: [
      "Comprensión del habla",
      "Procesamiento fonológico y léxico",
      "Integración con la vía dorsal del lenguaje (junto al área Spt)"
    ],
    connections: [
      "Fascículo arqueado con el área de Broca",
      "Corrientes ventral y dorsal (Hickok y Poeppel)",
      "Red de lenguaje izquierda"
    ],
    clinical: [
      "Afasia de Wernicke: fluente con parafasias y jerga, comprensión muy alterada, repetición alterada",
      "Anosognosia frecuente, a menudo sin déficit motor",
      "División inferior de la ACM izquierda, con cuadrantanopsia superior",
      "Afasia de conducción por daño de la vía dorsal o del arqueado"
    ],
    facts: [
      { k: "Área de Brodmann", v: "22 posterior (± 39/40)" },
      { k: "Lóbulo", v: "Temporal" },
      { k: "Irrigación", v: "ACM (división inferior)" },
      { k: "Red funcional", v: "Lenguaje" },
      { k: "Lateralización", v: "Izquierda en la mayoría" }
    ],
    related: ["ba22", "broca", "arcuate", "stg", "net_language", "art_mca"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "mtg": {
    en: "Middle temporal gyrus",
    short: "Giro temporal medio (BA 21): semántica y léxico, asociación auditiva; interfaz léxica de la corriente ventral del lenguaje.",
    description: "El giro temporal medio corresponde a BA 21 y se asocia a procesamiento semántico y léxico y a asociación auditiva. En el modelo de doble vía, el temporal medio e inferior posterior constituyen la interfaz léxica de la corriente ventral, que mapea sonido a significado. Es corteza heteromodal del lóbulo temporal lateral.",
    functions: [
      "Procesamiento semántico y léxico",
      "Asociación auditiva",
      "Interfaz léxica de la corriente ventral",
      "Comprensión (en gran medida bilateral)"
    ],
    connections: [
      "Corriente ventral del lenguaje",
      "Fascículo longitudinal medio",
      "IFOF y uncinado con el frontal",
      "Red de lenguaje y red por defecto (temporal lateral)"
    ],
    clinical: [
      "Comprensión robusta frente a lesiones unilaterales por bilateralidad ventral",
      "Lesión temporal lateral: alucinaciones auditivas y alteraciones del lenguaje"
    ],
    facts: [
      { k: "Área de Brodmann", v: "21" },
      { k: "Lóbulo", v: "Temporal" },
      { k: "Irrigación", v: "ACM" },
      { k: "Nivel de Mesulam", v: "Heteromodal" }
    ],
    related: ["ba21", "stg", "itg", "mdlf", "net_language"],
    source: "01-anatomia/03-areas-de-brodmann.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "itg": {
    en: "Inferior temporal gyrus",
    short: "Giro temporal inferior (BA 20): reconocimiento visual de objetos, final de la vía ventral del qué.",
    description: "El giro temporal inferior corresponde a BA 20 y constituye el extremo de la corriente visual ventral. Participa en el reconocimiento visual de objetos y aloja representaciones complejas, de nivel unimodal de asociación downstream. Se relaciona con el fusiforme (BA 37).",
    functions: [
      "Reconocimiento visual de objetos",
      "Representaciones complejas de una modalidad (asociación unimodal)",
      "Interfaz léxica de la corriente ventral del lenguaje (con el temporal medio)"
    ],
    connections: [
      "Corriente ventral: V1, V2, V4 y temporal inferior",
      "ILF con el occipital",
      "Fusiforme y parahipocampal"
    ],
    clinical: [
      "Agnosia visual de objetos y prosopagnosia por lesión ventral (37/20)",
      "Alexia pura por lesión del VWFA izquierdo"
    ],
    facts: [
      { k: "Área de Brodmann", v: "20" },
      { k: "Lóbulo", v: "Temporal" },
      { k: "Irrigación", v: "ACM y ACP" },
      { k: "Corriente visual", v: "Ventral (qué)" }
    ],
    related: ["ba20", "fusiform", "ilf", "v4", "mtg"],
    source: "01-anatomia/03-areas-de-brodmann.md; 04-funcional/03-sistemas-funcionales.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "fusiform": {
    en: "Fusiform gyrus",
    short: "Giro fusiforme (BA 37): reconocimiento de caras (FFA) y de la forma de palabras (VWFA); vía visual ventral.",
    description: "El giro fusiforme corresponde a BA 37, en la región occipitotemporal lateral y basal. Aloja el área fusiforme de caras (FFA) y el área visual de la forma de palabras (VWFA) izquierda. Pertenece a la vía ventral del qué. Se separa del giro parahipocampal por el surco colateral.",
    functions: [
      "Reconocimiento de caras (FFA)",
      "Forma de palabras escritas (VWFA, izquierda)",
      "Reconocimiento de objetos",
      "Áreas ventrales especializadas: lugares (PPA) y cuerpos (EBA) en su entorno"
    ],
    connections: [
      "Corriente visual ventral",
      "ILF y fascículo occipital vertical",
      "Occipital (V4) y temporal inferior"
    ],
    clinical: [
      "Prosopagnosia, más frecuente con lesiones bilaterales o derechas",
      "Alexia pura (VWFA izquierdo)",
      "Agnosia visual",
      "ACP: territorio de la cara inferomedial del temporal"
    ],
    facts: [
      { k: "Área de Brodmann", v: "37" },
      { k: "Lóbulo", v: "Temporal / occipitotemporal" },
      { k: "Irrigación", v: "ACP" },
      { k: "Lateralización", v: "FFA con sesgo derecho; VWFA izquierda" }
    ],
    related: ["ba37", "itg", "ilf", "visual_assoc", "parahippocampal", "vof"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "temporal_pole": {
    en: "Temporal pole",
    short: "Polo temporal (BA 38): conocimiento semántico (hub anterior) y procesamiento socio-emocional; afectado en la demencia semántica.",
    description: "El polo temporal corresponde a BA 38. Funciona como hub del conocimiento semántico, y se asocia al procesamiento socio-emocional. Es corteza paralímbica y forma parte de la red límbica, aunque su caracterización por rs-fMRI es limitada por artefactos de susceptibilidad. En el modelo de doble vía, el temporal anterior es la red combinatoria de la corriente ventral.",
    functions: [
      "Conocimiento semántico (hub)",
      "Procesamiento socio-emocional",
      "Red combinatoria de la corriente ventral del lenguaje"
    ],
    connections: [
      "Fascículo uncinado con el orbitofrontal y frontal inferior",
      "Amígdala y entorrinal",
      "Red límbica"
    ],
    clinical: [
      "Demencia semántica por afectación del polo temporal",
      "Región con baja relación señal-ruido en rs-fMRI"
    ],
    facts: [
      { k: "Área de Brodmann", v: "38" },
      { k: "Lóbulo", v: "Temporal" },
      { k: "Nivel de Mesulam", v: "Paralímbico" },
      { k: "Red funcional", v: "Límbica" }
    ],
    related: ["ba38", "uncinate", "ofc", "amygdala", "net_limbic"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "v1": {
    en: "Primary visual cortex (V1)",
    short: "Corteza estriada (BA 17) en el surco calcarino: mapa retinotópico del hemicampo contralateral; recibe la radiación óptica.",
    description: "La corteza visual primaria ocupa los labios del surco calcarino (BA 17). La estría de Gennari es visible a simple vista. Su mapa retinotópico representa el hemicampo contralateral: el campo superior en el labio inferior y la mácula en el polo (magnificación cortical). Presenta columnas de orientación y de dominancia ocular, y blobs de color. Recibe la radiación óptica desde el núcleo geniculado lateral.",
    functions: [
      "Retinotopía del hemicampo contralateral",
      "Selectividad a orientación y frecuencia espacial",
      "Disparidad y dominancia ocular",
      "Blobs (color)"
    ],
    connections: [
      "Geniculado lateral por la radiación óptica",
      "V2, V3 y áreas extraestriadas",
      "Corrientes dorsal y ventral",
      "Red visual"
    ],
    clinical: [
      "Hemianopsia homónima contralateral con respeto macular",
      "Ceguera cortical bilateral; síndrome de Anton con anosognosia",
      "Infarto de ACP"
    ],
    facts: [
      { k: "Área de Brodmann", v: "17" },
      { k: "Lóbulo", v: "Occipital (surco calcarino)" },
      { k: "Irrigación", v: "ACP" },
      { k: "Red funcional", v: "Visual" },
      { k: "Espesor", v: "Más delgada que la media cortical (~2,5 mm)" }
    ],
    related: ["ba17", "optic_radiation", "th_lgn", "v2v3", "net_visual", "art_pca"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "v2v3": {
    en: "Visual areas V2 and V3",
    short: "Áreas visuales secundarias (BA 18, paraestriada): contornos ilusorios, figura-fondo, forma dinámica y profundidad.",
    description: "V2 rodea a V1 y corresponde a BA 18, mientras V3 y V3A, dorsal y ventral a V2, comparten con BA 18 y 19. V2 procesa contornos ilusorios y bordes figura-fondo, con bandas finas, gruesas y pálidas en tinción de citocromo oxidasa. V3 procesa forma dinámica y profundidad. Son cortezas unimodales de asociación upstream.",
    functions: [
      "Contornos ilusorios",
      "Bordes de figura-fondo",
      "Forma dinámica y profundidad (V3/V3A)"
    ],
    connections: [
      "V1 (aferencia principal)",
      "V4 y V5/MT",
      "Corrientes dorsal y ventral",
      "Fascículo occipital vertical"
    ],
    clinical: [
      "Déficits visuales por lesión occipital de ACP",
      "Lesiones de corriente dorsal: ataxia óptica y síndrome de Bálint"
    ],
    facts: [
      { k: "Área de Brodmann", v: "18 (V2 y parte de V3)" },
      { k: "Lóbulo", v: "Occipital" },
      { k: "Irrigación", v: "ACP" },
      { k: "Red funcional", v: "Visual" }
    ],
    related: ["ba18", "v1", "v4", "v5mt", "net_visual"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/03-areas-de-brodmann.md"
  },
  "v4": {
    en: "Visual area V4",
    short: "Área visual V4 (occipital ventral, parte de BA 19): color y forma de complejidad intermedia; su lesión causa acromatopsia.",
    description: "V4 se localiza en el occipital ventral, en parte de BA 19. Procesa color y forma de complejidad intermedia, con fuerte modulación atencional. Es una corteza unimodal de asociación upstream de la corriente ventral. Su lesión produce acromatopsia.",
    functions: [
      "Color",
      "Forma de complejidad intermedia",
      "Modulación atencional fuerte"
    ],
    connections: [
      "V1 y V2",
      "Corriente ventral hacia el temporal inferior",
      "Fascículo longitudinal inferior"
    ],
    clinical: [
      "Acromatopsia",
      "Agnosia visual de objetos y prosopagnosia en la corriente ventral"
    ],
    facts: [
      { k: "Área de Brodmann", v: "19 (parte)" },
      { k: "Lóbulo", v: "Occipital (ventral)" },
      { k: "Irrigación", v: "ACP" },
      { k: "Corriente visual", v: "Ventral" }
    ],
    related: ["ba19", "v2v3", "itg", "ilf", "visual_assoc"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md"
  },
  "v5mt": {
    en: "Visual area V5/MT",
    short: "V5/MT (unión temporo-occipital lateral, BA 19/37): percepción del movimiento y su dirección; su lesión causa acinetopsia.",
    description: "V5/MT, o hMT+ en humanos, se localiza en la unión temporo-occipital lateral (BA 19/37). Procesa movimiento y dirección y es nodo de la red de atención dorsal. Pertenece a la corriente visual dorsal, parietal posterior. Es corteza unimodal de asociación upstream.",
    functions: [
      "Percepción del movimiento",
      "Dirección del movimiento",
      "Entrada visual de la corriente dorsal"
    ],
    connections: [
      "V1, V2 y V3",
      "Parietal posterior (corriente dorsal)",
      "Red de atención dorsal (MT+)"
    ],
    clinical: [
      "Acinetopsia por lesión de V5/MT",
      "Síndrome de Bálint y ataxia óptica en la corriente dorsal"
    ],
    facts: [
      { k: "Área de Brodmann", v: "19/37" },
      { k: "Lóbulo", v: "Occipital lateral / temporo-occipital" },
      { k: "Irrigación", v: "ACP y ACM (frontera)" },
      { k: "Red funcional", v: "Atención dorsal (MT+)" }
    ],
    related: ["ba19", "v2v3", "net_dorsal_attention", "spl", "vof"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "visual_assoc": {
    en: "Visual association cortex (LOC and BA 19)",
    short: "Corteza visual de asociación (BA 19 y complejo occipital lateral): forma de objetos y alimentación de las vías dorsal y ventral.",
    description: "Esta región incluye la periestriada BA 19, lateral a BA 18, y el complejo occipital lateral (LOC). Reúne áreas de asociación visual (V3, V4, V5/MT de forma aproximada) y procesa la forma de los objetos. Es corteza unimodal de asociación. Alimenta las corrientes dorsal y ventral.",
    functions: [
      "Forma de objetos (LOC)",
      "Asociación visual (V3, V4, V5/MT aprox.)",
      "Alimentación de las vías dorsal y ventral"
    ],
    connections: [
      "V1 y V2",
      "Corriente ventral hacia el temporal inferior y fusiforme",
      "Corriente dorsal hacia el parietal posterior",
      "ILF y fascículo occipital vertical"
    ],
    clinical: [
      "Agnosia visual de objetos",
      "Lesión de V4 (acromatopsia) y V5/MT (acinetopsia)"
    ],
    facts: [
      { k: "Área de Brodmann", v: "19" },
      { k: "Lóbulo", v: "Occipital" },
      { k: "Irrigación", v: "ACP" },
      { k: "Red funcional", v: "Visual" }
    ],
    related: ["ba19", "v4", "v5mt", "fusiform", "ilf", "net_visual"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 01-anatomia/03-areas-de-brodmann.md; 04-funcional/03-sistemas-funcionales.md"
  },
  "insula_ant": {
    en: "Anterior insula",
    short: "Ínsula anterior (agranular): conciencia interoceptiva, saliencia, asco, empatía y gusto; nodo de la red de saliencia.",
    description: "La ínsula anterior corresponde a los giros cortos, con citoarquitectura agranular anteroventral. Interviene en la conciencia interoceptiva, la saliencia, el asco, la empatía y el control autonómico. Es nodo de la red de saliencia junto al cíngulo anterior dorsal. Su lateralización autonómica es discutida. También forma parte de la corteza gustativa primaria con el opérculo frontal.",
    functions: [
      "Conciencia interoceptiva",
      "Saliencia",
      "Asco y empatía",
      "Control autonómico",
      "Corteza gustativa (con el opérculo frontal)"
    ],
    connections: [
      "Cíngulo anterior dorsal (red de saliencia)",
      "Amígdala y estriado ventral",
      "Orbitofrontal para el valor hedónico",
      "Ínsula posterior"
    ],
    clinical: [
      "Demencia frontotemporal variante conductual (red de saliencia)",
      "Epilepsia insular con síntomas viscerales y sensaciones laríngeas",
      "Infartos de ACM"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "Ínsula (13–16)" },
      { k: "Lóbulo", v: "Insular" },
      { k: "Irrigación", v: "ACM" },
      { k: "Red funcional", v: "Saliencia" }
    ],
    related: ["insula", "insula_post", "acc", "net_salience", "amygdala"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/02-redes-cerebrales-intrinsecas.md; 04-funcional/03-sistemas-funcionales.md"
  },
  "insula_post": {
    en: "Posterior insula",
    short: "Ínsula posterior (granular): interocepción primaria (temperatura, dolor, sensaciones viscerales) y corteza gustativa primaria.",
    description: "La ínsula posterior corresponde a los giros largos, con citoarquitectura granular. Es la sede de la interocepción primaria: temperatura, dolor y sensaciones viscerales, con proyección de lámina I vía el núcleo VMpo del tálamo según A. D. Craig. También forma parte de la corteza gustativa primaria con el opérculo frontal. Participa en la matriz del dolor con S1, S2 y cíngulo anterior.",
    functions: [
      "Interocepción primaria",
      "Temperatura y dolor",
      "Sensaciones viscerales",
      "Corteza gustativa primaria"
    ],
    connections: [
      "VMpo del tálamo por la vía espinotalámica",
      "VPM parvocelular para el gusto",
      "S2 y opérculo parietal",
      "Ínsula anterior"
    ],
    clinical: [
      "Epilepsia insular con sensaciones laríngeas, de constricción, salivación y síntomas viscerales",
      "Alteraciones de la matriz del dolor",
      "Infartos de ACM"
    ],
    facts: [
      { k: "Áreas de Brodmann", v: "Ínsula (13–16) y parainsular 52" },
      { k: "Lóbulo", v: "Insular" },
      { k: "Irrigación", v: "ACM" },
      { k: "Citoarquitectura", v: "Granular" }
    ],
    related: ["insula", "insula_ant", "operculum", "ba_insula", "th_vp"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  }
});
