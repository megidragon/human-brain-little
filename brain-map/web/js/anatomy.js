/* anatomy.js — definición anatómica del modelo
   Sistema de coordenadas (1 unidad ≈ 10 cm):  x = izquierda (+) / derecha (−),
   y = superior (+), z = anterior (+).
   El mapa sigue los markdowns del repositorio: lóbulos y áreas funcionales
   (01-anatomia/02), áreas de Brodmann (01-anatomia/03), estructuras subcorticales
   (01-anatomia/04), tronco, pares craneales y cerebelo (01-anatomia/05), tractos
   según Meynert (01-anatomia/06), territorios vasculares (01-anatomia/01) y redes
   intrínsecas (04-funcional/02). */
(function () {
  'use strict';
  const G = window.BrainGeo;
  const A = (window.BrainAnatomy = {});
  const { ell, tube, union, mirror, elongX, smin, smoothstep } = G;

  /* =====================================================================
     1. ENTIDADES
     ===================================================================== */
  const ENT = (A.entities = {});
  function def(id, name, cat, color, o) { ENT[id] = Object.assign({ id, name, cat, color }, o || {}); }

  function hsl(h, s, l) {
    h = ((h % 360) + 360) % 360; s /= 100; l /= 100;
    const k = (n) => (n + h / 30) % 12, a = s * Math.min(l, 1 - l);
    const f = (n) => l - a * Math.max(-1, Math.min(k(n) - 3, Math.min(9 - k(n), 1)));
    const to = (v) => Math.round(v * 255).toString(16).padStart(2, '0');
    return '#' + to(f(0)) + to(f(8)) + to(f(4));
  }

  // --- corteza: lóbulos
  def('cortex', 'Corteza cerebral', 'group', '#9fb4d8', { mode: 'lobes' });
  def('frontal', 'Lóbulo frontal', 'lobe', '#5B8FF9');
  def('parietal', 'Lóbulo parietal', 'lobe', '#F6BD16');
  def('temporal', 'Lóbulo temporal', 'lobe', '#4FD1A1');
  def('occipital', 'Lóbulo occipital', 'lobe', '#F0675A');
  def('limbic', 'Lóbulo límbico', 'lobe', '#B37FEB');
  def('insula', 'Ínsula', 'lobe', '#FF9845');

  // --- corteza: áreas funcionales  [id, nombre, etiqueta corta]
  const AREAS = [
    ['m1', 'Corteza motora primaria (M1)', 'M1'],
    ['s1', 'Corteza somatosensorial primaria (S1)', 'S1'],
    ['premotor', 'Corteza premotora', 'Premotora'],
    ['sma', 'Área motora suplementaria', 'AMS'],
    ['fef', 'Campos oculares frontales', 'FEF'],
    ['broca', 'Área de Broca', 'Broca'],
    ['dlpfc', 'Corteza prefrontal dorsolateral', 'CPF dorsolateral'],
    ['dmpfc', 'Corteza prefrontal dorsomedial', 'CPF dorsomedial'],
    ['vlpfc', 'Corteza prefrontal ventrolateral', 'CPF ventrolateral'],
    ['ofc', 'Corteza orbitofrontal', 'Orbitofrontal'],
    ['vmpfc', 'Corteza prefrontal ventromedial', 'CPF ventromedial'],
    ['frontopolar', 'Polo frontal', 'Polo frontal'],
    ['operculum', 'Opérculo subcentral (S2 y gusto)', 'Opérculo'],
    ['spl', 'Lóbulo parietal superior', 'Parietal superior'],
    ['smg', 'Giro supramarginal', 'Supramarginal'],
    ['angular', 'Giro angular', 'Angular'],
    ['precuneus', 'Precúneo', 'Precúneo'],
    ['a1', 'Corteza auditiva primaria (A1)', 'A1'],
    ['stg', 'Giro temporal superior', 'Temporal superior'],
    ['wernicke', 'Área de Wernicke', 'Wernicke'],
    ['mtg', 'Giro temporal medio', 'Temporal medio'],
    ['itg', 'Giro temporal inferior', 'Temporal inferior'],
    ['fusiform', 'Giro fusiforme', 'Fusiforme'],
    ['temporal_pole', 'Polo temporal', 'Polo temporal'],
    ['v1', 'Corteza visual primaria (V1)', 'V1'],
    ['v2v3', 'Áreas visuales V2 y V3', 'V2/V3'],
    ['v4', 'Área visual V4', 'V4'],
    ['v5mt', 'Área visual V5/MT', 'V5/MT'],
    ['visual_assoc', 'Corteza visual de asociación', 'Asociación visual'],
    ['acc', 'Corteza cingulada anterior', 'Cíngulo anterior'],
    ['pcc', 'Corteza cingulada posterior', 'Cíngulo posterior'],
    ['retrosplenial', 'Corteza retrosplenial', 'Retrosplenial'],
    ['entorhinal', 'Corteza entorrinal y uncus', 'Entorrinal'],
    ['parahippocampal', 'Giro parahipocampal', 'Parahipocampal'],
    ['insula_ant', 'Ínsula anterior', 'Ínsula anterior'],
    ['insula_post', 'Ínsula posterior', 'Ínsula posterior'],
  ];
  AREAS.forEach((a, i) => def(a[0], a[1], 'area', hsl(i * 137.508 + 20, 64, 63), { label: a[2] }));
  // colores fijados para las áreas clásicas
  Object.assign(ENT.m1, { color: '#F25F5C' });
  Object.assign(ENT.s1, { color: '#3FA7F5' });
  Object.assign(ENT.v1, { color: '#EC4899' });
  Object.assign(ENT.a1, { color: '#22D3A6' });
  Object.assign(ENT.broca, { color: '#B77BF3' });
  Object.assign(ENT.wernicke, { color: '#8E7BFF' });

  // --- áreas de Brodmann  [id, nombre, etiqueta]
  const BAS = [
    ['ba3', 'Áreas de Brodmann 3, 1 y 2', '3·1·2'], ['ba4', 'Área de Brodmann 4', '4'], ['ba5', 'Área de Brodmann 5', '5'],
    ['ba6', 'Área de Brodmann 6', '6'], ['ba7', 'Área de Brodmann 7', '7'], ['ba8', 'Área de Brodmann 8', '8'],
    ['ba9', 'Área de Brodmann 9', '9'], ['ba10', 'Área de Brodmann 10', '10'], ['ba11', 'Área de Brodmann 11', '11'],
    ['ba17', 'Área de Brodmann 17', '17'], ['ba18', 'Área de Brodmann 18', '18'], ['ba19', 'Área de Brodmann 19', '19'],
    ['ba20', 'Área de Brodmann 20', '20'], ['ba21', 'Área de Brodmann 21', '21'], ['ba22', 'Área de Brodmann 22', '22'],
    ['ba23', 'Área de Brodmann 23', '23'], ['ba24', 'Áreas de Brodmann 24 y 33', '24'], ['ba25', 'Área de Brodmann 25', '25'],
    ['ba28', 'Áreas de Brodmann 28 y 34', '28'], ['ba29', 'Áreas de Brodmann 26, 29 y 30', '29/30'], ['ba31', 'Área de Brodmann 31', '31'],
    ['ba32', 'Área de Brodmann 32', '32'], ['ba36', 'Áreas de Brodmann 35 y 36', '35/36'], ['ba37', 'Área de Brodmann 37', '37'],
    ['ba38', 'Área de Brodmann 38', '38'], ['ba39', 'Área de Brodmann 39', '39'], ['ba40', 'Área de Brodmann 40', '40'],
    ['ba41', 'Áreas de Brodmann 41 y 42', '41/42'], ['ba43', 'Área de Brodmann 43', '43'], ['ba44', 'Área de Brodmann 44', '44'],
    ['ba45', 'Área de Brodmann 45', '45'], ['ba46', 'Área de Brodmann 46', '46'], ['ba47', 'Área de Brodmann 47', '47'],
    ['ba_insula', 'Ínsula (áreas 13–16 y 52)', 'Ínsula'],
  ];
  BAS.forEach((b, i) => def(b[0], b[1], 'ba', hsl(i * 137.508 + 200, 60, 64), { label: b[2] }));

  // --- redes
  def('networks', 'Redes funcionales intrínsecas', 'group', '#c9b6ff', { mode: 'networks' });
  def('net_default', 'Red por defecto (DMN)', 'network', '#EF5B6B', { label: 'Por defecto' });
  def('net_salience', 'Red de saliencia', 'network', '#F4D35E', { label: 'Saliencia' });
  def('net_frontoparietal', 'Red de control frontoparietal', 'network', '#FF9F43', { label: 'Control frontoparietal' });
  def('net_dorsal_attention', 'Red de atención dorsal', 'network', '#2EBD6B', { label: 'Atención dorsal' });
  def('net_ventral_attention', 'Red de atención ventral', 'network', '#F78FE0', { label: 'Atención ventral' });
  def('net_somatomotor', 'Red somatomotora', 'network', '#4D96FF', { label: 'Somatomotora' });
  def('net_visual', 'Red visual', 'network', '#9C6ADE', { label: 'Visual' });
  def('net_limbic', 'Red límbica', 'network', '#D9F0A3', { label: 'Límbica' });
  def('net_language', 'Red del lenguaje', 'network', '#2EC4B6', { label: 'Lenguaje' });

  // --- ganglios basales y prosencéfalo basal
  def('basal_ganglia', 'Ganglios basales', 'group', '#29B6F6', { mode: 'deep' });
  def('caudate', 'Núcleo caudado', 'deep', '#06D6A0', { vasc: 'art_aca' });
  def('putamen', 'Putamen', 'deep', '#29B6F6', { vasc: 'art_mca' });
  def('globus_pallidus', 'Globo pálido', 'deep', '#8ECAE6', { vasc: 'art_mca' });
  def('gpe', 'Globo pálido externo (GPe)', 'deep', '#8ECAE6', { pickParent: 'globus_pallidus', label: 'GPe', vasc: 'art_mca' });
  def('gpi', 'Globo pálido interno (GPi)', 'deep', '#5C9DFF', { pickParent: 'globus_pallidus', label: 'GPi', vasc: 'art_mca' });
  def('accumbens', 'Núcleo accumbens', 'deep', '#FFB703', { vasc: 'art_aca' });
  def('subthalamic', 'Núcleo subtalámico', 'deep', '#FB8500', { vasc: 'art_pca' });
  def('substantia_nigra', 'Sustancia negra', 'deep', '#B0A8B9', { vasc: 'art_pca' });
  def('claustrum', 'Claustro', 'deep', '#90BE6D', { vasc: 'art_mca' });
  def('basal_forebrain', 'Núcleo basal de Meynert', 'deep', '#F9C74F', { vasc: 'art_aca' });
  def('septum', 'Núcleos septales y banda diagonal', 'deep', '#F7A072', { label: 'Septum', vasc: 'art_aca' });

  // --- diencéfalo
  def('diencephalon', 'Diencéfalo', 'group', '#FF8FAB', { mode: 'deep' });
  def('thalamus', 'Tálamo', 'deep', '#FF8FAB', { vasc: 'art_pca' });
  [['th_anterior', 'Núcleo anterior del tálamo', 'Anterior', '#FF6B9D'], ['th_md', 'Núcleo mediodorsal', 'MD', '#FFA94D'],
   ['th_vavl', 'Núcleos ventral anterior y ventral lateral', 'VA/VL', '#FFD43B'], ['th_vp', 'Núcleos ventrales posteriores (VPL/VPM)', 'VPL/VPM', '#69DB7C'],
   ['th_lp', 'Núcleos lateral dorsal y lateral posterior', 'LD/LP', '#4DABF7'], ['th_pulvinar', 'Pulvinar', 'Pulvinar', '#B197FC'],
   ['th_lgn', 'Cuerpo geniculado lateral', 'CGL', '#F783AC'], ['th_mgn', 'Cuerpo geniculado medial', 'CGM', '#63E6BE'],
  ].forEach((t) => def(t[0], t[1], 'deep', t[3], { pickParent: 'thalamus', label: t[2], vasc: 'art_pca' }));
  def('hypothalamus', 'Hipotálamo', 'deep', '#FFD166', { vasc: 'willis' });
  def('mammillary', 'Cuerpos mamilares', 'deep', '#F4978E', { vasc: 'art_pca' });
  def('pituitary', 'Hipófisis', 'deep', '#F9844A', { vasc: 'art_ica' });
  def('pineal', 'Glándula pineal', 'deep', '#90E0EF', { vasc: 'art_pca' });

  // --- límbico y comisuras
  def('limbic_system', 'Sistema límbico', 'group', '#C77DFF', { mode: 'deep' });
  def('hippocampus', 'Hipocampo', 'deep', '#C77DFF', { vasc: 'art_pca' });
  def('amygdala', 'Amígdala', 'deep', '#FF5D8F', { vasc: 'art_mca' });
  def('fornix', 'Fórnix', 'deep', '#E0AAFF', { vasc: 'art_aca' });
  def('corpus_callosum', 'Cuerpo calloso', 'deep', '#F1FAEE', { vasc: 'art_aca' });

  // --- ventrículos
  def('ventricles', 'Sistema ventricular y LCR', 'group', '#4CC9F0', { mode: 'deep' });
  def('lateral_ventricle', 'Ventrículos laterales', 'deep', '#4CC9F0');
  def('third_ventricle', 'Tercer ventrículo', 'deep', '#4895EF');
  def('fourth_ventricle', 'Cuarto ventrículo y acueducto', 'deep', '#6C8CFF', { label: 'IV ventrículo' });

  // --- tronco
  def('brainstem', 'Tronco del encéfalo', 'deep', '#F4A261', { vasc: 'art_vertebrobasilar' });
  def('midbrain', 'Mesencéfalo', 'deep', '#F4A261', { pickParent: 'brainstem', vasc: 'art_pca' });
  def('pons', 'Protuberancia', 'deep', '#E76F51', { pickParent: 'brainstem', vasc: 'art_vertebrobasilar' });
  def('medulla', 'Bulbo raquídeo', 'deep', '#E9C46A', { pickParent: 'brainstem', vasc: 'art_vertebrobasilar' });
  def('superior_colliculus', 'Colículo superior', 'deep', '#FFD6A5', { pickParent: 'midbrain', vasc: 'art_pca' });
  def('inferior_colliculus', 'Colículo inferior', 'deep', '#FDFFB6', { pickParent: 'midbrain', vasc: 'art_pca' });
  def('inferior_olive', 'Oliva inferior', 'deep', '#CAFFBF', { pickParent: 'medulla', vasc: 'art_vertebrobasilar' });
  def('red_nucleus', 'Núcleo rojo', 'deep', '#FF6B6B', { vasc: 'art_pca' });
  def('vta', 'Área tegmental ventral', 'deep', '#FFD60A', { label: 'VTA', vasc: 'art_pca' });
  def('locus_coeruleus', 'Locus coeruleus', 'deep', '#4EA8DE', { vasc: 'art_vertebrobasilar' });
  def('raphe', 'Núcleos del rafe', 'deep', '#80ED99', { vasc: 'art_vertebrobasilar' });
  def('ppn', 'Núcleos pedunculopontino y laterodorsal', 'deep', '#FF8FAB', { label: 'PPN/LDT', vasc: 'art_vertebrobasilar' });

  // --- cerebelo
  def('cerebellum', 'Cerebelo', 'deep', '#D8A47F', { vasc: 'art_vertebrobasilar' });
  def('cb_anterior', 'Lóbulo anterior del cerebelo', 'deep', '#E8B796', { pickParent: 'cerebellum', label: 'Lóbulo anterior', vasc: 'art_vertebrobasilar' });
  def('cb_posterior', 'Lóbulo posterior del cerebelo', 'deep', '#D8A47F', { pickParent: 'cerebellum', label: 'Lóbulo posterior', vasc: 'art_vertebrobasilar' });
  def('cb_vermis', 'Vermis', 'deep', '#C08552', { pickParent: 'cerebellum', vasc: 'art_vertebrobasilar' });
  def('cb_flocculonodular', 'Lóbulo floculonodular', 'deep', '#F3D5B5', { pickParent: 'cerebellum', label: 'Flóculo', vasc: 'art_vertebrobasilar' });
  def('dentate', 'Núcleo dentado', 'deep', '#FFCB77', { vasc: 'art_vertebrobasilar' });
  def('interposed', 'Núcleo interpósito', 'deep', '#FEC89A', { vasc: 'art_vertebrobasilar' });
  def('fastigial', 'Núcleo fastigio', 'deep', '#F8AD9D', { vasc: 'art_vertebrobasilar' });

  // --- pares craneales
  def('cranial_nerves', 'Pares craneales', 'group', '#FFE066', { mode: 'deep' });
  [['cn1', 'I · Nervio olfatorio (bulbo y tracto)', 'I'], ['cn2', 'II · Nervio óptico y quiasma', 'II'], ['cn3', 'III · Nervio oculomotor', 'III'],
   ['cn4', 'IV · Nervio troclear', 'IV'], ['cn5', 'V · Nervio trigémino', 'V'], ['cn6', 'VI · Nervio abducens', 'VI'],
   ['cn7', 'VII · Nervio facial', 'VII'], ['cn8', 'VIII · Nervio vestibulococlear', 'VIII'], ['cn9', 'IX · Nervio glosofaríngeo', 'IX'],
   ['cn10', 'X · Nervio vago', 'X'], ['cn11', 'XI · Nervio accesorio', 'XI'], ['cn12', 'XII · Nervio hipogloso', 'XII'],
  ].forEach((n, i) => def(n[0], n[1], 'nerve', hsl(48 - i * 4, 88, 66 - (i % 2) * 6), { label: n[2] }));

  // --- sustancia blanca
  def('tracts', 'Sustancia blanca', 'group', '#E9E4DC', { mode: 'tracts' });
  def('assoc_fibers', 'Fibras de asociación', 'group', '#FFD93D', { mode: 'tracts' });
  def('commissural_fibers', 'Fibras comisurales', 'group', '#F1FAEE', { mode: 'tracts' });
  def('projection_fibers', 'Fibras de proyección', 'group', '#FF6B6B', { mode: 'tracts' });
  def('arcuate', 'Fascículo arqueado', 'tract', '#FFD93D', { label: 'Arqueado' });
  def('slf1', 'Fascículo longitudinal superior I', 'tract', '#7BD389', { label: 'SLF I' });
  def('slf2', 'Fascículo longitudinal superior II', 'tract', '#38B000', { label: 'SLF II' });
  def('slf3', 'Fascículo longitudinal superior III', 'tract', '#9EF01A', { label: 'SLF III' });
  def('ilf', 'Fascículo longitudinal inferior', 'tract', '#4D96FF', { label: 'ILF' });
  def('ifof', 'Fascículo fronto-occipital inferior', 'tract', '#C77DFF', { label: 'IFOF' });
  def('uncinate', 'Fascículo uncinado', 'tract', '#FF9F1C', { label: 'Uncinado' });
  def('cingulum', 'Cíngulo', 'tract', '#FF70A6', { label: 'Cíngulo' });
  def('fat', 'Fascículo frontal oblicuo', 'tract', '#70D6FF', { label: 'FAT' });
  def('mdlf', 'Fascículo longitudinal medio', 'tract', '#B8F2E6', { label: 'MdLF' });
  def('vof', 'Fascículo occipital vertical', 'tract', '#FFA69E', { label: 'VOF' });
  def('anterior_commissure', 'Comisura anterior', 'tract', '#90E0EF');
  def('cst', 'Tracto corticoespinal', 'tract', '#FF6B6B', { label: 'Corticoespinal' });
  def('internal_capsule', 'Corona radiada y cápsula interna', 'tract', '#FFB4A2', { label: 'Cápsula interna' });
  def('thalamic_radiation', 'Radiación talámica anterior', 'tract', '#F4A7BB', { label: 'Rad. talámica' });
  def('optic_radiation', 'Vía óptica y radiación óptica', 'tract', '#F72585', { label: 'Radiación óptica' });
  def('cerebellar_peduncles', 'Pedúnculos cerebelosos', 'tract', '#D8A47F', { label: 'Ped. cerebelosos' });

  // --- neuromoduladores
  def('neuromodulators', 'Sistemas neuromoduladores', 'group', '#FFD60A', { mode: 'neuromod' });
  def('sys_dopamine', 'Sistema dopaminérgico', 'neuromod', '#FFD60A', { label: 'Dopamina' });
  def('sys_serotonin', 'Sistema serotoninérgico', 'neuromod', '#80ED99', { label: 'Serotonina' });
  def('sys_noradrenaline', 'Sistema noradrenérgico', 'neuromod', '#4EA8DE', { label: 'Noradrenalina' });
  def('sys_acetylcholine', 'Sistema colinérgico', 'neuromod', '#FF8FAB', { label: 'Acetilcolina' });
  def('sys_histamine', 'Sistema histaminérgico', 'neuromod', '#F4A261', { label: 'Histamina' });
  def('sys_orexin', 'Sistema de orexina', 'neuromod', '#C77DFF', { label: 'Orexina' });

  // --- irrigación
  def('vascular', 'Irrigación arterial', 'group', '#EF5350', { mode: 'vascular' });
  def('art_aca', 'Arteria cerebral anterior', 'vascular', '#4FC3F7', { label: 'ACA' });
  def('art_mca', 'Arteria cerebral media', 'vascular', '#EF5350', { label: 'ACM' });
  def('art_pca', 'Arteria cerebral posterior', 'vascular', '#FFCA28', { label: 'ACP' });
  def('art_vertebrobasilar', 'Sistema vertebrobasilar', 'vascular', '#66BB6A', { label: 'Vertebrobasilar' });
  def('art_ica', 'Arteria carótida interna', 'vascular', '#FF8A65', { label: 'Carótida interna' });
  def('willis', 'Polígono de Willis', 'vascular', '#F5F5F5', { label: 'Polígono de Willis' });
  def('watershed', 'Zonas limítrofes', 'vascular', '#B39DDB', { label: 'Zonas limítrofes' });

  def('neurons', 'Neuronas del encéfalo', 'special', '#7FDBFF', { mode: 'neurons' });

  /* =====================================================================
     2. PARCELAS CORTICALES  id: [lóbulo, área, Brodmann, red izq., red der.]
     ===================================================================== */
  const P = (A.parcels = {
    f_m1: ['frontal', 'm1', 'ba4', 'net_somatomotor'],
    f_pml: ['frontal', 'premotor', 'ba6', 'net_dorsal_attention'],
    f_sma: ['frontal', 'sma', 'ba6', 'net_somatomotor'],
    f_fef: ['frontal', 'fef', 'ba8', 'net_dorsal_attention'],
    f_9: ['frontal', 'dlpfc', 'ba9', 'net_frontoparietal'],
    f_46: ['frontal', 'dlpfc', 'ba46', 'net_frontoparietal'],
    f_9m: ['frontal', 'dmpfc', 'ba9', 'net_default'],
    f_10: ['frontal', 'frontopolar', 'ba10', 'net_frontoparietal'],
    f_10m: ['frontal', 'vmpfc', 'ba10', 'net_default'],
    f_44: ['frontal', 'broca', 'ba44', 'net_language', 'net_ventral_attention'],
    f_45: ['frontal', 'broca', 'ba45', 'net_language', 'net_ventral_attention'],
    f_47: ['frontal', 'vlpfc', 'ba47', 'net_language', 'net_ventral_attention'],
    f_11: ['frontal', 'ofc', 'ba11', 'net_limbic'],
    f_11m: ['frontal', 'vmpfc', 'ba11', 'net_limbic'],
    l_24: ['limbic', 'acc', 'ba24', 'net_salience'],
    l_32: ['limbic', 'acc', 'ba32', 'net_default'],
    l_25: ['limbic', 'acc', 'ba25', 'net_limbic'],
    l_23: ['limbic', 'pcc', 'ba23', 'net_default'],
    l_31: ['limbic', 'pcc', 'ba31', 'net_default'],
    l_rsp: ['limbic', 'retrosplenial', 'ba29', 'net_default'],
    l_28: ['limbic', 'entorhinal', 'ba28', 'net_default'],
    l_36: ['limbic', 'parahippocampal', 'ba36', 'net_default'],
    p_s1: ['parietal', 's1', 'ba3', 'net_somatomotor'],
    p_43: ['parietal', 'operculum', 'ba43', 'net_somatomotor'],
    p_5: ['parietal', 'spl', 'ba5', 'net_dorsal_attention'],
    p_7: ['parietal', 'spl', 'ba7', 'net_dorsal_attention'],
    p_7m: ['parietal', 'precuneus', 'ba7', 'net_default'],
    p_40d: ['parietal', 'smg', 'ba40', 'net_frontoparietal'],
    p_40v: ['parietal', 'smg', 'ba40', 'net_ventral_attention'],
    p_39: ['parietal', 'angular', 'ba39', 'net_default'],
    t_41: ['temporal', 'a1', 'ba41', 'net_somatomotor'],
    t_22: ['temporal', 'stg', 'ba22', 'net_somatomotor'],
    t_22p: ['temporal', 'wernicke', 'ba22', 'net_language', 'net_ventral_attention'],
    t_21: ['temporal', 'mtg', 'ba21', 'net_default'],
    t_20: ['temporal', 'itg', 'ba20', 'net_default'],
    t_37: ['temporal', 'fusiform', 'ba37', 'net_visual'],
    t_38: ['temporal', 'temporal_pole', 'ba38', 'net_limbic'],
    o_17: ['occipital', 'v1', 'ba17', 'net_visual'],
    o_18: ['occipital', 'v2v3', 'ba18', 'net_visual'],
    o_19: ['occipital', 'visual_assoc', 'ba19', 'net_visual'],
    o_v4: ['occipital', 'v4', 'ba19', 'net_visual'],
    o_mt: ['occipital', 'v5mt', 'ba19', 'net_dorsal_attention'],
    i_a: ['insula', 'insula_ant', 'ba_insula', 'net_salience'],
    i_p: ['insula', 'insula_post', 'ba_insula', 'net_somatomotor'],
  });
  A.parcelInfo = function (pid, side) {
    const p = P[pid];
    return { lobe: p[0], area: p[1], ba: p[2], network: side === 'R' && p[4] ? p[4] : p[3] };
  };
  // relaciones derivadas: área → lóbulo
  Object.keys(P).forEach((pid) => { const p = P[pid]; if (!ENT[p[1]].lobe) ENT[p[1]].lobe = p[0]; });

  /* =====================================================================
     3. CORTEZA: campo de distancia de un hemisferio (derecho; el izquierdo es su espejo)
     ===================================================================== */
  // Forma calibrada con las coordenadas MNI152 de Julich-Brain v3.1 (EBRAINS): polo frontal y cara orbitaria
  // inclinados hacia abajo, lóbulo temporal oblicuo (eje de la cisura de Silvio ≈ 22°) y occipital más bajo.
  const eF = ell([0, 0.13, 0.40], [0.60, 0.385, 0.47], [14, 0, 0]);
  const eP = ell([0, 0.22, -0.12], [0.67, 0.44, 0.50]);
  const eO = ell([0, 0.06, -0.60], [0.50, 0.265, 0.28]);
  const eT = ell([0.43, -0.17, -0.06], [0.21, 0.20, 0.47], [22, 0, 0]);
  // unión temporo-occipital (giros temporal inferior y fusiforme hacia el occipital), sobre la tienda del cerebelo
  const eTO = ell([0.36, -0.09, -0.42], [0.21, 0.13, 0.24]);
  // opérculo frontal: cierra la cisura de Silvio por delante (cubre la ínsula) y da volumen al giro frontal inferior
  const eFO = ell([0.40, 0.03, 0.27], [0.165, 0.135, 0.19]);

  function baseOpen(x, y, z) {
    let d = smin(eF.f(x, y, z), eP.f(x, y, z), 0.10);
    d = smin(d, eO.f(x, y, z), 0.10);
    d = smin(d, eTO.f(x, y, z), 0.09);
    d = smin(d, eFO.f(x, y, z), 0.08);
    return smin(d, eT.f(x, y, z), 0.07);
  }
  // con el corte de la cisura interhemisférica (hemisferio derecho: x > 0.012)
  function base(x, y, z) { return -smin(-baseOpen(x, y, z), x - 0.012, 0.04); }

  // cisura de Silvio: polilínea (z, y) de anterior a posterior (asciende hacia atrás, como en el espacio MNI)
  const SYL = [[0.56, -0.19], [0.40, -0.19], [0.25, -0.10], [0.06, -0.01], [-0.135, 0.073], [-0.28, 0.145], [-0.38, 0.12], [-0.50, 0.03]];
  function yS(z) {
    if (z >= SYL[0][0]) return SYL[0][1];
    for (let i = 0; i < SYL.length - 1; i++) {
      const a = SYL[i], b = SYL[i + 1];
      if (z >= b[0]) return a[1] + ((b[1] - a[1]) * (a[0] - z)) / (a[0] - b[0]);
    }
    return SYL[SYL.length - 1][1];
  }
  const GW = 0.105;                     // anchura de los giros precentral y poscentral
  // surco central (Rolando): oblicuo en la convexidad y desplazado hacia atrás al acercarse a la línea media
  const zc = (x, y) => 0.106 - 0.36 * y - 0.085 * Math.min(1, Math.max(0, 1 - x / 0.35)) * smoothstep(0.30, 0.55, y);
  const zo = (y) => -0.485 - 0.25 * Math.max(y, 0);   // límite parieto-occipital
  const Y_CALC = -0.02;                  // surco calcarino
  // elipse del cuerpo calloso en la cara medial (er = 1 en su contorno; ≈ 1,62 en el surco del cíngulo)
  function callosal(y, z) {
    const ez = (z - 0.05) / 0.39, ey = y / 0.215;
    return { er: Math.sqrt(ez * ez + ey * ey), th: (Math.atan2(ey, ez) * 180) / Math.PI };
  }

  function makeHemisphere(seed) {
    const noise = G.makeNoise(seed);
    const o1 = (seed % 97) * 0.37, o2 = (seed % 53) * 0.71;
    return function (x, y, z) {
      let d = base(x, y, z);
      if (d > 0 || d < -0.1) return d;
      const ys = yS(z);
      // --- surcos principales
      let carve = 0;
      const lat = smoothstep(0.28, 0.42, x);
      if (lat > 0 && z > -0.38 && z < 0.46) {
        carve += 0.06 * (1 - smoothstep(0, 0.036, Math.abs(y - ys))) * lat * smoothstep(-0.38, -0.29, z) * (1 - smoothstep(0.36, 0.46, z));
      }
      const dz = z - zc(x, y);
      const above = smoothstep(ys + 0.03, ys + 0.10, y) * smoothstep(0.015, 0.06, x);
      let band = 1;
      if (above > 0 && Math.abs(dz) < 0.19) {
        carve += 0.042 * (1 - smoothstep(0, 0.022, Math.abs(dz))) * above;
        carve += 0.024 * (1 - smoothstep(0, 0.018, Math.abs(Math.abs(dz) - GW))) * above;
        band = 1 - above * (1 - smoothstep(GW - 0.018, GW + 0.032, Math.abs(dz)));
      }
      const med = 1 - smoothstep(0.05, 0.13, x);
      if (med > 0) {
        if (y > 0.0) carve += 0.03 * (1 - smoothstep(0, 0.02, Math.abs(z - zo(y)))) * med * smoothstep(0.0, 0.08, y);
        if (z < -0.44) carve += 0.03 * (1 - smoothstep(0, 0.02, Math.abs(y - Y_CALC))) * med * smoothstep(-0.44, -0.52, z);
        const c = callosal(y, z);
        if (c.th > -15 && c.th < 165) carve += 0.022 * (1 - smoothstep(0, 0.06, Math.abs(c.er - 1.62))) * med;
      }
      // --- giros y surcos secundarios (ruido con deformación de dominio)
      const w1 = noise(x * 2.3 + 7.3 + o1, y * 2.3 + 1.7, z * 2.3 + 4.1);
      const w2 = noise(x * 2.3 + 31.4, y * 2.3 + 12.9 + o2, z * 2.3 + 8.2);
      const w3 = noise(x * 2.3 + 3.9, y * 2.3 + 27.1, z * 2.3 + 15.6 + o1);
      const n = noise(x * 6.6 + w1 * 1.25 + o2, y * 6.6 + w2 * 1.25, z * 6.0 + w3 * 1.25);
      carve += 0.03 * (1 - smoothstep(0.0, 0.105, Math.abs(n))) * band;
      return d + carve;
    };
  }

  // normal suave de la forma base (sin giros)
  function baseNormal(x, y, z) {
    const e = 0.012, b0 = base(x, y, z);
    let gx = base(x + e, y, z) - b0, gy = base(x, y + e, z) - b0, gz = base(x, y, z + e) - b0;
    const l = Math.sqrt(gx * gx + gy * gy + gz * gz) || 1;
    return [gx / l, gy / l, gz / l];
  }

  // Clasificación de un punto de la corteza (coordenadas del hemisferio derecho) → parcela
  function classify(x, y, z) {
    const g = baseNormal(x, y, z), gx = g[0], gy = g[1];
    const dz = z - zc(x, y);
    const occ = z < zo(y);
    // ---------- cara medial ----------
    if (x < 0.05 && gx < -0.5) {
      const c = callosal(y, z), er = c.er, th = c.th;
      if (er < 1.0) return null; // hilio: cuerpo calloso, tálamo, tronco
      if (occ) {
        const dc = Math.abs(y - Y_CALC);
        return dc < 0.055 ? 'o_17' : dc < 0.14 ? 'o_18' : 'o_19';
      }
      if (er < 1.62) {
        if (th > -78 && th < -8) { if (er < 1.45) return 'l_25'; }
        else if (th >= -8 && th < 100) return er < 1.3 ? 'l_24' : 'l_32';
        else if (th >= 100 && th < 160) return er < 1.3 ? 'l_23' : 'l_31';
        else if (th >= 160 || th < -140) { if (er < 1.36) return 'l_rsp'; }
        else return null;
      }
      if (y < 0.0 && z < 0.1) return 'l_36';
      if (dz > 0) {
        if (y < -0.17 || (y < -0.08 && z < 0.60)) return 'f_11m';   // giro recto y corteza orbitofrontal medial
        if (y > 0.25 && dz <= GW) return 'f_m1';                    // lobulillo paracentral
        if (y > 0.25 && dz <= 0.36) return 'f_sma';                 // AMS y pre-AMS
        if (z > 0.60 && y < 0.15) return 'f_10m';
        return 'f_9m';
      }
      if (dz >= -GW) return 'p_s1';
      if (dz >= -0.21) return 'p_5';
      return 'p_7m';
    }
    // ---------- hilio inferior (entre los lóbulos temporales) ----------
    if (gy < -0.45 && x < 0.24 && z > -0.46 && z < 0.25 && y > -0.27) return null;
    // ---------- occipital ----------
    if (occ) {
      if (z < -0.84 && Math.abs(y - Y_CALC) < 0.11) return 'o_17';
      if (gy < -0.45) return z > -0.74 ? 'o_v4' : 'o_18';
      if (z < -0.75) return 'o_18';
      if (x > 0.36 && y > -0.13 && y < 0.05 && z > -0.64) return 'o_mt';
      return 'o_19';
    }
    // ---------- temporal ----------
    const ys = yS(z), hS = ys - y;
    let isTemp;
    if (z > 0.12) isTemp = z < 0.45 && eT.f(x, y, z) < Math.min(eF.f(x, y, z), eP.f(x, y, z), eFO.f(x, y, z));
    else isTemp = hS > 0 && (x > 0.2 || z <= -0.46);
    if (isTemp) {
      if (z > 0.21) return 't_38';
      const ventral = gy < -0.5 && hS > 0.15;   // cara inferior real: mira hacia abajo y queda bien por debajo de la cisura
      if (gx < -0.35 || (ventral && x < 0.34)) return z > -0.06 ? 'l_28' : 'l_36';
      if (ventral) return z < -0.10 ? 't_37' : 't_20';
      if (hS < 0.105) {
        if (z < -0.40) return 'p_39';
        if (z < -0.19) return 't_22p';
        if (z < 0.03 && z > -0.14 && hS < 0.045) return 't_41';
        return 't_22';
      }
      if (z < -0.30 && hS >= 0.15) return 't_37';
      return hS < 0.235 ? 't_21' : 't_20';
    }
    const h = y - ys;
    // ---------- frontal ----------
    if (dz > 0) {
      if ((gy < -0.78 || (gy < -0.3 && x < 0.13 && y < -0.08)) && z > 0.12 && x < 0.40) return x < 0.13 ? 'f_11m' : 'f_11';   // cara orbitaria; el flanco lateral queda para el giro frontal inferior
      if (z > 0.70 && y < 0.15) return 'f_10';
      if (h < 0.06 && dz < 0.06) return 'p_43';
      // el área 4 ocupa todo el giro precentral arriba y se estrecha hacia el opérculo (queda en la pared del surco central)
      if (dz <= GW * (0.38 + 0.62 * smoothstep(0.10, 0.42, h))) return 'f_m1';
      const wPM = 0.19 + 0.12 * smoothstep(0.22, 0.40, h);   // la premotora es más ancha en la convexidad dorsal (6d) que junto al opérculo (6v)
      if (dz <= wPM) return x < 0.13 ? 'f_sma' : 'f_pml';
      if (h < 0.29) return (h < 0.10 && dz > 0.31) || dz > 0.44 ? 'f_47' : dz <= 0.31 ? 'f_44' : 'f_45';   // giro frontal inferior
      const sfg = x < 0.27 || h > 0.52;                                                                 // giro frontal superior
      if (dz <= 0.53) return sfg || h > 0.40 ? 'f_fef' : 'f_46';                                        // área 8
      return sfg ? 'f_9' : 'f_46';
    }
    // ---------- parietal ----------
    if (h < 0.06 && dz > -0.06) return 'p_43';
    if (dz >= -GW) return 'p_s1';
    if (y > 0.43 || x < 0.30) return dz >= -0.21 && x < 0.27 ? 'p_5' : 'p_7';
    if (z > -0.33) return h > 0.2 ? 'p_40d' : 'p_40v';
    return 'p_39';
  }

  // Territorio vascular cortical: 0 ACA · 1 ACM · 2 ACP · 3 zona limítrofe
  function vascular(x, y, z) {
    const g = baseNormal(x, y, z), gx = g[0], gy = g[1];
    const medial = x < 0.05 && gx < -0.5;
    const occ = z < zo(y);
    if (occ) { if (!medial && Math.abs(z - zo(y)) < 0.03 && gy > -0.3) return 3; return 2; }
    const inferior = gy < -0.45;
    if (z < 0.2 && y < -0.14 && (inferior || gx < -0.35) && x > 0.2) return 2; // cara inferomedial temporal
    if (medial) return y < -0.02 && z < 0.1 ? 2 : 0;
    if (inferior && z > 0.2) return x < 0.16 ? 0 : 1; // cara orbitaria
    if (gy > 0.2) { // convexidad dorsal: franja parasagital de la ACA
      if (x < 0.15) return 0;
      if (x < 0.21) return 3;
    }
    if (!inferior && Math.abs(z - zo(y)) < 0.035) return 3;
    return 1;
  }

  A.cortex = {
    min: [-0.02, -0.50, -0.92], max: [0.71, 0.70, 0.90],
    makeHemisphere, base, baseOpen, classify, vascular, yS, zc, zo, baseNormal,
    // proyecta un punto a la superficie (base) con un desplazamiento hacia fuera
    project(p, off) {
      let x = Math.abs(p[0]), y = p[1], z = p[2];
      for (let i = 0; i < 6; i++) {
        const d = base(x, y, z) - off, g = baseNormal(x, y, z);
        x -= g[0] * d; y -= g[1] * d; z -= g[2] * d;
      }
      return [p[0] < 0 ? -x : x, y, z];
    },
  };

  /* =====================================================================
     4. ESTRUCTURAS (mallas a partir de SDF). Coordenadas del lado derecho.
        bi = bilateral (se refleja); split = función que asigna sub-entidades.
     ===================================================================== */
  const S = (A.structures = []);
  const add = (key, entity, layer, bi, shape, o) => S.push(Object.assign({ key, entity, layer, bi, shape }, o || {}));
  const near = (x, y, z, c, r) => {
    const a = (x - c[0]) / r[0], b = (y - c[1]) / r[1], d = (z - c[2]) / r[2];
    return a * a + b * b + d * d;
  };

  // --- ínsula (bajo los opérculos)
  const eIns = ell([0.385, -0.02, 0.10], [0.025, 0.135, 0.24], [20, 0, 0]);
  add('insula', (x, y, z) => (z > 0.08 ? 'i_a' : 'i_p'), 'insula', true, eIns, { parcel: true });

  // --- tálamo con cuerpos geniculados
  const LGN = [[0.215, -0.085, -0.11], [0.03, 0.022, 0.03]], MGN = [[0.16, -0.08, -0.135], [0.028, 0.02, 0.026]];
  add('thalamus', function (x, y, z) {
    if (near(x, y, z, LGN[0], LGN[1]) < 1.7) return 'th_lgn';
    if (near(x, y, z, MGN[0], MGN[1]) < 1.7) return 'th_mgn';
    const w = (z + 0.04) / 0.165, u = (x - 0.115) / 0.10, v = (y - 0.01) / 0.085;
    if (w < -0.45) return 'th_pulvinar';
    if (w > 0.5 && v > -0.25) return 'th_anterior';
    if (u < -0.15) return 'th_md';
    if (v > 0.42) return 'th_lp';
    return w > -0.02 ? 'th_vavl' : 'th_vp';
  }, 'deep', true, union([ell([0.115, 0.01, -0.04], [0.10, 0.085, 0.165], [0, -12, 0]), ell(LGN[0], LGN[1]), ell(MGN[0], MGN[1])], 0.02), { cell: 0.0075 });

  add('hypothalamus', 'hypothalamus', 'deep', false, ell([0, -0.12, 0.10], [0.07, 0.05, 0.08]));
  add('mammillary', 'mammillary', 'deep', true, ell([0.028, -0.165, 0.065], [0.024, 0.022, 0.024]), { cell: 0.005 });
  add('pituitary', 'pituitary', 'deep', false, union([ell([0, -0.305, 0.175], [0.04, 0.03, 0.045]), tube([[0, -0.165, 0.115, 0.012], [0, -0.28, 0.17, 0.012]], 6)], 0.012), { cell: 0.005 });
  add('pineal', 'pineal', 'deep', false, ell([0, -0.04, -0.155], [0.02, 0.02, 0.028]), { cell: 0.004 });

  // --- ganglios basales
  add('caudate', 'caudate', 'deep', true, tube([[0.135, 0.0, 0.285, 0.062], [0.155, 0.10, 0.17, 0.046], [0.185, 0.14, 0.01, 0.032], [0.22, 0.135, -0.13, 0.026],
    [0.285, 0.07, -0.215, 0.021], [0.345, -0.03, -0.20, 0.018], [0.355, -0.10, -0.09, 0.016], [0.33, -0.15, 0.0, 0.014]], 48), { cell: 0.0075 });
  add('putamen', 'putamen', 'deep', true, ell([0.265, -0.05, 0.165], [0.052, 0.105, 0.165], [0, -8, 0]));
  add('gp', (x) => (x < 0.20 ? 'gpi' : 'gpe'), 'deep', true, ell([0.205, -0.06, 0.125], [0.038, 0.065, 0.10]), { cell: 0.006 });
  add('accumbens', 'accumbens', 'deep', true, ell([0.10, -0.135, 0.245], [0.04, 0.035, 0.045]), { cell: 0.005 });
  add('subthalamic', 'subthalamic', 'deep', true, ell([0.114, -0.125, 0.025], [0.036, 0.02, 0.04], [0, 0, 20]), { cell: 0.004 });
  add('substantia_nigra', 'substantia_nigra', 'deep', true, ell([0.075, -0.2, -0.035], [0.046, 0.018, 0.05], [0, 0, 28]), { cell: 0.004 });
  add('claustrum', 'claustrum', 'deep', true, ell([0.335, -0.04, 0.14], [0.011, 0.10, 0.17]), { cell: 0.005 });
  add('basal_forebrain', 'basal_forebrain', 'deep', true, ell([0.185, -0.14, 0.12], [0.04, 0.022, 0.035]), { cell: 0.0045 });
  add('septum', 'septum', 'deep', true, ell([0.018, -0.03, 0.20], [0.014, 0.05, 0.035]), { cell: 0.004 });

  // --- límbico
  add('hippocampus', 'hippocampus', 'deep', true, tube([[0.25, -0.235, 0.04, 0.048], [0.285, -0.185, -0.08, 0.042], [0.285, -0.13, -0.155, 0.034],
    [0.25, -0.07, -0.21, 0.025], [0.19, -0.02, -0.25, 0.017]], 36), { cell: 0.007 });
  add('amygdala', 'amygdala', 'deep', true, ell([0.25, -0.21, 0.105], [0.055, 0.055, 0.06]), { cell: 0.006 });
  add('fornix', 'fornix', 'deep', true, tube([[0.20, -0.03, -0.235, 0.014], [0.10, 0.06, -0.21, 0.014], [0.03, 0.115, -0.07, 0.016], [0.022, 0.095, 0.07, 0.016],
    [0.025, -0.02, 0.145, 0.014], [0.03, -0.11, 0.115, 0.012], [0.03, -0.16, 0.07, 0.012]], 44), { cell: 0.0045, alsoTracts: true });
  add('corpus_callosum', 'corpus_callosum', 'deep', false, elongX(tube([[0, -0.045, 0.31, 0.02], [0, 0.03, 0.395, 0.04], [0, 0.135, 0.32, 0.03],
    [0, 0.185, 0.10, 0.024], [0, 0.19, -0.10, 0.024], [0, 0.15, -0.235, 0.032], [0, 0.085, -0.285, 0.045]], 40), 0.14), { cell: 0.009 });

  // --- ventrículos
  add('lateral_ventricle', 'lateral_ventricle', 'ventricles', true, union([
    tube([[0.06, 0.04, 0.34, 0.03], [0.062, 0.105, 0.22, 0.028], [0.075, 0.13, 0.03, 0.025], [0.11, 0.14, -0.12, 0.026], [0.21, 0.08, -0.235, 0.04], [0.23, 0.035, -0.42, 0.02], [0.22, 0.01, -0.54, 0.011]], 36),
    tube([[0.215, 0.07, -0.24, 0.035], [0.285, -0.03, -0.215, 0.026], [0.325, -0.115, -0.13, 0.02], [0.305, -0.20, 0.0, 0.016]], 24)], 0.012), { cell: 0.0075 });
  add('third_ventricle', 'third_ventricle', 'ventricles', false, ell([0, -0.03, 0.01], [0.014, 0.095, 0.14]), { cell: 0.0045 });
  add('fourth_ventricle', 'fourth_ventricle', 'ventricles', false, union([tube([[0, -0.10, -0.16, 0.01], [0, -0.25, -0.172, 0.011]], 8), ell([0, -0.37, -0.185], [0.06, 0.085, 0.035])], 0.01), { cell: 0.0045 });

  // --- tronco del encéfalo (con colículos y olivas)
  const SC = [[0.03, -0.115, -0.165], [0.03, 0.028, 0.03]], IC = [[0.03, -0.175, -0.175], [0.026, 0.026, 0.026]], OLIVE = [[0.045, -0.56, -0.073], [0.022, 0.05, 0.02]];
  const bsMain = union([ell([0, -0.17, -0.07], [0.115, 0.10, 0.10]), ell([0, -0.36, -0.03], [0.15, 0.13, 0.125]),
    tube([[0, -0.46, -0.10, 0.085], [0, -0.60, -0.14, 0.07], [0, -0.78, -0.195, 0.054]], 14)], 0.05);
  const bsBumps = union([ell(SC[0], SC[1]), mirror(ell(SC[0], SC[1])), ell(IC[0], IC[1]), mirror(ell(IC[0], IC[1])), ell(OLIVE[0], OLIVE[1]), mirror(ell(OLIVE[0], OLIVE[1]))]);
  const brainstemShape = union([bsMain, bsBumps], 0.018);
  add('brainstem', function (x, y, z) {
    const ax = Math.abs(x);
    if (near(ax, y, z, SC[0], SC[1]) < 1.9 && z < -0.135) return 'superior_colliculus';
    if (near(ax, y, z, IC[0], IC[1]) < 1.9 && z < -0.145) return 'inferior_colliculus';
    if (near(ax, y, z, OLIVE[0], OLIVE[1]) < 1.6) return 'inferior_olive';
    return y > -0.255 ? 'midbrain' : y > -0.485 ? 'pons' : 'medulla';
  }, 'brainstem', false, brainstemShape, { cell: 0.0085, absSplit: false });

  // --- núcleos del tronco
  add('red_nucleus', 'red_nucleus', 'deep', true, ell([0.04, -0.165, -0.075], [0.028, 0.028, 0.03]), { cell: 0.004 });
  add('vta', 'vta', 'deep', false, ell([0, -0.2, -0.045], [0.03, 0.02, 0.035]), { cell: 0.004 });
  add('locus_coeruleus', 'locus_coeruleus', 'deep', true, ell([0.035, -0.33, -0.135], [0.012, 0.035, 0.012]), { cell: 0.0035 });
  add('raphe', 'raphe', 'deep', false, tube([[0, -0.20, -0.10, 0.014], [0, -0.36, -0.115, 0.016], [0, -0.55, -0.15, 0.013], [0, -0.68, -0.185, 0.011]], 16), { cell: 0.004 });
  add('ppn', 'ppn', 'deep', true, ell([0.05, -0.262, -0.105], [0.016, 0.03, 0.016]), { cell: 0.0035 });

  // --- cerebelo (con folia y flóculos)
  const FLOC = [[0.19, -0.465, -0.185], [0.05, 0.03, 0.035]];
  const cbBase = union([ell([0.25, -0.415, -0.45], [0.27, 0.19, 0.25]), ell([-0.25, -0.415, -0.45], [0.27, 0.19, 0.25]), ell([0, -0.385, -0.43], [0.10, 0.19, 0.25])], 0.07);
  const cbFloc = union([ell(FLOC[0], FLOC[1]), mirror(ell(FLOC[0], FLOC[1]))]);
  const cerebellumShape = G.custom(function (x, y, z) {
    let d = cbBase.f(x, y, z);
    if (d < 0.03 && d > -0.03) d += 0.0065 * Math.sin(Math.atan2(y + 0.39, z + 0.22) * 34 + 2.0 * Math.sin(x * 9));
    return smin(d, cbFloc.f(x, y, z), 0.02);
  }, [-0.56, -0.65, -0.74], [0.56, -0.16, -0.13]);
  add('cerebellum', function (x, y, z) {
    const ax = Math.abs(x);
    if (near(ax, y, z, FLOC[0], FLOC[1]) < 1.6) return 'cb_flocculonodular';
    if (y > -0.415 && z > -0.42) return 'cb_anterior';
    return ax < 0.075 ? 'cb_vermis' : 'cb_posterior';
  }, 'cerebellum', false, cerebellumShape, { cell: 0.0085, sideSplit: 0.075 });
  add('dentate', 'dentate', 'deep', true, ell([0.14, -0.375, -0.40], [0.065, 0.035, 0.05]), { cell: 0.005 });
  add('interposed', 'interposed', 'deep', true, ell([0.08, -0.345, -0.385], [0.022, 0.022, 0.03]), { cell: 0.004 });
  add('fastigial', 'fastigial', 'deep', true, ell([0.035, -0.335, -0.37], [0.02, 0.02, 0.025]), { cell: 0.004 });

  A.shapes = { brainstem: brainstemShape, cerebellum: cerebellumShape, cbBase };

  /* =====================================================================
     5. TUBOS: pares craneales y arterias. Puntos [x, y, z, radio, (1 = proyectar a la superficie cortical)]
     ===================================================================== */
  const TB = (A.tubes = []);
  const addT = (entity, layer, bi, paths) => TB.push({ entity, layer, bi, paths });

  addT('cn1', 'nerves', true, [[[0.085, -0.30, 0.60, 0.022, 1], [0.085, -0.31, 0.53, 0.026, 1], [0.09, -0.30, 0.45, 0.012, 1], [0.10, -0.28, 0.33, 0.011, 1], [0.125, -0.215, 0.24, 0.011]]]);
  addT('cn2', 'nerves', false, [
    [[0.27, -0.32, 0.66, 0.017], [0.11, -0.275, 0.34, 0.017], [0.02, -0.205, 0.19, 0.017], [-0.07, -0.17, 0.10, 0.015]],
    [[-0.27, -0.32, 0.66, 0.017], [-0.11, -0.275, 0.34, 0.017], [-0.02, -0.205, 0.19, 0.017], [0.07, -0.17, 0.10, 0.015]]]);
  addT('cn3', 'nerves', true, [[[0.025, -0.225, 0.015, 0.011], [0.07, -0.24, 0.14, 0.011], [0.12, -0.25, 0.27, 0.01]]]);
  addT('cn4', 'nerves', true, [[[0.02, -0.21, -0.185, 0.006], [0.115, -0.215, -0.11, 0.006], [0.135, -0.24, 0.05, 0.006], [0.145, -0.25, 0.22, 0.006]]]);
  addT('cn5', 'nerves', true, [[[0.135, -0.36, 0.01, 0.019], [0.21, -0.36, 0.08, 0.019], [0.27, -0.35, 0.17, 0.018]]]);
  addT('cn6', 'nerves', true, [[[0.03, -0.478, 0.045, 0.007], [0.05, -0.44, 0.14, 0.007], [0.085, -0.36, 0.25, 0.007]]]);
  addT('cn7', 'nerves', true, [[[0.10, -0.47, -0.025, 0.011], [0.20, -0.468, 0.0, 0.011], [0.29, -0.46, 0.02, 0.01]]]);
  addT('cn8', 'nerves', true, [[[0.12, -0.485, -0.055, 0.012], [0.21, -0.495, -0.035, 0.012], [0.30, -0.485, -0.02, 0.011]]]);
  addT('cn9', 'nerves', true, [[[0.075, -0.535, -0.10, 0.008], [0.16, -0.56, -0.08, 0.008], [0.225, -0.60, -0.06, 0.008]]]);
  addT('cn10', 'nerves', true, [[[0.075, -0.565, -0.105, 0.011], [0.16, -0.60, -0.09, 0.011], [0.215, -0.67, -0.07, 0.01]]]);
  addT('cn11', 'nerves', true, [[[0.07, -0.62, -0.12, 0.008], [0.15, -0.66, -0.11, 0.008], [0.195, -0.73, -0.10, 0.008]], [[0.06, -0.80, -0.18, 0.006], [0.085, -0.70, -0.14, 0.007], [0.15, -0.66, -0.11, 0.008]]]);
  addT('cn12', 'nerves', true, [[[0.03, -0.565, -0.052, 0.008], [0.08, -0.60, 0.0, 0.008], [0.125, -0.655, 0.055, 0.008]]]);

  // arterias
  const SYLV = [0.44, -0.09, 0.20];
  addT('art_ica', 'arteries', true, [[[0.10, -0.48, 0.22, 0.021], [0.10, -0.36, 0.205, 0.02], [0.118, -0.27, 0.15, 0.019], [0.10, -0.19, 0.155, 0.018]]]);
  addT('art_mca', 'arteries', true, [
    [[0.10, -0.19, 0.155, 0.017], [0.22, -0.185, 0.19, 0.016], [0.33, -0.15, 0.21, 0.015], [SYLV[0], SYLV[1], SYLV[2], 0.014]],
    [[SYLV[0], SYLV[1], SYLV[2], 0.012], [0.60, 0.05, 0.25, 0.011, 1], [0.60, 0.20, 0.20, 0.01, 1], [0.55, 0.36, 0.10, 0.008, 1]],
    [[SYLV[0], SYLV[1], SYLV[2], 0.012], [0.62, 0.05, -0.05, 0.011, 1], [0.62, 0.14, -0.28, 0.01, 1], [0.56, 0.24, -0.45, 0.008, 1]],
    [[SYLV[0], SYLV[1], SYLV[2], 0.011], [0.60, -0.16, 0.20, 0.01, 1], [0.64, -0.14, 0.0, 0.009, 1], [0.62, -0.06, -0.22, 0.007, 1]],
    [[0.60, 0.05, 0.25, 0.009, 1], [0.56, 0.14, 0.44, 0.008, 1], [0.46, 0.24, 0.58, 0.007, 1]]]);
  addT('art_aca', 'arteries', true, [
    [[0.10, -0.19, 0.155, 0.014], [0.05, -0.18, 0.21, 0.013], [0.012, -0.17, 0.25, 0.012], [0.007, -0.11, 0.40, 0.012], [0.007, 0.03, 0.475, 0.011],
     [0.007, 0.19, 0.40, 0.011], [0.007, 0.25, 0.10, 0.01], [0.007, 0.25, -0.12, 0.009], [0.007, 0.19, -0.31, 0.008]],
    [[0.007, 0.03, 0.475, 0.008], [0.007, 0.27, 0.56, 0.007], [0.05, 0.46, 0.44, 0.006, 1]],
    [[0.007, 0.25, 0.10, 0.008], [0.007, 0.46, 0.10, 0.007], [0.06, 0.64, -0.06, 0.006, 1]]]);
  addT('art_pca', 'arteries', true, [
    [[0, -0.235, 0.035, 0.014], [0.07, -0.225, 0.03, 0.013], [0.135, -0.205, -0.04, 0.013], [0.17, -0.17, -0.17, 0.012], [0.13, -0.12, -0.34, 0.011],
     [0.05, -0.06, -0.50, 0.01], [0.008, -0.01, -0.66, 0.009], [0.008, 0.0, -0.80, 0.008]],
    [[0.17, -0.17, -0.17, 0.009], [0.30, -0.29, -0.22, 0.008, 1], [0.34, -0.37, 0.0, 0.007, 1]]]);
  addT('art_vertebrobasilar', 'arteries', false, [
    [[0, -0.49, 0.02, 0.018], [0, -0.42, 0.09, 0.018], [0, -0.36, 0.112, 0.017], [0, -0.29, 0.095, 0.017], [0, -0.235, 0.035, 0.016]],
    [[0.07, -0.84, -0.11, 0.014], [0.06, -0.66, -0.05, 0.014], [0.025, -0.54, -0.005, 0.014], [0, -0.49, 0.02, 0.015]],
    [[-0.07, -0.84, -0.11, 0.014], [-0.06, -0.66, -0.05, 0.014], [-0.025, -0.54, -0.005, 0.014], [0, -0.49, 0.02, 0.015]],
    [[0, -0.262, 0.07, 0.009], [0.10, -0.268, 0.03, 0.009], [0.17, -0.265, -0.12, 0.008], [0.21, -0.245, -0.32, 0.007]],
    [[0, -0.262, 0.07, 0.009], [-0.10, -0.268, 0.03, 0.009], [-0.17, -0.265, -0.12, 0.008], [-0.21, -0.245, -0.32, 0.007]],
    [[0, -0.42, 0.09, 0.009], [0.13, -0.44, 0.0, 0.008], [0.24, -0.47, -0.19, 0.007]],
    [[0, -0.42, 0.09, 0.009], [-0.13, -0.44, 0.0, 0.008], [-0.24, -0.47, -0.19, 0.007]],
    [[0.055, -0.62, -0.035, 0.009], [0.105, -0.61, -0.15, 0.008], [0.08, -0.555, -0.32, 0.008], [0.16, -0.61, -0.48, 0.007]],
    [[-0.055, -0.62, -0.035, 0.009], [-0.105, -0.61, -0.15, 0.008], [-0.08, -0.555, -0.32, 0.008], [-0.16, -0.61, -0.48, 0.007]]]);
  addT('willis', 'arteries', false, [
    [[-0.012, -0.17, 0.25, 0.009], [0.012, -0.17, 0.25, 0.009]],
    [[0.10, -0.2, 0.15, 0.009], [0.095, -0.215, 0.09, 0.009], [0.07, -0.225, 0.03, 0.009]],
    [[-0.10, -0.2, 0.15, 0.009], [-0.095, -0.215, 0.09, 0.009], [-0.07, -0.225, 0.03, 0.009]]]);

  /* =====================================================================
     6. TRACTOS (haces de líneas de corriente). r0/r1 = dispersión en origen y destino
     ===================================================================== */
  const TR = (A.tracts = []);
  const addTr = (entity, bi, bundles) => TR.push({ entity, bi, bundles });

  addTr('arcuate', true, [{ pts: [[0.50, 0.06, 0.33], [0.44, 0.21, 0.18], [0.42, 0.27, -0.08], [0.44, 0.25, -0.32], [0.49, 0.12, -0.42], [0.53, -0.02, -0.30], [0.55, -0.12, -0.10]], n: 44, r0: [0.04, 0.07, 0.07], r1: [0.03, 0.05, 0.09], mid: 0.022 }]);
  addTr('slf1', true, [{ pts: [[0.14, 0.42, 0.44], [0.16, 0.50, 0.15], [0.17, 0.53, -0.15], [0.16, 0.48, -0.42]], n: 26, r0: [0.05, 0.03, 0.06], r1: [0.05, 0.03, 0.06], mid: 0.02 }]);
  addTr('slf2', true, [{ pts: [[0.36, 0.29, 0.44], [0.36, 0.32, 0.15], [0.37, 0.32, -0.15], [0.42, 0.28, -0.44]], n: 28, r0: [0.05, 0.05, 0.06], r1: [0.05, 0.05, 0.05], mid: 0.022 }]);
  addTr('slf3', true, [{ pts: [[0.50, 0.08, 0.36], [0.50, 0.16, 0.12], [0.51, 0.18, -0.10], [0.53, 0.16, -0.28]], n: 24, r0: [0.03, 0.05, 0.05], r1: [0.03, 0.05, 0.05], mid: 0.018 }]);
  addTr('ilf', true, [{ pts: [[0.22, -0.02, -0.78], [0.36, -0.10, -0.50], [0.44, -0.17, -0.25], [0.46, -0.26, 0.05], [0.44, -0.32, 0.27]], n: 34, r0: [0.08, 0.08, 0.03], r1: [0.04, 0.04, 0.04], mid: 0.022 }]);
  addTr('ifof', true, [{ pts: [[0.20, 0.03, -0.78], [0.33, -0.02, -0.45], [0.36, -0.08, -0.12], [0.335, -0.13, 0.15], [0.30, -0.10, 0.42], [0.27, -0.08, 0.70]], n: 34, r0: [0.08, 0.10, 0.03], r1: [0.10, 0.07, 0.03], mid: 0.016 }]);
  addTr('uncinate', true, [{ pts: [[0.20, -0.17, 0.60], [0.29, -0.17, 0.40], [0.345, -0.18, 0.27], [0.40, -0.25, 0.24], [0.43, -0.32, 0.29]], n: 24, r0: [0.06, 0.03, 0.05], r1: [0.04, 0.04, 0.03], mid: 0.015 }]);
  addTr('cingulum', true, [{ pts: [[0.05, -0.12, 0.33], [0.055, -0.02, 0.50], [0.06, 0.18, 0.44], [0.06, 0.265, 0.15], [0.06, 0.27, -0.12], [0.06, 0.21, -0.33], [0.09, 0.07, -0.40], [0.19, -0.06, -0.32], [0.27, -0.20, -0.14], [0.28, -0.27, 0.03]], n: 22, r0: [0.02, 0.03, 0.03], r1: [0.03, 0.02, 0.04], mid: 0.013, samples: 64 }]);
  addTr('fat', true, [{ pts: [[0.12, 0.50, 0.26], [0.26, 0.34, 0.30], [0.42, 0.14, 0.34], [0.50, 0.04, 0.36]], n: 18, r0: [0.04, 0.03, 0.05], r1: [0.03, 0.04, 0.05], mid: 0.014 }]);
  addTr('mdlf', true, [{ pts: [[0.50, -0.22, 0.27], [0.54, -0.06, 0.0], [0.52, 0.06, -0.25], [0.42, 0.27, -0.46]], n: 18, r0: [0.03, 0.03, 0.05], r1: [0.05, 0.05, 0.04], mid: 0.014 }]);
  addTr('vof', true, [{ pts: [[0.38, -0.12, -0.60], [0.42, 0.02, -0.60], [0.38, 0.20, -0.58]], n: 16, r0: [0.05, 0.03, 0.05], r1: [0.05, 0.03, 0.05], mid: 0.014 }]);
  addTr('anterior_commissure', false, [{ pts: [[-0.36, -0.27, 0.13], [-0.19, -0.135, 0.17], [0, -0.09, 0.17], [0.19, -0.135, 0.17], [0.36, -0.27, 0.13]], n: 20, r0: [0.04, 0.04, 0.05], r1: [0.04, 0.04, 0.05], mid: 0.007 }]);
  addTr('cst', true, [{ pts: [[0.28, 0.58, -0.06], [0.24, 0.36, -0.03], [0.215, 0.05, 0.01], [0.13, -0.17, -0.025], [0.06, -0.36, 0.03], [0.035, -0.56, -0.07], [0.0, -0.70, -0.13], [-0.035, -0.82, -0.2]],
    n: 46, r1: [0.012, 0.01, 0.012], mid: 0.011, samples: 56,
    // origen repartido a lo largo del giro precentral (somatotopía medial → lateral)
    r0: function (rnd) {
      const u = rnd(), x = 0.05 + 0.5 * u, y = 0.22 + 0.44 * Math.sqrt(Math.max(0, 1 - (x / 0.67) * (x / 0.67))) - 0.05;
      return [x - 0.28, y - 0.58, zc(x, y) + 0.05 + (rnd() - 0.5) * 0.05 + 0.06];
    } }]);
  addTr('internal_capsule', true, [
    { pts: [[0.25, 0.36, 0.58], [0.21, 0.14, 0.36], [0.185, -0.01, 0.22], [0.16, -0.10, 0.06], [0.12, -0.19, -0.03]], n: 26, r0: [0.16, 0.08, 0.12], r1: [0.015, 0.01, 0.015], mid: 0.012 },
    { pts: [[0.35, 0.46, -0.35], [0.28, 0.28, -0.16], [0.225, 0.05, -0.03], [0.14, -0.13, -0.03], [0.12, -0.2, -0.04]], n: 26, r0: [0.16, 0.08, 0.16], r1: [0.015, 0.01, 0.015], mid: 0.012 },
    { pts: [[0.52, -0.02, -0.25], [0.36, -0.03, -0.16], [0.25, -0.06, -0.10], [0.14, -0.14, -0.05], [0.12, -0.2, -0.05]], n: 14, r0: [0.05, 0.12, 0.14], r1: [0.012, 0.01, 0.012], mid: 0.01 }]);
  addTr('thalamic_radiation', true, [{ pts: [[0.09, 0.03, 0.04], [0.175, 0.0, 0.24], [0.21, 0.10, 0.45], [0.24, 0.14, 0.70]], n: 26, r0: [0.02, 0.03, 0.03], r1: [0.14, 0.11, 0.05], mid: 0.011 }]);
  addTr('optic_radiation', true, [
    { pts: [[0.015, -0.205, 0.19], [0.10, -0.165, 0.07], [0.18, -0.12, -0.05], [0.215, -0.09, -0.105]], n: 14, r0: [0.008, 0.008, 0.008], r1: [0.012, 0.01, 0.012], mid: 0.007 },
    { pts: [[0.22, -0.08, -0.115], [0.30, 0.0, -0.30], [0.26, 0.04, -0.60], [0.09, 0.06, -0.80]], n: 18, r0: [0.012, 0.01, 0.012], r1: [0.03, 0.035, 0.02], mid: 0.012 },
    { pts: [[0.22, -0.09, -0.11], [0.30, -0.14, 0.02], [0.36, -0.15, -0.08], [0.34, -0.10, -0.38], [0.24, -0.05, -0.64], [0.09, -0.05, -0.80]], n: 16, r0: [0.012, 0.01, 0.012], r1: [0.03, 0.03, 0.02], mid: 0.012 }]);
  addTr('cerebellar_peduncles', true, [
    { pts: [[0.14, -0.375, -0.40], [0.05, -0.30, -0.16], [0.0, -0.21, -0.10], [-0.05, -0.14, -0.06], [-0.13, -0.01, -0.01]], n: 12, r0: [0.04, 0.02, 0.03], r1: [0.02, 0.02, 0.03], mid: 0.008 },
    { pts: [[-0.05, -0.36, 0.05], [0.10, -0.37, 0.035], [0.20, -0.39, -0.16], [0.30, -0.42, -0.40]], n: 22, r0: [0.03, 0.06, 0.02], r1: [0.10, 0.08, 0.10], mid: 0.012 },
    { pts: [[0.06, -0.60, -0.13], [0.085, -0.47, -0.19], [0.10, -0.40, -0.36]], n: 10, r0: [0.015, 0.03, 0.015], r1: [0.06, 0.04, 0.06], mid: 0.008 }]);
  // cuerpo calloso: fibras en U con fórceps menor (rodilla) y mayor (esplenio)
  (function () {
    const bundles = [];
    const N = 15;
    for (let i = 0; i < N; i++) {
      const t = i / (N - 1);                    // 0 = rodilla · 1 = esplenio
      const zcc = 0.38 - 0.64 * t;
      const ycc = 0.02 + 0.17 * Math.sqrt(Math.max(0, 1 - Math.pow((zcc - 0.06) / 0.34, 2)));
      const zt = t < 0.5 ? zcc + (0.5 - t) * 0.80 : zcc - (t - 0.5) * 0.82;   // apertura en abanico hacia los polos
      const yt = 0.08 + (0.33 + 0.05 * smoothstep(0.35, 0.65, t)) * Math.pow(Math.sin(Math.PI * t), 0.8) + 0.04 * t;   // sigue el perfil de la convexidad: bajo en los polos
      const xt = 0.20 + 0.16 * Math.sin(Math.PI * t);
      bundles.push({ pts: [[-xt, yt, zt], [-0.17, ycc + 0.07, zcc + (zt - zcc) * 0.35], [0, ycc, zcc], [0.17, ycc + 0.07, zcc + (zt - zcc) * 0.35], [xt, yt, zt]],
        n: 9, r0: [0.10, 0.055, 0.05], r1: [0.10, 0.055, 0.05], mid: 0.012, samples: 44 });
    }
    addTr('corpus_callosum', false, bundles);
  })();

  /* =====================================================================
     7. SISTEMAS NEUROMODULADORES: núcleos de origen y proyecciones (lado derecho)
     ===================================================================== */
  function diffuse(o) { // proyección difusa a todo el encéfalo desde un núcleo
    return [
      { pts: [o, [0.05, -0.13, 0.08], [0.07, -0.06, 0.38], [0.12, 0.10, 0.60], [0.25, 0.20, 0.62]], n: 8, r1: [0.2, 0.12, 0.10] },
      { pts: [o, [0.05, -0.13, 0.10], [0.055, -0.02, 0.50], [0.065, 0.27, 0.30], [0.075, 0.29, -0.10], [0.1, 0.24, -0.45], [0.15, 0.08, -0.75]], n: 8, r1: [0.12, 0.1, 0.06] },
      { pts: [o, [0.1, -0.16, 0.0], [0.25, -0.22, 0.0], [0.4, -0.26, 0.08]], n: 6, r1: [0.1, 0.06, 0.2] },
      { pts: [o, [0.2, -0.05, -0.05], [0.4, 0.15, -0.1], [0.5, 0.3, -0.25]], n: 6, r1: [0.08, 0.16, 0.25] },
      { pts: [o, [0.07, -0.09, -0.01], [0.12, 0.02, -0.03]], n: 4, r1: [0.05, 0.04, 0.08] },
      { pts: [[o[0], Math.min(o[1], -0.3), o[2]], [0.06, -0.36, -0.24], [0.2, -0.41, -0.44]], n: 5, r1: [0.14, 0.07, 0.12] },
      { pts: [[o[0], Math.min(o[1], -0.4), -0.14], [0.02, -0.66, -0.18], [0.02, -0.84, -0.22]], n: 4, r1: [0.02, 0.01, 0.02] },
    ];
  }
  const VTA = [0.012, -0.2, -0.045], SNC = [0.075, -0.195, -0.035], NBM = [0.185, -0.14, 0.12];
  A.neuromod = [
    { entity: 'sys_dopamine', nuclei: ['substantia_nigra', 'vta'], targets: ['caudate', 'putamen', 'accumbens', 'amygdala', 'hypothalamus', 'pituitary'], paths: [
      { pts: [SNC, [0.13, -0.12, 0.03], [0.21, -0.07, 0.10], [0.265, -0.05, 0.165]], n: 10, r1: [0.035, 0.08, 0.12] },
      { pts: [SNC, [0.12, -0.10, 0.10], [0.14, 0.0, 0.27]], n: 6, r1: [0.04, 0.04, 0.05] },
      { pts: [VTA, [0.06, -0.16, 0.10], [0.10, -0.135, 0.245]], n: 7, r1: [0.025, 0.02, 0.025] },
      { pts: [VTA, [0.13, -0.17, 0.06], [0.25, -0.21, 0.105]], n: 4, r1: [0.03, 0.03, 0.03] },
      { pts: [VTA, [0.05, -0.14, 0.12], [0.07, -0.05, 0.38], [0.10, 0.08, 0.58], [0.2, 0.14, 0.70]], n: 10, r1: [0.16, 0.11, 0.05] },
      { pts: [[0.01, -0.14, 0.10], [0.006, -0.22, 0.145], [0.004, -0.29, 0.172]], n: 3, r1: [0.01, 0.01, 0.01] }] },
    { entity: 'sys_serotonin', nuclei: ['raphe'], targets: ['thalamus', 'hippocampus', 'amygdala', 'hypothalamus'], paths: diffuse([0.008, -0.24, -0.105]) },
    { entity: 'sys_noradrenaline', nuclei: ['locus_coeruleus'], targets: ['thalamus', 'hippocampus', 'amygdala'], paths: diffuse([0.035, -0.33, -0.135]) },
    { entity: 'sys_acetylcholine', nuclei: ['basal_forebrain', 'septum', 'ppn'], targets: ['hippocampus', 'amygdala', 'thalamus'], paths: [
      { pts: [NBM, [0.21, -0.02, 0.38], [0.25, 0.16, 0.64]], n: 7, r1: [0.18, 0.12, 0.08] },
      { pts: [NBM, [0.36, -0.02, 0.1], [0.45, 0.2, -0.1], [0.4, 0.36, -0.35]], n: 8, r1: [0.1, 0.12, 0.22] },
      { pts: [NBM, [0.3, -0.2, 0.12], [0.45, -0.26, 0.0]], n: 6, r1: [0.1, 0.06, 0.2] },
      { pts: [NBM, [0.06, -0.04, 0.47], [0.07, 0.27, 0.22], [0.08, 0.28, -0.25], [0.12, 0.12, -0.7]], n: 6, r1: [0.1, 0.1, 0.06] },
      { pts: [NBM, [0.22, -0.165, 0.115], [0.25, -0.21, 0.105]], n: 3, r1: [0.02, 0.02, 0.02] },
      { pts: [[0.018, -0.03, 0.20], [0.022, 0.095, 0.07], [0.03, 0.115, -0.07], [0.10, 0.06, -0.21], [0.20, -0.03, -0.235], [0.285, -0.15, -0.12]], n: 5, r1: [0.02, 0.02, 0.04] },
      { pts: [[0.05, -0.262, -0.105], [0.08, -0.12, -0.06], [0.115, 0.01, -0.04]], n: 5, r1: [0.05, 0.04, 0.08] },
      { pts: [[0.05, -0.262, -0.105], [0.045, -0.4, -0.1], [0.03, -0.55, -0.13]], n: 3, r1: [0.02, 0.02, 0.02] }] },
    { entity: 'sys_histamine', nuclei: ['hypothalamus'], targets: ['thalamus'], paths: diffuse([0.03, -0.15, 0.06]) },
    { entity: 'sys_orexin', nuclei: ['hypothalamus'], targets: ['locus_coeruleus', 'raphe', 'vta', 'basal_forebrain'], paths: [
      { pts: [[0.06, -0.12, 0.09], [0.05, -0.22, -0.06], [0.035, -0.33, -0.135]], n: 4, r1: [0.008, 0.02, 0.008] },
      { pts: [[0.06, -0.12, 0.09], [0.03, -0.19, -0.05], [0.006, -0.3, -0.108]], n: 4, r1: [0.008, 0.03, 0.008] },
      { pts: [[0.06, -0.12, 0.09], [0.04, -0.17, 0.02], [0.012, -0.2, -0.045]], n: 3, r1: [0.01, 0.01, 0.01] },
      { pts: [[0.06, -0.12, 0.09], [0.12, -0.13, 0.10], [0.185, -0.14, 0.12]], n: 3, r1: [0.015, 0.01, 0.015] },
      { pts: [[0.06, -0.12, 0.09], [0.07, -0.06, 0.38], [0.12, 0.10, 0.60], [0.25, 0.20, 0.62]], n: 6, r1: [0.2, 0.12, 0.10] },
      { pts: [[0.06, -0.12, 0.09], [0.2, -0.05, -0.05], [0.4, 0.15, -0.1], [0.5, 0.3, -0.25]], n: 6, r1: [0.08, 0.16, 0.25] }] },
  ];

  /* =====================================================================
     8. ÁRBOL DEL EXPLORADOR
     ===================================================================== */
  const areasOf = (lobe) => AREAS.map((a) => a[0]).filter((id) => ENT[id].lobe === lobe);
  A.tree = [
    { id: 'cortex', children: ['frontal', 'parietal', 'temporal', 'occipital', 'limbic', 'insula'].map((l) => ({ id: l, children: areasOf(l).map((id) => ({ id })) })) },
    { label: 'Áreas de Brodmann', mode: 'brodmann', children: BAS.map((b) => ({ id: b[0] })) },
    { id: 'networks', children: ['net_default', 'net_salience', 'net_frontoparietal', 'net_dorsal_attention', 'net_ventral_attention', 'net_somatomotor', 'net_visual', 'net_limbic', 'net_language'].map((id) => ({ id })) },
    { id: 'basal_ganglia', children: [{ id: 'caudate' }, { id: 'putamen' }, { id: 'globus_pallidus', children: [{ id: 'gpe' }, { id: 'gpi' }] }, { id: 'accumbens' }, { id: 'subthalamic' }, { id: 'substantia_nigra' }, { id: 'claustrum' }, { id: 'basal_forebrain' }, { id: 'septum' }] },
    { id: 'diencephalon', children: [{ id: 'thalamus', children: ['th_anterior', 'th_md', 'th_vavl', 'th_vp', 'th_lp', 'th_pulvinar', 'th_lgn', 'th_mgn'].map((id) => ({ id })) }, { id: 'hypothalamus' }, { id: 'mammillary' }, { id: 'pituitary' }, { id: 'pineal' }] },
    { id: 'limbic_system', children: [{ id: 'hippocampus' }, { id: 'amygdala' }, { id: 'fornix' }] },
    { id: 'brainstem', children: [{ id: 'midbrain', children: [{ id: 'superior_colliculus' }, { id: 'inferior_colliculus' }] }, { id: 'pons' }, { id: 'medulla', children: [{ id: 'inferior_olive' }] }, { id: 'red_nucleus' }, { id: 'vta' }, { id: 'locus_coeruleus' }, { id: 'raphe' }, { id: 'ppn' }] },
    { id: 'cerebellum', children: ['cb_anterior', 'cb_posterior', 'cb_vermis', 'cb_flocculonodular', 'dentate', 'interposed', 'fastigial'].map((id) => ({ id })) },
    { id: 'cranial_nerves', children: ['cn1', 'cn2', 'cn3', 'cn4', 'cn5', 'cn6', 'cn7', 'cn8', 'cn9', 'cn10', 'cn11', 'cn12'].map((id) => ({ id })) },
    { id: 'ventricles', children: [{ id: 'lateral_ventricle' }, { id: 'third_ventricle' }, { id: 'fourth_ventricle' }] },
    { id: 'tracts', children: [
      { id: 'assoc_fibers', children: ['arcuate', 'slf1', 'slf2', 'slf3', 'ilf', 'ifof', 'uncinate', 'cingulum', 'fat', 'mdlf', 'vof'].map((id) => ({ id })) },
      { id: 'commissural_fibers', children: [{ id: 'corpus_callosum' }, { id: 'anterior_commissure' }] },
      { id: 'projection_fibers', children: ['cst', 'internal_capsule', 'thalamic_radiation', 'optic_radiation', 'cerebellar_peduncles'].map((id) => ({ id })) }] },
    { id: 'neuromodulators', children: ['sys_dopamine', 'sys_serotonin', 'sys_noradrenaline', 'sys_acetylcholine', 'sys_histamine', 'sys_orexin'].map((id) => ({ id })) },
    { id: 'vascular', children: ['art_aca', 'art_mca', 'art_pca', 'art_vertebrobasilar', 'art_ica', 'willis', 'watershed'].map((id) => ({ id })) },
  ];
  // padre e hijos según el árbol (la primera aparición manda)
  (function walk(nodes, parent) {
    nodes.forEach((n) => {
      if (n.id) {
        const e = ENT[n.id];
        if (!e.parent && parent && n.id !== 'corpus_callosum') e.parent = parent;
        if (n.children) e.children = n.children.filter((c) => c.id).map((c) => c.id);
      }
      if (n.children) walk(n.children, n.id || parent);
    });
  })(A.tree, null);
  ENT.corpus_callosum.parent = 'commissural_fibers';
  ENT.fornix.parent = 'limbic_system';

  const MODE_BY_CAT = { lobe: 'lobes', area: 'areas', ba: 'brodmann', network: 'networks', deep: 'deep', nerve: 'deep', tract: 'tracts', neuromod: 'neuromod', vascular: 'vascular' };
  A.modeOf = function (id) { const e = ENT[id]; return e ? e.mode || MODE_BY_CAT[e.cat] || 'lobes' : 'lobes'; };
  A.label = function (id) { const e = ENT[id]; return e ? e.label || e.name : id; };
  A.VASC = ['art_aca', 'art_mca', 'art_pca', 'watershed'];
  // Transformación afín aproximada modelo ↔ espacio MNI152 (mm). +x del modelo = hemisferio izquierdo = x MNI negativa.
  // Factores y desplazamientos ajustados con los centroides de Julich-Brain v3.1 (EBRAINS / siibra).
  A.toMNI = (p) => [-105 * p[0], 104 * p[2] - 16, 110 * p[1] + 6];
  A.fromMNI = (m) => [-m[0] / 105, (m[2] - 6) / 110, (m[1] + 16) / 104];

  /* =====================================================================
     9. JULICH-BRAIN v3.1 (EBRAINS): áreas citoarquitectónicas situadas por su centroide en el espacio MNI152.
        Cada vértice de la corteza recibe el área cuyo centroide queda más cerca (los centroides de otro lóbulo
        se penalizan para respetar los surcos mayores); lejos de todo centroide queda como «GapMap» (sin mapa).
     ===================================================================== */
  A.CYTO = [];
  A.cyto = function () { return 0; };
  const JB = (A.julich = window.BRAIN_JULICH || null);
  if (JB && JB.areas) (function () {
    const GN = JB.groups.map((g) => g[1]);
    const LOBES = [['frontal lobe', 'jbg_frontal', 'frontal'], ['parietal lobe', 'jbg_parietal', 'parietal'], ['temporal lobe', 'jbg_temporal', 'temporal'],
      ['occipital lobe', 'jbg_occipital', 'occipital'], ['limbic lobe', 'jbg_limbic', 'limbic'], ['insula', 'jbg_insula', 'insula']];
    const lobeOf = (a) => { for (let i = 0; i < LOBES.length; i++) if (a.g.some((gi) => JB.groups[gi][0] === LOBES[i][0])) return i; return -1; };
    // Colores del visor de EBRAINS: se conserva el tono, pero se sube la saturación y la luminosidad de los apagados
    // para que cada área se distinga del fondo y del gris de los GapMaps (los grises reciben un tono propio).
    const vis = (c, i) => {
      const r = parseInt(c.substr(1, 2), 16) / 255, g = parseInt(c.substr(3, 2), 16) / 255, b = parseInt(c.substr(5, 2), 16) / 255;
      const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
      let h = 0, s = 0, l = (mx + mn) / 2;
      if (d > 0) { s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn); h = (mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4) / 6; }
      if (s < 0.12) h = (i * 0.61803) % 1;
      s = Math.max(s, 0.5); l = Math.min(0.7, Math.max(0.5, l));
      const q = l < 0.5 ? l * (1 + s) : l + s - l * s, p = 2 * l - q;
      const f = (t) => { t = ((t % 1) + 1) % 1; return t < 1 / 6 ? p + (q - p) * 6 * t : t < 1 / 2 ? q : t < 2 / 3 ? p + (q - p) * (2 / 3 - t) * 6 : p; };
      return '#' + [f(h + 1 / 3), f(h), f(h - 1 / 3)].map((v) => Math.round(v * 255).toString(16).padStart(2, '0')).join('');
    };
    const slug = (k) => 'jb_' + k.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_+|_+$/g, '');
    def('julich', 'Citoarquitectura (Julich-Brain)', 'group', '#7FDBFF', { mode: 'cyto', label: 'Julich-Brain', children: [] });
    LOBES.forEach((l) => def(l[1], ENT[l[2]].name + ': áreas de Julich-Brain', 'cyto', ENT[l[2]].color, { label: ENT[l[2]].name, parent: 'julich', children: [], lobe: l[2] }));
    def('jb_gap', 'GapMaps: corteza aún sin mapa citoarquitectónico', 'cyto', '#4a5163', { label: 'Sin mapa (GapMap)', parent: 'julich' });
    const surf = [];
    JB.areas.forEach((a, i) => {
      a.i = i; a.id = slug(a.k); a.lobe = lobeOf(a); a.path = a.g.map((gi) => GN[gi]);
      if ((a.t === 'ctx' || a.t === 'ins') && a.lobe >= 0) surf.push(a);
    });
    const nat = (p, q) => p.localeCompare(q, 'es', { numeric: true });
    surf.sort((p, q) => p.lobe - q.lobe || nat(p.path[p.path.length - 1], q.path[q.path.length - 1]) || nat(p.k, q.k));
    surf.forEach((a, i) => {
      const g = LOBES[a.lobe][1];
      def(a.id, a.n.replace(/^Area /, 'Área '), 'cyto', vis(a.c, i), { label: a.k, parent: g, jb: a.i, ci: i });
      ENT[g].children.push(a.id);
      (ENT[g].cr = ENT[g].cr || [i, i])[1] = i;
      A.CYTO.push(a.id);
    });
    const n = surf.length, GAP = n;
    A.CYTO.push('jb_gap');
    ENT.jb_gap.ci = GAP; ENT.jb_gap.cr = [GAP, GAP];
    ENT.julich.children = LOBES.map((l) => l[1]).concat(['jb_gap']);
    ENT.julich.cr = [0, GAP];
    A.tree.push({ id: 'julich', children: LOBES.map((l) => ({ id: l[1], children: ENT[l[1]].children.map((id) => ({ id })) })).concat([{ id: 'jb_gap' }]) });
    JB.surface = surf; JB.byId = {}; JB.areas.forEach((a) => { JB.byId[a.id] = a; });

    // Semillas en coordenadas del hemisferio (x > 0): el izquierdo usa los centroides izquierdos y el derecho los suyos.
    // Los centroides quedan dentro de la cinta cortical plegada (de media ~9 mm bajo la envolvente), así que se proyectan
    // radialmente a la superficie del modelo: las áreas del fondo de un surco aparecen en el labio de ese surco.
    const HC = [0.19, 0.08, -0.05];              // centro aproximado del hemisferio
    const radial = (q) => {
      const f = A.cortex.base;
      if (f(q[0], q[1], q[2]) >= 0) return A.cortex.project(q, 0);
      let dx = q[0] - HC[0], dy = q[1] - HC[1], dz = q[2] - HC[2];
      const dl = Math.hypot(dx, dy, dz) || 1; dx /= dl; dy /= dl; dz /= dl;
      let t0 = 0, t1 = 0.01;
      while (t1 < 0.6 && f(q[0] + dx * t1, q[1] + dy * t1, q[2] + dz * t1) < 0) { t0 = t1; t1 += 0.01; }
      for (let k = 0; k < 12; k++) { const t = (t0 + t1) / 2; if (f(q[0] + dx * t, q[1] + dy * t, q[2] + dz * t) < 0) t0 = t; else t1 = t; }
      return [Math.max(0, q[0] + dx * t1), q[1] + dy * t1, q[2] + dz * t1];
    };
    const toSurf = (f, x, y, z) => {
      const h = 0.004;
      for (let k = 0; k < 8; k++) {
        const d = f(x, y, z), gx = f(x + h, y, z) - f(x - h, y, z), gy = f(x, y + h, z) - f(x, y - h, z), gz = f(x, y, z + h) - f(x, y, z - h);
        const gl = Math.hypot(gx, gy, gz) || 1;
        x -= (gx / gl) * d; y -= (gy / gl) * d; z -= (gz / gl) * d;
      }
      return [x, y, z];
    };
    const mkSeeds = (key) => {
      const s = new Float32Array(n * 3);
      surf.forEach((a, i) => {
        let q = A.fromMNI(a[key]);
        q[0] = Math.abs(q[0]);
        q = a.lobe === 5 ? toSurf(eIns.f, q[0], q[1], q[2]) : radial(q);
        s[i * 3] = q[0]; s[i * 3 + 1] = q[1]; s[i * 3 + 2] = q[2];
      });
      return s;
    };
    const SEED = { L: mkSeeds('L'), R: mkSeeds('R') };
    const lobeIdx = surf.map((a) => a.lobe);
    // lóbulos de Julich que compiten sin penalización en cada parcela del modelo
    const LKEY = ['frontal', 'parietal', 'temporal', 'occipital', 'limbic', 'insula'], COMPAT = {};
    Object.keys(P).forEach((pid) => {
      let m = 1 << LKEY.indexOf(P[pid][0]);
      if (pid === 'l_28' || pid === 'l_36') m |= 1 << 2;   // el giro parahipocampal es «temporal» en Julich-Brain
      if (pid === 'p_43') m |= 1;                         // opérculos frontal y parietal
      COMPAT[pid] = m;
    });
    // Correspondencias seguras entre áreas de Julich-Brain y parcelas del modelo (equivalencias con Brodmann publicadas
    // por el propio grupo de Jülich): esas áreas ganan ventaja en «su» parcela, de modo que respetan los mismos surcos
    // que el resto de mapas. Las marcadas con * (áreas primarias) además se penalizan fuera de ella.
    const HOME = {
      '4a*': 'f_m1', '4p*': 'f_m1', '3a*': 'p_s1', '3b*': 'p_s1', '1*': 'p_s1', '2*': 'p_s1',
      'hOc1*': 'o_17', 'hOc2': 'o_18', 'hOc5': 'o_mt', 'Te 1.0*': 't_41', 'Te 1.1*': 't_41', 'Te 1.2*': 't_41',
      '44': 'f_44', '45': 'f_45', '6d1': 'f_pml', '6d2': 'f_pml', '6d3': 'f_pml', '6v1': 'f_pml', '6v2': 'f_pml', '6v3': 'f_pml', '6r1': 'f_pml',
      '6ma': 'f_sma', '6mp': 'f_sma', '8v1': 'f_fef', '8v2': 'f_fef', '8d1': 'f_fef', '8d2': 'f_fef',
      'Fp1': 'f_10 f_10m', 'Fp2': 'f_10 f_10m', 'Fo1': 'f_11 f_11m', 'Fo2': 'f_11 f_11m', 'Fo3': 'f_11 f_11m', 'Fo4': 'f_11 f_47', 'Fo5': 'f_11 f_47', 'Fo6': 'f_47 f_11', 'Fo7': 'f_47 f_11',
      'PF': 'p_40d p_40v', 'PFm': 'p_40d p_40v', 'PFt': 'p_40d p_40v', 'PFop': 'p_40v p_43', 'PFcm': 'p_40v p_43', 'PGa': 'p_39', 'PGp': 'p_39',
      '5L': 'p_5', '5M': 'p_5', '5Ci': 'p_5', '7A': 'p_7', '7PC': 'p_7', '7P': 'p_7 p_7m', '7M': 'p_7m',
      'Op1': 'p_43 p_40v', 'Op2': 'p_43 p_40v', 'Op3': 'p_43', 'Op4': 'p_43',
      'Te 2.1': 't_22 t_22p', 'Te 2.2': 't_22 t_22p', 'Te 3': 't_22 t_22p', 'TPJ': 't_22p p_39 p_40v',
      'FG1': 't_37', 'FG2': 't_37', 'FG3': 't_37 t_20', 'FG4': 't_37 t_20', 'EC': 'l_28', 'Ph1': 'l_36', 'Ph2': 'l_36', 'Ph3': 'l_36',
      '25': 'l_25', 's24': 'l_25 l_24', 'p24ab': 'l_24', 'p24c': 'l_24 l_32', '33': 'l_24', 'p32': 'l_32', 's32': 'l_32 l_25',
    };
    const PIDS = Object.keys(P), homeMask = new Array(n).fill(null), strict = new Uint8Array(n);
    Object.keys(HOME).forEach((key) => {
      const st = key.endsWith('*'), k = st ? key.slice(0, -1) : key, i = surf.findIndex((a) => a.k === k);
      if (i < 0) return;
      const m = {}; HOME[key].split(' ').forEach((pid) => { if (P[pid]) m[pid] = 1; });
      homeMask[i] = m; strict[i] = st ? 1 : 0;
    });
    // ajuste de distancia por parcela: ADJ[pid][i] (penalización de otro lóbulo, ventaja en casa, penalización fuera de casa)
    const PEN = 0.06, BON = 0.05, AWAY = 0.05, CUT = 0.17, ADJ = {};
    PIDS.forEach((pid) => {
      const adj = new Float32Array(n), mask = COMPAT[pid];
      for (let i = 0; i < n; i++) {
        let v = (mask >> lobeIdx[i]) & 1 ? 0 : PEN;
        if (homeMask[i]) v += homeMask[i][pid] ? -BON : strict[i] ? AWAY : 0;
        adj[i] = v;
      }
      ADJ[pid] = adj;
    });
    A.cyto = function (parcel, side, x, y, z) {   // → índice en A.CYTO
      const S = SEED[side === 'R' ? 'R' : 'L'], adj = ADJ[parcel], ins = ((COMPAT[parcel] || 0) >> 5) & 1;
      if (!adj) return GAP;
      let best = GAP, bd = ins ? 9 : CUT;
      for (let i = 0; i < n; i++) {
        if ((lobeIdx[i] === 5 ? 1 : 0) !== ins) continue;  // la ínsula solo compite consigo misma
        const dx = x - S[i * 3], dy = y - S[i * 3 + 1], dz = z - S[i * 3 + 2], lim = bd + BON, d2 = dx * dx + dy * dy + dz * dz;
        if (d2 >= lim * lim) continue;
        const d = Math.sqrt(d2) + adj[i];
        if (d < bd) { bd = d; best = i; }
      }
      return best;
    };
    A.cytoSeed = function (ci, side) { const S = SEED[side === 'R' ? 'R' : 'L']; return ci < n ? [(side === 'R' ? -1 : 1) * S[ci * 3], S[ci * 3 + 1], S[ci * 3 + 2]] : null; };
  })();

  MODE_BY_CAT.cyto = 'cyto';
})();
