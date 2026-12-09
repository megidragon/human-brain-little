window.BRAIN_INFO = window.BRAIN_INFO || {};
Object.assign(window.BRAIN_INFO, {
  // ===================== TRONCO DEL ENCÉFALO =====================
  "brainstem": {
    en: "Brainstem",
    short: "Mesencéfalo, protuberancia y bulbo: vía de paso de los tractos y sede de los pares III–XII, la formación reticular y los núcleos neuromoduladores.",
    description: "El tronco del encéfalo reúne mesencéfalo, protuberancia y bulbo y es la vía de paso de todos los tractos entre prosencéfalo, cerebelo y médula. En cortes transversales tiene un plan común: tectum (techo, solo en el mesencéfalo), tegmento (zona central) y basis (porción ventral con tractos descendentes). Contiene los núcleos de los pares craneales III–XII, la formación reticular y los principales núcleos neuromoduladores.",
    functions: [
      "Vía de paso de los tractos ascendentes y descendentes entre prosencéfalo, cerebelo y médula",
      "Núcleos de los pares craneales III a XII, organizados en columnas funcionales",
      "Formación reticular: postura, reflejos craneales, deglución, vómito, respiración y control cardiovascular",
      "Sistema activador reticular ascendente que mantiene la vigilia",
      "Sede de los núcleos neuromoduladores (locus coeruleus, rafe, sustancia negra, VTA, pedunculopontino)"
    ],
    connections: [
      "Tegmento: lemniscos, núcleo rojo, fascículo longitudinal medial y núcleos de pares craneales",
      "Basis: pedúnculos cerebrales (mesencéfalo), base pontina con núcleos pontinos y pirámides (bulbo)",
      "Formación reticular en tres columnas: rafe (medial, serotoninérgica), medial (magnocelular, efectora) y lateral (parvocelular, asociativa)",
      "El SARA proyecta al tálamo (intralaminares) y, vía hipotálamo y prosencéfalo basal, a la corteza"
    ],
    clinical: [
      "Síndromes cruzados: pares craneales ipsilaterales con vías largas contralaterales",
      "Las lesiones del tegmento pontomesencefálico rostral producen coma",
      "Síndromes clásicos: Weber y Benedikt (mesencéfalo), Millard-Gubler y enclaustramiento (protuberancia), Wallenberg y Dejerine (bulbo)"
    ],
    facts: [
      { k: "Divisiones", v: "Mesencéfalo, protuberancia (puente) y bulbo raquídeo" },
      { k: "Plano transversal", v: "Tectum (solo mesencéfalo), tegmento y basis" },
      { k: "Columnas de pares craneales", v: "ESG, EVE, EVG, AV, ASG y ASE" },
      { k: "Concepto de SARA", v: "Moruzzi y Magoun, 1949" }
    ],
    related: ["midbrain", "pons", "medulla", "cranial_nerves", "neuromodulators", "cerebellar_peduncles"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "midbrain": {
    en: "Midbrain (mesencephalon)",
    short: "Parte rostral del tronco: tectum con colículos, tegmento con núcleo rojo, sustancia negra y VTA, y pedúnculos cerebrales; aloja los pares III y IV.",
    description: "El mesencéfalo es el cerebro medio, con el acueducto cerebral (de Silvio) como cavidad. Su tectum contiene los colículos superiores e inferiores, el tegmento alberga el núcleo rojo, la sustancia negra, el área tegmental ventral y los núcleos oculomotores, y la basis forma los pedúnculos cerebrales. La decusación de los pedúnculos cerebelosos superiores ocurre a nivel del colículo inferior.",
    functions: [
      "Orientación visual de mirada y cabeza (colículo superior) y relé auditivo (colículo inferior)",
      "Motilidad ocular y parasimpático pupilar (núcleos III, Edinger-Westphal y IV)",
      "Reflejo fotomotor a través del pretectum (bilateral vía comisura posterior)",
      "Analgesia endógena, defensa, vocalización y micción (sustancia gris periacueductal)",
      "Producción de dopamina nigroestriatal, mesolímbica y mesocortical"
    ],
    connections: [
      "Pedúnculos cerebrales: corticopontinas frontales (medial), corticoespinales y corticobulbares (tercio medio), parieto-temporo-occipitopontinas (lateral)",
      "La sustancia negra reticulada es salida de ganglios basales hacia el tálamo y el colículo superior",
      "El núcleo rojo parvocelular se conecta con la oliva inferior por el tracto tegmental central",
      "Decusación de los pedúnculos cerebelosos superiores en el nivel del colículo inferior"
    ],
    clinical: [
      "Síndrome de Weber: parálisis del III ipsilateral con hemiparesia contralateral (pedúnculo ventral, ramas de la ACP)",
      "Síndrome de Benedikt: parálisis del III con temblor, ataxia o movimientos involuntarios contralaterales (núcleo rojo)",
      "Síndrome de Parinaud: parálisis de la mirada vertical hacia arriba por lesión dorsal (pinealomas)"
    ],
    facts: [
      { k: "Cavidad", v: "Acueducto cerebral (de Silvio)" },
      { k: "Pares craneales", v: "III (oculomotor) y IV (troclear)" },
      { k: "Derivado embrionario", v: "Mesencéfalo (cerebro medio)" },
      { k: "Irrigación asociada", v: "Ramas de la ACP, tálamo-perforantes y basilar" }
    ],
    related: ["superior_colliculus", "inferior_colliculus", "red_nucleus", "substantia_nigra", "vta", "cn3"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "pons": {
    en: "Pons",
    short: "Protuberancia: base con núcleos pontinos y fibras pontocerebelosas, y tegmento con núcleos V a VIII, locus coeruleus y centro de la mirada horizontal.",
    description: "La protuberancia deriva del metencéfalo y se divide en base y tegmento. La base pontina contiene los núcleos pontinos, que reciben las fibras corticopontinas y envían fibras pontocerebelosas transversas que forman el pedúnculo cerebeloso medio, el mayor. El tegmento aloja los núcleos de los pares V a VIII, el complejo olivar superior, el locus coeruleus y centros respiratorios.",
    functions: [
      "Relevo corticopontocerebeloso hacia el cerebelo a través del pedúnculo cerebeloso medio",
      "Núcleos de los pares V (motor y sensitivo principal), VI, VII y VIII y núcleo salival superior",
      "Localización sonora en el complejo olivar superior (diferencias interaurales de tiempo e intensidad)",
      "Mirada horizontal por la formación reticular pontina paramediana (FRPP)",
      "Relé visceral y de alerta en los núcleos parabraquiales y centros respiratorios pontinos"
    ],
    connections: [
      "Fibras corticopontinas hacia núcleos pontinos y, por el pedúnculo cerebeloso medio, al cerebelo",
      "Entre las fibras pontocerebelosas discurren haces corticoespinales",
      "El facial rodea el núcleo del VI y forma el colículo facial en el suelo del IV ventrículo",
      "El locus coeruleus ocupa el tegmento pontino dorsal rostral"
    ],
    clinical: [
      "Enclaustramiento (locked-in): lesión ventral bilateral con tetraplejía y conciencia y movimientos oculares verticales preservados",
      "Oftalmoplejía internuclear por lesión del fascículo longitudinal medial (esclerosis múltiple)",
      "Síndrome de Millard-Gubler: paresia del VI y VII ipsilateral con hemiparesia contralateral",
      "La oclusión de la basilar puede causar tetraplejía, coma o enclaustramiento"
    ],
    facts: [
      { k: "Derivado embrionario", v: "Metencéfalo" },
      { k: "Pedúnculo cerebeloso", v: "Medio (brachium pontis), el mayor, solo aferente" },
      { k: "Pares craneales", v: "V, VI, VII y VIII" },
      { k: "Centro de la mirada horizontal", v: "FRPP" }
    ],
    related: ["cerebellar_peduncles", "locus_coeruleus", "cn5", "cn6", "cn7", "cn8"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "medulla": {
    en: "Medulla oblongata",
    short: "Bulbo raquídeo: pirámides y decusación, núcleos de la columna dorsal, oliva inferior, núcleos de IX–XII y centros vitales respiratorios y cardiovasculares.",
    description: "El bulbo raquídeo (médula oblonga) es el mielencéfalo y conecta el encéfalo con la médula espinal. En él cruzan la decusación piramidal y el lemnisco medial, y se encuentran la oliva inferior, el núcleo del tracto solitario, el núcleo ambiguo, el núcleo motor dorsal del vago y el núcleo hipogloso. También contiene centros del ritmo respiratorio y del control simpático vasomotor.",
    functions: [
      "Decusación piramidal: aproximadamente 85–90 % del tracto corticoespinal cruza (cifra de manual)",
      "Núcleos grácil y cuneiforme: tacto fino y propiocepción hacia el lemnisco medial",
      "Núcleo del tracto solitario: gusto e información visceral (barorreceptores, quimiorreceptores)",
      "Control vasomotor simpático (RVLM y CVLM) y ritmo respiratorio (complejo pre-Bötzinger)",
      "Área postrema: órgano circunventricular quimiorreceptor del vómito"
    ],
    connections: [
      "Fibras arcuatas internas desde los núcleos grácil y cuneiforme forman el lemnisco medial",
      "La oliva inferior envía fibras trepadoras al cerebelo por el pedúnculo cerebeloso inferior",
      "Núcleo ambiguo y motor dorsal del vago: salida motora y parasimpática de IX y X",
      "Rafe magno y bulbo rostroventromedial: modulación descendente del dolor"
    ],
    clinical: [
      "Síndrome de Wallenberg (bulbar lateral; PICA o vertebral): hipoestesia termoalgésica facial ipsilateral y corporal contralateral, Horner, disfagia, ataxia, vértigo, hipo",
      "Síndrome bulbar medial (Dejerine): paresia lingual ipsilateral, hemiparesia y pérdida lemniscal contralaterales"
    ],
    facts: [
      { k: "Derivado embrionario", v: "Mielencéfalo" },
      { k: "Pares craneales", v: "IX, X, XI y XII (con núcleos vestibulares y espinal del V)" },
      { k: "Irrigación", v: "Vertebrales, PICA y espinal anterior" }
    ],
    related: ["inferior_olive", "cn9", "cn10", "cn12", "art_vertebrobasilar", "cst"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "superior_colliculus": {
    en: "Superior colliculus",
    short: "Colículo superior del tectum mesencefálico: capas superficiales visuales y profundas multimodales que orientan la mirada y la cabeza (sacadas).",
    description: "El colículo superior forma parte del tectum del mesencéfalo. Sus capas superficiales reciben información visual de la retina y de V1, y las profundas son multimodales. Su función principal es la orientación de la mirada y de la cabeza mediante sacadas.",
    functions: [
      "Orientación de la mirada y de la cabeza (sacadas)",
      "Procesamiento visual en capas superficiales y multimodal en las profundas",
      "Receptor de la salida de la sustancia negra reticulada de los ganglios basales"
    ],
    connections: [
      "Aferencias de la retina (células ganglionares) y de V1",
      "Recibe la salida GABAérgica de la sustancia negra reticulada",
      "Vía tectoespinal hacia centros motores del tronco y la médula"
    ],
    clinical: [
      "Síndrome de Parinaud: lesión dorsal del mesencéfalo (pinealomas) con parálisis de la mirada vertical hacia arriba"
    ],
    facts: [
      { k: "Localización", v: "Tectum del mesencéfalo (colículos superiores)" },
      { k: "Aferencias visuales", v: "Retina y V1" },
      { k: "Función", v: "Orientación de mirada y cabeza (sacadas)" }
    ],
    related: ["midbrain", "inferior_colliculus", "substantia_nigra", "cn2", "v1"],
    source: "01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "inferior_colliculus": {
    en: "Inferior colliculus",
    short: "Colículo inferior del tectum: relé auditivo obligado entre el lemnisco lateral y el cuerpo geniculado medial.",
    description: "El colículo inferior es la segunda estructura del tectum mesencefálico y funciona como relé auditivo obligatorio. Recibe el lemnisco lateral, que viene del complejo olivar superior y los núcleos cocleares, y proyecta al cuerpo geniculado medial del tálamo. La decusación de los pedúnculos cerebelosos superiores ocurre a su nivel.",
    functions: [
      "Relé auditivo obligado de la vía ascendente",
      "Integración de la información auditiva procedente del tronco encefálico",
      "Paso intermedio hacia el geniculado medial y la corteza auditiva primaria"
    ],
    connections: [
      "Lemnisco lateral (desde el complejo olivar superior y los núcleos cocleares) hacia el colículo inferior",
      "Colículo inferior hacia cuerpo geniculado medial y luego a A1 (giro de Heschl)",
      "Los nervios troclear emergen dorsalmente justo por debajo de él"
    ],
    facts: [
      { k: "Vía auditiva", v: "Cóclea, núcleos cocleares, olivar superior, lemnisco lateral, colículo inferior, geniculado medial, A1" },
      { k: "Localización", v: "Tectum del mesencéfalo" }
    ],
    related: ["midbrain", "th_mgn", "a1", "cn8", "superior_colliculus"],
    source: "01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "red_nucleus": {
    en: "Red nucleus",
    short: "Núcleo del tegmento mesencefálico: parte magnocelular (rubroespinal) y parvocelular (circuito dentato-rubro-olivar).",
    description: "El núcleo rojo se localiza en el tegmento del mesencéfalo. Su porción magnocelular origina el tracto rubroespinal, poco desarrollado en humanos, y la parvocelular se proyecta a la oliva inferior por el tracto tegmental central. Recibe además las eferencias del dentado y del interpósito cerebelosos.",
    functions: [
      "Origen del tracto rubroespinal (magnocelular)",
      "Relé del circuito dentato-rubro-olivar (parvocelular)",
      "Participa en la coordinación motora junto con el cerebelo"
    ],
    connections: [
      "Aferencias del dentado e interpósito por el pedúnculo cerebeloso superior (contralateral)",
      "Proyección parvocelular a la oliva inferior vía tracto tegmental central",
      "Tracto rubroespinal hacia la médula espinal"
    ],
    clinical: [
      "Síndrome de Benedikt: parálisis del III ipsilateral con temblor, ataxia o movimientos involuntarios contralaterales",
      "Circuito dentato-rubro-olivar: base del temblor de Holmes"
    ],
    facts: [
      { k: "Porciones", v: "Magnocelular y parvocelular" },
      { k: "Tracto", v: "Rubroespinal (poco desarrollado en humanos)" },
      { k: "Circuito", v: "Dentato-rubro-olivar" }
    ],
    related: ["midbrain", "dentate", "interposed", "inferior_olive", "cerebellar_peduncles"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "vta": {
    en: "Ventral tegmental area",
    short: "Área tegmental ventral (A10): origen de la dopamina mesolímbica y mesocortical, ligada a la recompensa y al error de predicción.",
    description: "El área tegmental ventral (A10) se sitúa en el mesencéfalo ventromedial. Origina las vías dopaminérgicas mesolímbica, hacia núcleo accumbens, amígdala e hipocampo, y mesocortical, hacia la corteza prefrontal. Sus neuronas dopaminérgicas codifican el error de predicción de recompensa.",
    functions: [
      "Error de predicción de recompensa y motivación",
      "Vía mesolímbica: accumbens, amígdala e hipocampo",
      "Vía mesocortical: corteza prefrontal (función ejecutiva, memoria de trabajo)",
      "En algunas neuronas, co-liberación de glutamato y dopamina"
    ],
    connections: [
      "Proyección mesolímbica hacia estriado ventral y amígdala",
      "Proyección mesocortical hacia la corteza prefrontal",
      "Regulada por orexina del hipotálamo lateral"
    ],
    clinical: [
      "Implicada en adicción y esquizofrenia"
    ],
    facts: [
      { k: "Grupo celular", v: "A10" },
      { k: "Neurotransmisor", v: "Dopamina" },
      { k: "Receptores", v: "D1-like (Gs) y D2-like (Gi)" },
      { k: "Localización", v: "Mesencéfalo ventromedial" }
    ],
    related: ["sys_dopamine", "accumbens", "amygdala", "dlpfc", "substantia_nigra", "sys_orexin"],
    source: "01-anatomia/05-tronco-cerebelo.md; 02-celular/04-sinapsis-y-neurotransmisores.md"
  },

  "locus_coeruleus": {
    en: "Locus coeruleus",
    short: "Locus coeruleus (A6): núcleo noradrenérgico pontino con proyección difusa a todo el SNC; alerta, atención y respuesta al estrés.",
    description: "El locus coeruleus se encuentra en el tegmento pontino dorsal rostral, en el suelo del IV ventrículo, y es visible como una mancha azul-negra por su neuromelanina. Es la principal fuente de noradrenalina y proyecta a prácticamente todo el SNC. En humanos tiene aproximadamente 19.000–46.000 neuronas en total (ambos lados), según estereología en 5 cerebros.",
    functions: [
      "Alerta y atención (modos fásico y tónico)",
      "Respuesta al estrés y memoria emocional",
      "Ganancia de la señal cortical y plasticidad",
      "Parte del sistema activador ascendente de la vigilia"
    ],
    connections: [
      "Proyección difusa a corteza, hipocampo, cerebelo y médula",
      "Modulado por las neuronas orexinérgicas del hipotálamo lateral",
      "Integra el SARA junto con otros grupos neuroquímicos"
    ],
    clinical: [
      "Degenera muy precozmente en el Alzheimer (patología tau)",
      "Afectado en el Parkinson (estadio 2 de Braak de α-sinucleína)"
    ],
    facts: [
      { k: "Neurotransmisor", v: "Noradrenalina" },
      { k: "Grupo celular", v: "A6 (grupos A1–A7 en el tronco)" },
      { k: "Neuronas humanas", v: "~19.000–46.000 en total, 5 cerebros (German et al.)" },
      { k: "Receptores", v: "α1 (Gq), α2 (Gi), β1–3 (Gs)" }
    ],
    related: ["sys_noradrenaline", "pons", "neuromodulators", "sys_orexin", "hippocampus"],
    source: "01-anatomia/05-tronco-cerebelo.md; 02-celular/04-sinapsis-y-neurotransmisores.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "raphe": {
    en: "Raphe nuclei",
    short: "Núcleos del rafe (B1–B9): origen de la serotonina; los rostrales proyectan al prosencéfalo y los caudales a la médula.",
    description: "Los núcleos del rafe se distribuyen en la línea media del tronco del encéfalo. Los rostrales, dorsal (B7) y mediano (B8), proyectan al prosencéfalo; los caudales (magno, pálido, oscuro) proyectan a la médula. Constituyen la columna medial serotoninérgica de la formación reticular.",
    functions: [
      "Estado de ánimo y apetito",
      "Ciclo sueño-vigilia",
      "Impulsividad",
      "Modulación del dolor (rafe magno y bulbo rostroventromedial)"
    ],
    connections: [
      "Rostrales (B7, B8): proyección difusa al prosencéfalo",
      "Caudales: proyección a la médula (dolor, control motor)",
      "Regulado por la orexina del hipotálamo lateral"
    ],
    clinical: [
      "Diana de los ISRS a través del transportador SERT",
      "Los núcleos del rafe caudales se afectan en el estadio 2 de Braak del Parkinson"
    ],
    facts: [
      { k: "Neurotransmisor", v: "Serotonina (5-HT)" },
      { k: "Grupos celulares", v: "B1–B9" },
      { k: "Rostrales", v: "Dorsal (B7) y mediano (B8)" },
      { k: "Caudales", v: "Magno, pálido y oscuro" }
    ],
    related: ["sys_serotonin", "neuromodulators", "brainstem", "sys_orexin", "medulla"],
    source: "01-anatomia/05-tronco-cerebelo.md; 02-celular/04-sinapsis-y-neurotransmisores.md"
  },

  "ppn": {
    en: "Pedunculopontine and laterodorsal tegmental nuclei",
    short: "Núcleos pedunculopontino (Ch5) y laterodorsal tegmental (Ch6): colinérgicos de la unión pontomesencefálica, para vigilia, sueño REM y locomoción.",
    description: "Los núcleos pedunculopontino (PPN, Ch5) y laterodorsal tegmental (LDT, Ch6) se sitúan en la unión pontomesencefálica. Son los grupos colinérgicos del tronco que proyectan al tálamo, los ganglios basales y otras áreas del tronco. Forman parte del sistema activador ascendente.",
    functions: [
      "Vigilia y sueño REM",
      "Locomoción (PPN)",
      "Activación talámica dentro del sistema activador reticular ascendente"
    ],
    connections: [
      "Proyecciones colinérgicas al tálamo, ganglios basales y tronco",
      "Parte del SARA con grupos noradrenérgicos, serotoninérgicos, dopaminérgicos e histaminérgicos"
    ],
    clinical: [
      "El PPN es diana de la estimulación cerebral profunda en trastornos de la marcha",
      "Afectado en el estadio 3 de Braak del Parkinson"
    ],
    facts: [
      { k: "Neurotransmisor", v: "Acetilcolina" },
      { k: "Grupos celulares", v: "Ch5 (PPN) y Ch6 (LDT)" },
      { k: "Localización", v: "Unión pontomesencefálica" }
    ],
    related: ["sys_acetylcholine", "brainstem", "thalamus", "basal_ganglia", "neuromodulators"],
    source: "01-anatomia/05-tronco-cerebelo.md; 02-celular/04-sinapsis-y-neurotransmisores.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "inferior_olive": {
    en: "Inferior olive",
    short: "Oliva inferior bulbar: única fuente de fibras trepadoras del cerebelo, que transmiten la señal de error a las células de Purkinje.",
    description: "La oliva inferior está en el bulbo y es la única fuente de fibras trepadoras hacia el cerebelo, que entran por el pedúnculo cerebeloso inferior. Cada célula de Purkinje recibe una fibra trepadora de la oliva contralateral, cuya señal es instructiva o de error. Sus neuronas se sincronizan en parte mediante sinapsis eléctricas.",
    functions: [
      "Origen exclusivo de las fibras trepadoras",
      "Señal de error que produce la espiga compleja de Purkinje",
      "Su coactivación con fibras paralelas induce depresión a largo plazo (modelo de Marr-Albus-Ito)"
    ],
    connections: [
      "Fibras trepadoras a Purkinje, con colaterales a los núcleos cerebelosos profundos",
      "Entrada desde el núcleo rojo parvocelular por el tracto tegmental central",
      "Organización en microzonas acopladas a regiones de los núcleos profundos"
    ],
    clinical: [
      "Circuito dentato-rubro-olivar: base del temblor de Holmes"
    ],
    facts: [
      { k: "Eferencia", v: "Fibras trepadoras (1 por célula de Purkinje, contralateral)" },
      { k: "Vía de entrada al cerebelo", v: "Pedúnculo cerebeloso inferior" },
      { k: "Sinapsis eléctricas", v: "Conexina 36 (Cx36)" }
    ],
    related: ["medulla", "cerebellum", "red_nucleus", "dentate", "cerebellar_peduncles"],
    source: "01-anatomia/05-tronco-cerebelo.md; 02-celular/04-sinapsis-y-neurotransmisores.md"
  },

  // ===================== CEREBELO =====================
  "cerebellum": {
    en: "Cerebellum",
    short: "Cerebelo: ~10 % de la masa encefálica y ~80 % de sus neuronas (69,03 × 10⁹); coordinación, aprendizaje motor y funciones cognitivas.",
    description: "El cerebelo ocupa la fosa craneal posterior, bajo la tienda del cerebelo y dorsal al IV ventrículo, y consta de vermis, zonas paravermianas y hemisferios. Contiene unas 69,03 ± 6,65 × 10⁹ neuronas, aproximadamente el 80 % de las del encéfalo, en cerca del 10 % de la masa encefálica; la mayoría son células granulares. Su superficie cortical desplegada es de unos 1.590 cm², casi el 78 % de la neocorteza.",
    functions: [
      "Coordinación y temporización del movimiento, ganancia de reflejos (VOR)",
      "Aprendizaje motor y adaptación (prismática, condicionamiento palpebral)",
      "Modelos internos que predicen las consecuencias sensoriales",
      "Funciones cognitivas y afectivas (ejecutivas, visuoespaciales, lenguaje)",
      "Corteza de tres capas: molecular, de Purkinje y granular"
    ],
    connections: [
      "Fibras musgosas (puente, médula, vestibulares, reticular) excitan granulares y, vía fibras paralelas, a Purkinje",
      "Fibras trepadoras exclusivamente de la oliva inferior contralateral",
      "La célula de Purkinje (GABA) es la única salida cortical y proyecta a los núcleos profundos",
      "Tres pedúnculos: inferior, medio (solo aferente, el mayor) y superior (principal eferente)"
    ],
    clinical: [
      "Síndrome cerebeloso ipsilateral (las vías cruzan dos veces): ataxia, dismetría, disdiadococinesia, temblor intencional, hipotonía, disartria escándida, nistagmo",
      "Lesión vermiana: ataxia de tronco y de la marcha (alcoholismo: vermis anterior)",
      "Síndrome cognitivo-afectivo cerebeloso (Schmahmann y Sherman 1998), sobre todo por lesiones del lóbulo posterior"
    ],
    facts: [
      { k: "Neuronas", v: "69,03 ± 6,65 × 10⁹ (~80 % del encéfalo; Azevedo et al. 2009)" },
      { k: "Masa", v: "~10 % de la masa encefálica" },
      { k: "Superficie cortical desplegada", v: "~1.590 cm², ≈78 % de la neocorteza (Sereno et al. 2020)" },
      { k: "Células de Purkinje", v: "Del orden de 15 × 10⁶ en humanos (cifra de manual)" },
      { k: "Mapas funcionales", v: "Al menos dos mapas homotópicos del cerebro (Buckner et al. 2011)" }
    ],
    related: ["cb_anterior", "cb_posterior", "cb_vermis", "cb_flocculonodular", "cerebellar_peduncles", "neurons"],
    source: "01-anatomia/05-tronco-cerebelo.md; 01-anatomia/01-organizacion-general.md"
  },

  "cb_anterior": {
    en: "Cerebellar anterior lobe",
    short: "Lóbulo anterior del cerebelo (lobulillos I–V de Larsell), delante de la fisura primaria; espinocerebelo y representación somatomotora.",
    description: "El lóbulo anterior comprende los lobulillos I–V de Larsell y está separado del posterior por la fisura primaria. Pertenece en gran parte al espinocerebelo, con vermis y paravermis. Con conectividad funcional, el lóbulo anterior y el lobulillo VIII se asocian a la red somatomotora.",
    functions: [
      "Postura, marcha y corrección en curso de movimientos de las extremidades",
      "Representación somatomotora del cerebelo",
      "Recibe aferencias espinocerebelosas"
    ],
    connections: [
      "Aferencias espinocerebelosas dorsales por el pedúnculo cerebeloso inferior y ventrales por el superior",
      "Vermis proyecta al fastigio y paravermis al interpósito",
      "Salida hacia núcleo rojo, tálamo VL y núcleos vestibulares y reticulares"
    ],
    clinical: [
      "Lesión del vermis anterior en el alcoholismo: ataxia de tronco y de la marcha",
      "Las lesiones del lóbulo anterior producen solo cambios cognitivos menores"
    ],
    facts: [
      { k: "Lobulillos", v: "I–V de Larsell" },
      { k: "Límite", v: "Fisura primaria (con el lóbulo posterior)" },
      { k: "Red asociada", v: "Somatomotora (Buckner et al. 2011)" }
    ],
    related: ["cerebellum", "cb_vermis", "interposed", "fastigial", "net_somatomotor"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "cb_posterior": {
    en: "Cerebellar posterior lobe (hemispheres, Crus I/II)",
    short: "Lóbulo posterior (lobulillos VI–IX): hemisferios con Crus I y II, cerebrocerebelo ligado a planificación motora y cognición.",
    description: "El lóbulo posterior abarca los lobulillos VI–IX: lobulillo simple (VI), Crus I y Crus II (VIIA), VIIB, VIII y IX (amígdala cerebelosa y úvula). Hay una fisura horizontal entre Crus I y Crus II. Los hemisferios laterales forman el cerebrocerebelo y se asocian con las redes frontoparietal y por defecto.",
    functions: [
      "Planificación y temporización motora y aprendizaje motor",
      "Funciones cognitivas (ejecutivas, visuoespaciales, lenguaje) y afectivas",
      "Conectividad con las redes de asociación cerebrales"
    ],
    connections: [
      "Corteza cerebral, vía puente y pedúnculo cerebeloso medio, hacia el hemisferio cerebeloso",
      "Hemisferio al dentado, luego tálamo VL y de ahí a corteza motora, prefrontal y parietal",
      "Crus I/II asociados a las redes frontoparietal y por defecto"
    ],
    clinical: [
      "Las lesiones del lóbulo posterior causan el síndrome cognitivo-afectivo cerebeloso",
      "Síndrome cerebeloso ipsilateral: dismetría, disdiadococinesia, temblor intencional"
    ],
    facts: [
      { k: "Lobulillos", v: "VI–IX (Crus I y II en VIIA)" },
      { k: "Núcleo profundo", v: "Dentado" },
      { k: "Divisiones funcional", v: "Cerebrocerebelo (neocerebelo)" }
    ],
    related: ["cerebellum", "dentate", "net_frontoparietal", "net_default", "cerebellar_peduncles"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "cb_vermis": {
    en: "Cerebellar vermis",
    short: "Vermis: zona cerebelosa de la línea media; proyecta al fastigio y controla postura y marcha de tronco.",
    description: "El vermis ocupa la línea media del cerebelo y, junto con la paravermis, forma el espinocerebelo (paleocerebelo). Su núcleo profundo es el fastigio, mientras que la paravermis se proyecta al interpósito. Participa en la postura y la marcha.",
    functions: [
      "Postura y marcha",
      "Corrección en curso de movimientos del tronco y las extremidades",
      "Integra aferencias de la médula espinal y de vías vestibuloespinal y reticuloespinal"
    ],
    connections: [
      "Aferencias de la médula espinal (espinocerebelosas)",
      "Proyección al núcleo del fastigio",
      "Salida hacia núcleos vestibulares y formación reticular"
    ],
    clinical: [
      "Lesión vermiana: ataxia de tronco y de la marcha",
      "En el alcoholismo se afecta el vermis anterior"
    ],
    facts: [
      { k: "Núcleo profundo", v: "Fastigio" },
      { k: "División funcional", v: "Espinocerebelo (paleocerebelo)" },
      { k: "Posición", v: "Línea media" }
    ],
    related: ["cerebellum", "fastigial", "cb_anterior", "cb_flocculonodular", "medulla"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "cb_flocculonodular": {
    en: "Flocculonodular lobe",
    short: "Lóbulo floculonodular (lobulillo X: nódulo y flóculos): vestibulocerebelo para equilibrio, reflejo vestíbulo-ocular y seguimiento ocular.",
    description: "El lóbulo floculonodular, lobulillo X, está separado del resto por la fisura posterolateral y forma el vestibulocerebelo (arquicerebelo). Recibe aferencias vestibulares y visuales y proyecta directamente a los núcleos vestibulares, además de al fastigio. Incluye células en cepillo unipolares.",
    functions: [
      "Equilibrio",
      "Reflejo vestíbulo-ocular",
      "Seguimiento ocular"
    ],
    connections: [
      "Aferencias vestibulares y visuales",
      "Proyección directa a los núcleos vestibulares",
      "Núcleo profundo: fastigio"
    ],
    clinical: [
      "La disfunción produce alteración del equilibrio y nistagmo (síndrome cerebeloso)"
    ],
    facts: [
      { k: "Lobulillo", v: "X (nódulo y flóculos)" },
      { k: "Límite", v: "Fisura posterolateral" },
      { k: "División funcional", v: "Vestibulocerebelo (arquicerebelo)" }
    ],
    related: ["cerebellum", "cn8", "fastigial", "cb_vermis", "medulla"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "dentate": {
    en: "Dentate nucleus",
    short: "Núcleo dentado: el más lateral de los núcleos cerebelosos profundos; salida del cerebrocerebelo hacia tálamo VL y núcleo rojo.",
    description: "El dentado es el más lateral de los núcleos cerebelosos profundos (de medial a lateral: fastigio, globoso, emboliforme, dentado). Recibe de los hemisferios laterales y envía su salida por el pedúnculo cerebeloso superior al núcleo rojo y al tálamo VL contralaterales. De ahí llega a corteza motora y a áreas prefrontales y parietales.",
    functions: [
      "Planificación y temporización motora",
      "Aprendizaje motor",
      "Funciones cognitivas a través de la proyección a corteza prefrontal y parietal"
    ],
    connections: [
      "Aferencia inhibitoria GABAérgica de las células de Purkinje de los hemisferios",
      "Eferencia por el pedúnculo cerebeloso superior a tálamo VL y núcleo rojo contralaterales",
      "Parte del circuito dentato-rubro-olivar"
    ],
    clinical: [
      "El circuito dentato-rubro-olivar se implica en el temblor de Holmes",
      "Lesión del cerebrocerebelo: dismetría y temblor intencional ipsilaterales"
    ],
    facts: [
      { k: "Posición", v: "Núcleo cerebeloso más lateral" },
      { k: "División funcional", v: "Cerebrocerebelo (neocerebelo)" },
      { k: "Pedúnculo", v: "Superior (brachium conjunctivum)" }
    ],
    related: ["cerebellum", "cb_posterior", "red_nucleus", "th_vavl", "cerebellar_peduncles"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "interposed": {
    en: "Interposed nucleus (emboliform and globose)",
    short: "Núcleo interpósito (emboliforme y globoso): núcleo profundo de la paravermis, ligado al espinocerebelo y a la vía hacia el núcleo rojo.",
    description: "El interpósito reúne el núcleo emboliforme y el globoso y recibe la proyección de la paravermis (zona intermedia) del espinocerebelo. Su salida va, por el pedúnculo cerebeloso superior, al núcleo rojo y al tálamo VL contralaterales.",
    functions: [
      "Postura y marcha",
      "Corrección en curso de movimientos de las extremidades",
      "Relé del espinocerebelo hacia el núcleo rojo y el tálamo"
    ],
    connections: [
      "Aferencia de la paravermis (Purkinje GABAérgicas)",
      "Eferencia al núcleo rojo y al tálamo VL contralaterales por el pedúnculo cerebeloso superior",
      "Colaterales de fibras musgosas y trepadoras"
    ],
    clinical: [
      "Lesión espinocerebelosa: ataxia de la marcha y dismetría ipsilateral"
    ],
    facts: [
      { k: "Componentes", v: "Emboliforme + globoso" },
      { k: "Aferencia cortical", v: "Paravermis (zona intermedia)" },
      { k: "Mnemotecnia", v: "Fastigio, globoso, emboliforme, dentado (medial a lateral)" }
    ],
    related: ["cerebellum", "red_nucleus", "th_vavl", "cb_anterior", "fastigial"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "fastigial": {
    en: "Fastigial nucleus",
    short: "Núcleo del fastigio: el más medial de los núcleos cerebelosos profundos; recibe del vermis y proyecta a núcleos vestibulares y formación reticular.",
    description: "El núcleo del fastigio es el más medial de los núcleos cerebelosos profundos. Recibe el vermis del espinocerebelo y participa en el vestibulocerebelo. Sus eferencias alcanzan los núcleos vestibulares y la formación reticular.",
    functions: [
      "Postura y marcha de tronco",
      "Equilibrio con el vestibulocerebelo",
      "Salida del vermis hacia vías vestibuloespinal y reticuloespinal"
    ],
    connections: [
      "Aferencia del vermis (Purkinje GABAérgicas)",
      "Eferencia a núcleos vestibulares y formación reticular",
      "Relación con el lóbulo floculonodular"
    ],
    clinical: [
      "Lesión vermiana y del fastigio: ataxia de tronco y de la marcha"
    ],
    facts: [
      { k: "Posición", v: "Núcleo profundo más medial" },
      { k: "Aferencia cortical", v: "Vermis" },
      { k: "Mnemotecnia", v: "Fat Guys Eat Doughnuts (fastigio, globoso, emboliforme, dentado)" }
    ],
    related: ["cerebellum", "cb_vermis", "cb_flocculonodular", "interposed", "medulla"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  // ===================== PARES CRANEALES =====================
  "cranial_nerves": {
    en: "Cranial nerves",
    short: "Los 12 pares craneales: núcleos del III al XII en el tronco, organizados en columnas funcionales; I y II pertenecen al prosencéfalo.",
    description: "Los doce pares craneales comprenden el olfatorio (telencéfalo) y el óptico (diencéfalo) junto con los pares III a XII, cuyos núcleos están en el tronco. Los núcleos se organizan en columnas funcionales a ambos lados del surco limitante, con las motoras en posición medial y las sensitivas en posición lateral. Las columnas son ESG, EVE, EVG (parasimpática), aferente visceral (núcleo del tracto solitario), ASG (trigémino) y ASE (vestibulococlear).",
    functions: [
      "Sensibilidad especial: olfato, visión, audición, equilibrio y gusto",
      "Motilidad ocular y masticación",
      "Mímica facial, fonación, deglución y movimiento de la lengua",
      "Control parasimpático de pupila, glándulas y vísceras",
      "Sensibilidad general de cara, meninges y vísceras"
    ],
    connections: [
      "Origen aparente: III en fosa interpeduncular; IV dorsal bajo los colículos inferiores; V en la cara lateral del puente",
      "VI a VIII en el surco bulbopontino",
      "IX a XI en el surco retroolivar o postolivar; XII en el surco preolivar",
      "I y II son prolongaciones del SNC (bulbo olfatorio y retina)"
    ],
    clinical: [
      "Síndromes cruzados del tronco: par craneal ipsilateral con vías largas contralaterales",
      "Lesión del XII: la lengua se desvía hacia el lado lesionado",
      "Wallenberg, Weber, Millard-Gubler y Dejerine se definen por combinaciones de afectación de pares craneales"
    ],
    facts: [
      { k: "Columnas funcionales", v: "ESG, EVE, EVG, AV, ASG, ASE" },
      { k: "Núcleos en el tronco", v: "Pares III a XII" },
      { k: "Único dorsal y completamente decusado", v: "IV (troclear)" }
    ],
    related: ["brainstem", "cn1", "cn2", "cn3", "cn5", "cn10"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn1": {
    en: "Olfactory nerve (CN I)",
    short: "I par, olfatorio: aferente sensitivo especial (ASE) desde el bulbo olfatorio por la lámina cribosa; vía sin relevo obligatorio en el tálamo.",
    description: "El nervio olfatorio es sensitivo (ASE) y su origen está en el bulbo olfatorio, que pertenece al telencéfalo. Sale por la lámina cribosa del etmoides. Es el único sentido cuya vía principal no hace relevo obligatorio en el tálamo antes de la corteza primaria.",
    functions: [
      "Olfato",
      "Acceso directo a estructuras límbicas (emoción y memoria)",
      "Aferencia a la corteza piriforme y orbitofrontal (valor hedónico y sabor)"
    ],
    connections: [
      "Neuronas receptoras olfatorias, bulbo olfatorio (glomérulos) y tracto olfatorio",
      "Corteza piriforme, núcleo olfatorio anterior, amígdala cortical y corteza entorrinal",
      "Hacia orbitofrontal por vía directa o por el tálamo mediodorsal"
    ],
    clinical: [
      "En el Parkinson la hiposmia es un síntoma premotor (afectación del bulbo olfatorio)"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ASE (sensitivo)" },
      { k: "Origen", v: "Bulbo olfatorio (telencéfalo)" },
      { k: "Salida del cráneo", v: "Lámina cribosa del etmoides" }
    ],
    related: ["cranial_nerves", "entorhinal", "amygdala", "ofc", "net_limbic"],
    source: "01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "cn2": {
    en: "Optic nerve (CN II)",
    short: "II par, óptico: tracto del SNC de células ganglionares retinianas hacia CGL, colículo superior, pretectum y NSQ; sale por el conducto óptico.",
    description: "El nervio óptico es sensitivo (ASE) y es en realidad un tracto del SNC, formado por axones de las células ganglionares de la retina. Sale por el conducto óptico y tras el quiasma, con decusación de las fibras nasales, continúa como tracto óptico. Sus dianas son el cuerpo geniculado lateral, el colículo superior, el pretectum y el núcleo supraquiasmático.",
    functions: [
      "Visión",
      "Reflejo pupilar (pretectum)",
      "Orientación ocular (colículo superior)",
      "Ritmos circadianos (NSQ, células con melanopsina)"
    ],
    connections: [
      "Retina, nervio óptico, quiasma y tracto óptico",
      "Núcleo geniculado lateral, radiaciones ópticas y V1 (área 17)",
      "Colículo superior, pretectum y núcleo supraquiasmático"
    ],
    clinical: [
      "Neuritis óptica: manifestación típica de la esclerosis múltiple",
      "Lesiones de la vía óptica producen defectos campimétricos"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ASE (sensitivo; tracto del SNC)" },
      { k: "Origen", v: "Células ganglionares retinianas" },
      { k: "Salida del cráneo", v: "Conducto óptico" }
    ],
    related: ["cranial_nerves", "optic_radiation", "th_lgn", "superior_colliculus", "v1"],
    source: "01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn3": {
    en: "Oculomotor nerve (CN III)",
    short: "III par, oculomotor (ESG y EVG): núcleo oculomotor y Edinger-Westphal; mueve cuatro músculos extraoculares y el elevador del párpado; pupila.",
    description: "El nervio oculomotor es motor somático (ESG) y parasimpático (EVG) y nace del núcleo oculomotor y del núcleo de Edinger-Westphal en el mesencéfalo. Emerge en la fosa interpeduncular y sale por la fisura orbitaria superior. Inerva los músculos rectos superior, inferior y medial, el oblicuo inferior y el elevador del párpado, y media la miosis y la acomodación.",
    functions: [
      "Movimiento ocular por los rectos superior, inferior, medial y el oblicuo inferior",
      "Elevación del párpado",
      "Miosis y acomodación (parasimpático, vía ganglio ciliar)"
    ],
    connections: [
      "Núcleo oculomotor y Edinger-Westphal en el mesencéfalo",
      "El parasimpático pupilar hace relevo en el ganglio ciliar",
      "Interneuronas del abducens, vía FLM, coordinan la mirada conjugada"
    ],
    clinical: [
      "Síndrome de Weber: parálisis del III (ojo abajo y afuera, ptosis, midriasis) con hemiparesia contralateral",
      "Síndrome de Benedikt: parálisis del III con temblor o ataxia contralateral"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ESG + EVG" },
      { k: "Núcleos", v: "Oculomotor y Edinger-Westphal (mesencéfalo)" },
      { k: "Salida del cráneo", v: "Fisura orbitaria superior" },
      { k: "Origen aparente", v: "Fosa interpeduncular" }
    ],
    related: ["cranial_nerves", "midbrain", "cn4", "cn6", "red_nucleus"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn4": {
    en: "Trochlear nerve (CN IV)",
    short: "IV par, troclear (ESG): único par que sale por la cara dorsal y decusa por completo; inerva el oblicuo superior.",
    description: "El nervio troclear es motor somático (ESG) y su núcleo está en el mesencéfalo. Es el único par craneal que emerge por la cara dorsal del tronco y que decusa completo, saliendo bajo los colículos inferiores. Sale del cráneo por la fisura orbitaria superior para inervar el oblicuo superior.",
    functions: [
      "Músculo oblicuo superior",
      "Intorsión ocular",
      "Descenso del ojo en aducción"
    ],
    connections: [
      "Núcleo troclear en el mesencéfalo",
      "Decusación completa antes de emerger dorsalmente",
      "Trayecto a la órbita por la fisura orbitaria superior"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ESG" },
      { k: "Núcleo", v: "Troclear (mesencéfalo)" },
      { k: "Salida del cráneo", v: "Fisura orbitaria superior" },
      { k: "Origen aparente", v: "Dorsal, bajo los colículos inferiores" }
    ],
    related: ["cranial_nerves", "midbrain", "inferior_colliculus", "cn3", "cn6"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "cn5": {
    en: "Trigeminal nerve (CN V)",
    short: "V par, trigémino (ASG y EVE): sensibilidad de cara y meninges y músculos masticadores; tres ramas con salidas craneales distintas.",
    description: "El trigémino combina fibras sensitivas generales (ASG) y motoras branquiales (EVE). Sus núcleos son el sensitivo principal (puente), el espinal (puente, bulbo y médula), el mesencefálico (propiocepción, con somas dentro del SNC) y el motor (puente). Emerge por la cara lateral del puente y se divide en V1, V2 y V3.",
    functions: [
      "Sensibilidad facial y de las meninges",
      "Músculos masticadores",
      "Dolor y temperatura de la cara (núcleo espinal)",
      "Propiocepción (núcleo mesencefálico)"
    ],
    connections: [
      "Núcleos trigeminales hacia el VPM del tálamo y de ahí a S1",
      "Núcleo espinal se extiende de puente a médula",
      "Inervación sensitiva principal de la duramadre"
    ],
    clinical: [
      "Síndrome de Wallenberg: hipoestesia termoalgésica facial ipsilateral por afectación del núcleo espinal del V"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ASG + EVE" },
      { k: "Salida V1", v: "Fisura orbitaria superior" },
      { k: "Salida V2", v: "Agujero redondo" },
      { k: "Salida V3", v: "Agujero oval" },
      { k: "Origen aparente", v: "Cara lateral del puente" }
    ],
    related: ["cranial_nerves", "pons", "th_vp", "s1", "medulla"],
    source: "01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn6": {
    en: "Abducens nerve (CN VI)",
    short: "VI par, abducens (ESG): núcleo pontino que inerva el recto lateral e interneuronas que vía FLM coordinan la mirada conjugada con el III contralateral.",
    description: "El nervio abducens es motor somático (ESG) y su núcleo se encuentra en el puente, rodeado por la rodilla interna del facial, que forma el colículo facial en el suelo del IV ventrículo. Emerge en el surco bulbopontino y sale por la fisura orbitaria superior. Inerva el recto lateral, y sus interneuronas, por el FLM, activan el III contralateral.",
    functions: [
      "Músculo recto lateral",
      "Abducción ocular",
      "Mirada conjugada horizontal vía FLM y núcleo oculomotor contralateral"
    ],
    connections: [
      "Núcleo abducens en el puente",
      "Interneuronas, fascículo longitudinal medial y III contralateral",
      "Relacionado con la FRPP (centro de la mirada horizontal)"
    ],
    clinical: [
      "Síndrome de Millard-Gubler: paresia del VI y del VII ipsilateral con hemiparesia contralateral",
      "Oftalmoplejía internuclear por lesión del FLM"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ESG" },
      { k: "Núcleo", v: "Abducens (puente)" },
      { k: "Salida del cráneo", v: "Fisura orbitaria superior" },
      { k: "Origen aparente", v: "Surco bulbopontino" }
    ],
    related: ["cranial_nerves", "pons", "cn3", "cn7", "fourth_ventricle"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn7": {
    en: "Facial nerve (CN VII)",
    short: "VII par, facial (EVE, EVG, AVE, ASG): mímica facial, estapedio, glándulas lagrimal y salivales y gusto de los 2/3 anteriores de la lengua.",
    description: "El facial es un nervio mixto con componentes branquiomotor (EVE), parasimpático (EVG), gustativo (AVE) y sensitivo general (ASG). Sus núcleos son el motor facial en el puente, el salival superior y el del tracto solitario para el gusto de los dos tercios anteriores de la lengua, vía cuerda del tímpano. Entra por el conducto auditivo interno y sale por el agujero estilomastoideo.",
    functions: [
      "Músculos de la mímica facial y estapedio",
      "Glándulas lagrimal, submandibular y sublingual",
      "Gusto de los 2/3 anteriores de la lengua"
    ],
    connections: [
      "Núcleo motor facial en el puente; su rodilla interna rodea el VI",
      "Núcleo salival superior (parasimpático)",
      "Núcleo del tracto solitario (gusto) por la cuerda del tímpano"
    ],
    clinical: [
      "Síndrome de Millard-Gubler: parálisis facial periférica con paresia del VI y hemiparesia contralateral"
    ],
    facts: [
      { k: "Tipo de fibras", v: "EVE + EVG + AVE + ASG" },
      { k: "Núcleos", v: "Motor facial (puente), salival superior, NTS" },
      { k: "Salida del cráneo", v: "Conducto auditivo interno, agujero estilomastoideo" },
      { k: "Origen aparente", v: "Surco bulbopontino" }
    ],
    related: ["cranial_nerves", "pons", "cn6", "cn8", "fourth_ventricle"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn8": {
    en: "Vestibulocochlear nerve (CN VIII)",
    short: "VIII par, vestibulococlear (ASE): audición y equilibrio; núcleos cocleares (2) y vestibulares (4); sale por el conducto auditivo interno.",
    description: "El nervio vestibulococlear es sensitivo especial (ASE) y está formado por las raíces coclear y vestibular. Sus núcleos son los cocleares, dorsal y ventral, y los cuatro vestibulares, en el tegmento pontino. Emerge en el surco bulbopontino y pasa por el conducto auditivo interno.",
    functions: [
      "Audición",
      "Equilibrio",
      "Aferencia al vestibulocerebelo y a los núcleos vestibulares"
    ],
    connections: [
      "Núcleos cocleares, complejo olivar superior, lemnisco lateral, colículo inferior, geniculado medial y A1",
      "Núcleos vestibulares conectados con el flóculo y el nódulo del cerebelo",
      "Cóclea con tonotopía en la membrana basilar"
    ],
    clinical: [
      "En el síndrome de Wallenberg aparecen vértigo y nistagmo por afectación vestibular"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ASE" },
      { k: "Núcleos", v: "Cocleares (dorsal y ventral) y vestibulares (4)" },
      { k: "Salida del cráneo", v: "Conducto auditivo interno" },
      { k: "Origen aparente", v: "Surco bulbopontino" }
    ],
    related: ["cranial_nerves", "pons", "inferior_colliculus", "a1", "cb_flocculonodular", "cn7"],
    source: "01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn9": {
    en: "Glossopharyngeal nerve (CN IX)",
    short: "IX par, glosofaríngeo (EVE, EVG, AVG/AVE, ASG): estilofaríngeo, parótida, gusto y sensibilidad del 1/3 posterior de la lengua, seno y cuerpo carotídeo.",
    description: "El glosofaríngeo es un nervio mixto con núcleos en el ambiguo, el salival inferior, el núcleo del tracto solitario y el espinal del V. Sale del cráneo por el agujero yugular y emerge en el surco retroolivar o postolivar. Inerva el estilofaríngeo y la parótida (vía ganglio ótico), y recoge el gusto y la sensibilidad del tercio posterior de la lengua y la información del seno y el cuerpo carotídeo.",
    functions: [
      "Músculo estilofaríngeo",
      "Parótida (parasimpático vía ganglio ótico)",
      "Gusto y sensibilidad del 1/3 posterior de la lengua",
      "Información de barorreceptores y quimiorreceptores (seno y cuerpo carotídeo)"
    ],
    connections: [
      "Núcleo ambiguo (motor) y salival inferior (parasimpático)",
      "Núcleo del tracto solitario: gusto y aferencias viscerales",
      "Núcleo espinal del trigémino para la sensibilidad general"
    ],
    clinical: [
      "Afectación en el síndrome de Wallenberg (disfagia por núcleo ambiguo)",
      "En el Parkinson, el núcleo motor dorsal de IX y X es el primero en acumular α-sinucleína (estadio 1)"
    ],
    facts: [
      { k: "Tipo de fibras", v: "EVE + EVG + AVG/AVE + ASG" },
      { k: "Núcleos", v: "Ambiguo, salival inferior, NTS, espinal del V" },
      { k: "Salida del cráneo", v: "Agujero yugular" },
      { k: "Origen aparente", v: "Surco retroolivar" }
    ],
    related: ["cranial_nerves", "medulla", "cn10", "cn11", "operculum"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn10": {
    en: "Vagus nerve (CN X)",
    short: "X par, vago (EVE, EVG, AVG, ASG): faringe, laringe, parasimpático torácico-abdominal hasta el ángulo esplénico y sensibilidad visceral.",
    description: "El vago es un nervio mixto con núcleos en el ambiguo, el motor dorsal del vago, el núcleo del tracto solitario y el espinal del V. Sale por el agujero yugular. Inerva faringe y laringe (fonación), da parasimpático al tórax y al abdomen hasta el ángulo esplénico del colon y recoge la sensibilidad visceral.",
    functions: [
      "Músculos de faringe y laringe (fonación)",
      "Parasimpático torácico y abdominal (hasta el ángulo esplénico del colon)",
      "Sensibilidad visceral",
      "Parasimpático cardiaco (núcleo ambiguo)"
    ],
    connections: [
      "Núcleo ambiguo (motor branquial y parasimpático cardiaco)",
      "Núcleo motor dorsal del vago (parasimpático visceral)",
      "Núcleo del tracto solitario (barorreceptores, quimiorreceptores)"
    ],
    clinical: [
      "Síndrome de Wallenberg: disfagia y disfonía por afectación del núcleo ambiguo",
      "Parkinson: el núcleo motor dorsal del vago se afecta en el estadio 1 de Braak"
    ],
    facts: [
      { k: "Tipo de fibras", v: "EVE + EVG + AVG + ASG" },
      { k: "Núcleos", v: "Ambiguo, motor dorsal del vago, NTS, espinal del V" },
      { k: "Salida del cráneo", v: "Agujero yugular" },
      { k: "Origen aparente", v: "Surco retroolivar" }
    ],
    related: ["cranial_nerves", "medulla", "cn9", "cn11", "insula"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "cn11": {
    en: "Accessory nerve (CN XI)",
    short: "XI par, accesorio espinal (EVE/ESG, discutido): núcleo espinal accesorio C1–C5/6; esternocleidomastoideo y trapecio.",
    description: "El nervio accesorio espinal se clasifica como EVE o ESG, un punto discutido. Su núcleo, el espinal accesorio, se extiende de C1 a C5/6. Sale del cráneo por el agujero yugular e inerva el esternocleidomastoideo y el trapecio. Su origen aparente está en el surco retroolivar o postolivar.",
    functions: [
      "Músculo esternocleidomastoideo",
      "Músculo trapecio",
      "Movimientos de la cabeza y del hombro"
    ],
    connections: [
      "Núcleo espinal accesorio en la médula cervical (C1–C5/6)",
      "Ascenso por el foramen magno y salida por el agujero yugular"
    ],
    facts: [
      { k: "Tipo de fibras", v: "EVE/ESG (discutido)" },
      { k: "Núcleo", v: "Espinal accesorio (C1–C5/6)" },
      { k: "Salida del cráneo", v: "Agujero yugular" },
      { k: "Origen aparente", v: "Surco retroolivar o postolivar" }
    ],
    related: ["cranial_nerves", "medulla", "cn9", "cn10", "cn12"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },

  "cn12": {
    en: "Hypoglossal nerve (CN XII)",
    short: "XII par, hipogloso (ESG): núcleo bulbar que inerva los músculos de la lengua; su lesión desvía la lengua hacia el lado lesionado.",
    description: "El nervio hipogloso es motor somático (ESG) y su núcleo está en el bulbo. Emerge por el surco preolivar y sale del cráneo por el conducto del hipogloso. Inerva los músculos de la lengua.",
    functions: [
      "Músculos de la lengua",
      "Movimiento de la lengua",
      "Participación en la articulación y la deglución"
    ],
    connections: [
      "Núcleo hipogloso en el bulbo",
      "Origen aparente en el surco preolivar"
    ],
    clinical: [
      "Lesión del XII: desviación de la lengua hacia el lado lesionado",
      "Síndrome bulbar medial (Dejerine): paresia lingual ipsilateral con hemiparesia contralateral",
      "La ELA afecta a los núcleos motores del tronco"
    ],
    facts: [
      { k: "Tipo de fibras", v: "ESG" },
      { k: "Núcleo", v: "Hipogloso (bulbo)" },
      { k: "Salida del cráneo", v: "Conducto del hipogloso" },
      { k: "Origen aparente", v: "Surco preolivar" }
    ],
    related: ["cranial_nerves", "medulla", "cn10", "cn11", "cst"],
    source: "01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  // ===================== NEUROMODULADORES =====================
  "neuromodulators": {
    en: "Neuromodulatory systems",
    short: "Sistemas neuromoduladores: núcleos pequeños con proyecciones difusas que cambian el estado global del cerebro (vigilia, atención, motivación).",
    description: "La neuromodulación actúa durante cientos de milisegundos hasta minutos, con frecuencia por transmisión de volumen desde varicosidades axónicas. Estos sistemas surgen de núcleos pequeños del tronco, el hipotálamo y el prosencéfalo basal, de unos miles a decenas o centenares de miles de neuronas, que proyectan de forma muy divergente. Incluyen dopamina, noradrenalina, serotonina, acetilcolina muscarínica, histamina y neuropéptidos como la orexina.",
    functions: [
      "Cambiar el estado global del cerebro: vigilia, atención y motivación",
      "Mantener la vigilia dentro del sistema activador reticular ascendente",
      "Modular circuitos mediante receptores metabotrópicos (proteínas G)",
      "Co-liberación con transmisores clásicos"
    ],
    connections: [
      "Dopamina: sustancia negra compacta (A9), VTA (A10) y arcuato (A12)",
      "Noradrenalina: locus coeruleus (A6); serotonina: rafe (B1–B9)",
      "Acetilcolina: prosencéfalo basal, PPN y LDT; histamina: tuberomamilar",
      "Orexina del hipotálamo lateral estabiliza la vigilia proyectando a LC, rafe, TMN, VTA y corteza"
    ],
    clinical: [
      "Parkinson: degeneración dopaminérgica nigroestriatal",
      "Alzheimer: degeneración del núcleo basal colinérgico y del locus coeruleus",
      "Narcolepsia tipo 1: pérdida de orexina",
      "Antihistamínicos H1 que cruzan la BHE producen somnolencia"
    ],
    facts: [
      { k: "Sistemas", v: "Dopamina, noradrenalina, serotonina, acetilcolina, histamina, orexina" },
      { k: "Receptores", v: "Mayoría metabotrópicos (GPCR)" },
      { k: "Escala temporal", v: "Cientos de ms a minutos" },
      { k: "Tamaño de los núcleos", v: "De unos miles a decenas o centenares de miles de neuronas" }
    ],
    related: ["sys_dopamine", "sys_serotonin", "sys_noradrenaline", "sys_acetylcholine", "sys_histamine", "sys_orexin"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md"
  },

  "sys_dopamine": {
    en: "Dopamine system",
    short: "Dopamina (SNc A9, VTA A10, arcuato A12): vías nigroestriada, mesolímbica, mesocortical y tuberoinfundibular; movimiento, recompensa y prolactina.",
    description: "La dopamina se sintetiza a partir de tirosina por la tirosina hidroxilasa, enzima limitante. Sus grupos son la sustancia negra compacta (A9), el área tegmental ventral (A10) y el núcleo arcuato del hipotálamo (A12). Actúa sobre receptores D1-like (D1, D5; Gs, aumentan AMPc) y D2-like (D2, D3, D4; Gi, reducen AMPc), y se termina por DAT, MAO y COMT.",
    functions: [
      "Nigroestriatal: control motor y aprendizaje de hábitos",
      "Mesolímbica: recompensa y error de predicción",
      "Mesocortical: función ejecutiva y memoria de trabajo",
      "Tuberoinfundibular: inhibe la prolactina"
    ],
    connections: [
      "Nigroestriatal: sustancia negra compacta hacia estriado dorsal",
      "Mesolímbica: VTA hacia accumbens, amígdala e hipocampo; mesocortical: VTA hacia corteza prefrontal",
      "Tuberoinfundibular: arcuato hacia eminencia media",
      "En los ganglios basales, vía directa (D1, facilita) e indirecta (D2, inhibe)"
    ],
    clinical: [
      "Parkinson: pérdida de neuronas dopaminérgicas de la sustancia negra compacta (α-sinucleína, cuerpos de Lewy), con bradicinesia, rigidez y temblor",
      "Implicada en adicción y esquizofrenia (VTA)"
    ],
    facts: [
      { k: "Síntesis", v: "Tirosina, tirosina hidroxilasa, L-DOPA, DOPA descarboxilasa" },
      { k: "Receptores", v: "D1-like (D1, D5; Gs) y D2-like (D2, D3, D4; Gi)" },
      { k: "Grupos celulares", v: "A9 (SNc), A10 (VTA), A12 (arcuato)" },
      { k: "Terminación", v: "DAT, MAO y COMT" }
    ],
    related: ["substantia_nigra", "vta", "caudate", "putamen", "accumbens", "neuromodulators"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "sys_serotonin": {
    en: "Serotonin system",
    short: "Serotonina (5-HT) de los núcleos del rafe B1–B9: proyección difusa que modula estado de ánimo, sueño, apetito, impulsividad y dolor.",
    description: "La serotonina se sintetiza a partir de triptófano por la triptófano hidroxilasa 2 en el cerebro. Existen 14 subtipos de receptor en 7 familias; el 5-HT₃ es ionotrópico y los demás metabotrópicos. Sus neuronas se concentran en los núcleos del rafe (B1–B9), con proyección difusa.",
    functions: [
      "Estado de ánimo",
      "Sueño y vigilia",
      "Apetito e impulsividad",
      "Modulación del dolor"
    ],
    connections: [
      "Rafe rostral (dorsal B7, mediano B8) hacia el prosencéfalo",
      "Rafe caudal hacia la médula (dolor, control motor)",
      "Modulada por la orexina del hipotálamo lateral"
    ],
    clinical: [
      "Diana de los ISRS (transportador SERT)",
      "Los psicodélicos actúan sobre el receptor 5-HT₂A"
    ],
    facts: [
      { k: "Síntesis", v: "Triptófano, triptófano hidroxilasa 2, 5-HTP" },
      { k: "Receptores", v: "14 subtipos en 7 familias; 5-HT₃ ionotrópico" },
      { k: "Núcleos", v: "Rafe B1–B9 (dorsal, mediano, magno, pálido, oscuro)" },
      { k: "Terminación", v: "SERT; MAO-A" }
    ],
    related: ["raphe", "neuromodulators", "brainstem", "sys_orexin", "sys_noradrenaline"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md"
  },

  "sys_noradrenaline": {
    en: "Noradrenaline system",
    short: "Noradrenalina del locus coeruleus (A6) y grupos A1–A7: alerta, vigilia, atención, estrés y ganancia de la señal cortical.",
    description: "La noradrenalina se sintetiza a partir de dopamina por la dopamina β-hidroxilasa. Su fuente principal es el locus coeruleus, con proyección difusa a todo el SNC, más los grupos A1–A7 del tronco. Actúa por receptores α1 (Gq), α2 (Gi, autorreceptor) y β1–3 (Gs), y se termina por NET, MAO y COMT.",
    functions: [
      "Alerta y vigilia",
      "Atención (modos fásico y tónico)",
      "Respuesta al estrés",
      "Ganancia de la señal cortical y memoria emocional"
    ],
    connections: [
      "Locus coeruleus hacia corteza, hipocampo, cerebelo y médula",
      "Componente del SARA",
      "Regulado por la orexina del hipotálamo lateral"
    ],
    clinical: [
      "El locus coeruleus degenera muy precozmente en el Alzheimer y afecta al Parkinson",
      "La adrenalina deriva de la noradrenalina (PNMT) en los grupos C1–C3 del bulbo"
    ],
    facts: [
      { k: "Síntesis", v: "Dopamina, dopamina β-hidroxilasa" },
      { k: "Receptores", v: "α1 (Gq), α2 (Gi), β1–3 (Gs)" },
      { k: "Núcleo principal", v: "Locus coeruleus (A6)" },
      { k: "Terminación", v: "NET; MAO y COMT" }
    ],
    related: ["locus_coeruleus", "neuromodulators", "pons", "sys_orexin", "sys_dopamine"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md"
  },

  "sys_acetylcholine": {
    en: "Acetylcholine system",
    short: "Acetilcolina: prosencéfalo basal (Ch1–Ch4), PPN y LDT (Ch5–Ch6) e interneuronas estriatales; atención, memoria, sueño REM.",
    description: "La acetilcolina se sintetiza a partir de colina y acetil-CoA por la colina acetiltransferasa (ChAT). Actúa sobre receptores nicotínicos (ionotrópicos; p. ej. α4β2, α7) y muscarínicos M1–M5. Sus fuentes son el prosencéfalo basal (núcleo basal de Meynert, septum medial, banda diagonal), el PPN (Ch5) y el LDT (Ch6) en el tronco, las interneuronas colinérgicas del estriado y las motoneuronas.",
    functions: [
      "Atención y codificación de memoria",
      "Plasticidad cortical",
      "Vigilia y sueño REM",
      "Locomoción (PPN)"
    ],
    connections: [
      "Prosencéfalo basal hacia corteza e hipocampo",
      "PPN y LDT hacia tálamo, ganglios basales y tronco",
      "Interneuronas colinérgicas estriatales y motoneuronas (unión neuromuscular)"
    ],
    clinical: [
      "Alzheimer: degeneración del núcleo basal de Meynert, base de los inhibidores de colinesterasa",
      "El PPN es diana de estimulación cerebral profunda en trastornos de la marcha"
    ],
    facts: [
      { k: "Síntesis", v: "Colina + acetil-CoA, ChAT" },
      { k: "Receptores", v: "Nicotínicos (ionotrópicos) y muscarínicos M1–M5" },
      { k: "Núcleos del tronco", v: "PPN (Ch5) y LDT (Ch6)" },
      { k: "Terminación", v: "Acetilcolinesterasa" }
    ],
    related: ["ppn", "basal_forebrain", "septum", "neuromodulators", "hippocampus", "thalamus"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "sys_histamine": {
    en: "Histamine system",
    short: "Histamina del núcleo tuberomamilar del hipotálamo posterior: proyección a todo el encéfalo que sostiene la vigilia y la atención.",
    description: "La histamina se sintetiza a partir de histidina por la histidina descarboxilasa. Su origen es el núcleo tuberomamilar del hipotálamo posterior, con proyección a todo el encéfalo. Actúa por receptores H1 (Gq), H2 (Gs), H3 (Gi, autorreceptor) y H4, y se degrada por HNMT, sin recaptación de alta afinidad conocida.",
    functions: [
      "Vigilia",
      "Atención",
      "Componente del sistema activador ascendente"
    ],
    connections: [
      "Núcleo tuberomamilar hacia todo el encéfalo",
      "Regulado por la orexina del hipotálamo lateral",
      "Inhibido por neuronas del VLPO durante el sueño (interruptor flip-flop)"
    ],
    clinical: [
      "Los antihistamínicos H1 que cruzan la BHE producen somnolencia"
    ],
    facts: [
      { k: "Síntesis", v: "Histidina, histidina descarboxilasa" },
      { k: "Receptores", v: "H1 (Gq), H2 (Gs), H3 (Gi), H4" },
      { k: "Núcleo", v: "Tuberomamilar (hipotálamo posterior)" },
      { k: "Terminación", v: "HNMT" }
    ],
    related: ["hypothalamus", "neuromodulators", "sys_orexin", "brainstem", "mammillary"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md"
  },

  "sys_orexin": {
    en: "Orexin (hypocretin) system",
    short: "Orexina o hipocretina del hipotálamo lateral: estabiliza la vigilia; su pérdida causa narcolepsia tipo 1.",
    description: "Las orexinas, o hipocretinas, son neuropéptidos de neuronas del hipotálamo lateral que proyectan al locus coeruleus, al rafe, al núcleo tuberomamilar, a la VTA y a la corteza. Estabilizan el interruptor flip-flop entre sueño y vigilia. Como neuropéptidos, se empaquetan en vesículas de núcleo denso, actúan casi siempre por receptores metabotrópicos y se degradan por peptidasas extracelulares.",
    functions: [
      "Estabilizar la vigilia",
      "Estabilizar el interruptor VLPO-sistemas activadores (flip-flop de Saper)",
      "Excitar los núcleos monoaminérgicos del tronco y el hipotálamo"
    ],
    connections: [
      "Hipotálamo lateral hacia locus coeruleus, rafe, tuberomamilar, VTA y corteza",
      "El VLPO inhibe a los sistemas activadores y se inhiben mutuamente"
    ],
    clinical: [
      "Narcolepsia tipo 1: su pérdida causa la enfermedad",
      "El trastorno de conducta del sueño REM es precursor frecuente de sinucleinopatías (relacionado con la atonía REM)"
    ],
    facts: [
      { k: "Tipo de transmisor", v: "Neuropéptido" },
      { k: "Origen", v: "Hipotálamo lateral" },
      { k: "Dianas", v: "LC, rafe, TMN, VTA y corteza" },
      { k: "Enfermedad", v: "Narcolepsia tipo 1" }
    ],
    related: ["hypothalamus", "locus_coeruleus", "raphe", "vta", "sys_histamine", "neuromodulators"],
    source: "02-celular/04-sinapsis-y-neurotransmisores.md; 01-anatomia/05-tronco-cerebelo.md; 04-funcional/03-sistemas-funcionales.md"
  },

  // ===================== IRRIGACIÓN =====================
  "vascular": {
    en: "Cerebral arterial supply",
    short: "Irrigación cerebral: sistema carotídeo (anterior) y vertebrobasilar (posterior), polígono de Willis, drenaje venoso y barrera hematoencefálica.",
    description: "El encéfalo recibe sangre por dos sistemas. El carotídeo (anterior) nace de las ACI y termina en la ACA y la ACM, aportando 2/3 o más del flujo hemisférico. El vertebrobasilar (posterior) nace de las vertebrales y se une en la basilar, que termina en las ACP. Ambos se conectan en el polígono de Willis, y el drenaje se hace por venas corticales y profundas hacia los senos durales y las yugulares internas.",
    functions: [
      "Sistema carotídeo: oftálmica, comunicante posterior, coroidea anterior, ACA y ACM",
      "Sistema vertebrobasilar: PICA, espinales, AICA, ramas pontinas, SCA y ACP",
      "Drenaje venoso: sagital superior; venas cerebrales internas, vena de Galeno y seno recto; luego senos transversos, sigmoideos y yugulares internas",
      "Barrera hematoencefálica: unidad neurovascular de endotelio con uniones estrechas, pericitos y pies astrocitarios"
    ],
    connections: [
      "Anastomosis en el polígono de Willis alrededor del quiasma y la hipófisis",
      "Las zonas limítrofes (watershed) se sitúan entre territorios arteriales",
      "Los órganos circunventriculares carecen de BHE (área postrema, OVLT, órgano subfornical, eminencia media, neurohipófisis, pineal)"
    ],
    clinical: [
      "Síndromes por territorio: ACA (pierna, abulia), ACM (faciobraquial, afasia, negligencia), ACP (hemianopsia, alexia sin agrafia)",
      "Sistema vertebrobasilar: Wallenberg, síndromes cruzados y enclaustramiento",
      "Hipoperfusión global: infartos en zonas limítrofes"
    ],
    facts: [
      { k: "Aporte carotídeo", v: "~2/3 o más del flujo hemisférico" },
      { k: "Consumo energético cerebral", v: "~20 % del metabolismo basal corporal" },
      { k: "Transportadores de la BHE", v: "GLUT1, LAT1; bombas de eflujo P-glicoproteína y BCRP" },
      { k: "Peso del encéfalo", v: "~2 % del peso corporal" }
    ],
    related: ["art_ica", "art_vertebrobasilar", "willis", "art_aca", "art_mca", "art_pca"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "art_aca": {
    en: "Anterior cerebral artery",
    short: "Arteria cerebral anterior: cara medial de lóbulos frontal y parietal, 2/3 anteriores del cuerpo calloso y cabeza del caudado vía Heubner.",
    description: "La ACA es una rama terminal de la carótida interna. Irriga la cara medial de los lóbulos frontal y parietal hasta el surco parietooccipital, el lóbulo paracentral y los dos tercios anteriores del cuerpo calloso. Mediante la arteria recurrente de Heubner llega a la cabeza del caudado y al brazo anterior de la cápsula interna.",
    functions: [
      "Irrigar la cara medial frontal y parietal",
      "Irrigar los 2/3 anteriores del cuerpo calloso y el lóbulo paracentral",
      "Irrigar la cabeza del caudado y el brazo anterior de la cápsula interna (Heubner)"
    ],
    connections: [
      "Segmento A1 forma parte del polígono de Willis",
      "Unida a la ACA contralateral por la comunicante anterior",
      "Su frontera con la ACM es una zona limítrofe"
    ],
    clinical: [
      "Paresia e hipoestesia contralaterales de predominio crural (pierna > brazo)",
      "Abulia, incontinencia urinaria y reflejos de prensión",
      "Apraxia del miembro izquierdo por desconexión callosa",
      "Bilateral: mutismo acinético"
    ],
    facts: [
      { k: "Territorio", v: "Cara medial frontal y parietal, 2/3 anteriores del cuerpo calloso" },
      { k: "Rama profunda", v: "Arteria recurrente de Heubner" },
      { k: "Síndrome típico", v: "Déficit crural, abulia, incontinencia" }
    ],
    related: ["vascular", "willis", "art_ica", "corpus_callosum", "caudate", "watershed"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "art_mca": {
    en: "Middle cerebral artery",
    short: "Arteria cerebral media: mayor parte de la convexidad lateral e ínsula; lenticuloestriadas a putamen, pálido y cápsula interna.",
    description: "La ACM es la otra rama terminal de la carótida interna. Irriga la mayor parte de la convexidad lateral de los lóbulos frontal, parietal y temporal y la ínsula. Sus arterias lenticuloestriadas irrigan el putamen, el pálido lateral y el brazo posterior y la rodilla de la cápsula interna.",
    functions: [
      "Irrigar la convexidad lateral frontal, parietal y temporal",
      "Irrigar la ínsula",
      "Irrigar putamen, pálido lateral y cápsula interna vía lenticuloestriadas"
    ],
    connections: [
      "Rama terminal de la ACI",
      "Fronteras con la ACA y con la ACP son zonas limítrofes",
      "División superior (frontal lateral y parietal anterior) e inferior (temporal lateral y parietal inferior)"
    ],
    clinical: [
      "Hemiplejía e hipoestesia contralaterales faciobraquiales, hemianopsia homónima y desviación de la mirada",
      "Hemisferio dominante: afasia global, de Broca (división superior) o de Wernicke (inferior)",
      "No dominante: negligencia hemiespacial, anosognosia y apraxia del vestido",
      "Infarto lacunar lenticuloestriado: hemiparesia motora pura"
    ],
    facts: [
      { k: "Territorio", v: "Convexidad lateral, ínsula, ganglios basales y cápsula interna" },
      { k: "Ramas profundas", v: "Lenticuloestriadas" },
      { k: "Síndrome típico", v: "Déficit faciobraquial más afasia o negligencia" }
    ],
    related: ["vascular", "willis", "art_ica", "insula", "putamen", "internal_capsule"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "art_pca": {
    en: "Posterior cerebral artery",
    short: "Arteria cerebral posterior: lóbulo occipital, cara inferomedial del temporal, esplenio, tálamo y mesencéfalo; origen de hemianopsia con respeto macular.",
    description: "La ACP es la terminación de la basilar. Irriga el lóbulo occipital, la cara inferomedial del temporal (hipocampo) y el esplenio del cuerpo calloso. Sus ramas talamoperforantes y talamogeniculadas irrigan el tálamo y el mesencéfalo.",
    functions: [
      "Irrigar el lóbulo occipital",
      "Irrigar la cara inferomedial del temporal, incluido el hipocampo",
      "Irrigar el esplenio, el tálamo y el mesencéfalo"
    ],
    connections: [
      "Segmento P1 forma parte del polígono de Willis",
      "Unida a la ACI por la comunicante posterior",
      "ACP fetal: origen dominante desde la ACI (variante)"
    ],
    clinical: [
      "Hemianopsia homónima contralateral con respeto macular",
      "Alexia sin agrafia (hemisferio dominante; occipital más esplenio)",
      "Bilateral: ceguera cortical, síndrome de Anton y alteraciones de memoria",
      "Síndrome de Dejerine-Roussy (talámico) y síndrome de Weber (mesencéfalo)"
    ],
    facts: [
      { k: "Territorio", v: "Occipital, temporal inferomedial, esplenio, tálamo, mesencéfalo" },
      { k: "Ramas", v: "Talamoperforantes y talamogeniculadas" },
      { k: "Origen", v: "Bifurcación de la basilar" }
    ],
    related: ["vascular", "willis", "art_vertebrobasilar", "occipital", "hippocampus", "thalamus"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "art_vertebrobasilar": {
    en: "Vertebrobasilar system",
    short: "Sistema vertebrobasilar: vertebrales, basilar, PICA, AICA y SCA; irriga tronco y cerebelo y termina en las ACP.",
    description: "Las arterias vertebrales originan la PICA y las espinales y se unen en la arteria basilar. De la basilar nacen la AICA, las ramas pontinas y la cerebelosa superior (SCA), y termina bifurcándose en las arterias cerebrales posteriores. Irriga el bulbo, la protuberancia, el mesencéfalo y el cerebelo.",
    functions: [
      "Irrigar tronco del encéfalo y cerebelo",
      "Aportar el flujo posterior al polígono de Willis",
      "Terminar en las ACP"
    ],
    connections: [
      "Vertebrales, basilar y ACP unidas a las ACI por las comunicantes posteriores",
      "PICA, AICA y SCA irrigan el cerebelo",
      "Ramas hacia bulbo, puente y mesencéfalo"
    ],
    clinical: [
      "Síndrome de Wallenberg (PICA o vertebral)",
      "Síndrome bulbar medial de Dejerine (espinal anterior o vertebral)",
      "Oclusión de la basilar: tetraplejía, coma o enclaustramiento",
      "Síndromes cruzados con vértigo, diplopía, disartria, disfagia y ataxia"
    ],
    facts: [
      { k: "Ramas principales", v: "PICA, AICA, SCA, pontinas, espinales" },
      { k: "Termina en", v: "Arterias cerebrales posteriores" },
      { k: "Territorio", v: "Bulbo, puente, mesencéfalo y cerebelo" }
    ],
    related: ["vascular", "willis", "art_pca", "brainstem", "cerebellum", "medulla"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "art_ica": {
    en: "Internal carotid artery",
    short: "Arteria carótida interna: base del sistema anterior; da oftálmica, comunicante posterior y coroidea anterior y termina en ACA y ACM.",
    description: "Las arterias carótidas internas forman el sistema carotídeo o anterior, que aporta 2/3 o más del flujo hemisférico. Dan la arteria oftálmica, la comunicante posterior y la coroidea anterior, y terminan en la ACA y la ACM. En el polígono de Willis, las ACI terminales son uno de sus componentes.",
    functions: [
      "Aportar 2/3 o más del flujo hemisférico",
      "Dar la oftálmica, la comunicante posterior y la coroidea anterior",
      "Terminar en ACA y ACM"
    ],
    connections: [
      "Comunicante posterior hacia la ACP",
      "Terminación en ACA y ACM",
      "Coroidea anterior: brazo posterior de la cápsula interna, cola del caudado, hipocampo, plexo coroideo y tracto óptico"
    ],
    clinical: [
      "Oclusión de la coroidea anterior: hemiparesia, hemihipoestesia y hemianopsia",
      "ACP fetal: origen dominante de la ACP desde la ACI (variante)"
    ],
    facts: [
      { k: "Sistema", v: "Carotídeo (anterior)" },
      { k: "Ramas", v: "Oftálmica, comunicante posterior, coroidea anterior" },
      { k: "Terminación", v: "ACA y ACM" }
    ],
    related: ["vascular", "willis", "art_aca", "art_mca", "art_pca", "internal_capsule"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  },

  "willis": {
    en: "Circle of Willis",
    short: "Polígono de Willis: anastomosis arterial en la base del encéfalo que une los sistemas carotídeo y vertebrobasilar; variable en la población.",
    description: "El polígono de Willis es una anastomosis en la base del encéfalo, alrededor del quiasma y la hipófisis. Lo forman las ACA (segmento A1) con la comunicante anterior, las ACI terminales, las comunicantes posteriores y las ACP (segmento P1). El polígono completo de libro es inconstante.",
    functions: [
      "Anastomosis entre los sistemas carotídeo y vertebrobasilar",
      "Circulación colateral entre hemisferios",
      "Distribución del flujo hacia ACA, ACM y ACP"
    ],
    connections: [
      "ACA derecha e izquierda unidas por la comunicante anterior",
      "ACI conectadas con las ACP por las comunicantes posteriores",
      "ACP unidas a la basilar"
    ],
    clinical: [
      "Variantes: hipoplasia o aplasia de A1 o de comunicantes y ACP fetal",
      "Polígono completo en aproximadamente 20–50 % según población, edad, sexo y técnica; en un estudio de gemelos, configuración anterior completa en el 45 %"
    ],
    facts: [
      { k: "Componentes", v: "A1, comunicante anterior, ACI terminales, comunicantes posteriores, P1" },
      { k: "Polígono completo", v: "~20–50 % según estudios de angio-RM" },
      { k: "Localización", v: "Base del encéfalo, alrededor de quiasma e hipófisis" }
    ],
    related: ["vascular", "art_aca", "art_ica", "art_pca", "art_vertebrobasilar", "pituitary"],
    source: "01-anatomia/01-organizacion-general.md"
  },

  "watershed": {
    en: "Watershed zones",
    short: "Zonas limítrofes ACA–ACM y ACM–ACP: fronteras arteriales vulnerables a la hipoperfusión global.",
    description: "Las zonas limítrofes, o watershed, son las fronteras entre los territorios de la ACA y la ACM y entre los de la ACM y la ACP. Son vulnerables a la hipoperfusión global.",
    functions: [
      "Marcan los límites entre territorios arteriales",
      "Indican las regiones más expuestas a la hipoperfusión",
      "Explican infartos frontera tras hipoperfusión global"
    ],
    connections: [
      "Frontera ACA–ACM",
      "Frontera ACM–ACP"
    ],
    clinical: [
      "Afasia transcortical mixta (aislamiento del área del lenguaje): típica de hipoperfusión de territorios frontera",
      "Afasia transcortical motora: territorio ACA o frontera ACA-ACM",
      "Afasia transcortical sensitiva: unión temporo-parieto-occipital (frontera ACM-ACP)"
    ],
    facts: [
      { k: "Fronteras", v: "ACA–ACM y ACM–ACP" },
      { k: "Mecanismo", v: "Hipoperfusión global" }
    ],
    related: ["vascular", "art_aca", "art_mca", "art_pca", "net_language"],
    source: "01-anatomia/01-organizacion-general.md; 05-recursos/04-neurologia-clinica-basica.md"
  }
});
