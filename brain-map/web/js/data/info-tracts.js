window.BRAIN_INFO = window.BRAIN_INFO || {};
Object.assign(window.BRAIN_INFO, {
  "tracts": {
    en: "White matter and tractography",
    short: "Axones mielinizados que conectan la corteza consigo misma, entre hemisferios y con estructuras subcorticales; se estudian con tractografía por difusión.",
    description: "La sustancia blanca está formada por axones mielinizados (la mielina, rica en lípidos, le da su color), oligodendrocitos, astrocitos fibrosos y vasos. En el adulto tiene un volumen comparable al de la sustancia gris, con una trayectoria vital en U invertida (pico en la mediana edad). Según la clasificación de Meynert, sus fibras se dividen en asociación, comisurales y de proyección. In vivo se reconstruye con tractografía por difusión, una técnica indirecta con limitaciones importantes.",
    functions: [
      "Comunicar regiones corticales del mismo hemisferio (fibras de asociación)",
      "Integrar la información entre ambos hemisferios (fibras comisurales)",
      "Conectar la corteza con tálamo, ganglios basales, tronco y médula (fibras de proyección)",
      "Servir de base anatómica de las redes estructurales del conectoma",
      "Guiar la planificación neuroquirúrgica al preservar corticoespinal, arqueado y radiación óptica"
    ],
    connections: [
      "Asociación: conectan regiones corticales del mismo hemisferio, cortas (fibras en U) y largas (arqueado, SLF, ILF, IFOF, uncinado, cíngulo, FAT)",
      "Comisurales: cuerpo calloso, comisura anterior, comisura posterior, comisura hipocampal y comisura habenular",
      "Proyección: corona radiada, cápsula interna, corticoespinal, corticobulbar, corticopontino, radiaciones talámicas y ópticas, fórnix"
    ],
    clinical: [
      "Esclerosis múltiple: desmielinización de la sustancia blanca periventricular, yuxtacortical, infratentorial y medular",
      "Síndromes de desconexión callosa, afasia de conducción y alexia sin agrafia por lesión de fascículos concretos",
      "La tractografía se usa en el estudio de esclerosis múltiple, traumatismo craneal, desarrollo, envejecimiento y psiquiatría (estudios de correlación de FA)"
    ],
    facts: [
      { k: "Clasificación", v: "Meynert: asociación, comisurales y de proyección" },
      { k: "Anisotropía", v: "El agua difunde más rápido a lo largo de los axones (base del DTI)" },
      { k: "DTI", v: "Tensor de difusión por vóxel, Basser, Mattiello y LeBihan (1994)" },
      { k: "Medidas derivadas", v: "FA (0 a 1), MD, AD y RD" },
      { k: "Falsos positivos", v: "Maier-Hein 2017: 96 envíos de 20 grupos; recuperaron el 90 % de los haces reales pero produjeron de media cuatro veces más haces inválidos que válidos; algunos inválidos aparecieron en el 81-95 % de los envíos" },
      { k: "Colores direccionales", v: "Rojo izquierda-derecha, verde anteroposterior, azul superior-inferior" }
    ],
    related: ["assoc_fibers", "commissural_fibers", "projection_fibers", "corpus_callosum", "networks"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 03-conectomica/03-human-connectome-project.md"
  },
  "assoc_fibers": {
    en: "Association fibers",
    short: "Fibras que conectan regiones corticales del mismo hemisferio: cortas (fibras en U) y largas (arqueado, SLF, ILF, IFOF, uncinado, cíngulo, FAT).",
    description: "Las fibras de asociación conectan regiones corticales del mismo hemisferio. Las cortas son las fibras en U entre giros adyacentes; las largas forman fascículos como el arqueado, el SLF, el ILF, el IFOF, el uncinado, el cíngulo y el fascículo frontal oblicuo. El fascículo occipitofrontal superior se menciona como discutido.",
    functions: [
      "Integrar áreas corticales dentro de un mismo hemisferio",
      "Soportar el lenguaje (arqueado, IFOF, FAT) y la atención visuoespacial (SLF)",
      "Sostener la vía ventral visual (ILF) y la memoria y el procesamiento emocional (uncinado, cíngulo)",
      "Conectar las vías visuales ventral y dorsal (VOF)"
    ],
    connections: [
      "Cortas: fibras en U entre giros adyacentes",
      "Largas: arqueado, SLF I-III, ILF, IFOF, uncinado, cíngulo, FAT, MdLF y VOF",
      "Las largas unen lóbulos distintos, por ejemplo occipital con frontal (IFOF) o temporal con frontal (arqueado)"
    ],
    clinical: [
      "Afasia de conducción por lesión del arqueado",
      "Negligencia por lesión del SLF (sobre todo derecho)",
      "Demencia frontotemporal con afectación del uncinado; degeneración temprana del cíngulo en Alzheimer"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, intrahemisféricas" },
      { k: "Subtipos", v: "Cortas (fibras en U) y largas" },
      { k: "Fascículos largos", v: "Arqueado, SLF, ILF, IFOF, uncinado, cíngulo, FAT" },
      { k: "Discutido", v: "Fascículo occipitofrontal superior" }
    ],
    related: ["tracts", "arcuate", "ifof", "ilf", "uncinate", "slf2"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "commissural_fibers": {
    en: "Commissural fibers",
    short: "Fibras que conectan los dos hemisferios: cuerpo calloso, comisura anterior, comisura posterior, comisura hipocampal y comisura habenular.",
    description: "Las fibras comisurales cruzan la línea media para conectar los dos hemisferios. La mayor es el cuerpo calloso; las restantes son la comisura anterior, la posterior, la hipocampal (del fórnix) y la habenular. El quiasma óptico no es una comisura en sentido estricto, sino una decusación parcial de fibras nasales de la retina.",
    functions: [
      "Integrar y coordinar la información entre hemisferios",
      "Cuerpo calloso: conectar áreas homólogas frontales, motoras, parietales, temporales y occipitales",
      "Comisura anterior: unir lóbulos temporales y estructuras olfatorias",
      "Comisura posterior: participar en el reflejo fotomotor consensual y la mirada vertical"
    ],
    connections: [
      "Cuerpo calloso: rostro, rodilla, tronco, istmo y esplenio",
      "Comisura anterior: temporal medio e inferior, amígdala y estructuras olfatorias",
      "Comisura posterior: pretectum y núcleos de la mirada vertical",
      "Comisuras hipocampal y habenular: formaciones hipocampales y habénulas"
    ],
    clinical: [
      "Síndrome de desconexión callosa (cerebro dividido, mano ajena, anomia táctil izquierda)",
      "Agenesia del cuerpo calloso (haces de Probst)",
      "Esclerosis múltiple con lesiones calloso-septales; enfermedad de Marchiafava-Bignami"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Comisurales, interhemisféricas" },
      { k: "Mayor comisura", v: "Cuerpo calloso" },
      { k: "Fibras callosas", v: "138 millones de media (estudio estereológico, 10 varones daneses de 39-60 años)" },
      { k: "Otras comisuras", v: "Anterior, posterior, hipocampal y habenular" }
    ],
    related: ["tracts", "corpus_callosum", "anterior_commissure", "fornix", "cn2"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "projection_fibers": {
    en: "Projection fibers",
    short: "Fibras que unen la corteza con tálamo, ganglios basales, tronco y médula, en ambos sentidos: corona radiada, cápsula interna, corticoespinal y radiaciones.",
    description: "Las fibras de proyección conectan la corteza con estructuras subcorticales (tálamo, ganglios basales, tronco y médula) en ambas direcciones. Se abren en abanico como corona radiada y convergen en la cápsula interna. Incluyen los tractos corticoespinal, corticobulbar y corticopontino, las radiaciones talámicas y ópticas y el fórnix.",
    functions: [
      "Transmitir órdenes motoras de la corteza al tronco y la médula",
      "Llevar información sensitiva, visual y auditiva desde el tálamo a la corteza",
      "Conectar la corteza con el cerebelo a través de los núcleos pontinos",
      "Comunicar la corteza prefrontal y el cíngulo con el tálamo (radiación talámica anterior)"
    ],
    connections: [
      "Corona radiada, que converge en la cápsula interna entre tálamo/caudado y núcleo lenticular",
      "Corticoespinal, corticobulbar y corticopontino hacia tronco, médula y cerebelo",
      "Radiaciones talámicas y ópticas entre tálamo y corteza"
    ],
    clinical: [
      "Infartos lacunares en la cápsula interna: hemiparesia motora pura o hemisíndrome sensitivo-motor",
      "Lesión del corticoespinal: signos de primera motoneurona y signo de Babinski"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Proyección, cortico-subcorticales" },
      { k: "Mayor proyección descendente", v: "Corticopontinas (en número)" },
      { k: "Ejemplos", v: "Corona radiada, cápsula interna, corticoespinal, corticobulbar, radiaciones talámicas y ópticas, fórnix" }
    ],
    related: ["tracts", "internal_capsule", "cst", "thalamic_radiation", "optic_radiation", "cerebellar_peduncles"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "arcuate": {
    en: "Arcuate fasciculus",
    short: "Fascículo de asociación que rodea la cisura de Silvio y une la región de Wernicke con la de Broca; vía dorsal del lenguaje, lateralizada a la izquierda.",
    description: "El fascículo arqueado rodea el extremo posterior de la cisura de Silvio y conecta el giro temporal superior y medio posterior (Wernicke) con el frontal inferior y premotor ventral (Broca). Catani describe un segmento largo (temporal-frontal) y dos indirectos: anterior (parietal inferior-frontal) y posterior (temporal-parietal inferior). Está marcadamente lateralizado a la izquierda en la mayoría de las personas.",
    functions: [
      "Fonología del lenguaje",
      "Repetición de palabras y frases",
      "Vía dorsal del lenguaje"
    ],
    connections: [
      "Segmento largo: temporal posterior (Wernicke) con frontal inferior/premotor ventral (Broca)",
      "Segmento anterior: parietal inferior con frontal",
      "Segmento posterior: temporal con parietal inferior",
      "Trayecto: rodea el extremo posterior de la cisura de Silvio"
    ],
    clinical: [
      "Afasia de conducción: repetición muy alterada con comprensión preservada y fluencia con parafasias fonémicas",
      "La lesión se localiza en el fascículo arqueado o el giro supramarginal"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Lateralización", v: "Marcadamente izquierda en la mayoría" },
      { k: "Regiones", v: "GTS/GTM posterior (Wernicke) con frontal inferior (Broca)" },
      { k: "Segmentos (Catani)", v: "Largo, anterior y posterior" },
      { k: "Esquema SLF (Makris 2005)", v: "4 componentes: SLF I, II, III y arqueado" }
    ],
    related: ["broca", "wernicke", "net_language", "smg", "slf3"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "slf1": {
    en: "Superior longitudinal fasciculus I",
    short: "Componente medial-dorsal del SLF entre parietal superior/precúneo y frontal superior; red dorsal de atención y control de la posición de los miembros.",
    description: "El SLF I discurre en la sustancia blanca medial y dorsal de los lóbulos parietal y frontal superiores. Conecta el lóbulo parietal superior y el precúneo con el frontal superior, el área motora suplementaria y la premotora dorsal. Es aproximadamente simétrico entre hemisferios.",
    functions: [
      "Red dorsal de atención",
      "Control de la posición de los miembros",
      "Conectar parietal superior/precúneo con frontal superior, AMS y premotora dorsal"
    ],
    connections: [
      "Lóbulo parietal superior y precúneo con frontal superior",
      "Conexión con el área motora suplementaria y la premotora dorsal",
      "Trayecto medial-dorsal en la sustancia blanca parietal y frontal superior"
    ],
    clinical: [
      "El markdown no asigna una clínica específica al SLF I",
      "La subdivisión del SLF humano sigue debatiéndose; los límites terminales se extrapolan de trazadores en macaco"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Lateralización", v: "Aproximadamente simétrico (Thiebaut de Schotten 2011)" },
      { k: "Regiones", v: "LPS/precúneo con frontal superior, AMS y premotora dorsal" },
      { k: "Esquema de 4 componentes", v: "Makris et al. 2005, extrapolado de macaco" }
    ],
    related: ["spl", "precuneus", "sma", "premotor", "net_dorsal_attention"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "slf2": {
    en: "Superior longitudinal fasciculus II",
    short: "Componente central del SLF sobre la ínsula, entre giro angular/parietal inferior y frontal medio; atención visuoespacial y memoria de trabajo.",
    description: "El SLF II ocupa el núcleo central de la sustancia blanca por encima de la ínsula. Conecta el giro angular y el lóbulo parietal inferior posterior con el frontal medio caudal y la corteza prefrontal dorsolateral. Muestra tendencia a la lateralización derecha.",
    functions: [
      "Atención visuoespacial",
      "Memoria de trabajo",
      "Conectar giro angular/parietal inferior con frontal medio caudal y CPF dorsolateral"
    ],
    connections: [
      "Giro angular y lóbulo parietal inferior posterior con frontal medio caudal",
      "Conexión con la corteza prefrontal dorsolateral",
      "Trayecto por el núcleo central de la sustancia blanca, por encima de la ínsula"
    ],
    clinical: [
      "Negligencia, asociada a la lesión del SLF",
      "Negligencia hemiespacial: afecta sobre todo al hemisferio derecho e implica a la sustancia blanca que conecta parietal, frontal, tálamo y ganglios basales (SLF)"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Lateralización", v: "Tendencia a la derecha (Thiebaut de Schotten 2011)" },
      { k: "Regiones", v: "Giro angular/LPI posterior con frontal medio caudal y CPF dorsolateral" }
    ],
    related: ["angular", "dlpfc", "insula", "net_frontoparietal", "slf3"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "slf3": {
    en: "Superior longitudinal fasciculus III",
    short: "Componente opercular del SLF entre giro supramarginal y frontal inferior; red ventral de atención, articulación y praxis; lateralizado a la derecha.",
    description: "El SLF III discurre por la sustancia blanca de los opérculos parietal y frontal. Conecta el giro supramarginal con el frontal inferior y la premotora ventral. Está significativamente lateralizado a la derecha, y su mayor volumen derecho se relacionó con el rendimiento visuoespacial.",
    functions: [
      "Red ventral de atención (reorientación)",
      "Articulación",
      "Praxis"
    ],
    connections: [
      "Giro supramarginal con frontal inferior y premotora ventral",
      "Trayecto por la sustancia blanca de los opérculos parietal y frontal"
    ],
    clinical: [
      "Heminegligencia (derecha)",
      "La red atencional ventral está lateralizada a la derecha (Corbetta y Shulman)"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Lateralización", v: "Significativamente derecha (Thiebaut de Schotten et al. 2011)" },
      { k: "Regiones", v: "Giro supramarginal con frontal inferior y premotor ventral" },
      { k: "Hallazgo", v: "Mayor volumen del SLF derecho, sobre todo SLF III, ligado a asimetrías visuoespaciales" }
    ],
    related: ["smg", "vlpfc", "net_ventral_attention", "arcuate", "slf2"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "ilf": {
    en: "Inferior longitudinal fasciculus",
    short: "Fascículo ventral temporo-occipital entre polo occipital/fusiforme y polo temporal anterior; vía ventral visual: objetos, caras, lectura.",
    description: "El fascículo longitudinal inferior discurre por la sustancia blanca temporo-occipital. Conecta el polo occipital y el giro fusiforme con el polo temporal anterior. Forma parte de la vía ventral visual.",
    functions: [
      "Reconocimiento de objetos y caras",
      "Lectura",
      "Memoria visual"
    ],
    connections: [
      "Polo occipital y fusiforme con polo temporal anterior",
      "Trayecto ventral por la sustancia blanca temporo-occipital"
    ],
    clinical: [
      "Agnosia visual",
      "Prosopagnosia",
      "Alexia"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Vía", v: "Ventral visual" },
      { k: "Regiones", v: "Polo occipital y fusiforme con polo temporal anterior" }
    ],
    related: ["fusiform", "occipital", "temporal_pole", "net_visual", "ifof"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "ifof": {
    en: "Inferior fronto-occipital fasciculus",
    short: "Fascículo que va del lóbulo occipital al frontal por la cápsula extrema; vía ventral semántica del lenguaje, lectura y atención visual.",
    description: "El IFOF parte del lóbulo occipital (y del parietal y temporal posterior), pasa por la cápsula extrema y el istmo temporal y llega al lóbulo frontal. Conecta el occipital con el frontal inferior y orbitofrontal. Su existencia en monos se ha discutido; en humanos se ha demostrado por disección y tractografía.",
    functions: [
      "Vía ventral semántica del lenguaje",
      "Lectura",
      "Atención visual"
    ],
    connections: [
      "Occipital con frontal inferior y orbitofrontal",
      "Trayecto por la cápsula extrema y el istmo temporal",
      "Origen también parietal y temporal posterior"
    ],
    clinical: [
      "Parafasias semánticas en estimulación intraoperatoria"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Vía", v: "Ventral semántica del lenguaje" },
      { k: "Controversia", v: "Existencia discutida en monos; demostrado en humanos por disección y tractografía" },
      { k: "Paso", v: "Cápsula extrema/externa" }
    ],
    related: ["occipital", "ofc", "vlpfc", "net_language", "ilf", "uncinate"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "uncinate": {
    en: "Uncinate fasciculus",
    short: "Fascículo en gancho alrededor del limen de la ínsula que une polo temporal, amígdala y parahipocampal anterior con la corteza orbitofrontal y el polo frontal.",
    description: "El fascículo uncinado forma un gancho alrededor del limen de la ínsula. Conecta el polo temporal, la amígdala y el parahipocampal anterior con la corteza orbitofrontal y el polo frontal. Se asocia a la memoria semántica y a la regulación emocional.",
    functions: [
      "Memoria semántica y nombres propios",
      "Regulación emocional",
      "Procesamiento socioafectivo"
    ],
    connections: [
      "Polo temporal, amígdala y parahipocampal anterior con COF y polo frontal",
      "Trayecto en gancho alrededor del limen de la ínsula",
      "Discurre por las cápsulas externa y extrema junto con el IFOF"
    ],
    clinical: [
      "Demencia frontotemporal (variante conductual y semántica)",
      "Psicopatía (estudios de correlación)"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Regiones", v: "Polo temporal, amígdala, parahipocampal anterior con COF y polo frontal" },
      { k: "Forma", v: "Gancho alrededor del limen de la ínsula" }
    ],
    related: ["amygdala", "temporal_pole", "ofc", "frontopolar", "ifof", "limbic_system"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "cingulum": {
    en: "Cingulum",
    short: "Fascículo del giro del cíngulo que rodea el cuerpo calloso hasta el parahipocampal; memoria, atención, emoción y red por defecto.",
    description: "El cíngulo discurre en la sustancia blanca del giro del cíngulo y rodea el cuerpo calloso hasta el giro parahipocampal. Conecta el cíngulo, la corteza prefrontal medial y el precúneo con el parahipocampal y la corteza entorrinal. Se asocia a la memoria, la atención, la emoción y la red por defecto.",
    functions: [
      "Memoria",
      "Atención",
      "Emoción",
      "Red por defecto"
    ],
    connections: [
      "Cíngulo, CPF medial y precúneo con parahipocampal y entorrinal",
      "Trayecto rodeando el cuerpo calloso"
    ],
    clinical: [
      "Degeneración temprana (parahipocampal) en la enfermedad de Alzheimer"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Regiones", v: "Cíngulo, CPF medial y precúneo con parahipocampal/entorrinal" },
      { k: "Red", v: "Red por defecto" }
    ],
    related: ["acc", "pcc", "parahippocampal", "net_default", "corpus_callosum"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "fat": {
    en: "Frontal aslant tract",
    short: "Fascículo vertical del lóbulo frontal entre el área motora suplementaria/pre-AMS y el frontal inferior (Broca); iniciación del habla y fluencia verbal.",
    description: "El fascículo frontal oblicuo (FAT) discurre vertical en el lóbulo frontal. Conecta el área motora suplementaria y la pre-AMS con el frontal inferior (Broca). Se asocia a la iniciación del habla y la fluencia verbal.",
    functions: [
      "Iniciación del habla",
      "Fluencia verbal",
      "Conectar AMS/pre-AMS con el área de Broca"
    ],
    connections: [
      "AMS y pre-AMS con frontal inferior (Broca)",
      "Trayecto vertical en el lóbulo frontal"
    ],
    clinical: [
      "Afasia progresiva no fluente",
      "Tartamudez"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Regiones", v: "AMS/pre-AMS con frontal inferior (Broca)" },
      { k: "Función", v: "Iniciación del habla y fluencia verbal" }
    ],
    related: ["sma", "broca", "net_language", "arcuate"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "mdlf": {
    en: "Middle longitudinal fasciculus",
    short: "Fascículo del giro temporal superior entre temporal superior/polo y parietal; asociado a audición y lenguaje (función en discusión).",
    description: "El fascículo longitudinal medio (MdLF) discurre en el giro temporal superior. Conecta el temporal superior y el polo temporal con el lóbulo parietal. Su función se asocia a la audición y el lenguaje, aunque está en discusión.",
    functions: [
      "Audición y lenguaje (en discusión)",
      "Conectar temporal superior/polo con parietal",
      "Discurrir por el giro temporal superior"
    ],
    connections: [
      "Temporal superior y polo temporal con parietal",
      "Trayecto por el giro temporal superior"
    ],
    clinical: [
      "El markdown no atribuye una clínica específica al MdLF"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Regiones", v: "Temporal superior/polo con parietal" },
      { k: "Estado", v: "Función en discusión" }
    ],
    related: ["stg", "temporal_pole", "parietal", "a1"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "vof": {
    en: "Vertical occipital fasciculus",
    short: "Fascículo vertical posterolateral de Wernicke que une las vías visuales ventral y dorsal (occipitotemporal ventral con parietal dorsal/occipital); lectura.",
    description: "El fascículo occipital vertical (VOF, de Wernicke) discurre vertical y posterolateral. Conecta el área occipitotemporal ventral con el parietal dorsal y occipital. Une las vías visuales ventral y dorsal y se asocia a la lectura.",
    functions: [
      "Conectar las vías visuales ventral y dorsal",
      "Lectura",
      "Conectar occipitotemporal ventral con parietal dorsal y occipital"
    ],
    connections: [
      "Occipitotemporal ventral con parietal dorsal y occipital",
      "Trayecto vertical posterolateral"
    ],
    clinical: [
      "El markdown no atribuye una clínica específica al VOF"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Asociación, larga" },
      { k: "Nombre", v: "Fascículo de Wernicke" },
      { k: "Regiones", v: "Occipitotemporal ventral con parietal dorsal/occipital" }
    ],
    related: ["fusiform", "visual_assoc", "spl", "net_visual", "ilf"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "anterior_commissure": {
    en: "Anterior commissure",
    short: "Comisura que une los lóbulos temporales (porción posterior) y las estructuras olfatorias (porción anterior); cruza por delante de las columnas del fórnix.",
    description: "La comisura anterior conecta los lóbulos temporales mediante su porción posterior (temporal medio e inferior, amígdala) y las estructuras olfatorias mediante su porción anterior. Tiene forma de bicicleta y cruza por delante de las columnas del fórnix.",
    functions: [
      "Conectar los lóbulos temporales entre sí",
      "Conectar las estructuras olfatorias de ambos lados",
      "Cruzar la línea media por delante de las columnas del fórnix"
    ],
    connections: [
      "Porción posterior: temporal medio e inferior y amígdala",
      "Porción anterior: estructuras olfatorias",
      "Cruza por delante de las columnas del fórnix"
    ],
    clinical: [
      "El markdown no atribuye una clínica específica a la comisura anterior"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Comisural, interhemisférica" },
      { k: "Forma", v: "De bicicleta" },
      { k: "Regiones", v: "Lóbulos temporales (amígdala) y estructuras olfatorias" }
    ],
    related: ["commissural_fibers", "amygdala", "temporal", "fornix", "cn1"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "cst": {
    en: "Corticospinal tract",
    short: "Tracto piramidal desde M1, premotora, AMS y S1 por cápsula interna, pedúnculo, puente y pirámide; el 85-90 % decusa en el bulbo.",
    description: "El tracto corticoespinal nace en la corteza motora primaria (BA 4), la premotora y el AMS (BA 6), S1 (3, 1, 2) y la corteza parietal (5, 7). Desciende por la corona radiada, el brazo posterior de la cápsula interna, los tres quintos medios del pedúnculo cerebral y la base de la protuberancia hasta la pirámide bulbar. Allí cruza en su mayoría (decusación piramidal). Las conexiones corticomotoneuronales directas sobre las motoneuronas de la mano son propias de primates y base de la destreza digital.",
    functions: [
      "Movimiento voluntario contralateral",
      "Destreza digital mediante conexiones corticomotoneuronales monosinápticas (primates)",
      "Corticoespinal anterior: musculatura axial bilateral"
    ],
    connections: [
      "Corteza (BA 4, 6, 3/1/2, 5, 7), corona radiada, brazo posterior de la cápsula interna",
      "Pedúnculo cerebral (3/5 medios), base de la protuberancia (haces dispersos), pirámide bulbar",
      "Decusación piramidal: 85-90 % cruza hacia el corticoespinal lateral; 10-15 % no cruza (anterior)",
      "Corticobulbar: inervación bilateral de la mayoría de núcleos motores craneales, salvo la parte inferior del facial y con frecuencia el XII"
    ],
    clinical: [
      "Signos de primera motoneurona: paresia, espasticidad, hiperreflexia y signo de Babinski",
      "Hemiparesia motora pura por infarto lacunar del brazo posterior de la cápsula interna",
      "Parálisis facial central que respeta la frente (lesión de primera motoneurona)",
      "ELA: afectación de motoneuronas superiores, corteza motora y tracto corticoespinal"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Proyección" },
      { k: "Decusación", v: "~85-90 % cruza en la pirámide bulbar; ~10-15 % no cruza (cifras de manual)" },
      { k: "Células de Betz", v: "Aportan solo una pequeña fracción de los axones (dato de manual)" },
      { k: "Origen", v: "M1 (BA 4), premotora y AMS (BA 6), S1, parietal (5, 7)" },
      { k: "Color en DTI", v: "Azul (superior-inferior)" }
    ],
    related: ["m1", "internal_capsule", "medulla", "pons", "midbrain", "premotor"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "internal_capsule": {
    en: "Corona radiata and internal capsule",
    short: "Abanico de fibras de proyección (corona radiada) que converge en la cápsula interna, en V entre tálamo/caudado y núcleo lenticular; con cinco segmentos.",
    description: "Las fibras de proyección forman en abanico la corona radiada, que converge en la cápsula interna, entre el tálamo y el caudado (medial) y el núcleo lenticular (lateral). En cortes horizontales tiene forma de V abierta lateralmente. Se divide en brazo anterior, rodilla, brazo posterior, porción retrolenticular y porción sublenticular. Las cápsulas externa y extrema, entre putamen-claustro y claustro-ínsula, contienen fibras del IFOF, el uncinado y claustrocorticales.",
    functions: [
      "Brazo anterior: radiación talámica anterior y fibras frontopontinas",
      "Rodilla: fibras corticobulbares a los núcleos motores de pares craneales",
      "Brazo posterior: corticoespinales, radiaciones talamocorticales somatosensitivas y corticorrubras",
      "Retrolenticular y sublenticular: radiación óptica, radiación auditiva, parietopontinas, occipitopontinas y temporopontinas"
    ],
    connections: [
      "Brazo anterior: caudado y lenticular; MD/anterior con CPF y cíngulo",
      "Brazo posterior: tálamo y lenticular; corticoespinales con somatotopía (brazo anterior, pierna posterior)",
      "Retrolenticular: CGL con V1 (radiación óptica)",
      "Sublenticular: CGM con A1 (radiación auditiva)"
    ],
    clinical: [
      "Infartos lacunares: hemiparesia motora pura (brazo posterior) o hemisíndrome sensitivo-motor, por la alta densidad de fibras en un espacio reducido",
      "Rama lenticuloestriada de la ACM: hemiparesia motora pura faciobraquiocrural, sin afasia ni defecto campimétrico"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Proyección" },
      { k: "Irrigación brazo anterior", v: "Lenticuloestriadas (ACM) y recurrente de Heubner (ACA)" },
      { k: "Irrigación rodilla", v: "Lenticuloestriadas y ramas directas de la ACI" },
      { k: "Irrigación brazo posterior", v: "Lenticuloestriadas (ACM) y coroidea anterior" },
      { k: "Irrigación retro y sublenticular", v: "Coroidea anterior y ACP (retrolenticular); coroidea anterior (sublenticular)" },
      { k: "Forma", v: "V abierta lateralmente en corte horizontal" }
    ],
    related: ["projection_fibers", "cst", "thalamic_radiation", "optic_radiation", "thalamus", "art_mca"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "thalamic_radiation": {
    en: "Anterior thalamic radiation",
    short: "Radiación del brazo anterior de la cápsula interna entre núcleos mediodorsal/anterior del tálamo y corteza prefrontal y cíngulo.",
    description: "La radiación talámica anterior ocupa el brazo anterior de la cápsula interna, entre el caudado y el núcleo lenticular. Conecta el núcleo mediodorsal y el anterior del tálamo con la corteza prefrontal y el cíngulo. Pertenece a las radiaciones talámicas, que salen por los pedúnculos talámicos anterior, superior, posterior e inferior.",
    functions: [
      "Comunicación recíproca tálamo-prefrontal",
      "Conexión del tálamo con el cíngulo",
      "Conectar MD y núcleo anterior con la corteza prefrontal"
    ],
    connections: [
      "MD y núcleo anterior del tálamo con CPF y cíngulo",
      "Trayecto por el brazo anterior de la cápsula interna",
      "Pedúnculos talámicos: anterior, superior, posterior e inferior"
    ],
    clinical: [
      "Irrigada por lenticuloestriadas (ACM) y recurrente de Heubner (ACA)",
      "Los síndromes frontales y apático-abúlicos del markdown clínico no se atribuyen explícitamente a este haz"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Proyección" },
      { k: "Segmento", v: "Brazo anterior de la cápsula interna" },
      { k: "Regiones", v: "Tálamo (MD, anterior) con CPF y cíngulo" },
      { k: "Irrigación", v: "Lenticuloestriadas (ACM), recurrente de Heubner (ACA)" }
    ],
    related: ["th_md", "th_anterior", "dlpfc", "acc", "internal_capsule", "projection_fibers"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md"
  },
  "optic_radiation": {
    en: "Optic pathway and optic radiation",
    short: "Vía visual del tracto óptico y CGL a V1 por la radiación óptica retrolenticular, con asa de Meyer; su lesión temporal causa cuadrantanopsia superior.",
    description: "La radiación óptica va del cuerpo geniculado lateral a V1 y ocupa la porción retrolenticular de la cápsula interna, con parte en la sublenticular. El asa de Meyer, formada por las fibras del cuadrante visual superior, se curva anteriormente en el lóbulo temporal. El nervio óptico (II par) proyecta además a colículo superior, pretectum y núcleo supraquiasmático.",
    functions: [
      "Transmitir la información visual del CGL a la corteza visual primaria",
      "Asa de Meyer: transportar el cuadrante visual superior",
      "Ocupar la porción retrolenticular de la cápsula interna"
    ],
    connections: [
      "CGL con V1 (BA 17)",
      "Porción retrolenticular y parte de la sublenticular de la cápsula interna",
      "Asa de Meyer: se curva anteriormente en el lóbulo temporal",
      "El II par proyecta a CGL, colículo superior, pretectum y núcleo supraquiasmático"
    ],
    clinical: [
      "Su sección en lobectomía temporal causa cuadrantanopsia superior contralateral (pie in the sky)",
      "ACM, división inferior: cuadrantanopsia o hemianopsia superior",
      "ACP: hemianopsia homónima contralateral con respeto macular",
      "Irrigación de la porción retrolenticular por coroidea anterior y ACP"
    ],
    facts: [
      { k: "Tipo (Meynert)", v: "Proyección" },
      { k: "Trayecto", v: "CGL con V1" },
      { k: "Asa de Meyer", v: "Fibras del cuadrante visual superior" },
      { k: "Déficit", v: "Cuadrantanopsia superior contralateral" },
      { k: "Irrigación", v: "Coroidea anterior y ACP" }
    ],
    related: ["th_lgn", "v1", "cn2", "temporal", "art_pca", "net_visual"],
    source: "01-anatomia/06-sustancia-blanca-tractos.md; 05-recursos/04-neurologia-clinica-basica.md"
  },
  "cerebellar_peduncles": {
    en: "Cerebellar peduncles",
    short: "Tres pares: inferior (aferencias espinales, olivares y vestibulares), medio (pontocerebeloso, el mayor, solo aferente) y superior (principal eferente).",
    description: "Los pedúnculos cerebelosos conectan el cerebelo con el tronco del encéfalo. El inferior, formado por cuerpo restiforme y yuxtarrestiforme, lleva aferencias espinocerebelosas dorsales, cuneocerebelosas, olivocerebelosas (trepadoras) y vestibulares. El medio (brachium pontis) es solo aferente, pontocerebeloso y el mayor. El superior (brachium conjunctivum) es el principal eferente: dentado e interpósito hacia el núcleo rojo y el tálamo VL contralaterales.",
    functions: [
      "Inferior: entrada de aferencias espinales, olivares (fibras trepadoras) y vestibulares, y salida a núcleos vestibulares",
      "Medio: entrada desde la corteza vía núcleos pontinos",
      "Superior: salida cerebelosa hacia núcleo rojo y tálamo VL",
      "Superior: aferencia espinocerebelosa ventral"
    ],
    connections: [
      "Inferior: médula, núcleos cuneiforme y vestibulares, oliva inferior (única fuente de fibras trepadoras) con cerebelo",
      "Medio: corteza, núcleos pontinos y cerebelo contralateral (fibras pontocerebelosas transversas)",
      "Superior: dentado e interpósito con núcleo rojo y tálamo VL contralaterales; decusa a nivel del colículo inferior"
    ],
    clinical: [
      "Síndrome cerebeloso ipsilateral (las vías cruzan dos veces): ataxia, dismetría, disdiadococinesia, temblor intencional, hipotonía, disartria escándida y nistagmo",
      "Circuito dentato-rubro-olivar: temblor de Holmes por lesión del núcleo rojo y sus conexiones"
    ],
    facts: [
      { k: "Inferior", v: "Cuerpo restiforme y yuxtarrestiforme" },
      { k: "Medio", v: "Brachium pontis, solo aferente, el mayor" },
      { k: "Superior", v: "Brachium conjunctivum, principal eferente" },
      { k: "Fibras trepadoras", v: "Exclusivamente de la oliva inferior contralateral" }
    ],
    related: ["cerebellum", "pons", "inferior_olive", "dentate", "red_nucleus", "cb_vermis"],
    source: "01-anatomia/05-tronco-cerebelo.md"
  },
  "neurons": {
    en: "Neurons of the brain: count and distribution",
    short: "El encéfalo humano tiene unos 86.000 millones de neuronas: cerebelo 69.030 millones, corteza 16.340 millones, resto menos de 1.000 millones; glía:neurona ≈ 1:1.",
    description: "Azevedo y Herculano-Houzel contaron en 2009 las células de encéfalos humanos enteros (4 varones adultos) con el fraccionador isotrópico: 86,1 ± 8,1 mil millones de células NeuN positivas y 84,6 ± 9,8 mil millones de células no neuronales. La relación global es de aproximadamente 1:1, y el cerebro humano es un cerebro de primate escalado isométricamente. El cerebelo concentra cerca del 80 % de las neuronas, casi todas células granulares, mientras que la corteza cerebral aloja cerca del 19 %. La relación 10:1 de glía y neuronas es un mito.",
    functions: [
      "Neuronas NeuN positivas: unidades de procesamiento del encéfalo (86,1 ± 8,1 × 10⁹)",
      "Corteza cerebral: 16,34 × 10⁹ neuronas y 60,84 × 10⁹ células no neuronales",
      "Cerebelo: 69,03 × 10⁹ neuronas y 16,04 × 10⁹ células no neuronales",
      "Resto del encéfalo: ~0,69 × 10⁹ neuronas (tronco, diencéfalo y ganglios basales)"
    ],
    connections: [
      "Sinapsis totales en el neocórtex: ≈ 0,15 × 10¹⁵ (Pakkenberg et al. 2003)",
      "1 mm³ de corteza temporal: ~57.000 células, ~150 millones de sinapsis y ~230 mm de vasos (Shapson-Coe et al. 2024)",
      "La cifra de ~10¹⁵ sinapsis en todo el cerebro es una extrapolación de orden de magnitud, no un recuento directo"
    ],
    clinical: [
      "Pérdida de neuronas neocorticales entre los 20 y los 90 años: menos del 10 % (≈ 9,5 % de media)",
      "Limitación del método: NeuN no marca algunas neuronas (Purkinje, algunas del bulbo olfatorio y de la retina), lo que puede subestimar ligeramente su número"
    ],
    facts: [
      { k: "Neuronas totales", v: "86,1 ± 8,1 × 10⁹ (Azevedo et al. 2009; 4 varones adultos)" },
      { k: "Células no neuronales", v: "84,6 ± 9,8 × 10⁹; relación no-neuronal:neuronal ≈ 1:1" },
      { k: "Cerebelo", v: "69,03 × 10⁹ neuronas, ~80 %; relación no-neur./neur. ~0,23" },
      { k: "Corteza cerebral", v: "16,34 × 10⁹ neuronas, ~19 %; 60,84 × 10⁹ no neuronales; relación ~3,7" },
      { k: "Resto del encéfalo", v: "~0,69 × 10⁹ neuronas, menos del 1 %; relación ~11" },
      { k: "Método", v: "Fraccionador isotrópico: homogeneizado en suspensión de núcleos, DAPI para todas las células y NeuN para neuronas" }
    ],
    related: ["cortex", "cerebellum", "cb_posterior", "brainstem", "networks"],
    source: "02-celular/01-conteo-neuronas-y-glia.md; 01-anatomia/05-tronco-cerebelo.md"
  }
});
