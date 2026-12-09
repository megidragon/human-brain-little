window.BRAIN_INFO = window.BRAIN_INFO || {};
Object.assign(window.BRAIN_INFO, {
  "ba3": {
    en: "Brodmann areas 3, 1 and 2 (S1)",
    short: "Áreas 3, 1 y 2: corteza somatosensorial primaria del giro postcentral.",
    description: "Ocupan el giro postcentral y la pared posterior del surco central. El área 3 (3a en el fondo, 3b en la pared) es la S1 propiamente dicha; el área 1 está en la cresta del giro y el área 2 en su pared posterior.",
    functions: ["Área 3a: propiocepción muscular.", "Área 3b: tacto cutáneo.", "Área 1: textura táctil.", "Área 2: forma y tamaño, propiocepción integrada."],
    clinical: [],
    facts: [{ k: "Áreas incluidas", v: "3, 1 y 2" }, { k: "Tipo de corteza", v: "primaria" }, { k: "Nombre funcional", v: "S1" }, { k: "Citoarquitectura", v: "área 3b: granular (koniocorteza)" }],
    related: ["s1", "parietal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba4": {
    en: "Brodmann area 4",
    short: "Área 4: corteza motora primaria (M1), agranular con células de Betz.",
    description: "Se localiza en el giro precentral, en la pared anterior del surco central y en el lóbulo paracentral anterior. Es la corteza motora primaria.",
    functions: ["Ejecución motora con organización somatotópica.", "Origen de una parte del tracto corticoespinal (células de Betz en capa V)."],
    clinical: ["Con el área 6, su lesión produce hemiparesia contralateral y apraxia."],
    facts: [{ k: "Tipo de corteza", v: "primaria (agranular)" }, { k: "Nombre funcional", v: "M1" }, { k: "Células características", v: "células de Betz" }],
    related: ["m1", "cst"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba5": {
    en: "Brodmann area 5",
    short: "Área 5: asociación somatosensitiva en el lóbulo parietal superior anterior.",
    description: "Se sitúa en la parte anterior del lóbulo parietal superior, justo detrás de S1.",
    functions: ["Asociación somatosensitiva.", "Integración propioceptiva para el alcance."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Ubicación", v: "lóbulo parietal superior anterior" }],
    related: ["spl", "parietal"],
    source: "01-anatomia/03-areas-de-brodmann.md"
  },
  "ba6": {
    en: "Brodmann area 6",
    short: "Área 6: corteza premotora lateral y área motora suplementaria/pre-AMS medial.",
    description: "Ocupa la región posterior del lóbulo frontal, con una parte lateral (premotora) y una medial (AMS y pre-AMS). Incluye parte de los campos oculares frontales.",
    functions: ["Planificación motora.", "Secuenciación de movimientos.", "Selección de movimientos guiados sensorialmente (lateral); iniciación y secuencias internas (medial)."],
    clinical: ["Hemiparesia contralateral y apraxia junto con el área 4; la lesión del área 6 medial (AMS) produce acinesia y mano ajena."],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal (agranular)" }, { k: "Subdivisiones", v: "premotora lateral (PMd/PMv) y AMS/pre-AMS medial" }],
    related: ["premotor", "sma", "fef"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba7": {
    en: "Brodmann area 7",
    short: "Área 7: lóbulo parietal superior posterior y precúneo.",
    description: "Comprende la parte posterior del lóbulo parietal superior y el precúneo.",
    functions: ["Integración visuomotora.", "Atención espacial."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Ubicación", v: "lóbulo parietal superior posterior y precúneo" }],
    related: ["spl", "precuneus"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba8": {
    en: "Brodmann area 8",
    short: "Área 8: frontal superior/medio caudal, campos oculares frontales.",
    description: "Se encuentra en la región caudal de los giros frontales superior y medio. Corresponde a los campos oculares frontales.",
    functions: ["Campos oculares frontales: sacadas voluntarias.", "Control atencional.", "Incertidumbre."],
    clinical: ["Su lesión causa desviación oculocefálica hacia el lado de la lesión."],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Nombre funcional", v: "campos oculares frontales (FEF)" }],
    related: ["fef", "frontal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba9": {
    en: "Brodmann area 9",
    short: "Área 9: frontal superior/medio, dorsolateral y medial.",
    description: "Ocupa los giros frontales superior y medio, en su parte dorsolateral y medial. Su porción dorsolateral forma parte del córtex prefrontal dorsolateral.",
    functions: ["Memoria de trabajo.", "Funciones ejecutivas."],
    clinical: ["Con el área 46, su lesión produce síndrome disejecutivo y perseveración."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "CPF dorsolateral (con el área 46)" }],
    related: ["dlpfc", "dmpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba10": {
    en: "Brodmann area 10",
    short: "Área 10: polo frontal (frontopolar).",
    description: "Se localiza en el polo frontal.",
    functions: ["Metacognición.", "Cognición prospectiva.", "Multitarea."],
    clinical: ["Con las áreas 11 y 47, su lesión causa desinhibición y alteración de la toma de decisiones (tarea de Iowa)."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "polo frontal" }],
    related: ["frontopolar", "vmpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba11": {
    en: "Brodmann area 11",
    short: "Área 11: giros orbitarios y giro recto (orbitofrontal medial).",
    description: "Ocupa los giros orbitarios y el giro recto, en la región orbitofrontal medial.",
    functions: ["Valoración de recompensa.", "Toma de decisiones."],
    clinical: ["Con las áreas 47 y 10, su lesión produce desinhibición y alteración de la toma de decisiones (tarea de Iowa)."],
    facts: [{ k: "Tipo de corteza", v: "límbica/paralímbica (orbitofrontal)" }, { k: "Nombre funcional", v: "corteza orbitofrontal" }],
    related: ["ofc", "vmpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba17": {
    en: "Brodmann area 17",
    short: "Área 17: V1, corteza visual primaria (estriada) en el surco calcarino.",
    description: "Se encuentra en los labios del surco calcarino, en la cara medial del lóbulo occipital. Es la corteza estriada, con la estría de Gennari visible a simple vista.",
    functions: ["Retinotopía del hemicampo visual contralateral.", "Columnas de orientación y de dominancia ocular."],
    clinical: ["Su lesión produce hemianopsia homónima contralateral; la lesión bilateral causa ceguera cortical."],
    facts: [{ k: "Tipo de corteza", v: "primaria (granular, koniocorteza)" }, { k: "Nombre funcional", v: "V1" }, { k: "Ubicación", v: "labios del surco calcarino" }],
    related: ["v1", "optic_radiation"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba18": {
    en: "Brodmann area 18",
    short: "Área 18: corteza paraestriada que rodea el área 17 (V2 y parte de V3).",
    description: "Es la corteza paraestriada, que rodea el área 17. Corresponde a V2 y a parte de V3.",
    functions: ["Procesamiento visual secundario.", "Contornos ilusorios y figura-fondo."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Nombre funcional", v: "V2 y parte de V3" }],
    related: ["v2v3", "occipital"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba19": {
    en: "Brodmann area 19",
    short: "Área 19: corteza periestriada de asociación visual (V3, V4, V5/MT aprox.).",
    description: "Es la corteza periestriada, lateral al área 18. Corresponde de forma aproximada a V3, V4 y V5/MT.",
    functions: ["Asociación visual.", "V4: color y forma.", "V5/MT: movimiento."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Correspondencia", v: "V3, V4 y V5/MT (aproximada)" }],
    related: ["visual_assoc", "v4", "v5mt"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba20": {
    en: "Brodmann area 20",
    short: "Área 20: giro temporal inferior, vía visual ventral.",
    description: "Corresponde al giro temporal inferior.",
    functions: ["Reconocimiento visual de objetos (vía ventral)."],
    clinical: ["Con el área 37, su lesión produce prosopagnosia, alexia pura (VWFA izquierda) y agnosia visual."],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Ubicación", v: "giro temporal inferior" }],
    related: ["itg", "fusiform"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba21": {
    en: "Brodmann area 21",
    short: "Área 21: giro temporal medio, procesamiento semántico y léxico.",
    description: "Corresponde al giro temporal medio.",
    functions: ["Procesamiento semántico y léxico.", "Asociación auditiva."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Ubicación", v: "giro temporal medio" }],
    related: ["mtg", "temporal"],
    source: "01-anatomia/03-areas-de-brodmann.md"
  },
  "ba22": {
    en: "Brodmann area 22",
    short: "Área 22: giro temporal superior; su parte posterior es el área de Wernicke.",
    description: "Corresponde al giro temporal superior. Su porción posterior forma parte del área de Wernicke.",
    functions: ["Asociación auditiva.", "Comprensión del habla (porción posterior)."],
    clinical: ["Su lesión posterior izquierda produce afasia de Wernicke."],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal (auditiva)" }, { k: "Nombre funcional", v: "giro temporal superior; Wernicke (posterior)" }],
    related: ["stg", "wernicke"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba23": {
    en: "Brodmann area 23",
    short: "Área 23: cíngulo posterior ventral, red por defecto.",
    description: "Se localiza en la porción ventral del cíngulo posterior.",
    functions: ["Red por defecto.", "Memoria autobiográfica.", "Evaluación."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "corteza cingulada posterior" }],
    related: ["pcc", "limbic"],
    source: "01-anatomia/03-areas-de-brodmann.md"
  },
  "ba24": {
    en: "Brodmann areas 24 and 33",
    short: "Áreas 24 y 33: cíngulo anterior ventral y pregenual adyacente al cuerpo calloso.",
    description: "El área 24 ocupa el cíngulo anterior ventral y el área 33 el cíngulo anterior pregenual, adyacente al cuerpo calloso.",
    functions: ["Motivación.", "Dolor afectivo.", "Monitorización.", "Control autonómico."],
    clinical: [],
    facts: [{ k: "Áreas incluidas", v: "24 y 33" }, { k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "corteza cingulada anterior" }],
    related: ["acc", "limbic"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba25": {
    en: "Brodmann area 25",
    short: "Área 25: región subgenual bajo el rodete del cuerpo calloso.",
    description: "Es el área subgenual, situada bajo el rodete calloso.",
    functions: ["Regulación afectiva.", "Regulación autonómica."],
    clinical: ["Es diana de estimulación cerebral profunda en la depresión resistente."],
    facts: [{ k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "CPF ventromedial / subgenual" }],
    related: ["acc", "vmpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba28": {
    en: "Brodmann areas 28 and 34 (entorhinal cortex)",
    short: "Áreas 28 y 34: corteza entorrinal ventral y dorsal (uncus).",
    description: "El área 28 es la entorrinal ventral, en el giro parahipocampal anterior; el área 34 es la entorrinal dorsal, en el uncus.",
    functions: ["Interfaz entre la neocorteza y el hipocampo.", "Células de rejilla.", "Área 34: olfacción y memoria."],
    clinical: ["Con el área 35, su lesión causa amnesia anterógrada (junto con el hipocampo).", "Es el primer lugar de ovillos en el Alzheimer (estadios de Braak I–II, transentorrinal)."],
    facts: [{ k: "Áreas incluidas", v: "28 y 34" }, { k: "Tipo de corteza", v: "límbica (formación hipocampal/paralímbica)" }, { k: "Nombre funcional", v: "corteza entorrinal" }],
    related: ["entorhinal", "hippocampus", "parahippocampal"],
    source: "01-anatomia/03-areas-de-brodmann.md"
  },
  "ba29": {
    en: "Brodmann areas 29, 30 and 26 (retrosplenial cortex)",
    short: "Áreas 29, 30 y 26: región retrosplenial alrededor del esplenio.",
    description: "El área 29 es retrosplenial granular, el 30 retrosplenial agranular y el 26 ectoesplenial, rodeando el esplenio del cuerpo calloso.",
    functions: ["Memoria espacial.", "Navegación.", "Memoria episódica."],
    clinical: [],
    facts: [{ k: "Áreas incluidas", v: "26, 29 y 30" }, { k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "corteza retrosplenial" }],
    related: ["retrosplenial", "limbic"],
    source: "01-anatomia/03-areas-de-brodmann.md"
  },
  "ba31": {
    en: "Brodmann area 31",
    short: "Área 31: cíngulo posterior dorsal, red por defecto.",
    description: "Se localiza en la porción dorsal del cíngulo posterior.",
    functions: ["Red por defecto.", "Atención interna."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "corteza cingulada posterior" }],
    related: ["pcc", "precuneus"],
    source: "01-anatomia/03-areas-de-brodmann.md"
  },
  "ba32": {
    en: "Brodmann area 32",
    short: "Área 32: cíngulo anterior dorsal (pregenual).",
    description: "Corresponde al cíngulo anterior dorsal, en su porción pregenual.",
    functions: ["Control cognitivo.", "Detección de error y conflicto.", "Regulación emocional."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "corteza cingulada anterior (dorsal)" }],
    related: ["acc", "dmpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba36": {
    en: "Brodmann areas 35 and 36",
    short: "Áreas 35 y 36: corteza perirrinal y ectorrinal/parahipocampal posterior.",
    description: "El área 35 es la perirrinal, en el surco rinal; el área 36 es la ectorrinal o parahipocampal posterior.",
    functions: ["Área 35: memoria de objetos y familiaridad.", "Área 36: memoria contextual y espacial."],
    clinical: ["Con el área 28/34, su lesión causa amnesia anterógrada (junto con el hipocampo)."],
    facts: [{ k: "Áreas incluidas", v: "35 y 36" }, { k: "Tipo de corteza", v: "límbica/paralímbica" }, { k: "Nombre funcional", v: "perirrinal y parahipocampal" }],
    related: ["parahippocampal", "hippocampus"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba37": {
    en: "Brodmann area 37",
    short: "Área 37: giro fusiforme y occipitotemporal; caras y forma de palabras.",
    description: "Ocupa el giro fusiforme y la región occipitotemporal.",
    functions: ["Reconocimiento de caras (FFA).", "Reconocimiento de la forma de palabras (VWFA)."],
    clinical: ["Con el área 20, su lesión produce prosopagnosia, alexia pura (VWFA izquierda) y agnosia visual."],
    facts: [{ k: "Tipo de corteza", v: "asociación unimodal" }, { k: "Nombre funcional", v: "giro fusiforme (FFA, VWFA)" }],
    related: ["fusiform", "itg"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba38": {
    en: "Brodmann area 38",
    short: "Área 38: polo temporal, semántica y procesamiento socioemocional.",
    description: "Corresponde al polo temporal.",
    functions: ["Conocimiento semántico.", "Procesamiento socioemocional."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "heteromodal/paralímbica" }, { k: "Nombre funcional", v: "polo temporal" }],
    related: ["temporal_pole", "temporal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba39": {
    en: "Brodmann area 39",
    short: "Área 39: giro angular del lóbulo parietal inferior.",
    description: "Corresponde al giro angular, en el lóbulo parietal inferior.",
    functions: ["Lectura.", "Cálculo.", "Semántica.", "Red por defecto."],
    clinical: ["Izquierda (con el área 40): síndrome de Gerstmann, alexia con agrafia y apraxia ideomotora.", "Derecha (con el área 40): heminegligencia y anosognosia."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "giro angular" }],
    related: ["angular", "parietal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba40": {
    en: "Brodmann area 40",
    short: "Área 40: giro supramarginal del lóbulo parietal inferior.",
    description: "Corresponde al giro supramarginal, en el lóbulo parietal inferior.",
    functions: ["Fonología.", "Praxias.", "Atención."],
    clinical: ["Izquierda (con el área 39): síndrome de Gerstmann, alexia con agrafia y apraxia ideomotora.", "Derecha (con el área 39): heminegligencia y anosognosia."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "giro supramarginal" }, { k: "Nota", v: "algunos lo incluyen en una Wernicke ampliada" }],
    related: ["smg", "parietal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba41": {
    en: "Brodmann areas 41 and 42 (auditory cortex)",
    short: "Áreas 41 y 42: giro transverso de Heschl; A1 y cinturón auditivo.",
    description: "Ocupan el giro transverso de Heschl: el área 41 en su parte medial y el área 42 en su parte lateral.",
    functions: ["Área 41 (A1): corteza auditiva primaria, con tonotopía.", "Área 42: corteza auditiva secundaria (cinturón)."],
    clinical: [],
    facts: [{ k: "Áreas incluidas", v: "41 y 42" }, { k: "Tipo de corteza", v: "41 primaria; 42 asociación unimodal" }, { k: "Nombre funcional", v: "A1 (41) y cinturón (42)" }],
    related: ["a1", "temporal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba43": {
    en: "Brodmann area 43",
    short: "Área 43: opérculo subcentral, corteza gustativa primaria.",
    description: "Se localiza en el opérculo subcentral, entre el parietal y el frontal.",
    functions: ["Corteza gustativa primaria (junto a la ínsula y el opérculo frontal).", "Somatosensación oral."],
    clinical: [],
    facts: [{ k: "Tipo de corteza", v: "primaria" }, { k: "Nombre funcional", v: "opérculo subcentral / corteza gustativa" }],
    related: ["operculum", "insula_post"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba44": {
    en: "Brodmann area 44",
    short: "Área 44: pars opercularis del giro frontal inferior; Broca posterior.",
    description: "Corresponde a la pars opercularis del giro frontal inferior. Es la parte posterior del área de Broca.",
    functions: ["Fonología.", "Articulación.", "Sintaxis."],
    clinical: ["Su lesión izquierda (con el área 45) produce afasia de Broca, con extensión a sustancia blanca e ínsula."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "Broca (posterior)" }, { k: "Lateralización", v: "predominio izquierdo" }],
    related: ["broca", "vlpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba45": {
    en: "Brodmann area 45",
    short: "Área 45: pars triangularis del giro frontal inferior; Broca anterior.",
    description: "Corresponde a la pars triangularis del giro frontal inferior. Es la parte anterior del área de Broca.",
    functions: ["Semántica.", "Selección léxica."],
    clinical: ["Su lesión izquierda (con el área 44) produce afasia de Broca, con extensión a sustancia blanca e ínsula."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "Broca (anterior)" }, { k: "Lateralización", v: "predominio izquierdo" }],
    related: ["broca", "vlpfc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba46": {
    en: "Brodmann area 46",
    short: "Área 46: giro frontal medio dorsolateral.",
    description: "Corresponde al giro frontal medio, en la región dorsolateral del córtex prefrontal.",
    functions: ["Memoria de trabajo.", "Control atencional."],
    clinical: ["Con el área 9, su lesión produce síndrome disejecutivo y perseveración."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal" }, { k: "Nombre funcional", v: "CPF dorsolateral (con el área 9)" }],
    related: ["dlpfc", "frontal"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba47": {
    en: "Brodmann area 47",
    short: "Área 47: pars orbitalis del giro frontal inferior (a menudo 47/12).",
    description: "Corresponde a la pars orbitalis del giro frontal inferior, a menudo designada 47/12.",
    functions: ["Procesamiento semántico.", "Control inhibitorio."],
    clinical: ["Con las áreas 11 y 10, su lesión produce desinhibición y alteración de la toma de decisiones (tarea de Iowa)."],
    facts: [{ k: "Tipo de corteza", v: "heteromodal/paralímbica (orbitofrontal)" }, { k: "Nombre funcional", v: "CPF ventrolateral (pars orbitalis)" }],
    related: ["vlpfc", "ofc"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "ba_insula": {
    en: "Insula (Brodmann areas 13-16 and 52)",
    short: "Ínsula: áreas 13–16 descritas en otros primates y área 52 parainsular.",
    description: "Las áreas 13 a 16 fueron descritas por Brodmann en primates no humanos para la ínsula, y atlas posteriores usan la 13 para la OFC posterior o ínsula agranular. El área 52 es parainsular y ocupa la unión temporal–ínsula.",
    functions: ["Área 52: transición insular/auditiva.", "Ínsula posterior: interocepción primaria y gusto.", "Ínsula anterior: saliencia, conciencia interoceptiva y control autonómico."],
    clinical: [],
    facts: [{ k: "Áreas incluidas", v: "13–16 (otros primates) y 52 (parainsular)" }, { k: "Tipo de corteza", v: "paralímbica" }, { k: "Citoarquitectura", v: "agranular anteroventral a granular posterior" }],
    related: ["insula", "insula_ant", "insula_post"],
    source: "01-anatomia/03-areas-de-brodmann.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },

  "networks": {
    en: "Intrinsic brain networks",
    short: "Redes intrínsecas: regiones cuya señal BOLD en reposo co-fluctúa; parcelaciones de Yeo 7/17 y gradientes.",
    description: "La conectividad funcional intrínseca es la correlación temporal de las fluctuaciones lentas (menores de ~0,1 Hz) de la señal BOLD entre regiones durante el reposo. Las regiones que co-fluctúan forman redes intrínsecas, identificadas con semillas, ICA, agrupamiento (Yeo 2011) o detección de comunidades (Power 2011). Yeo 2011 las dividió en 7 o 17 redes a partir de 1000 sujetos, y Margulies 2016 describió un gradiente principal que va de las cortezas sensoriales y motoras primarias a la red por defecto.",
    functions: ["Describen la organización funcional a gran escala que atraviesa varios lóbulos.", "Yeo 17 subdivide las redes de Yeo 7 (p. ej. tres subredes de control frontoparietal A/B/C).", "Gradiente principal G1: eje unimodal–transmodal, con la DMN en el extremo más alejado de la entrada sensorial.", "Gradiente secundario G2: visual frente a somatomotor/auditivo."],
    connections: ["Orden de las redes de Yeo a lo largo de G1: somatomotora/visual, atención dorsal/ventral, límbica/control frontoparietal y default.", "G1 se alinea con la mielinización T1w/T2w, la expresión génica y la expansión cortical evolutiva (eje sensorimotor–asociativo).", "Modelo de triple red (Menon): la saliencia conmuta entre DMN y control frontoparietal."],
    clinical: ["La conectividad funcional no implica conexión anatómica directa y es sensible a movimiento, respiración y preprocesado.", "El mapeo individual de precisión muestra que la topografía de redes es idiosincrática."],
    facts: [{ k: "Yeo 2011", v: "7 y 17 redes, 1000 sujetos" }, { k: "Power 2011", v: "264 nodos" }, { k: "Gradiente principal", v: "Margulies 2016 (humano y macaco)" }, { k: "Frecuencia", v: "menor de ~0,1 Hz" }],
    related: ["cortex", "net_default", "net_salience", "net_frontoparietal", "net_visual", "net_somatomotor"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md; 04-funcional/01-parcelaciones-y-atlas.md"
  },
  "net_default": {
    en: "Default mode network (DMN)",
    short: "Red por defecto: corteza prefrontal medial, cíngulo posterior/precúneo, giro angular, temporal lateral e hipocampo.",
    description: "Es la red cuyos nodos son la corteza prefrontal medial, el cíngulo posterior y el precúneo, el lóbulo parietal inferior (giro angular), el temporal lateral y la formación hipocampal. Raichle (2001) propuso un estado basal organizado que se suspende durante conductas dirigidas a metas. Se desactiva en tareas externas exigentes y ocupa el extremo del gradiente principal.",
    functions: ["Pensamiento autorreferencial.", "Memoria autobiográfica.", "Simulación prospectiva.", "Cognición social (mentalización).", "Divagación mental."],
    connections: ["Corteza prefrontal medial.", "Cíngulo posterior y precúneo.", "Lóbulo parietal inferior (giro angular).", "Temporal lateral y formación hipocampal."],
    clinical: ["El depósito de amiloide en el Alzheimer coincide con nodos de la DMN.", "Alteraciones en depresión y esquizofrenia."],
    facts: [{ k: "Equivalente Yeo 7", v: "Default" }, { k: "Posición en G1", v: "extremo transmodal" }, { k: "Dinámica", v: "anticorrelación con DAN y control" }],
    related: ["vmpfc", "dmpfc", "pcc", "precuneus", "angular", "hippocampus"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_salience": {
    en: "Salience / cingulo-opercular network",
    short: "Red de saliencia: ínsula anterior, cíngulo anterior dorsal y opérculo frontal.",
    description: "Seeley (2007) la disoció de la red de control ejecutivo. Sus nodos son la ínsula anterior (frontoinsular), el cíngulo anterior dorsal y el opérculo frontal, además de la amígdala y el estriado ventral. Detecta estímulos relevantes y conmuta entre la DMN y el control ejecutivo.",
    functions: ["Detección de estímulos relevantes, internos y externos.", "Interocepción.", "Conmutación entre DMN y control ejecutivo."],
    connections: ["Ínsula anterior (frontoinsular).", "Cíngulo anterior dorsal.", "Opérculo frontal.", "Amígdala y estriado ventral."],
    clinical: ["Demencia frontotemporal variante conductual (Seeley)."],
    facts: [{ k: "Equivalente Yeo 7", v: "Ventral Attention (en Yeo 7 incluye saliencia)" }, { k: "Otro nombre", v: "cíngulo-opercular" }, { k: "Seeley 2007", v: "la ansiedad previa al escáner covariaba con su conectividad" }],
    related: ["insula_ant", "acc", "operculum", "amygdala", "accumbens"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_frontoparietal": {
    en: "Frontoparietal control network",
    short: "Red de control frontoparietal: CPF dorsolateral, parietal posterior lateral y cíngulo medio.",
    description: "Sus nodos son la corteza prefrontal dorsolateral, el parietal posterior lateral (IPS/IPL) y el cíngulo medio. Actúa como hub flexible que cambia su patrón de conectividad según la tarea.",
    functions: ["Memoria de trabajo.", "Control flexible.", "Mantenimiento de reglas."],
    connections: ["Corteza prefrontal dorsolateral.", "Parietal posterior lateral (IPS/IPL).", "Cíngulo medio."],
    clinical: ["Disfunción ejecutiva transdiagnóstica."],
    facts: [{ k: "Equivalente Yeo 7", v: "Frontoparietal (Control)" }, { k: "Yeo 17", v: "subredes de control A/B/C" }, { k: "Dinámica", v: "hub adaptable según la tarea" }],
    related: ["dlpfc", "spl", "smg", "acc"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_dorsal_attention": {
    en: "Dorsal attention network (DAN)",
    short: "Atención dorsal: surco intraparietal/lóbulo parietal superior, campos oculares frontales y MT+.",
    description: "Corbetta y Shulman (2002) la describieron como el sistema de atención dirigido a metas (top-down). Sus nodos son el surco intraparietal y el lóbulo parietal superior, los campos oculares frontales y MT+.",
    functions: ["Orientación voluntaria (top-down) de la atención espacial.", "Mapas de prioridad."],
    connections: ["Surco intraparietal y lóbulo parietal superior.", "Campos oculares frontales (FEF).", "MT+."],
    clinical: ["Contribuye a la heminegligencia, junto con la red ventral."],
    facts: [{ k: "Equivalente Yeo 7", v: "Dorsal Attention" }, { k: "Dinámica", v: "la DMN tiende a desactivarse cuando aumenta la DAN" }],
    related: ["spl", "fef", "v5mt"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_ventral_attention": {
    en: "Ventral attention network (VAN)",
    short: "Atención ventral: unión temporoparietal y corteza frontal ventral, lateralizada a la derecha.",
    description: "Es el sistema de atención dirigido por el estímulo (Corbetta y Shulman, 2002), que actúa como interruptor de circuito del sistema dorsal. Sus nodos son la unión temporoparietal (TPJ) y la corteza frontal ventral, con lateralización derecha.",
    functions: ["Reorientación ante estímulos inesperados relevantes (circuit breaker)."],
    connections: ["Unión temporoparietal (TPJ).", "Corteza frontal ventral."],
    clinical: ["Las lesiones de la TPJ derecha producen negligencia espacial."],
    facts: [{ k: "Equivalente Yeo 7", v: "Ventral Attention" }, { k: "Lateralización", v: "derecha" }, { k: "Nota", v: "en Gordon 2016 y Power 2011 aparece separada de la saliencia" }],
    related: ["vlpfc", "parietal", "temporal"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md; 01-anatomia/02-corteza-cerebral-lobulos.md"
  },
  "net_somatomotor": {
    en: "Somatomotor network",
    short: "Red somatomotora: giros precentral y poscentral, área motora suplementaria y corteza auditiva.",
    description: "Sus nodos son los giros precentral y poscentral, el área motora suplementaria y, en parte, la corteza auditiva. Es una red local en las cortezas sensoriomotoras y se sitúa en el extremo primario del gradiente principal.",
    functions: ["Ejecución motora.", "Procesamiento somatosensorial."],
    connections: ["Giros precentral y poscentral.", "Área motora suplementaria.", "Corteza auditiva (en Yeo 7 se agrupa aquí en parte)."],
    clinical: [],
    facts: [{ k: "Equivalente Yeo 7", v: "Somatomotor" }, { k: "Yeo 17", v: "somatomotora A/B" }, { k: "Posición en G1", v: "extremo sensorial/motor" }],
    related: ["m1", "s1", "sma", "a1"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_visual": {
    en: "Visual network",
    short: "Red visual: corteza occipital, de V1 a las áreas extrastriadas.",
    description: "Comprende la corteza occipital, de V1 a las áreas extrastriadas. Es una red local y, con la somatomotora, ocupa el extremo sensorial del gradiente principal.",
    functions: ["Procesamiento visual."],
    connections: ["Corteza occipital (V1 y áreas extrastriadas)."],
    clinical: [],
    facts: [{ k: "Equivalente Yeo 7", v: "Visual" }, { k: "Yeo 17", v: "visual central y periférica" }, { k: "Posición en G1", v: "extremo sensorial" }],
    related: ["v1", "v2v3", "occipital"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_limbic": {
    en: "Limbic network",
    short: "Red límbica: corteza orbitofrontal y polo temporal.",
    description: "Sus nodos son la corteza orbitofrontal y el polo temporal. En rs-fMRI estas regiones tienen baja relación señal-ruido por artefactos de susceptibilidad, lo que limita su caracterización.",
    functions: ["Valor.", "Emoción."],
    connections: ["Corteza orbitofrontal.", "Polo temporal."],
    clinical: [],
    facts: [{ k: "Equivalente Yeo 7", v: "Limbic" }, { k: "Limitación", v: "baja SNR por artefactos de susceptibilidad" }, { k: "Posición en G1", v: "intermedia (límbica/control frontoparietal)" }],
    related: ["ofc", "temporal_pole"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  },
  "net_language": {
    en: "Language network",
    short: "Red del lenguaje: giro frontal inferior izquierdo y temporal superior/medio posterior izquierdo.",
    description: "Sus nodos son el giro frontal inferior izquierdo y el temporal superior y medio posterior izquierdo. Está lateralizada a la izquierda y se define bien con mapeo individual (localizadores de Fedorenko y otros). No está separada en Yeo 7, donde se reparte entre control y default.",
    functions: ["Comprensión lingüística.", "Producción lingüística."],
    connections: ["Giro frontal inferior izquierdo.", "Temporal superior y medio posterior izquierdo."],
    clinical: ["Afasias."],
    facts: [{ k: "Equivalente Yeo 7", v: "no separada (se reparte entre control y default)" }, { k: "Lateralización", v: "izquierda" }, { k: "Mapeo", v: "individual (localizadores de Fedorenko)" }],
    related: ["broca", "stg", "mtg", "wernicke"],
    source: "04-funcional/02-redes-cerebrales-intrinsecas.md"
  }
});
