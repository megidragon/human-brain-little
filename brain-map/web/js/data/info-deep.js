window.BRAIN_INFO = window.BRAIN_INFO || {};
Object.assign(window.BRAIN_INFO, {
  "basal_ganglia": {
    en: "Basal ganglia",
    short: "Núcleos subcorticales (estriado, pálido, subtalámico, sustancia negra) que seleccionan y suprimen acciones mediante bucles con la corteza y el tálamo.",
    description: "Los ganglios basales comprenden el estriado (caudado, putamen y estriado ventral con accumbens), el globo pálido (externo e interno), el núcleo subtalámico y la sustancia negra. El estriado es la principal entrada y el pálido interno, junto con la pars reticulata de la sustancia negra, la principal salida hacia el tálamo. Forman bucles córtico-estriado-tálamo-corticales y su disfunción produce trastornos del movimiento como el Parkinson y el Huntington.",
    functions: [
      "Selección y inhibición de acciones y movimientos competidores",
      "Aprendizaje por refuerzo y formación de hábitos",
      "Control motor, oculomotor, ejecutivo, de conducta social y de motivación mediante circuitos paralelos",
      "Vía hiperdirecta: freno global rápido a través del núcleo subtalámico"
    ],
    connections: [
      "Vía directa: corteza → neuronas espinosas medianas D1 → GPi/SNr → tálamo; desinhibe el tálamo y facilita el movimiento seleccionado.",
      "Vía indirecta: corteza → neuronas D2 → GPe → núcleo subtalámico → GPi/SNr → tálamo; aumenta la inhibición talámica y suprime movimientos competidores.",
      "Vía hiperdirecta: corteza (motora, AMS, CPF inferior) → núcleo subtalámico → GPi/SNr; excitación rápida y amplia de la salida.",
      "Circuitos paralelos de Alexander, DeLong y Strick: motor (putamen), oculomotor, prefrontal dorsolateral, orbitofrontal lateral y límbico (estriado ventral); todos vuelven a la corteza vía VA/VL o MD."
    ],
    clinical: [
      "Parkinson: degeneración de la sustancia negra compacta; menos dopamina, hiperactividad de la salida GPi/SNr e hipocinesia.",
      "Huntington: pérdida de neuronas espinosas medianas del caudado y putamen, primero las de la vía indirecta; corea.",
      "Hemibalismo por lesión del núcleo subtalámico.",
      "La estimulación cerebral profunda del núcleo subtalámico o del GPi es un tratamiento establecido."
    ],
    facts: [
      { k: "Entrada principal", v: "Estriado (cerca del 95 % son neuronas espinosas medianas GABAérgicas)" },
      { k: "Salida principal", v: "GPi y sustancia negra pars reticulata (GABA)" },
      { k: "Único núcleo excitador", v: "Núcleo subtalámico (glutamato)" },
      { k: "Modelos", v: "Tasa (Albin, Young y Penney 1989; DeLong 1990); centro-periferia de Nambu" },
      { k: "Limitaciones del modelo clásico", v: "Colaterales de neuronas D1 al GPe, células arkypallidales, coactivación de ambas vías y oscilaciones beta en Parkinson" }
    ],
    related: ["caudate", "putamen", "globus_pallidus", "subthalamic", "substantia_nigra", "th_vavl"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "caudate": {
    en: "Caudate nucleus",
    short: "Parte del estriado dorsal con cabeza, cuerpo y cola; participa en funciones ejecutivas, sacadas y conducta social, y degenera en la enfermedad de Huntington.",
    description: "El núcleo caudado es, junto con el putamen, el estriado dorsal y una de las principales entradas de los ganglios basales. Tiene cabeza, cuerpo y cola, y recibe proyecciones de la corteza asociativa y oculomotora. Sus neuronas espinosas medianas GABAérgicas se organizan en estriosomas y matriz.",
    functions: [
      "Entrada de los circuitos prefrontal dorsolateral y orbitofrontal lateral",
      "Control de movimientos oculares sacádicos (circuito oculomotor, cuerpo del caudado)",
      "Funciones ejecutivas y conducta social con inhibición",
      "Aprendizaje por refuerzo y selección de acciones"
    ],
    connections: [
      "Aferencias glutamatérgicas de la corteza (FEF, CPF dorsolateral, parietal posterior, COF) y dopaminérgicas de la sustancia negra compacta.",
      "Eferencias hacia GPe y GPi/SNr, y desde allí a VA y MD del tálamo y de vuelta a la corteza.",
      "Cabeza dorsolateral: circuito prefrontal dorsolateral; caudado ventromedial: circuito orbitofrontal lateral."
    ],
    clinical: [
      "Huntington: atrofia caudada visible en neuroimagen por pérdida de neuronas espinosas medianas; corea y alteración cognitiva y psiquiátrica.",
      "Expansión de CAG en el gen HTT, con penetrancia completa a partir de 40 repeticiones.",
      "Irrigación por la arteria recurrente de Heubner (ACA) para la cabeza y por la coroidea anterior para la cola; su infarto afecta funciones ejecutivas y conducta."
    ],
    facts: [
      { k: "Subdivisiones", v: "Cabeza, cuerpo y cola" },
      { k: "Neuronas principales", v: "Neuronas espinosas medianas GABAérgicas (cerca del 95 % del estriado)" },
      { k: "Irrigación", v: "Recurrente de Heubner (cabeza); coroidea anterior (cola)" },
      { k: "Término clásico", v: "Cuerpo estriado = caudado + núcleo lentiforme" }
    ],
    related: ["putamen", "basal_ganglia", "dlpfc", "fef", "th_md", "substantia_nigra"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "putamen": {
    en: "Putamen",
    short: "Parte lateral del estriado dorsal; entrada del circuito motor de los ganglios basales desde M1, AMS, premotora y S1.",
    description: "El putamen forma con el globo pálido el núcleo lentiforme y, con el caudado, el estriado dorsal. Es la principal entrada del circuito motor cortico-ganglio basal-tálamo-cortical y recibe dopamina de la sustancia negra compacta.",
    functions: [
      "Entrada del circuito motor (movimiento)",
      "Selección y ejecución de programas motores",
      "Aprendizaje de habilidades y hábitos (memoria procedimental, junto con el cerebelo)"
    ],
    connections: [
      "Aferencias de M1, AMS, premotora y S1, además de dopamina nigroestriatal.",
      "Eferencias por las vías directa e indirecta hacia GPi/SNr y GPe.",
      "Circuito motor de retorno: GPi → VL (VLo) y VA del tálamo → corteza motora."
    ],
    clinical: [
      "Parkinson: la pérdida de dopamina nigroestriatal reduce el aporte al putamen y produce bradicinesia, rigidez y temblor de reposo.",
      "Huntington: afectación temprana del putamen y el caudado.",
      "Las ramas lenticuloestriadas de la ACM lo irrigan; su oclusión produce infartos lacunares con hemiparesia motora pura."
    ],
    facts: [
      { k: "Circuito", v: "Motor (M1, AMS, premotora, S1 → putamen → GPi → VL/VA)" },
      { k: "Neurotransmisor", v: "GABA (neuronas espinosas medianas)" },
      { k: "Irrigación", v: "Arterias lenticuloestriadas de la ACM" },
      { k: "Término clásico", v: "Lentiforme = putamen + globo pálido" }
    ],
    related: ["caudate", "globus_pallidus", "m1", "sma", "substantia_nigra", "art_mca"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 01-anatomia/01-organizacion-general.md"
  },

  "globus_pallidus": {
    en: "Globus pallidus",
    short: "Núcleo del lentiforme con segmentos externo (GPe) e interno (GPi); el GPi es la principal salida GABAérgica de los ganglios basales.",
    description: "El globo pálido se divide en un segmento externo (GPe) y otro interno (GPi), y existe además un pálido ventral. Junto con el putamen forma el núcleo lentiforme. El GPi, con la pars reticulata de la sustancia negra, constituye la principal salida de los ganglios basales hacia el tálamo.",
    functions: [
      "GPi: salida inhibitoria tónica hacia el tálamo VA/VL",
      "GPe: relevo de la vía indirecta, que inhibe el núcleo subtalámico",
      "Modulación del movimiento seleccionado frente a los competidores"
    ],
    connections: [
      "Recibe GABA del estriado (D1 hacia GPi, D2 hacia GPe) y glutamato del núcleo subtalámico.",
      "GPi proyecta a VA y VL del tálamo, que a su vez excita premotora, AMS, CPF y M1.",
      "El pálido ventral recibe proyecciones del estriado ventral y alcanza MD."
    ],
    clinical: [
      "Parkinson: hiperactividad de la salida GPi/SNr e hipocinesia.",
      "La estimulación cerebral profunda del GPi es tratamiento establecido.",
      "Lesiones lenticulares en infartos de ramas lenticuloestriadas de la ACM."
    ],
    facts: [
      { k: "Segmentos", v: "Externo (GPe), interno (GPi) y pálido ventral" },
      { k: "Neurotransmisor", v: "GABA" },
      { k: "Diana de ECP", v: "GPi (tratamiento establecido)" },
      { k: "Irrigación", v: "Lenticuloestriadas (ACM)" }
    ],
    related: ["gpe", "gpi", "putamen", "subthalamic", "basal_ganglia", "th_vavl"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "gpe": {
    en: "Globus pallidus externus",
    short: "Segmento externo del pálido: relevo de la vía indirecta que recibe del estriado D2 y modula al núcleo subtalámico con GABA.",
    description: "El globo pálido externo es el segmento lateral del pálido. Recibe proyecciones GABAérgicas de las neuronas espinosas medianas D2 (encefalina) y proyecta al núcleo subtalámico. También recibe excitación recíproca del núcleo subtalámico.",
    functions: [
      "Relevo de la vía indirecta",
      "Inhibición del núcleo subtalámico",
      "Regulación recíproca con el subtalámico (circuito de oscilaciones)",
      "Retroalimentación al estriado a través de poblaciones arkypallidales"
    ],
    connections: [
      "Aferencia GABAérgica del estriado D2 y glutamatérgica del subtalámico.",
      "Eferencia GABAérgica al núcleo subtalámico.",
      "Poblaciones arkypallidales proyectan de vuelta al estriado, algo que el modelo clásico no recoge."
    ],
    clinical: [
      "En el modelo clásico, la pérdida de dopamina aumenta la inhibición del GPe, desinhibe al subtalámico y eleva la salida GPi/SNr (Parkinson).",
      "Oscilaciones beta patológicas en la red subtalámico-pálida en Parkinson.",
      "Lesiones del circuito subtalámico se asocian con hemibalismo."
    ],
    facts: [
      { k: "Neurotransmisor", v: "GABA" },
      { k: "Vía", v: "Indirecta (estriado D2 → GPe → núcleo subtalámico → GPi/SNr)" },
      { k: "Peptido de la vía", v: "Encefalina en las neuronas D2" }
    ],
    related: ["gpi", "subthalamic", "putamen", "caudate", "basal_ganglia"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "gpi": {
    en: "Globus pallidus internus",
    short: "Segmento interno del pálido: principal núcleo de salida GABAérgico de los ganglios basales hacia el tálamo VA/VL; diana de estimulación cerebral profunda.",
    description: "El globo pálido interno es, junto con la pars reticulata de la sustancia negra, la principal salida de los ganglios basales. Mantiene una inhibición tónica sobre el tálamo VA/VL; las vías directa e indirecta modulan esa inhibición.",
    functions: [
      "Inhibición tónica del tálamo VA/VL",
      "Liberación del movimiento seleccionado (vía directa) o supresión de los competidores (indirecta)",
      "Receptor de la señal rápida de freno de la vía hiperdirecta"
    ],
    connections: [
      "Aferencias del estriado D1 (sustancia P, dinorfina) y del núcleo subtalámico (glutamato).",
      "Eferencias a VA y VL (VLa) del tálamo, y desde allí a premotora, AMS, CPF y M1.",
      "Recibe también la proyección hiperdirecta cortico-subtalámica de motora, AMS y CPF inferior."
    ],
    clinical: [
      "Parkinson: hiperactividad de la salida GPi/SNr; hipocinesia.",
      "La estimulación cerebral profunda del GPi es tratamiento establecido.",
      "Su hipoactividad relativa se asocia con hipercinesias (modelo de tasa)."
    ],
    facts: [
      { k: "Neurotransmisor", v: "GABA (inhibitorio)" },
      { k: "Diana de ECP", v: "GPi (tratamiento establecido)" },
      { k: "Proyección talámica", v: "VA y VL (VLa)" },
      { k: "Irrigación", v: "Lenticuloestriadas (ACM); ramas de la ACI" }
    ],
    related: ["gpe", "subthalamic", "th_vavl", "globus_pallidus", "substantia_nigra", "basal_ganglia"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "accumbens": {
    en: "Nucleus accumbens",
    short: "Estriado ventral que recibe dopamina del VTA; núcleo clave de la motivación y la recompensa en el circuito límbico de los ganglios basales.",
    description: "El núcleo accumbens forma el estriado ventral junto con el tubérculo olfatorio. Está formado sobre todo por neuronas espinosas medianas GABAérgicas y recibe dopamina del área tegmental ventral. Es la entrada del circuito límbico o del cíngulo anterior.",
    functions: [
      "Motivación y recompensa",
      "Procesamiento del error de predicción de recompensa (con las neuronas dopaminérgicas del VTA)",
      "Puente entre sistemas límbicos y motores"
    ],
    connections: [
      "Aferencias de cíngulo anterior y COF medial, además de dopamina del VTA.",
      "Eferencias al pálido ventral y, desde allí, al tálamo MD y la corteza.",
      "Circuito límbico: estriado ventral → pálido ventral → MD → cíngulo anterior y COF medial."
    ],
    clinical: [
      "Circuito alterado en trastornos de motivación y recompensa (apatía, adicciones), con mayor detalle en otros apartados.",
      "El circuito límbico se ve afectado en lesiones de cíngulo anterior con abulia y apatía."
    ],
    facts: [
      { k: "Neurotransmisor", v: "GABA (neuronas espinosas medianas)" },
      { k: "Dopamina", v: "Proviene del VTA" },
      { k: "Circuito", v: "Límbico / cíngulo anterior (motivación, recompensa)" },
      { k: "Parte de", v: "Estriado ventral y prosencéfalo basal" }
    ],
    related: ["vta", "sys_dopamine", "acc", "ofc", "th_md", "basal_ganglia"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "subthalamic": {
    en: "Subthalamic nucleus",
    short: "Único núcleo glutamatérgico del circuito de los ganglios basales; relevo de la vía indirecta y diana de la vía hiperdirecta y de la estimulación profunda.",
    description: "El núcleo subtalámico es de origen diencefálico y el único núcleo excitador (glutamatérgico) del circuito de los ganglios basales. Recibe la vía hiperdirecta desde la corteza y la proyección inhibitoria del GPe, y excita GPi/SNr y GPe.",
    functions: [
      "Freno global rápido (vía hiperdirecta, modelo centro-periferia de Nambu)",
      "Relevo de la vía indirecta",
      "Excitación de la salida GPi/SNr"
    ],
    connections: [
      "Aferencia hiperdirecta glutamatérgica desde corteza motora, AMS y CPF inferior.",
      "Aferencia GABAérgica del GPe.",
      "Eferencias glutamatérgicas a GPi/SNr y a GPe."
    ],
    clinical: [
      "Hemibalismo por lesión del núcleo subtalámico (hipercinesia).",
      "La estimulación cerebral profunda del núcleo subtalámico es tratamiento establecido para el Parkinson.",
      "Oscilaciones beta patológicas en Parkinson."
    ],
    facts: [
      { k: "Neurotransmisor", v: "Glutamato (único núcleo excitador del circuito)" },
      { k: "Origen", v: "Diencefálico" },
      { k: "Diana de ECP", v: "Núcleo subtalámico (tratamiento establecido)" }
    ],
    related: ["gpe", "gpi", "basal_ganglia", "substantia_nigra", "m1", "sma"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "substantia_nigra": {
    en: "Substantia nigra",
    short: "Núcleo mesencefálico con pars compacta dopaminérgica y pars reticulata GABAérgica de salida; su degeneración causa el Parkinson.",
    description: "La sustancia negra está en el mesencéfalo y tiene dos partes: la pars compacta (SNc), dopaminérgica, y la pars reticulata (SNr), GABAérgica y de salida de los ganglios basales. La SNc proyecta dopamina al estriado y modula las vías directa e indirecta.",
    functions: [
      "SNc: dopamina nigroestriatal que excita la vía directa (D1) e inhibe la indirecta (D2); ambos efectos favorecen el movimiento",
      "SNr: salida GABAérgica hacia el tálamo, junto con el GPi",
      "Espirales estriado-nigro-estriatales entre circuitos límbicos, asociativos y motores"
    ],
    connections: [
      "SNc → estriado (dopamina).",
      "SNr recibe del estriado D1 y del subtalámico; proyecta a VA/VL del tálamo.",
      "Espirales que conectan circuitos límbicos con asociativos y motores."
    ],
    clinical: [
      "Parkinson: pérdida de neuronas dopaminérgicas de la SNc con cuerpos y neuritas de Lewy (alfa-sinucleína); bradicinesia, rigidez y temblor de reposo.",
      "En los estadios de Braak de alfa-sinucleína, aparece en el estadio 3 (mesencéfalo).",
      "Síntomas premotores: hiposmia, estreñimiento, trastorno de conducta del sueño REM y depresión."
    ],
    facts: [
      { k: "Pars compacta", v: "Dopaminérgica (SNc)" },
      { k: "Pars reticulata", v: "GABAérgica de salida (SNr)" },
      { k: "Patología en Parkinson", v: "Cuerpos de Lewy (alfa-sinucleína)" },
      { k: "Estadio de Braak", v: "3 (alfa-sinucleína)" }
    ],
    related: ["sys_dopamine", "basal_ganglia", "midbrain", "putamen", "caudate", "gpi"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "claustrum": {
    en: "Claustrum",
    short: "Lámina fina de sustancia gris entre cápsula externa y extrema con conexiones recíprocas con casi toda la corteza; su función es aún especulativa.",
    description: "El claustro es una lámina delgada e irregular de sustancia gris entre la cápsula externa (junto al putamen) y la cápsula extrema (junto a la ínsula). Presenta conexiones recíprocas con prácticamente toda la corteza y con estructuras subcorticales, con una densidad de conexión muy alta por volumen.",
    functions: [
      "Integración de información perceptiva, cognitiva y motora (hipótesis de Crick y Koch 2005, especulativa)",
      "En roedores: atención y control de la actividad cortical",
      "Saliencia y ondas lentas del sueño (propuesto)"
    ],
    connections: [
      "Conexiones recíprocas con casi toda la corteza.",
      "Conexiones con estructuras subcorticales.",
      "Las cápsulas externa y extrema contienen fibras del IFOF, del fascículo uncinado y claustrocorticales."
    ],
    clinical: [
      "Las cápsulas externa y extrema que lo rodean transportan IFOF y fascículo uncinado, vinculados a la lesión de lenguaje y a la demencia frontotemporal.",
      "No hay un síndrome clínico bien establecido; su función se mantiene como hipótesis."
    ],
    facts: [
      { k: "Localización", v: "Entre cápsula externa y cápsula extrema" },
      { k: "Hipótesis de Crick y Koch (2005)", v: "Director de orquesta de la percepción consciente; hipótesis especulativa" },
      { k: "Conectividad", v: "Recíproca con casi toda la corteza" }
    ],
    related: ["insula", "putamen", "ifof", "uncinate", "cortex"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 01-anatomia/06-sustancia-blanca-tractos.md"
  },

  "basal_forebrain": {
    en: "Basal nucleus of Meynert (basal forebrain)",
    short: "Núcleo colinérgico (Ch4) bajo el estriado que proyecta a toda la neocortex y a la amígdala; degenera pronto en el Alzheimer.",
    description: "El núcleo basal de Meynert (Ch4) forma parte del prosencéfalo basal, ventral y medial al estriado por debajo de la comisura anterior. Es la principal fuente de acetilcolina cortical. Su degeneración temprana en la enfermedad de Alzheimer y en la demencia con cuerpos de Lewy es la base de los inhibidores de colinesterasa.",
    functions: [
      "Atención y plasticidad cortical mediante acetilcolina",
      "Activación cortical (sistema activador ascendente del sueño y la vigilia)",
      "Modulación de la amígdala"
    ],
    connections: [
      "Proyecta a toda la neocorteza y a la amígdala.",
      "Nomenclatura de Mesulam: Ch4 (Meynert), Ch1-Ch3 (septo y banda diagonal), Ch5-Ch6 en el tronco (pedunculopontino y laterodorsal tegmental).",
      "Integra el sistema activador ascendente colinérgico junto con grupos del tronco."
    ],
    clinical: [
      "Alzheimer: degeneración temprana del núcleo basal de Meynert; base de los inhibidores de colinesterasa.",
      "Demencia con cuerpos de Lewy.",
      "En Parkinson aparece afectado en el estadio 4 de Braak (prosencéfalo basal)."
    ],
    facts: [
      { k: "Neurotransmisor", v: "Acetilcolina" },
      { k: "Nomenclatura de Mesulam", v: "Ch4" },
      { k: "Diana", v: "Toda la neocorteza y la amígdala" },
      { k: "Clínica", v: "Degeneración temprana en Alzheimer; base de los inhibidores de colinesterasa" }
    ],
    related: ["sys_acetylcholine", "septum", "amygdala", "cortex", "ppn", "accumbens"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "septum": {
    en: "Septal nuclei and diagonal band",
    short: "Septum medial (Ch1) y banda diagonal de Broca (Ch2-Ch3): colinérgicos y GABAérgicos que proyectan al hipocampo vía fórnix y generan el ritmo theta.",
    description: "Los núcleos septales y la banda diagonal de Broca forman parte del prosencéfalo basal. El septum medial (Ch1) y la rama vertical de la banda diagonal (Ch2) proyectan al hipocampo por el fórnix; la rama horizontal (Ch3) proyecta al bulbo olfatorio. Usan acetilcolina y GABA.",
    functions: [
      "Generación del ritmo theta hipocampal",
      "Modulación colinérgica del hipocampo",
      "Participación en circuitos límbicos de motivación y recompensa"
    ],
    connections: [
      "Eferencia al hipocampo por el fórnix precomisural.",
      "Ch3 (banda diagonal horizontal) proyecta al bulbo olfatorio.",
      "Relacionado con la sustancia innominada y el pálido ventral (GABA, ACh)."
    ],
    clinical: [
      "No se detalla en los markdowns una enfermedad específica; el sistema colinérgico basal se afecta en Alzheimer.",
      "Las lesiones del fórnix que lo conecta con el hipocampo causan amnesia."
    ],
    facts: [
      { k: "Neurotransmisores", v: "Acetilcolina y GABA" },
      { k: "Nomenclatura de Mesulam", v: "Ch1 (septum medial), Ch2 (banda vertical), Ch3 (banda horizontal)" },
      { k: "Vía", v: "Fórnix (precomisural)" }
    ],
    related: ["basal_forebrain", "hippocampus", "fornix", "sys_acetylcholine", "limbic_system"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "diencephalon": {
    en: "Diencephalon",
    short: "Parte central del prosencéfalo, alrededor del III ventrículo: tálamo, hipotálamo, epitálamo y subtálamo; integra sensación, motor, autonomía y endocrino.",
    description: "El diencéfalo deriva del prosencéfalo y rodea el tercer ventrículo. Incluye el tálamo, el hipotálamo, el epitálamo (epífisis y habénula) y el subtálamo, y también la retina, el nervio óptico y la neurohipófisis. Casi toda la información que llega a la corteza, salvo la olfatoria, pasa por el tálamo, mientras que el hipotálamo integra el sistema autónomo y el endocrino.",
    functions: [
      "Relevo sensorial y motor hacia la corteza (tálamo)",
      "Control autónomo, endocrino y conductas motivadas (hipotálamo)",
      "Ritmos circadianos y secreción de melatonina (epitálamo)",
      "Habénula: codificación de recompensa negativa"
    ],
    connections: [
      "Cavidad: tercer ventrículo, que comunica con los laterales por los agujeros de Monro y con el IV por el acueducto.",
      "El tálamo comunica con la corteza, los ganglios basales y el cerebelo.",
      "El hipotálamo se conecta con la hipófisis y con el tronco y la médula."
    ],
    clinical: [
      "Síndrome de Dejerine-Roussy (lesión talámica por ramas de la ACP): hipoestesia y dolor central contralaterales.",
      "Lesión de cuerpos mamilares y tálamo en el síndrome de Wernicke-Korsakoff (memoria).",
      "Pérdida de orexina hipotalámica: narcolepsia tipo 1."
    ],
    facts: [
      { k: "Derivado de", v: "Prosencéfalo (diencéfalo)" },
      { k: "Cavidad", v: "Tercer ventrículo" },
      { k: "Componentes", v: "Tálamo, hipotálamo, epitálamo y subtálamo" },
      { k: "Irrigación talámica", v: "Ramas talamoperforantes y talamogeniculadas de la ACP" }
    ],
    related: ["thalamus", "hypothalamus", "pineal", "pituitary", "third_ventricle", "art_pca"],
    source: "01-anatomia/01-organizacion-general.md; 01-anatomia/04-estructuras-subcorticales.md"
  },

  "thalamus": {
    en: "Thalamus",
    short: "Masa diencefálica par que retransmite a la corteza casi toda la información sensorial y motora, con relés de primer orden y de orden superior.",
    description: "Masa diencefálica par de unos 3 cm anteroposteriores, a ambos lados del tercer ventrículo, a menudo unida por la adhesión intertalámica. La lámina medular interna lo divide en grupos anterior, medial y lateral, y el núcleo reticular GABAérgico lo envuelve. Prácticamente toda la información que llega a la corteza, excepto la olfatoria, pasa por él.",
    functions: [
      "Relé de primer orden: CGL, VPL/VPM y CGM transmiten impulsores de vías ascendentes a la corteza primaria",
      "Relé de orden superior (pulvinar, MD, LP): vías transtalámicas desde la capa V cortical",
      "Alerta, atención y compuerta atencional (núcleo reticular, husos de sueño)",
      "Disparo tónico para la transmisión y en ráfagas (canales T) durante el sueño de ondas lentas"
    ],
    connections: [
      "Grupos: anterior (AN), medial (MD), lateral ventral (VA, VL, VPL, VPM), lateral dorsal (LD, LP), pulvinar, metatálamo (CGL, CGM), intralaminares y línea media.",
      "Los relés de orden superior forman la mayor parte del tálamo.",
      "El núcleo reticular proyecta a otros núcleos talámicos, no a la corteza."
    ],
    clinical: [
      "Síndrome de Dejerine-Roussy por lesión de ramas talamogeniculadas de la ACP: hipoestesia y dolor central contralaterales.",
      "Infartos talámicos de la ACP causan alteraciones de memoria y síndromes talámicos.",
      "El tálamo VL (Vim) es diana de estimulación profunda en el temblor esencial."
    ],
    facts: [
      { k: "Tamaño", v: "~3 cm anteroposterior (cifra de manual)" },
      { k: "Irrigación", v: "Ramas talamoperforantes y talamogeniculadas de la ACP" },
      { k: "Núcleo reticular", v: "GABAérgico; no proyecta a la corteza" },
      { k: "Excepción", v: "La olfacción no hace relevo obligatorio en el tálamo" }
    ],
    related: ["diencephalon", "th_md", "th_vavl", "th_vp", "th_pulvinar", "third_ventricle"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "th_anterior": {
    en: "Anterior thalamic nucleus",
    short: "Núcleo anterior del tálamo: recibe de los cuerpos mamilares y subículo y proyecta al cíngulo; relevo del circuito de Papez y de la memoria.",
    description: "El núcleo anterior es el grupo más rostral del tálamo, en el extremo anterior de la lámina medular interna. Recibe aferencias de los cuerpos mamilares por el tracto mamilotalámico y del subículo, y proyecta al cíngulo y a la corteza retrosplenial.",
    functions: [
      "Memoria episódica (circuito de Papez)",
      "Células de dirección de la cabeza (navegación)",
      "Integración hipocampo-cíngulo"
    ],
    connections: [
      "Aferencias: cuerpos mamilares (tracto mamilotalámico de Vicq d'Azyr) y subículo.",
      "Proyección cortical: cíngulo anterior y posterior, y corteza retrosplenial, por las radiaciones talámicas anteriores.",
      "Circuito de Papez: hipocampo → fórnix → cuerpos mamilares → anterior → cíngulo → parahipocampal → hipocampo."
    ],
    clinical: [
      "Su lesión o la de los cuerpos mamilares afecta a la memoria (síndrome de Wernicke-Korsakoff).",
      "Su afectación talámica forma parte del cuadro de amnesia diencefálica."
    ],
    facts: [
      { k: "Sigla", v: "AN" },
      { k: "Aferencias", v: "Cuerpos mamilares y subículo" },
      { k: "Proyección", v: "Cíngulo anterior y posterior, retrosplenial" },
      { k: "Función", v: "Memoria; células de dirección de la cabeza" }
    ],
    related: ["mammillary", "fornix", "limbic_system", "retrosplenial", "acc", "thalamic_radiation"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "th_md": {
    en: "Mediodorsal thalamic nucleus",
    short: "Núcleo mediodorsal: relé de orden superior con la corteza prefrontal, la amígdala y el pálido ventral; funciones ejecutivas, memoria de trabajo y emoción.",
    description: "El núcleo mediodorsal (MD) es el núcleo medial del tálamo. Recibe aferencias de la amígdala, el pálido ventral, la corteza orbitofrontal y la prefrontal, y proyecta a la corteza prefrontal. Es la estación talámica de los circuitos prefrontal, orbitofrontal y límbico de los ganglios basales.",
    functions: [
      "Funciones ejecutivas",
      "Memoria de trabajo",
      "Emoción",
      "Memoria declarativa episódica (diencéfalo)"
    ],
    connections: [
      "Aferencias: amígdala, pálido ventral, COF y CPF.",
      "Proyección cortical: corteza prefrontal.",
      "Estación talámica de los circuitos oculomotor, prefrontal dorsolateral, orbitofrontal y límbico de los ganglios basales."
    ],
    clinical: [
      "Su daño contribuye a la amnesia diencefálica y al síndrome disejecutivo.",
      "Su alteración se vincula con el síndrome de Wernicke-Korsakoff."
    ],
    facts: [
      { k: "Sigla", v: "MD" },
      { k: "Grupo", v: "Medial" },
      { k: "Proyección cortical", v: "Corteza prefrontal" },
      { k: "Tipo de relé", v: "Orden superior" }
    ],
    related: ["dlpfc", "ofc", "amygdala", "accumbens", "thalamus", "net_frontoparietal"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "th_vavl": {
    en: "Ventral anterior and ventral lateral thalamic nuclei",
    short: "VA y VL: relés motores que reciben de los ganglios basales (GPi, SNr) y del cerebelo y proyectan a M1, premotora y AMS; VL (Vim) es diana de ECP.",
    description: "Los núcleos ventral anterior (VA) y ventral lateral (VL) son el relé motor del tálamo. El VA recibe del GPi y la SNr; el VL recibe del cerebelo (núcleo dentado, VLp) y del GPi (VLa). Cierran los bucles de los ganglios basales y del cerebelo hacia la corteza motora.",
    functions: [
      "Relé de los ganglios basales hacia la corteza motora y prefrontal",
      "Relé cerebelosa hacia M1 (vía dentatotalámica)",
      "Planificación y ejecución del movimiento"
    ],
    connections: [
      "VA: aferencias de GPi y SNr; proyección a premotora, AMS y CPF.",
      "VL: aferencias del cerebelo (dentado, VLp) y del GPi (VLa); proyección a M1 y premotora.",
      "Bucle motor: putamen → GPi → VL/VA → corteza motora."
    ],
    clinical: [
      "El Vim del VL es diana de estimulación cerebral profunda en el temblor esencial.",
      "En Parkinson, la hiperactividad del GPi aumenta la inhibición sobre VA/VL con hipocinesia.",
      "La lesión cerebelosa que afecta su vía produce ataxia y temblor intencional."
    ],
    facts: [
      { k: "Aferencias VA", v: "GPi y SNr" },
      { k: "Aferencias VL", v: "Cerebelo (VLp) y GPi (VLa)" },
      { k: "Proyección", v: "M1, premotora, AMS y CPF" },
      { k: "Diana de ECP", v: "Vim (temblor esencial)" }
    ],
    related: ["gpi", "dentate", "m1", "premotor", "sma", "basal_ganglia"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "th_vp": {
    en: "Ventral posterior thalamic nuclei (VPL/VPM)",
    short: "VPL y VPM: relés somatosensoriales del cuerpo (lemnisco medial, espinotalámico) y de la cara (trigémino, gusto) hacia S1 y la ínsula.",
    description: "Los núcleos ventrales posteriores son relés de primer orden de la somatosensación. El VPL recibe el lemnisco medial y el tracto espinotalámico y proyecta a S1 (cuerpo). El VPM recibe el lemnisco trigeminal y el gusto (VPMpc) y proyecta a S1 (cara) y a la ínsula y el opérculo.",
    functions: [
      "Somatosensación del cuerpo (tacto fino, vibración, propiocepción, dolor y temperatura)",
      "Somatosensación facial",
      "Gusto (porción parvocelular del VPM)"
    ],
    connections: [
      "VPL: lemnisco medial y espinotalámico → S1 (cuerpo).",
      "VPM: lemnisco trigeminal → S1 (cara); gusto desde el núcleo del tracto solitario → ínsula anterior y opérculo.",
      "Los axones talamocorticales pasan por el brazo posterior de la cápsula interna."
    ],
    clinical: [
      "Síndrome de Dejerine-Roussy (ramas talamogeniculadas de la ACP): hipoestesia y dolor central contralaterales.",
      "Infartos lacunares del brazo posterior de la cápsula interna pueden dar un hemisíndrome sensitivo-motor."
    ],
    facts: [
      { k: "VPL", v: "Cuerpo: lemnisco medial y espinotalámico → S1" },
      { k: "VPM", v: "Cara: trigémino → S1; gusto → ínsula y opérculo" },
      { k: "Tipo de relé", v: "Primer orden" },
      { k: "Irrigación", v: "Ramas talamogeniculadas de la ACP" }
    ],
    related: ["s1", "operculum", "insula_ant", "cn5", "internal_capsule", "thalamus"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "th_lp": {
    en: "Lateral dorsal and lateral posterior thalamic nuclei",
    short: "Núcleos LD y LP: reciben del colículo superior y de la corteza parietal y proyectan a parietal y cíngulo; integración y atención.",
    description: "Los núcleos lateral dorsal (LD) y lateral posterior (LP) forman el grupo lateral dorsal del tálamo. Reciben del colículo superior y de la corteza parietal y proyectan a la corteza parietal y al cíngulo. El LP es un relé de orden superior.",
    functions: [
      "Integración sensorial",
      "Atención",
      "Relé transtalámico de orden superior"
    ],
    connections: [
      "Aferencias: colículo superior y corteza parietal.",
      "Proyección cortical: parietal y cíngulo.",
      "Reciben impulsores de la capa V cortical (vías transtalámicas)."
    ],
    clinical: [
      "Los markdowns dicen poco de una clínica específica de estos núcleos.",
      "Las lesiones talámicas figuran entre las causas de negligencia hemiespacial, junto con parietal inferior, frontal, ganglios basales y SLF."
    ],
    facts: [
      { k: "Grupo", v: "Lateral dorsal" },
      { k: "Aferencias", v: "Colículo superior y corteza parietal" },
      { k: "Proyección", v: "Parietal y cíngulo" },
      { k: "Nota", v: "Ficha general; poco detalle en la base de conocimiento" }
    ],
    related: ["th_pulvinar", "superior_colliculus", "parietal", "spl", "thalamus"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "th_pulvinar": {
    en: "Pulvinar",
    short: "Pulvinar: relé de orden superior del tálamo posterior, ligado a colículo superior y corteza visual y asociativa; atención visual y sincronía cortical.",
    description: "El pulvinar forma el grupo posterior del tálamo. Recibe aferencias del colículo superior y de la corteza visual y asociativa, y proyecta a las cortezas parietal, temporal y occipital. Es un relé de orden superior de las vías cortico-tálamo-corticales.",
    functions: [
      "Atención visual",
      "Sincronización cortico-cortical",
      "Relé transtalámico de orden superior"
    ],
    connections: [
      "Aferencias: colículo superior y corteza visual y asociativa.",
      "Proyección cortical: parietal, temporal y occipital.",
      "Recibe impulsores de la capa V cortical."
    ],
    clinical: [
      "Los markdowns detallan poco su clínica específica.",
      "Las lesiones talámicas figuran entre las causas de negligencia hemiespacial, junto con parietal inferior, frontal y ganglios basales."
    ],
    facts: [
      { k: "Grupo", v: "Posterior" },
      { k: "Aferencias", v: "Colículo superior; corteza visual y asociativa" },
      { k: "Proyección", v: "Parietal, temporal y occipital" },
      { k: "Tipo de relé", v: "Orden superior" }
    ],
    related: ["superior_colliculus", "th_lp", "visual_assoc", "net_dorsal_attention", "thalamus"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "th_lgn": {
    en: "Lateral geniculate nucleus",
    short: "Cuerpo geniculado lateral: relé visual con seis capas (magno 1-2, parvo 3-6, konio interlaminar) que envía a V1 por la radiación óptica.",
    description: "El cuerpo geniculado lateral (CGL) es parte del metatálamo y recibe las aferencias de la retina por el tracto óptico. Tiene seis capas: magnocelulares (1-2), parvocelulares (3-6) y koniocelulares interlaminares. Proyecta a V1 por las radiaciones ópticas.",
    functions: [
      "Relé de primer orden de la visión",
      "Segregación de canales magno, parvo y konio",
      "Transmisión de la información retiniana a V1"
    ],
    connections: [
      "Aferencia: retina por el tracto óptico, tras la decusación de fibras nasales en el quiasma.",
      "Eferencia: V1 (BA 17) por la radiación óptica, en la porción retrolenticular de la cápsula interna.",
      "El asa de Meyer lleva el cuadrante visual superior por el lóbulo temporal."
    ],
    clinical: [
      "La sección del asa de Meyer en una lobectomía temporal causa cuadrantanopsia superior contralateral.",
      "Lesiones de la ACP o de la vía óptica producen hemianopsia homónima contralateral."
    ],
    facts: [
      { k: "Capas", v: "6 (magno 1-2, parvo 3-6, konio interlaminar)" },
      { k: "Aferencia", v: "Retina (tracto óptico)" },
      { k: "Proyección", v: "V1 (BA 17)" },
      { k: "Grupo", v: "Metatálamo" }
    ],
    related: ["optic_radiation", "v1", "cn2", "ba17", "superior_colliculus", "thalamus"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/06-sustancia-blanca-tractos.md"
  },

  "th_mgn": {
    en: "Medial geniculate nucleus",
    short: "Cuerpo geniculado medial: relé auditivo que recibe del colículo inferior por el brazo y proyecta a A1 por la radiación auditiva.",
    description: "El cuerpo geniculado medial (CGM) forma el metatálamo junto al CGL. Recibe del colículo inferior a través de su brazo y proyecta a la corteza auditiva primaria (giro de Heschl) por las radiaciones auditivas, que pasan por la porción sublenticular de la cápsula interna.",
    functions: [
      "Relé de primer orden de la audición",
      "Transmisión de la información auditiva tonotópica a A1",
      "Paso obligado de la vía auditiva ascendente antes de la corteza"
    ],
    connections: [
      "Aferencia: colículo inferior (por su brazo).",
      "Eferencia: A1 (giro de Heschl, BA 41/42) por la radiación auditiva.",
      "Vía auditiva: cóclea → núcleos cocleares → complejo olivar superior → lemnisco lateral → colículo inferior → CGM → A1."
    ],
    clinical: [
      "Los markdowns no describen una clínica específica del CGM.",
      "Su radiación auditiva viaja por la porción sublenticular de la cápsula interna, irrigada por la coroidea anterior."
    ],
    facts: [
      { k: "Aferencia", v: "Colículo inferior (brazo)" },
      { k: "Proyección", v: "A1 (BA 41/42)" },
      { k: "Paso por cápsula interna", v: "Porción sublenticular" },
      { k: "Grupo", v: "Metatálamo" }
    ],
    related: ["inferior_colliculus", "a1", "ba41", "internal_capsule", "cn8", "thalamus"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md; 01-anatomia/06-sustancia-blanca-tractos.md"
  },

  "hypothalamus": {
    en: "Hypothalamus",
    short: "Región pequeña del suelo del III ventrículo que integra sistema autónomo, endocrino y conductas motivadas: reloj, apetito, sueño y temperatura.",
    description: "El hipotálamo pesa unos 4 g (menos del 1 % del encéfalo; cifra de manual) y forma el suelo y las paredes inferiores del tercer ventrículo. Integra el sistema nervioso autónomo, el endocrino (vía hipófisis) y conductas de supervivencia. Se organiza en zonas periventricular, medial y lateral, y en regiones preóptica, supraóptica, tuberal y mamilar.",
    functions: [
      "Reloj circadiano maestro (supraquiasmático) con aferencia de células ganglionares con melanopsina",
      "Neurosecreción: vasopresina y oxitocina (supraóptico y paraventricular magnocelular); CRH y TRH (paraventricular parvocelular)",
      "Apetito y balance energético: arcuato (AgRP/NPY y POMC/CART), ventromedial (saciedad), hipotálamo lateral (hambre, orexina, MCH)",
      "Termorregulación (preóptico medial, anterior y posterior) y sueño (VLPO; histamina del tuberomamilar)",
      "Conducta sexual y parental, defensa y agresión (VMH)"
    ],
    connections: [
      "Eje hipotálamo-hipofisario: factores liberadores a la adenohipófisis vía sistema porta; tracto hipotálamo-hipofisario a la neurohipófisis.",
      "Aferencia retinohipotalámica al núcleo supraquiasmático.",
      "Neuronas paraventriculares preautonómicas proyectan a tronco y médula.",
      "Recibe de la amígdala (estría terminal, vía amigdalófuga ventral) y se relaciona con el fórnix y los cuerpos mamilares."
    ],
    clinical: [
      "Pérdida de neuronas de orexina del hipotálamo lateral: narcolepsia tipo 1.",
      "Lesión de los cuerpos mamilares en el síndrome de Wernicke-Korsakoff.",
      "Eje HPA y respuesta al estrés (CRH)."
    ],
    facts: [
      { k: "Tamaño", v: "~4 g, <1 % del encéfalo (cifra de manual)" },
      { k: "Núcleos preópticos", v: "MPO, MnPO (sed), VLPO (sueño), INAH 1-4 (dimórficos)" },
      { k: "Núcleos anteriores", v: "Supraquiasmático, supraóptico, paraventricular" },
      { k: "Núcleos tuberales", v: "Arcuato, ventromedial, dorsomedial, lateral y eminencia media" },
      { k: "Región mamilar", v: "Cuerpos mamilares, tuberomamilar (histamina), hipotálamo posterior" }
    ],
    related: ["pituitary", "mammillary", "sys_orexin", "sys_histamine", "third_ventricle", "amygdala"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "mammillary": {
    en: "Mammillary bodies",
    short: "Cuerpos mamilares de la región posterior del hipotálamo: relevo del circuito de Papez entre el fórnix y el núcleo anterior del tálamo; clave en la memoria.",
    description: "Los cuerpos mamilares forman la región mamilar (posterior) del hipotálamo. Reciben el fórnix poscomisural desde el hipocampo y proyectan al núcleo anterior del tálamo por el tracto mamilotalámico de Vicq d'Azyr. Su lesión se asocia al síndrome de Wernicke-Korsakoff.",
    functions: [
      "Memoria episódica (circuito de Papez)",
      "Relevo hipocampo-tálamo anterior",
      "Nodo diencefálico de la memoria junto con el núcleo anterior y el MD"
    ],
    connections: [
      "Aferencia: hipocampo y subículo por el fórnix poscomisural.",
      "Eferencia: núcleo anterior del tálamo por el tracto mamilotalámico.",
      "Circuito de Papez: hipocampo → fórnix → mamilares → anterior → cíngulo → parahipocampal → hipocampo."
    ],
    clinical: [
      "Lesión en el síndrome de Wernicke-Korsakoff (amnesia).",
      "Participa en la amnesia diencefálica junto con el núcleo anterior y el MD."
    ],
    facts: [
      { k: "Región", v: "Mamilar (posterior) del hipotálamo" },
      { k: "Haz de salida", v: "Tracto mamilotalámico de Vicq d'Azyr" },
      { k: "Haz de entrada", v: "Fórnix (poscomisural)" },
      { k: "Función", v: "Memoria (circuito de Papez)" }
    ],
    related: ["fornix", "th_anterior", "hippocampus", "limbic_system", "hypothalamus"],
    source: "01-anatomia/04-estructuras-subcorticales.md"
  },

  "pituitary": {
    en: "Pituitary gland",
    short: "Hipófisis: neurohipófisis (axones del supraóptico y paraventricular) y adenohipófisis controlada por factores hipotalámicos vía sistema porta.",
    description: "La hipófisis se sitúa en la silla turca, bajo el hipotálamo, junto al polígono de Willis y el quiasma óptico. La adenohipófisis responde a factores liberadores hipotalámicos que llegan por el sistema porta hipofisario; la neurohipófisis contiene axones del supraóptico y del paraventricular que liberan vasopresina y oxitocina.",
    functions: [
      "Adenohipófisis: respuesta a las hormonas hipofisiotrópicas (CRH, TRH, GHRH, GnRH) y a la inhibición dopaminérgica de la prolactina",
      "Neurohipófisis: liberación de vasopresina (ADH) y oxitocina",
      "Eje hipotálamo-hipófisis-suprarrenal (HPA)"
    ],
    connections: [
      "Tracto hipotálamo-hipofisario desde los núcleos supraóptico y paraventricular magnocelular.",
      "Sistema porta con liberación de hormonas hipofisiotrópicas en la eminencia media.",
      "La neurohipófisis, la eminencia media y el órgano subfornical son órganos circunventriculares sin barrera hematoencefálica."
    ],
    clinical: [
      "Su relación con el quiasma óptico y el polígono de Willis es relevante en la patología de la región selar.",
      "Ficha general; los markdowns tratan poco de patología hipofisaria."
    ],
    facts: [
      { k: "Partes", v: "Adenohipófisis y neurohipófisis" },
      { k: "Control", v: "Factores liberadores vía sistema porta; tracto hipotálamo-hipofisario" },
      { k: "Nota", v: "Ficha general; poco detalle en la base de conocimiento" }
    ],
    related: ["hypothalamus", "cn2", "willis", "diencephalon", "third_ventricle"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 01-anatomia/01-organizacion-general.md"
  },

  "pineal": {
    en: "Pineal gland",
    short: "Glándula pineal o epífisis: parte del epitálamo, sin barrera hematoencefálica; relacionada con los ritmos circadianos.",
    description: "La glándula pineal (epífisis) forma parte del epitálamo, en el diencéfalo, junto a la habénula. Es un órgano circunventricular, sin barrera hematoencefálica. Por conocimiento general de manual, secreta melatonina bajo el control del reloj circadiano.",
    functions: [
      "Secreción de melatonina (conocimiento general de manual)",
      "Participación en los ritmos circadianos con el núcleo supraquiasmático",
      "Órgano circunventricular sin barrera hematoencefálica"
    ],
    connections: [
      "Derivado del diencéfalo (epitálamo).",
      "Controlada por el reloj circadiano hipotalámico (conocimiento general de manual).",
      "Relacionada con la comisura posterior y la habénula."
    ],
    clinical: [
      "Los tumores de la región pineal pueden comprimir el acueducto cerebral y causar hidrocefalia obstructiva (conocimiento general de manual).",
      "Frecuentemente se calcifica con la edad (conocimiento general de manual)."
    ],
    facts: [
      { k: "Parte de", v: "Epitálamo (diencéfalo)" },
      { k: "Barrera hematoencefálica", v: "Ausente (órgano circunventricular)" },
      { k: "Nota", v: "Ficha general; poco detalle en la base de conocimiento" }
    ],
    related: ["diencephalon", "hypothalamus", "third_ventricle", "thalamus", "fourth_ventricle"],
    source: "01-anatomia/01-organizacion-general.md"
  },

  "limbic_system": {
    en: "Limbic system",
    short: "Concepto funcional heterogéneo (Broca, Papez, MacLean) que agrupa memoria, emoción y motivación; hoy se prefieren circuitos específicos.",
    description: "El concepto procede del lóbulo límbico de Broca (1878), del circuito de la emoción de Papez (1937) y del sistema límbico de MacLean (1952). Hoy se considera heterogéneo: incluye estructuras para la memoria (hipocampo) y la emoción (amígdala), y la noción de un sistema unitario de la emoción está cuestionada. Comprende hipocampo, amígdala, fórnix, cuerpos mamilares, núcleo anterior del tálamo, cíngulo, septum, accumbens, habénula, ínsula y COF.",
    functions: [
      "Memoria declarativa y navegación espacial (hipocampo, circuito de Papez)",
      "Detección de saliencia y aprendizaje emocional (amígdala)",
      "Motivación y recompensa (accumbens, septum)",
      "Regulación autónoma y emocional (cíngulo, hipotálamo)"
    ],
    connections: [
      "Circuito de Papez: hipocampo/subículo → fórnix → cuerpos mamilares → tracto mamilotalámico → núcleo anterior → radiaciones talámicas anteriores → cíngulo → parahipocampal/entorrinal → vía perforante → hipocampo.",
      "Hoy se interpreta sobre todo como circuito de memoria episódica y navegación más que de emoción.",
      "Habénula: proyecta por el fascículo retroflejo al núcleo interpeduncular y regula VTA y rafe."
    ],
    clinical: [
      "Síndrome de Klüver-Bucy tras lesión bilateral de la amígdala (en monos).",
      "Amnesia por lesión bilateral del fórnix o de la formación hipocampal (caso H.M.).",
      "Esclerosis del hipocampo en epilepsia temporal mesial; atrofia temprana en Alzheimer."
    ],
    facts: [
      { k: "Orígenes del concepto", v: "Broca 1878; Papez 1937; MacLean 1952" },
      { k: "Estado actual", v: "Se considera demasiado amplio; se prefieren circuitos específicos" },
      { k: "Componentes", v: "Hipocampo, amígdala, fórnix, mamilares, núcleo anterior, cíngulo, septum, accumbens, habénula" }
    ],
    related: ["hippocampus", "amygdala", "fornix", "mammillary", "th_anterior", "limbic"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "hippocampus": {
    en: "Hippocampus",
    short: "Formación hipocampal del lóbulo temporal medial: consolidación de memoria declarativa, células de lugar y circuito trisináptico; vulnerable en Alzheimer.",
    description: "La formación hipocampal incluye el giro dentado, el cuerno de Ammon (CA1-CA4), el subículo y se conecta con la corteza entorrinal. Se ubica en el suelo del asta temporal del ventrículo lateral, con cabeza, cuerpo y cola. Es clave en la memoria declarativa y la navegación espacial.",
    functions: [
      "Consolidación de la memoria declarativa (episódica); caso H.M.",
      "Células de lugar (O'Keefe); en la entorrinal, células de rejilla (Moser)",
      "Separación de patrones (giro dentado) y completado de patrones (CA3)",
      "Reactivación durante el sueño (ondas lentas, sharp-wave ripples)"
    ],
    connections: [
      "Circuito trisináptico: entorrinal capa II → vía perforante → giro dentado → fibras musgosas → CA3 → colaterales de Schaffer → CA1 → subículo → entorrinal o fórnix.",
      "Vía directa entorrinal capa III → CA1 (temporoamónica).",
      "Eferencias por la fimbria y el fórnix: poscomisural a cuerpos mamilares y precomisural a septum y prosencéfalo basal."
    ],
    clinical: [
      "Caso H.M.: resección temporal medial bilateral (1953) con amnesia anterógrada grave y memoria procedimental preservada.",
      "CA1 (sector de Sommer) es vulnerable a la hipoxia; esclerosis hipocampal en la epilepsia temporal mesial.",
      "Alzheimer: afectación temprana de entorrinal e hipocampo (estadios de Braak I-IV).",
      "Neurogénesis adulta en el giro dentado humano: probablemente existe a niveles bajos y variables, disminuida en Alzheimer, pero la controversia sigue abierta."
    ],
    facts: [
      { k: "Subregiones", v: "Giro dentado, CA1-CA4 (CA4 = hilio), subículo, pre- y parasubículo" },
      { k: "Neurogénesis adulta", v: "Controvertida: Sorrells 2018 (casi ausente) vs. Boldrini 2018 y Moreno-Jiménez 2019 (persistente)" },
      { k: "Irrigación", v: "ACP y coroidea anterior" },
      { k: "Posición", v: "Suelo del asta temporal del ventrículo lateral" }
    ],
    related: ["entorhinal", "fornix", "limbic_system", "parahippocampal", "amygdala", "lateral_ventricle"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 02-celular/06-desarrollo-y-plasticidad.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "amygdala": {
    en: "Amygdala",
    short: "Complejo nuclear del polo temporal medial: detecta amenaza, aprende el miedo y modula la memoria emocional; salida por la estría terminal y la vía ventral.",
    description: "La amígdala es un complejo nuclear en el polo anterior del lóbulo temporal medial, anterosuperior a la cabeza del hipocampo y al asta temporal. Se divide en grupos basolateral, centromedial y cortical, además de masas intercaladas GABAérgicas. Detecta saliencia y amenaza y participa en el aprendizaje emocional.",
    functions: [
      "Detección de saliencia y amenaza",
      "Aprendizaje asociativo y condicionamiento del miedo (núcleo lateral recibe; central produce respuestas)",
      "Modulación de la consolidación de la memoria con el hipocampo",
      "Reconocimiento de expresiones de miedo y procesamiento de recompensa"
    ],
    connections: [
      "Basolateral: entrada sensorial desde tálamo y corteza.",
      "Centromedial: salida a hipotálamo y tronco (autonómica, endocrina y conductual, como la congelación).",
      "Eferencias por la estría terminal (BNST, hipotálamo) y la vía amigdalófuga ventral (hipotálamo, tálamo MD, tronco).",
      "Masas intercaladas GABAérgicas participan en la extinción."
    ],
    clinical: [
      "Síndrome de Klüver-Bucy tras lesión bilateral (en monos).",
      "Paciente S.M. (Urbach-Wiethe) con ausencia de miedo.",
      "Afectada en Parkinson desde el estadio 3 de Braak de alfa-sinucleína y en el estadio III-IV de tau en Alzheimer."
    ],
    facts: [
      { k: "Grupos nucleares", v: "Basolateral, centromedial, cortical/superficial y masas intercaladas" },
      { k: "Salidas", v: "Estría terminal y vía amigdalófuga ventral" },
      { k: "Amígdala extendida", v: "BNST" },
      { k: "Casos", v: "Klüver-Bucy (monos); S.M. (Urbach-Wiethe)" }
    ],
    related: ["hypothalamus", "hippocampus", "limbic_system", "th_md", "uncinate", "net_limbic"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "fornix": {
    en: "Fornix",
    short: "Principal eferencia del hipocampo, un haz arqueado que lleva unos 1,2 millones de fibras por lado (cifra de manual) a mamilares, septum y prosencéfalo basal.",
    description: "El fórnix es la principal eferencia del hipocampo. La fimbria da origen a los pilares del fórnix, que forman el cuerpo y las columnas hasta los cuerpos mamilares (fórnix poscomisural) y el septum y el prosencéfalo basal (precomisural). Es proyección y comisura del sistema hipocampal.",
    functions: [
      "Conducción de la salida hipocampal",
      "Parte del circuito de Papez (memoria episódica)",
      "Vía septo-hipocámpica (ritmo theta)"
    ],
    connections: [
      "Fimbria → pilares → cuerpo → columnas.",
      "Poscomisural: cuerpos mamilares; precomisural: septum y prosencéfalo basal.",
      "Las columnas pasan por delante de la comisura anterior.",
      "La comisura hipocampal (del fórnix) conecta ambas formaciones hipocampales y es pequeña en humanos."
    ],
    clinical: [
      "Su lesión bilateral (por ejemplo quirúrgica en tumores del tercer ventrículo) causa amnesia.",
      "Su afectación interrumpe el circuito de Papez."
    ],
    facts: [
      { k: "Fibras", v: "~1,2 millones por lado (cifra de manual; Nieuwenhuys et al.)" },
      { k: "Función", v: "Principal eferencia del hipocampo" },
      { k: "Tipo de fibra", v: "Proyección (y comisura hipocampal)" },
      { k: "Destinos", v: "Cuerpos mamilares; septum y prosencéfalo basal" }
    ],
    related: ["hippocampus", "mammillary", "septum", "limbic_system", "projection_fibers", "third_ventricle"],
    source: "01-anatomia/04-estructuras-subcorticales.md; 01-anatomia/06-sustancia-blanca-tractos.md"
  },

  "corpus_callosum": {
    en: "Corpus callosum",
    short: "La mayor comisura interhemisférica, con rostro, rodilla, tronco, istmo y esplenio; un estudio estereológico contó 138 millones de fibras mielinizadas.",
    description: "El cuerpo calloso es la mayor comisura del encéfalo. Un estudio estereológico en 10 varones daneses de 39-60 años halló de media 138 millones de fibras mielinizadas; la cifra clásica de unos 200 millones incluye estimaciones antiguas por microscopía óptica. Se divide de anterior a posterior en rostro, rodilla, tronco, istmo y esplenio.",
    functions: [
      "Comunicación entre ambos hemisferios",
      "Rodilla: corteza prefrontal (fórceps menor)",
      "Cuerpo: premotora/AMS y M1/S1; istmo: parietal y temporal superior",
      "Esplenio: occipital y temporal inferior (fórceps mayor) y vías visuales"
    ],
    connections: [
      "Topografía de Witelson: rodilla → CPF; cuerpo anterior → premotora/AMS; cuerpo medio-posterior → M1 y S1; istmo → parietal/temporal superior; esplenio → occipital y temporal inferior.",
      "Densidad de fibras finas máxima en la rodilla; fibras gruesas abundantes en el cuerpo posterior y partes del esplenio.",
      "Irrigado por la ACA en sus dos tercios anteriores y por la ACP (esplenio)."
    ],
    clinical: [
      "Síndrome de desconexión callosa: cerebro dividido, apraxia unilateral izquierda, mano ajena y anomia táctil izquierda.",
      "Alexia sin agrafia: lesión de V1 izquierda más el esplenio.",
      "Agenesia del cuerpo calloso (haces de Probst), esclerosis múltiple (lesiones calloso-septales) y Marchiafava-Bignami."
    ],
    facts: [
      { k: "Fibras mielinizadas", v: "138 × 10⁶ (estereología, 10 varones daneses); la cifra clásica de ~200 millones es de manual" },
      { k: "Partes", v: "Rostro, rodilla, tronco, istmo y esplenio" },
      { k: "Sexo", v: "Sin diferencias en la composición de fibras en la serie de Aboitiz et al. (20 cerebros)" },
      { k: "Irrigación", v: "ACA (2/3 anteriores del cuerpo calloso); ACP (esplenio)" }
    ],
    related: ["commissural_fibers", "frontal", "occipital", "art_aca", "tracts", "ventricles"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "ventricles": {
    en: "Ventricular system and CSF",
    short: "Sistema de cavidades que produce y distribuye el LCR (~150 mL; producción ~0,3-0,6 mL/min); incluye el sistema glinfático y los linfáticos meníngeos.",
    description: "El sistema ventricular comprende los ventrículos laterales, el tercero, el acueducto cerebral y el cuarto ventrículo. Los plexos coroideos producen la mayor parte del LCR, que sale al espacio subaracnoideo por los agujeros de Magendie y Luschka. El volumen de LCR es de unos 150 mL, unos 25 mL ventriculares y unos 125 mL subaracnoideos.",
    functions: [
      "Amortiguación mecánica por flotación del encéfalo",
      "Homeostasis del líquido intersticial y eliminación de metabolitos",
      "Transporte de señales; relevante para el desarrollo cerebral",
      "Sistema glinfático: entrada de LCR por espacios periarteriales, paso por AQP4 astrocitaria y salida perivenosa"
    ],
    connections: [
      "Circulación: ventrículos laterales → agujeros de Monro → III → acueducto de Silvio → IV → agujeros de Magendie (medial) y de Luschka (laterales) → espacio subaracnoideo y conducto central.",
      "Reabsorción: granulaciones aracnoideas en los senos durales, vainas de nervios craneales y espinales, lámina cribosa y linfáticos meníngeos (Louveau 2015).",
      "Producción: ~2/3 a 80 % por plexos coroideos; el resto es extracoroideo (intersticial, epéndimo, capilares). La contribución exacta está en debate."
    ],
    clinical: [
      "Hidrocefalia obstructiva (estenosis del acueducto, tumores de fosa posterior) o comunicante (fallo de reabsorción).",
      "Hidrocefalia normotensiva del adulto: tríada de Hakim con marcha, demencia e incontinencia.",
      "Glinfático: en ratones sin AQP4 el aclaramiento de solutos intersticiales se redujo ~70 % (Iliff 2012); la relevancia en humanos y en Alzheimer sigue en debate."
    ],
    facts: [
      { k: "Volumen de LCR", v: "~150 mL (≈25 mL ventricular, ≈125 mL subaracnoideo)" },
      { k: "Producción", v: "~0,3-0,6 mL/min (≈430-860 mL/día; la cifra clásica es ~500 mL/día)" },
      { k: "Renovación", v: "~4 veces al día; se enlentece con la edad" },
      { k: "Composición (valores de manual)", v: "Proteína ~0,2-0,4 g/L; glucosa ~60 % de la plasmática" },
      { k: "Glinfático", v: "Propuesto por Iliff y Nedergaard 2012 en ratón; evidencia sobre todo en roedores" }
    ],
    related: ["lateral_ventricle", "third_ventricle", "fourth_ventricle", "corpus_callosum", "neurons"],
    source: "01-anatomia/01-organizacion-general.md"
  },

  "lateral_ventricle": {
    en: "Lateral ventricles",
    short: "Cavidades del telencéfalo con astas frontal, temporal y occipital, cuerpo y atrio; comunican con el III por los agujeros interventriculares de Monro.",
    description: "Los ventrículos laterales son la cavidad del telencéfalo. Tienen astas frontal, temporal y occipital, un cuerpo y un atrio, y se comunican con el tercer ventrículo por los agujeros de Monro. Contienen plexos coroideos, principal fuente del LCR.",
    functions: [
      "Producción de LCR por los plexos coroideos",
      "Circulación del LCR hacia el III ventrículo",
      "Relación estructural con caudado, cuerpo calloso e hipocampo (asta temporal)"
    ],
    connections: [
      "Agujeros interventriculares de Monro → III ventrículo.",
      "El hipocampo se ubica en el suelo del asta temporal.",
      "La cola del caudado y el cuerpo calloso se relacionan con las paredes de los ventrículos laterales."
    ],
    clinical: [
      "Hidrocefalia obstructiva o comunicante con ventriculomegalia.",
      "Hidrocefalia normotensiva del adulto: marcha, demencia e incontinencia.",
      "Esclerosis múltiple con lesiones periventriculares."
    ],
    facts: [
      { k: "Partes", v: "Astas frontal, temporal y occipital, cuerpo y atrio" },
      { k: "Comunicación", v: "Agujeros interventriculares de Monro" },
      { k: "Derivado de", v: "Telencéfalo" },
      { k: "Plexos coroideos", v: "Principal fuente del LCR" }
    ],
    related: ["ventricles", "third_ventricle", "hippocampus", "caudate", "corpus_callosum", "fornix"],
    source: "01-anatomia/01-organizacion-general.md; 01-anatomia/04-estructuras-subcorticales.md"
  },

  "third_ventricle": {
    en: "Third ventricle",
    short: "Cavidad del diencéfalo entre ambos tálamos; recibe el LCR por los agujeros de Monro y lo envía al IV por el acueducto de Silvio.",
    description: "El tercer ventrículo es la cavidad del diencéfalo. Está flanqueado por los tálamos (unidos a menudo por la adhesión intertalámica), y su suelo y paredes inferiores forman el hipotálamo. Recibe LCR de los ventrículos laterales y lo envía por el acueducto cerebral al cuarto ventrículo.",
    functions: [
      "Circulación del LCR",
      "Producción de LCR en su techo (plexos coroideos)",
      "Cavidad central del diencéfalo en relación con tálamo e hipotálamo"
    ],
    connections: [
      "Entrada: agujeros de Monro desde los ventrículos laterales.",
      "Salida: acueducto cerebral de Silvio al IV ventrículo.",
      "Límites: lámina terminal y quiasma (anterior), cuerpos mamilares (posterior)."
    ],
    clinical: [
      "La estenosis del acueducto o los tumores de la región pineal pueden causar hidrocefalia obstructiva.",
      "La cirugía de tumores del III ventrículo puede lesionar el fórnix y causar amnesia."
    ],
    facts: [
      { k: "Derivado de", v: "Diencéfalo" },
      { k: "Conexiones", v: "Monro (entrada) y acueducto de Silvio (salida)" },
      { k: "Paredes", v: "Tálamo e hipotálamo" },
      { k: "Plexos", v: "En el techo del III ventrículo" }
    ],
    related: ["ventricles", "lateral_ventricle", "fourth_ventricle", "thalamus", "hypothalamus", "fornix"],
    source: "01-anatomia/01-organizacion-general.md; 01-anatomia/04-estructuras-subcorticales.md"
  },

  "fourth_ventricle": {
    en: "Fourth ventricle and cerebral aqueduct",
    short: "Cavidad del rombencéfalo y acueducto mesencefálico; el LCR sale al espacio subaracnoideo por Magendie y Luschka o baja por el conducto central.",
    description: "El acueducto cerebral de Silvio atraviesa el mesencéfalo y comunica el tercer ventrículo con el cuarto, que ocupa metencéfalo y mielencéfalo. El cuarto ventrículo vierte el LCR al espacio subaracnoideo por el agujero medial de Magendie y los laterales de Luschka, y también comunica con el conducto central de la médula.",
    functions: [
      "Paso del LCR desde el III ventrículo al espacio subaracnoideo",
      "Producción de LCR en su techo (plexos coroideos)",
      "Cavidad del rombencéfalo en relación con protuberancia, bulbo y cerebelo"
    ],
    connections: [
      "Entrada: acueducto cerebral desde el III ventrículo.",
      "Salida: agujero de Magendie (medial) y agujeros de Luschka (laterales) → cisternas subaracnoideas.",
      "Continuación caudal: conducto central de la médula."
    ],
    clinical: [
      "Estenosis del acueducto y tumores de fosa posterior causan hidrocefalia obstructiva.",
      "Cisternas como la magna (cerebelobulbar) y la pontina se relacionan con su salida."
    ],
    facts: [
      { k: "Cavidad de", v: "Metencéfalo (porción superior) y mielencéfalo (porción inferior)" },
      { k: "Salidas", v: "Magendie (medial) y Luschka (laterales)" },
      { k: "Acueducto", v: "Cavidad del mesencéfalo (acueducto de Silvio)" },
      { k: "Plexos", v: "En el techo del IV ventrículo" }
    ],
    related: ["ventricles", "third_ventricle", "pons", "medulla", "midbrain", "cerebellum"],
    source: "01-anatomia/01-organizacion-general.md"
  }
});
