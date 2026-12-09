/* ui.js — interfaz: vistas, explorador, ficha de información, buscador, barra de herramientas y leyenda */
(function () {
  'use strict';
  const A = window.BrainAnatomy, ENT = A.entities, App = window.BrainApp;
  const INFO = window.BRAIN_INFO || {}, X = window.BRAIN_EXTRA || {};
  const UI = (window.BrainUI = {});
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const norm = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

  const ICONS = {
    menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
    cyto: '<path d="M12 3.2l3.6 2.1v4.2L12 11.6 8.4 9.5V5.3zM7.8 12.4l3.6 2.1v4.2l-3.6 2.1-3.6-2.1v-4.2zM16.2 12.4l3.6 2.1v4.2l-3.6 2.1-3.6-2.1v-4.2z"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    close: '<path d="M6 6l12 12M18 6 6 18"/>',
    chev: '<path d="m9 6 6 6-6 6"/>',
    lobes: '<path d="M12 5c-2.4-1.7-6-.4-6.3 2.7C3.5 8.600 3 11.200 4.400 12.800c-1 2 0 4.600 2.300 5 .700 2 3.400 2.700 5.300 1.300z"/><path d="M12 5c2.400-1.700 6-.4 6.300 2.700 2.200.900 2.700 3.500 1.300 5.100 1 2 0 4.600-2.300 5-.700 2-3.400 2.700-5.300 1.300"/>',
    areas: '<path d="M4 5h7v6H4zM13 5h7v9h-7zM4 13h7v6H4zM13 16h7v3h-7z"/>',
    brodmann: '<rect x="3.500" y="5" width="17" height="14" rx="3"/><text x="12" y="15.800" text-anchor="middle" font-size="9.500" font-weight="700" fill="currentColor" stroke="none" font-family="system-ui,sans-serif">44</text>',
    networks: '<circle cx="6" cy="7" r="2.200"/><circle cx="18" cy="6" r="2.200"/><circle cx="12" cy="17" r="2.200"/><circle cx="19.500" cy="15.500" r="1.500"/><path d="M8.200 6.800 15.800 6.200M7 9l4 6M17 8l-4 7M14.200 16.800l3.800-.9"/>',
    deep: '<circle cx="12" cy="12" r="8.500" stroke-dasharray="3 3"/><ellipse cx="12" cy="12" rx="4.500" ry="3.200"/><circle cx="12" cy="12" r=".8"/>',
    tracts: '<path d="M4 18c2-8 6-12 16-12M4 13.500c3-6 7-8.500 13.500-8.500M7 20c2-6.500 6-9.500 13-9.500"/>',
    neurons: '<circle cx="9" cy="10" r="3"/><path d="M11.300 12.200 18.500 19M9 7V3.500M6.300 8.600 3.200 7.300M6.500 12 4 15M9 13v4M18.500 19l2.300-.5M18.500 19l-.5 2.300"/>',
    neuromod: '<path d="M12 3.500c3 4 5.500 6.600 5.500 10a5.500 5.500 0 0 1-11 0c0-3.400 2.500-6 5.500-10z"/><path d="M9.500 14a2.500 2.500 0 0 0 2.500 2.500"/>',
    vascular: '<path d="M12 21V11M12 11c0-4-5-3.500-5-8M12 11c0-4 5-3.500 5-8M12 15c-3 0-4-2-6-2M12 17.500c3 0 4-2 6-2"/>',
    tour: '<circle cx="12" cy="12" r="9"/><path d="m15.500 8.500-2 5-5 2 2-5z"/>',
    quiz: '<circle cx="12" cy="12" r="9"/><path d="M9.600 9.300a2.500 2.500 0 1 1 3.600 2.300c-.8.5-1.200 1-1.200 2M12 16.900v.1"/>',
    data: '<path d="M5 20V10M10 20V4M15 20v-7M20 20V8"/>',
    help: '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 10h.01M11 10h.01M15 10h.01M7.500 14h9"/>',
    focus: '<path d="M4 9V5h4M20 9V5h-4M4 15v4h4M20 15v4h-4"/><circle cx="12" cy="12" r="2.500"/>',
    isolate: '<circle cx="12" cy="12" r="4"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/>',
    up: '<path d="M12 19V6M6 11l6-6 6 6"/>',
    home: '<path d="M4 11 12 4l8 7M6 10v9h12v-9"/>',
    tag: '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.500" cy="8.500" r="1.200"/>',
    rotate: '<path d="M20 12a8 8 0 1 1-2.600-5.900M20 4v4h-4"/>',
    camera: '<path d="M4 8h3l1.500-2h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.200"/>',
    full: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    cut: '<path d="M4 20 20 4"/><path d="M5 11c0-4 3-7 7-7M19 13c0 4-3 7-7 7" stroke-dasharray="2.500 2.500"/>',
    explode: '<path d="M12 3v5M12 16v5M3 12h5M16 12h5M5.600 5.600l3 3M15.400 15.400l3 3M18.400 5.600l-3 3M8.600 15.400l-3 3"/>',
    opacity: '<circle cx="12" cy="12" r="8.500"/><path d="M12 3.500v17M12 7.500h7.200M12 12h8.500M12 16.500h7.200"/>',
    layers: '<path d="m12 4 9 5-9 5-9-5zM3 14l9 5 9-5"/>',
    panel: '<rect x="3.500" y="5" width="17" height="14" rx="2"/><path d="M14.500 5v14"/>',
    link: '<path d="M14 5h5v5M19 5l-8 8M11 7H6v11h11v-5"/>',
    book: '<path d="M5 4h10a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h10"/>',
    spark: '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.500 2.500M15.500 15.500 18 18M18 6l-2.500 2.500M8.500 15.500 6 18"/>',
    play: '<path d="M7 5v14l12-7z"/>',
  };
  const ic = (name, size) => '<svg class="ic" viewBox="0 0 24 24" width="' + (size || 20) + '" height="' + (size || 20) + '" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (ICONS[name] || '') + '</svg>';
  Object.assign(UI, { $, $$, esc, norm, ic });

  const CAT = { group: 'Sistema', lobe: 'Lóbulo', area: 'Área funcional', ba: 'Área de Brodmann', network: 'Red funcional', deep: 'Estructura', nerve: 'Par craneal', tract: 'Tracto de sustancia blanca', neuromod: 'Sistema neuromodulador', vascular: 'Irrigación', cyto: 'Citoarquitectura · Julich-Brain', special: 'Vista' };
  UI.CAT = CAT;
  const MODE_ORDER = ['lobes', 'areas', 'brodmann', 'cyto', 'networks', 'deep', 'tracts', 'neurons', 'neuromod', 'vascular'];
  UI.MODE_ORDER = MODE_ORDER;
  const MODE_NOTE = {
    lobes: 'Un clic selecciona el lóbulo; el segundo clic entra en sus áreas funcionales.',
    areas: 'Los surcos central, lateral (Silvio), parietooccipital y calcarino coinciden con los límites entre áreas.',
    brodmann: 'Límites aproximados: Brodmann los definió en un solo cerebro y varían entre individuos.',
    cyto: 'Cada área ocupa la corteza más próxima al centroide de su mapa probabilístico. En gris, la corteza que el atlas aún no ha cartografiado (GapMaps).',
    networks: 'Lenguaje lateralizado a la izquierda y atención ventral a la derecha, como describe la base de conocimiento.',
    deep: 'Clic en el tálamo, el tronco o el cerebelo para entrar en sus núcleos y subdivisiones.',
    tracts: 'Asociación (dentro de un hemisferio), comisurales (entre hemisferios) y de proyección (corteza ↔ centros inferiores).',
    neurons: '',
    neuromod: 'Elige un sistema en la leyenda para ver sus núcleos de origen y sus proyecciones.',
    vascular: 'ACA: cara medial · ACM: cara lateral · ACP: occipital y temporal inferior. Las franjas lila son zonas limítrofes.',
  };
  let ready = false;
  let legendCollapsed = null;
  let autoDeep = false;

  /* ---------------------------------------------------------------- utilidades */
  let toastTimer = 0;
  UI.toast = function (msg, ms) {
    const t = $('#toast');
    t.textContent = msg; t.classList.add('on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove('on'), ms || 3200);
  };
  function parentsOf(id) {
    const out = []; let e = ENT[id], guard = 0;
    while (e && e.parent && guard++ < 8) { out.push(e.parent); e = ENT[e.parent]; }
    return out;
  }
  UI.parentsOf = parentsOf;
  // referencias cruzadas entre mapas (lóbulo ↔ área ↔ Brodmann ↔ red) a partir de la parcelación
  const XREF = {};
  Object.keys(A.parcels).forEach((pid) => {
    ['L', 'R'].forEach((side) => {
      const p = A.parcelInfo(pid, side), ids = [p.lobe, p.area, p.ba, p.network];
      ids.forEach((a) => ids.forEach((b) => { if (a !== b) (XREF[a] = XREF[a] || new Set()).add(b); }));
    });
  });
  const chip = (id) => (ENT[id] ? '<button type="button" class="chip" data-go="' + id + '"><i style="background:' + ENT[id].color + '"></i>' + esc(A.label(id)) + '</button>' : '');
  UI.chip = chip;


  /* ---------------------------------------------------------------- Julich-Brain (EBRAINS): fichas generadas a partir del atlas */
  const JB = A.julich && A.julich.surface ? A.julich : null;
  const JB_SRC = '04-funcional/05-atlas-julich-brain-ebrains.md';
  const mm = (v) => (v < 0 ? '−' : '') + Math.abs(Math.round(v));
  const mni = (c) => (c ? mm(c[0]) + ', ' + mm(c[1]) + ', ' + mm(c[2]) : '—');
  UI.mni = mni;
  // lo que se sabe de cada familia de áreas (publicaciones del grupo de Jülich y tabla de Brodmann de la base de conocimiento)
  const JB_FAM = [
    [/^4a$/, 'Corteza motora primaria (área 4 de Brodmann), parte anterior: ocupa la superficie del giro precentral.'],
    [/^4p$/, 'Corteza motora primaria (área 4 de Brodmann), parte posterior: queda en la pared anterior del surco central.'],
    [/^3a$/, 'Corteza somatosensorial primaria en el fondo del surco central; recibe sobre todo información propioceptiva.'],
    [/^3b$/, 'Corteza somatosensorial primaria en la pared posterior del surco central: principal entrada táctil desde el tálamo.'],
    [/^1$/, 'Corteza somatosensorial en la corona del giro postcentral (área 1 de Brodmann).'],
    [/^2$/, 'Corteza somatosensorial en la parte posterior del giro postcentral; integra tacto y propiocepción.'],
    [/^44$/, 'Pars opercularis del giro frontal inferior. Con el área 45 forma la región de Broca en el hemisferio dominante.'],
    [/^45$/, 'Pars triangularis del giro frontal inferior. Con el área 44 forma la región de Broca en el hemisferio dominante.'],
    [/^hOc1$/, 'Corteza visual primaria (V1, área 17 o corteza estriada), en los labios y el fondo del surco calcarino.'],
    [/^hOc2$/, 'Corteza visual secundaria (V2, área 18), que rodea a la corteza visual primaria.'],
    [/^hOc3[dv]$/, 'Corteza visual extraestriada: equivalente citoarquitectónico de V3 (d, dorsal; v, ventral).'],
    [/^hOc4d$/, 'Corteza visual extraestriada dorsal, candidata a V3A.'],
    [/^hOc4v$/, 'Corteza visual extraestriada ventral, candidata a V4 (forma y color).'],
    [/^hOc4l[ap]$/, 'Corteza occipital lateral, implicada en el reconocimiento de objetos.'],
    [/^hOc5$/, 'Equivalente citoarquitectónico de V5/MT+, especializada en el movimiento visual.'],
    [/^hOc6$/, 'Área occipital medial junto al surco parietooccipital.'],
    [/^hPO1$/, 'Área del surco parietooccipital, en la transición entre la corteza occipital y la parietal.'],
    [/^hIP[1-8]$/, 'Área del surco intraparietal, entre los lóbulos parietales superior e inferior: atención espacial, coordinación visuomotora y procesamiento numérico.'],
    [/^FG[1-5]$/, 'Área del giro fusiforme, en la corriente visual ventral: reconocimiento de caras, objetos y palabras escritas.'],
    [/^Te 1\.[012]$/, 'Corteza auditiva primaria, en el giro transverso de Heschl (área 41 de Brodmann).'],
    [/^Te 2\.[12]$/, 'Corteza auditiva secundaria, alrededor de la primaria en el plano temporal.'],
    [/^Te 3$/, 'Corteza auditiva de asociación en la cara lateral del giro temporal superior (área 22).'],
    [/^STS[12]$/, 'Área del surco temporal superior: voz, lenguaje e integración audiovisual y social.'],
    [/^TPJ$/, 'Unión temporoparietal, donde confluyen el giro temporal superior y el supramarginal.'],
    [/^T(e)?I$/, 'Área de transición entre el giro temporal superior y la ínsula.'],
    [/^PF/, 'Área del lóbulo parietal inferior en el giro supramarginal (área 40 de Brodmann).'],
    [/^PG[ap]$/, 'Área del lóbulo parietal inferior en el giro angular (área 39 de Brodmann).'],
    [/^5(L|M|Ci)$/, 'Área 5 del lóbulo parietal superior: corteza somatosensorial de asociación.'],
    [/^7(A|P|PC|M)$/, 'Área 7 del lóbulo parietal superior y la precuña: integración visuoespacial y visuomotora.'],
    [/^Op[1-4]$/, 'Área del opérculo parietal, la región de la corteza somatosensorial secundaria (SII).'],
    [/^Op([5-9]|10)$/, 'Área del opérculo frontal, bajo el giro frontal inferior y por delante de la ínsula.'],
    [/^Fp[12]$/, 'Polo frontal (área 10 de Brodmann): Fp1 en la cara lateral y Fp2 en la medial.'],
    [/^Fo[1-7]$/, 'Área de la corteza orbitofrontal: valor de la recompensa y toma de decisiones.'],
    [/^6d[1-3]$/, 'Corteza premotora dorsal (área 6 de Brodmann).'],
    [/^6(v[1-3]|r1)$/, 'Corteza premotora ventral (área 6 de Brodmann).'],
    [/^6mp$/, 'Área motora suplementaria (SMA), en la cara medial del área 6.'],
    [/^6ma$/, 'Área motora presuplementaria (pre-SMA), por delante de la SMA.'],
    [/^8[dv][12]$/, 'Área 8, en la parte posterior de los giros frontales superior y medio; región de los campos oculares frontales.'],
    [/^(SFG|MFG)\d$/, 'Área de la corteza prefrontal dorsolateral, en los giros frontales superior y medio.'],
    [/^SFS[12]$/, 'Área del surco frontal superior, en la corteza prefrontal dorsolateral.'],
    [/^IFS[1-4]$/, 'Área del surco frontal inferior, entre los giros frontales medio e inferior.'],
    [/^IFJ[12]$/, 'Unión frontal inferior, donde se cruzan el surco frontal inferior y el precentral; participa en el control cognitivo.'],
    [/^EC$/, 'Corteza entorrinal (área 28): la puerta de entrada de la neocorteza al hipocampo.'],
    [/^Ph[123]$/, 'Área del giro parahipocampal.'],
    [/^CoS1$/, 'Área del surco colateral, entre los giros parahipocampal y fusiforme.'],
    [/^OTS1$/, 'Área del surco occipitotemporal, lateral al giro fusiforme.'],
    [/^(p24ab|p24c|p32)$/, 'Corteza cingulada anterior pregenual, por delante de la rodilla del cuerpo calloso.'],
    [/^(s24|s32|25)$/, 'Corteza cingulada anterior subgenual, bajo la rodilla del cuerpo calloso; implicada en la regulación del estado de ánimo.'],
    [/^33$/, 'Área 33, pegada al cuerpo calloso en el surco calloso.'],
    [/^Ig[1-3]$/, 'Ínsula granular (posterior): interocepción y somatosensación.'],
    [/^Id\d+$/, 'Ínsula disgranular (intermedia).'],
    [/^Ia[1-3]$/, 'Ínsula agranular (anterior): integración emocional y autonómica.'],
    [/^(Tu|TuTi)$/, 'Corteza olfatoria del prosencéfalo basal (tubérculo olfatorio).'],
    [/^PirTB?$/, 'Corteza piriforme: corteza olfatoria primaria.'],
  ];
  const jbNote = (k) => { const f = JB_FAM.find((r) => r[0].test(k)); return f ? f[1] : ''; };
  const JB_METHOD = 'Julich-Brain delimita cada área en cortes histológicos teñidos de diez cerebros post mortem: un algoritmo localiza dónde cambia el patrón laminar de los cuerpos celulares, y los diez mapas individuales se superponen en el espacio MNI152 como mapa probabilístico. ';
  if (JB) {
    const M = JB.meta, LOBE_TXT = ['lóbulo frontal', 'lóbulo parietal', 'lóbulo temporal', 'lóbulo occipital', 'lóbulo límbico', 'ínsula'];
    JB.surface.forEach((a) => {
      const where = a.path[a.path.length - 1], note = jbNote(a.k);
      const facts = [{ k: 'Código', v: a.k }, { k: 'Jerarquía', v: a.path.join(' › ') }, { k: 'Centroide izquierdo (MNI, mm)', v: mni(a.L) }, { k: 'Centroide derecho (MNI, mm)', v: mni(a.R) }];
      if (a.s && a.s.length) facts.push({ k: 'Subdivisiones', v: a.s.join(', ') });
      INFO[a.id] = {
        en: a.n,
        short: note || 'Área citoarquitectónica de Julich-Brain en: ' + where + ' (' + LOBE_TXT[a.lobe] + ').',
        description: JB_METHOD + 'En este modelo el área ocupa la corteza más próxima al centroide de ese mapa; su extensión real sigue los pliegues y varía de un cerebro a otro.',
        facts, source: JB_SRC,
      };
    });
    ['frontal', 'parietal', 'temporal', 'occipital', 'limbic', 'insula'].forEach((l, i) => {
      const g = ENT['jbg_' + l]; if (!g) return;
      const fam = {}; g.children.forEach((id) => { const a = JB.byId[id], w = a.path[a.path.length - 1]; (fam[w] = fam[w] || []).push(a.k); });
      INFO[g.id] = {
        en: 'Julich-Brain · ' + ['frontal lobe', 'parietal lobe', 'temporal lobe', 'occipital lobe', 'limbic lobe', 'insula'][i],
        short: g.children.length + ' áreas citoarquitectónicas cartografiadas en ' + (i === 5 ? 'la ' : 'el ') + LOBE_TXT[i] + ' por Julich-Brain v' + M.version + '.',
        description: JB_METHOD + 'Elige un área en la lista o haz clic sobre el modelo.',
        facts: Object.keys(fam).map((w) => ({ k: w.charAt(0).toUpperCase() + w.slice(1), v: fam[w].join(' · ') })),
        source: JB_SRC,
      };
    });
    INFO.julich = {
      en: M.name + ' v' + M.version,
      short: 'El atlas citoarquitectónico del cerebro humano más completo: ' + M.areas + ' regiones con mapa propio por hemisferio, definidas al microscopio y publicadas en EBRAINS.',
      description: JB_METHOD + 'A diferencia del mapa de Brodmann (un solo cerebro, límites dibujados a ojo), cada área lleva asociada la probabilidad de encontrarla en cada punto. Este modelo coloca cada área por su centroide y está calibrado con esos mismos centroides.',
      facts: [{ k: 'Versión', v: M.version }, { k: 'Espacio de referencia', v: M.space }, { k: 'Regiones en la jerarquía', v: String(M.regions) },
        { k: 'Áreas corticales', v: M.counts.ctx + ' + ' + M.counts.ins + ' de la ínsula' }, { k: 'Regiones subcorticales', v: String(M.counts.sub) }, { k: 'GapMaps', v: String(M.counts.gap) },
        { k: 'DOI', v: M.doi }, { k: 'Datos consultados', v: M.fetched + ' (API pública de siibra)' }],
      source: JB_SRC,
    };
    INFO.jb_gap = {
      en: 'GapMaps',
      short: 'Corteza que Julich-Brain aún no ha subdividido en áreas citoarquitectónicas.',
      description: 'El atlas agrupa la corteza pendiente de cartografiar en «mapas de huecos» (GapMaps), que se van reduciendo con cada versión. En este modelo aparece en gris la corteza que queda lejos del centroide de cualquier área publicada, de modo que su forma es solo orientativa.',
      facts: JB.areas.filter((a) => a.t === 'gap').map((a) => ({ k: a.k, v: 'centroide izq. ' + mni(a.L) + ' · der. ' + mni(a.R) })),
      source: JB_SRC,
    };
  }
  // estructuras profundas del modelo ↔ regiones subcorticales de Julich-Brain
  const JB_DEEP = {
    thalamus: 'AV AM LD MD MV Pv VA VAmc VLA VLP VIM VM VPL VPM VPMpc VPi LP PUa PUm PUl PUi Po Li Sg CL|CM Thalamus|Pf sPf Rt ZI CGL CGM',
    th_anterior: 'AV AM LD', th_md: 'MD MV Pv', th_vavl: 'VA VAmc VLA VLP VIM VM', th_vp: 'VPL VPM VPMpc VPi', th_lp: 'LP', th_pulvinar: 'PUa PUm PUl PUi', th_lgn: 'CGL', th_mgn: 'CGM',
    amygdala: 'LB|CM Amygdala|SF Astr VTM IF MF', hippocampus: 'CA1 CA2 CA3 DG Subc HATA TrS', accumbens: 'AcbM AcbL FuCd FuP', globus_pallidus: 'VP',
    basal_forebrain: 'Ch 123|Ch 4|BST', septum: 'Ch 123', subthalamic: 'STN ZI', substantia_nigra: 'SNC SNR', red_nucleus: 'NRp NRm',
    cerebellum: 'Ndentd Ndentv Ninterp Nfast', dentate: 'Ndentd Ndentv', interposed: 'Ninterp', fastigial: 'Nfast',
  };
  const jbCodes = (str) => str.split('|').reduce((o, part) => o.concat(/ /.test(part) && JB.areas.some((a) => a.k === part) ? [part] : part.split(' ')), []);
  function julichSection(id) {
    if (!JB) return '';
    const e = ENT[id], M = JB.meta;
    const foot = '<p class="sec-note">Julich-Brain v' + M.version + ' · <a href="' + M.viewer + '" target="_blank" rel="noopener">visor de EBRAINS</a> · <a href="https://doi.org/' + M.doi + '" target="_blank" rel="noopener">doi:' + M.doi + '</a></p>';
    if (e.cat === 'cyto') {
      const mod = (A.jbModel && A.jbModel[id]) || [];
      const ba = []; mod.forEach((ar) => (XREF[ar] ? Array.from(XREF[ar]) : []).forEach((x) => { if (ENT[x].cat === 'ba' && !ba.includes(x)) ba.push(x); }));
      return (mod.length ? '<section class="sec"><h3>En los otros mapas del modelo</h3><div class="xr"><span>Áreas funcionales</span><div class="chips">' + mod.map(chip).join('') + '</div></div>' +
        (ba.length ? '<div class="xr"><span>Brodmann</span><div class="chips">' + ba.slice(0, 6).map(chip).join('') + '</div></div>' : '') + '</section>' : '') +
        '<section class="sec"><h3>Atlas de origen</h3>' + foot + '</section>';
    }
    let ids = null, title = 'Áreas de Julich-Brain en esta zona';
    if (e.cat === 'area') ids = (A.jbOfArea && A.jbOfArea[id]) || [];
    else if (e.cat === 'ba') { ids = []; (XREF[id] ? Array.from(XREF[id]) : []).forEach((x) => { if (ENT[x].cat === 'area') ((A.jbOfArea && A.jbOfArea[x]) || []).forEach((j) => { if (!ids.includes(j)) ids.push(j); }); }); }
    else if (e.cat === 'lobe' && ENT['jbg_' + id]) { ids = ['jbg_' + id]; title = 'Citoarquitectura (Julich-Brain)'; }
    if (ids && ids.length) return '<section class="sec"><h3>' + title + '</h3><div class="chips">' + ids.slice(0, 18).map(chip).join('') + '</div>' + foot + '</section>';
    if (JB_DEEP[id]) {
      const rows = jbCodes(JB_DEEP[id]).map((k) => JB.areas.find((a) => a.k === k)).filter(Boolean);
      if (!rows.length) return '';
      return '<section class="sec"><h3>En el atlas Julich-Brain</h3><div class="mini-wrap"><table class="mini"><thead><tr><th>Región</th><th>MNI izq.</th><th>MNI der.</th></tr></thead><tbody>' +
        rows.map((a) => '<tr><td><b>' + esc(a.k.replace(/ (Amygdala|Thalamus)$/, '')) + '</b><span>' + esc(a.n.replace(/^[^(]*\(/, '').replace(/\)$/, '')) + '</span></td><td class="num">' + mni(a.L) + '</td><td class="num">' + mni(a.R) + '</td></tr>').join('') +
        '</tbody></table></div><p class="sec-note">Centroides de los mapas probabilísticos (mm, espacio MNI152). ' + foot.replace(/^<p class="sec-note">|<\/p>$/g, '') + '</p></section>';
    }
    return '';
  }

  /* ---------------------------------------------------------------- estructura estática */
  function buildStatic() {
    $('#btn-explorer').innerHTML = ic('menu');
    $('#btn-explorer').title = 'Explorador de estructuras y capas (E)';
    $('.brand-mark').innerHTML = ic('lobes', 24);
    $('.search-ic').innerHTML = ic('search', 18);
    $('#btn-tour').innerHTML = ic('tour', 18) + '<span>Recorrido</span>';
    $('#btn-quiz').innerHTML = ic('quiz', 18) + '<span>Quiz</span>';
    $('#btn-data').innerHTML = ic('data', 18) + '<span>Datos y glosario</span>';
    $('#btn-help').innerHTML = ic('help');
    $('#btn-help').title = 'Ayuda y atajos (?)';
    $('#btn-info').innerHTML = ic('panel');
    $('#btn-info').title = 'Mostrar u ocultar la ficha (I)';

    $('#rail').innerHTML = MODE_ORDER.map((m, i) =>
      '<button type="button" class="rail-btn" data-mode="' + m + '" title="' + esc(App.MODES[m].desc) + '">' + ic(m, 22) + '<span>' + esc(App.MODES[m].name) + '</span><kbd>' + ((i + 1) % 10) + '</kbd></button>').join('');

    $('#explorer').innerHTML =
      '<div class="ex-head"><div class="tabs"><button type="button" data-tab="tree" class="on">Estructuras</button><button type="button" data-tab="layers">Capas</button></div>' +
      '<button type="button" class="ibtn sm" id="ex-close" aria-label="Cerrar">' + ic('close', 16) + '</button></div>' +
      '<div class="ex-pane" data-pane="tree"><input id="tree-filter" type="search" placeholder="Filtrar estructuras…" autocomplete="off" spellcheck="false"><div id="tree">' + A.tree.map((n) => treeNode(n, 0)).join('') + '</div></div>' +
      '<div class="ex-pane" data-pane="layers" hidden><p class="ex-note">Activa capas y ajusta su transparencia. Cada vista parte de una combinación propia.</p><div id="layers"></div></div>';

    const views = [['left', 'Izq', 'Lateral izquierda'], ['right', 'Der', 'Lateral derecha'], ['top', 'Sup', 'Superior'], ['bottom', 'Inf', 'Inferior (basal)'], ['front', 'Ant', 'Anterior'], ['back', 'Post', 'Posterior']];
    $('#toolbar').innerHTML =
      '<div class="tb-group">' + views.map((v) => '<button type="button" class="tb-btn txt" data-view="' + v[0] + '" title="Vista ' + v[2].toLowerCase() + '">' + v[1] + '</button>').join('') +
      '<button type="button" class="tb-btn" data-act="reset" title="Vista general (R)">' + ic('home', 18) + '</button></div>' +
      '<div class="tb-group"><button type="button" class="tb-btn txt tog" data-hemi="L" title="Mostrar u ocultar el hemisferio izquierdo">H. izq</button><button type="button" class="tb-btn txt tog" data-hemi="R" title="Mostrar u ocultar el hemisferio derecho">H. der</button></div>' +
      '<div class="tb-group"><button type="button" class="tb-btn tog" data-act="labels" title="Etiquetas (L)">' + ic('tag', 18) + '</button>' +
      '<button type="button" class="tb-btn tog" data-act="rotate" title="Rotación automática (Espacio)">' + ic('rotate', 18) + '</button></div>' +
      '<div class="tb-group"><button type="button" class="tb-btn lbl-btn" data-pop="opacity" title="Transparencia de la superficie">' + ic('opacity', 18) + '<span>Transparencia</span></button>' +
      '<button type="button" class="tb-btn lbl-btn" data-pop="explode" title="Separar las piezas del modelo">' + ic('explode', 18) + '<span>Separar</span></button>' +
      '<button type="button" class="tb-btn lbl-btn" data-pop="cut" title="Plano de corte (C)">' + ic('cut', 18) + '<span>Corte</span></button></div>' +
      '<div class="tb-group"><button type="button" class="tb-btn" data-act="shot" title="Guardar imagen PNG">' + ic('camera', 18) + '</button>' +
      '<button type="button" class="tb-btn" data-act="full" title="Pantalla completa">' + ic('full', 18) + '</button></div>' +
      '<div id="popover" hidden></div>';

    $('#gizmo').innerHTML = '<svg viewBox="-34 -34 68 68" width="68" height="68"><g id="gz"></g></svg>';
  }

  function treeNode(n, depth) {
    const id = n.id || '', e = id ? ENT[id] : null, name = e ? e.name : n.label, kids = n.children || [];
    const key = norm(name + ' ' + (e && e.label ? e.label : '') + ' ' + (INFO[id] ? INFO[id].en : ''));
    return '<div class="tn' + (kids.length ? ' has-kids' : '') + '" data-id="' + id + '" data-mode="' + (n.mode || '') + '" data-key="' + esc(key) + '">' +
      '<div class="tn-row" style="--d:' + depth + '">' +
      (kids.length ? '<button type="button" class="tn-caret" aria-label="Desplegar">' + ic('chev', 14) + '</button>' : '<span class="tn-caret"></span>') +
      '<button type="button" class="tn-label"><i style="background:' + (e ? e.color : '#8f9bb3') + '"></i><span>' + esc(name) + '</span>' + (kids.length ? '<em>' + kids.length + '</em>' : '') + '</button></div>' +
      (kids.length ? '<div class="tn-kids">' + kids.map((k) => treeNode(k, depth + 1)).join('') + '</div>' : '') + '</div>';
  }

  /* ---------------------------------------------------------------- tarjeta de la vista y leyenda */
  const seg = (name, opts, cur) => '<div class="seg" data-seg="' + name + '">' + opts.map((o) => '<button type="button" data-v="' + o[0] + '" class="' + (o[0] === cur ? 'on' : '') + '">' + o[1] + '</button>').join('') + '</div>';
  function renderModeCard() {
    const m = App.state.mode, M = App.MODES[m];
    let extra = '', note = MODE_NOTE[m];
    if (m === 'neurons') {
      extra = seg('neuronDist', [['visual', 'Visual'], ['real', 'Proporción real']], App.state.neuronDist);
      note = App.state.neuronDist === 'real'
        ? '1 punto ≈ 1 millón de neuronas: cerebelo ≈ 69.000 · corteza ≈ 16.300 · resto < 1.000. El cerebelo concentra cerca del 80 % de las neuronas.'
        : 'Puntos coloreados por región sobre la cinta de sustancia gris. Los destellos viajan por los axones largos de la sustancia blanca.';
    }
    if (m === 'tracts') {
      extra = seg('tractColor', [['tract', 'Por fascículo'], ['dti', 'Por dirección (DTI)']], App.state.tractColor);
      if (App.state.tractColor === 'dti') note = 'Convención DTI: <b class="c-r">rojo</b> izquierda–derecha · <b class="c-g">verde</b> anterior–posterior · <b class="c-b">azul</b> superior–inferior.';
    }
    $('#modecard').innerHTML = '<div class="mc-top">' + ic(m, 18) + '<h2>' + esc(M.name) + '</h2></div><p>' + esc(M.desc) + '</p>' + extra + (note ? '<p class="mc-note">' + note + '</p>' : '');
  }
  let legendQueued = false;
  function queueLegend() { if (legendQueued) return; legendQueued = true; requestAnimationFrame(() => { legendQueued = false; renderLegend(); }); }
  function renderLegend() {
    const items = App.legend(), sel = App.state.selected, box = $('#legend');
    const collapsed = legendCollapsed === null ? (App.state.mode !== 'cyto' && items.length > 16) || window.innerWidth < 900 : legendCollapsed;
    const st = box.querySelector('.lg-list'), scroll = st ? st.scrollTop : 0;
    box.innerHTML = '<button type="button" class="lg-head">' + ic('layers', 15) + '<b>Leyenda</b><em>' + items.length + '</em>' + ic('chev', 13) + '</button>' +
      '<div class="lg-list">' + items.map((it) => '<button type="button" class="lg-item' + (it.id === sel ? ' on' : '') + (it.sub ? ' sub' : '') + '" data-id="' + it.id + '"><i style="background:' + it.color + '"></i><span>' + esc(it.name) + '</span></button>').join('') + '</div>';
    box.classList.toggle('collapsed', collapsed);
    box.hidden = !items.length || (UI.quiz && UI.quiz.hideNames);
    const nl = box.querySelector('.lg-list'); if (nl) nl.scrollTop = scroll;
  }

  /* ---------------------------------------------------------------- capas */
  const HAS_T = { cortex: 1, insula: 1, cerebellum: 1, brainstem: 1, deep: 1, ventricles: 1 };
  function renderLayers() {
    const st = App.state.layers;
    $('#layers').innerHTML = App.LAYERS.map((l) => {
      const ly = st[l[0]] || { on: false, t: 0 };
      return '<div class="ly" data-layer="' + l[0] + '"><label class="sw"><input type="checkbox"' + (ly.on ? ' checked' : '') + '><span></span></label><div class="ly-main"><b>' + l[1] + '</b>' +
        (HAS_T[l[0]] ? '<input type="range" min="0" max="0.97" step="0.01" value="' + ly.t + '" aria-label="Transparencia de ' + l[1] + '">' : '') + '</div></div>';
    }).join('');
  }
  function syncLayers() {
    const st = App.state.layers;
    $$('#layers .ly').forEach((row) => {
      const ly = st[row.dataset.layer]; if (!ly) return;
      row.querySelector('input[type=checkbox]').checked = ly.on;
      const r = row.querySelector('input[type=range]');
      if (r && document.activeElement !== r) r.value = ly.t;
    });
  }
  function syncToolbar() {
    const s = App.state;
    $$('#toolbar [data-hemi]').forEach((b) => b.classList.toggle('on', s.hemi[b.dataset.hemi]));
    $('#toolbar [data-act=labels]').classList.toggle('on', s.labels);
    $('#toolbar [data-act=rotate]').classList.toggle('on', s.autoRotate);
    $('#toolbar [data-pop=cut]').classList.toggle('on', s.clip.on);
    $('#toolbar [data-pop=explode]').classList.toggle('on', s.explode > 0.01);
  }

  /* ---------------------------------------------------------------- ficha de información */
  const list = (title, arr, cls) => (arr && arr.length ? '<section class="sec ' + (cls || '') + '"><h3>' + title + '</h3><ul>' + arr.map((t) => '<li>' + esc(t) + '</li>').join('') + '</ul></section>' : '');
  function xrefSection(id) {
    const set = XREF[id]; if (!set) return '';
    const by = { lobe: [], area: [], ba: [], network: [] }, order = Object.keys(ENT);
    Array.from(set).sort((a, b) => order.indexOf(a) - order.indexOf(b)).forEach((x) => { const c = ENT[x] && ENT[x].cat; if (by[c]) by[c].push(x); });
    const names = { lobe: 'Lóbulo', area: 'Áreas funcionales', ba: 'Brodmann', network: 'Redes' };
    const own = ENT[id].cat;
    const rows = Object.keys(by).filter((c) => c !== own && by[c].length).map((c) => '<div class="xr"><span>' + names[c] + '</span><div class="chips">' + by[c].map(chip).join('') + '</div></div>').join('');
    return rows ? '<section class="sec"><h3>En los otros mapas</h3>' + rows + '</section>' : '';
  }
  function widget(id) {
    const e = ENT[id];
    let out = '';
    if ((id === 'm1' || id === 's1') && X.homunculus) {
      out += '<section class="sec"><h3>Somatotopía (homúnculo)</h3><div class="homun"><div class="homun-bar"></div>' +
        X.homunculus.map((h, i) => '<span style="left:' + (h.pos * 100).toFixed(1) + '%" class="' + (i % 2 ? 'dn' : 'up') + '">' + esc(h.part) + '</span>').join('') +
        '</div><p class="sec-note">De la cara medial (izquierda del esquema) a la lateral del giro: pie → mano → cara. Posiciones orientativas.</p></section>';
    }
    if (id === 'neurons') {
      const rows = [['Cerebelo', 69.03, '#FFB86B'], ['Corteza cerebral', 16.34, '#7FDBFF'], ['Resto del encéfalo', 0.69, '#C3A6FF']];
      out += '<section class="sec"><h3>Reparto de neuronas (miles de millones)</h3><div class="bars">' + rows.map((r) => '<div class="bar-row"><span>' + r[0] + '</span><div class="bar-t"><i style="width:' + ((r[1] / 69.03) * 100).toFixed(1) + '%;background:' + r[2] + '"></i></div><b>' + String(r[1]).replace('.', ',') + '</b></div>').join('') + '</div><p class="sec-note">Azevedo et al., 2009 (fraccionador isotrópico).</p></section>';
    }
    if ((e.cat === 'lobe' || e.cat === 'area' || e.cat === 'ba' || id === 'cortex') && X.layers) {
      out += '<section class="sec"><details class="layers-d"><summary>Citoarquitectura: las seis capas de la neocorteza</summary><div class="cx-layers">' +
        X.layers.map((l, i) => '<div class="cx-l" style="--h:' + [10, 12, 22, 12, 20, 24][i] + '"><b>' + esc(l.id) + '</b><div><strong>' + esc(l.name) + '</strong><span>' + esc(l.desc) + '</span></div></div>').join('') +
        '</div><p class="sec-note">La alocorteza (hipocampo, corteza olfatoria) tiene tres capas; la ínsula anterior y el cíngulo son zonas de transición.</p></details></section>';
    }
    return out;
  }
  function renderEntity(id) {
    const e = ENT[id], inf = INFO[id] || {};
    const crumbs = parentsOf(id).reverse();
    const kids = (e.children || []).filter((k) => ENT[k]);
    const related = (inf.related || []).filter((k) => ENT[k] && k !== id);
    const src = String(inf.source || '').split(';').map((s) => s.trim()).filter(Boolean);
    const parent = e.parent && ENT[e.parent] ? e.parent : null;
    return '<article class="ent" style="--c:' + e.color + '">' +
      '<header class="ent-head">' +
      '<div class="crumbs">' + (e.cat === 'ba' ? '<span>Áreas de Brodmann</span>' : crumbs.map((c) => '<button type="button" data-go="' + c + '">' + esc(A.label(c)) + '</button>').join('<i>›</i>')) + '</div>' +
      '<div class="ent-title"><span class="dot"></span><h2>' + esc(e.name) + '</h2></div>' +
      '<div class="ent-sub">' + (inf.en ? '<span class="en">' + esc(inf.en) + '</span>' : '') + '<span class="cat">' + (CAT[e.cat] || '') + '</span></div>' +
      (inf.short ? '<p class="lead">' + esc(inf.short) + '</p>' : '') +
      '<div class="actions">' +
      '<button type="button" class="abtn" data-do="focus">' + ic('focus', 16) + 'Enfocar</button>' +
      '<button type="button" class="abtn' + (App.state.isolate ? ' on' : '') + '" data-do="isolate">' + ic('isolate', 16) + 'Aislar</button>' +
      (parent ? '<button type="button" class="abtn" data-go="' + parent + '" title="' + esc(A.label(parent)) + '">' + ic('up', 16) + 'Nivel superior</button>' : '') +
      '<button type="button" class="abtn ghost" data-do="clear" title="Quitar la selección (Esc)">' + ic('close', 16) + '</button>' +
      '</div></header><div class="ent-body">' +
      (kids.length ? '<section class="sec"><h3>Contiene</h3><div class="chips">' + kids.map(chip).join('') + '</div></section>' : '') +
      (inf.description ? '<section class="sec"><h3>Descripción</h3><p>' + esc(inf.description) + '</p></section>' : '') +
      list('Funciones', inf.functions, 'fn') +
      list('Conexiones', inf.connections, 'cn') +
      list('Relevancia clínica', inf.clinical, 'cl') +
      (inf.facts && inf.facts.length ? '<section class="sec"><h3>Datos</h3><dl class="facts">' + inf.facts.map((f) => '<div><dt>' + esc(f.k) + '</dt><dd>' + esc(f.v) + '</dd></div>').join('') + '</dl></section>' : '') +
      widget(id) + xrefSection(id) + julichSection(id) +
      (related.length ? '<section class="sec"><h3>Relacionado</h3><div class="chips">' + related.map(chip).join('') + '</div></section>' : '') +
      (src.length ? '<section class="sec src"><h3>Fuente en la base de conocimiento</h3>' + src.map((s) => /\.md$/.test(s) ? '<a href="../' + esc(s) + '" target="_blank" rel="noopener">' + ic('book', 14) + esc(s) + '</a>' : '<span>' + esc(s) + '</span>').join('') + '</section>' : '') +
      '</div></article>';
  }
  let factIdx = Math.floor(Math.random() * 1000);
  function factCard() {
    const f = X.facts && X.facts.length ? X.facts[factIdx % X.facts.length] : null;
    if (!f) return '';
    return '<div class="fact"><div class="fact-k">' + ic('spark', 14) + 'Dato</div><b>' + esc(f.value) + '</b><span>' + esc(f.label) + '</span><p>' + esc(f.detail) + '</p><div class="fact-f"><em>' + esc(f.source || '') + '</em><button type="button" data-do="fact">Otro dato</button></div></div>';
  }
  function renderOverview() {
    const m = App.state.mode, M = App.MODES[m], items = App.legend();
    return '<article class="ent ov"><header class="ent-head"><div class="crumbs"><span>Vista actual</span></div>' +
      '<div class="ent-title">' + ic(m, 22) + '<h2>' + esc(M.name) + '</h2></div><p class="lead">' + esc(M.desc) + '</p></header><div class="ent-body">' +
      '<section class="sec howto"><div><kbd>Clic</kbd> selecciona y acerca</div><div><kbd>Arrastrar</kbd> rota</div><div><kbd>Rueda</kbd> zoom</div><div><kbd>Botón derecho</kbd> desplaza</div><div><kbd>Doble clic</kbd> en el fondo: vista general</div><div><kbd>Esc</kbd> quita la selección</div></section>' +
      (items.length ? '<section class="sec"><h3>En esta vista</h3><div class="chips">' + items.slice(0, 60).map((it) => chip(it.id)).join('') + '</div></section>' : '') +
      '<section class="sec">' + factCard() + '</section>' +
      '<section class="sec quick"><h3>Explora más</h3>' +
      '<button type="button" data-do="tour">' + ic('tour', 18) + '<div><b>Recorrido guiado</b><span>La anatomía del encéfalo, parada a parada</span></div></button>' +
      '<button type="button" data-do="quiz">' + ic('quiz', 18) + '<div><b>Quiz</b><span>Localiza estructuras y pon a prueba lo aprendido</span></div></button>' +
      '<button type="button" data-do="data">' + ic('data', 18) + '<div><b>Datos y glosario</b><span>Cifras, conectomas, tipos celulares, técnicas…</span></div></button>' +
      '</section></div></article>';
  }
  function renderInfo() {
    const id = App.state.selected, box = $('#info');
    box.innerHTML = id && ENT[id] ? renderEntity(id) : renderOverview();
    box.scrollTop = 0;
  }
  UI.renderInfo = renderInfo;
  UI.refreshLegend = renderLegend;

  /* ---------------------------------------------------------------- buscador */
  const INDEX = Object.keys(ENT).map((id) => {
    const e = ENT[id], inf = INFO[id] || {};
    return { id, name: e.name, n: norm(e.name + ' ' + (e.label || '')), en: norm(inf.en), short: norm(inf.short), cat: e.cat };
  });
  const GLOSS = (X.glossary || []).map((g) => ({ term: g.term, n: norm(g.term), en: norm(g.en), def: g.def }));
  function search(q) {
    q = norm(q).trim();
    if (!q) return [];
    const out = [];
    INDEX.forEach((it) => {
      let s = 0;
      if (it.n === q) s = 120;
      else if (it.n.startsWith(q)) s = 100;
      else if (it.n.split(/[\s(),/-]+/).some((w) => w.startsWith(q))) s = 80;
      else if (it.n.includes(q)) s = 60;
      else if (it.en.includes(q)) s = 50;
      else if (it.id.replace(/_/g, ' ').includes(q)) s = 45;
      else if (q.length > 2 && it.short.includes(q)) s = 20;
      if (s) out.push({ s: s - it.name.length * 0.05, id: it.id });
    });
    GLOSS.forEach((g) => {
      let s = 0;
      if (g.n.startsWith(q)) s = 55; else if (g.n.includes(q) || g.en.includes(q)) s = 30;
      if (s) out.push({ s, term: g.term, def: g.def });
    });
    return out.sort((a, b) => b.s - a.s).slice(0, 12);
  }
  let results = [], resIdx = 0;
  function renderResults() {
    const box = $('#search-results');
    if (!results.length) { box.innerHTML = $('#search-input').value.trim() ? '<div class="sr-empty">Sin resultados</div>' : ''; box.classList.toggle('on', !!$('#search-input').value.trim()); return; }
    box.innerHTML = results.map((r, i) => r.id
      ? '<button type="button" class="sr' + (i === resIdx ? ' on' : '') + '" data-i="' + i + '"><i style="background:' + ENT[r.id].color + '"></i><span><b>' + esc(ENT[r.id].name) + '</b><em>' + esc((INFO[r.id] && INFO[r.id].short) || '') + '</em></span><small>' + CAT[ENT[r.id].cat] + '</small></button>'
      : '<button type="button" class="sr' + (i === resIdx ? ' on' : '') + '" data-i="' + i + '"><i class="gl">' + ic('book', 13) + '</i><span><b>' + esc(r.term) + '</b><em>' + esc(r.def) + '</em></span><small>Glosario</small></button>').join('');
    box.classList.add('on');
  }
  function pickResult(i) {
    const r = results[i]; if (!r) return;
    $('#search-input').value = ''; results = []; renderResults(); $('#search-input').blur();
    if (r.id) App.select(r.id); else if (UI.openData) UI.openData('glosario', r.term);
  }

  /* ---------------------------------------------------------------- menús emergentes de la barra */
  let popOpen = null;
  function closePop() { popOpen = null; const p = $('#popover'); p.hidden = true; $$('#toolbar [data-pop]').forEach((b) => b.classList.remove('open')); }
  function openPop(kind, btn) {
    if (popOpen === kind) return closePop();
    closePop();
    popOpen = kind; btn.classList.add('open');
    const p = $('#popover'), s = App.state;
    if (kind === 'opacity') {
      const cur = s.layers.cortex.on ? s.layers.cortex.t : 0;
      p.innerHTML = '<h4>Transparencia de la superficie</h4><input type="range" id="pp-op" min="0" max="0.96" step="0.01" value="' + cur + '"><div class="pp-row"><span>Opaco</span><span>Cristal</span></div>' +
        '<label class="ck"><input type="checkbox" id="pp-deep"' + (s.layers.deep.on ? ' checked' : '') + '><span>Mostrar núcleos y ventrículos del interior</span></label>' +
        '<p class="pp-note">Afecta a corteza, ínsula, cerebelo y tronco. El ajuste fino por capa está en el explorador (E → Capas).</p>';
    } else if (kind === 'explode') {
      p.innerHTML = '<h4>Separar las piezas</h4><input type="range" id="pp-ex" min="0" max="1" step="0.01" value="' + s.explode + '"><div class="pp-row"><span>Unido</span><span>Despiece</span></div><p class="pp-note">Aleja los lóbulos, el cerebelo y el tronco para ver las caras ocultas.</p>';
    } else if (kind === 'cut') {
      const c = s.clip, r = App.clipRange(c.axis);
      p.innerHTML = '<h4>Plano de corte</h4><label class="ck"><input type="checkbox" id="pp-cut"' + (c.on ? ' checked' : '') + '><span>Activar corte</span></label>' +
        seg('clipAxis', [['x', 'Sagital'], ['z', 'Coronal'], ['y', 'Axial']], c.axis) +
        '<input type="range" id="pp-cpos" min="' + r[0] + '" max="' + r[1] + '" step="0.005" value="' + c.pos + '">' +
        '<div class="pp-row"><button type="button" class="mini" id="pp-flip">Invertir el lado visible</button><button type="button" class="mini" id="pp-mid">Centrar</button></div>' +
        '<p class="pp-note">La sección muestra la cinta de sustancia gris, la sustancia blanca, los núcleos y los ventrículos. Se puede hacer clic sobre ella.</p>';
    }
    p.hidden = false;
    const tb = $('#toolbar').getBoundingClientRect(), b = btn.getBoundingClientRect();
    const w = p.offsetWidth, x = Math.max(8, Math.min(tb.width - w - 8, b.left - tb.left + b.width / 2 - w / 2));
    p.style.left = x + 'px';
  }
  function surfaceT(v) {
    const map = { cortex: { t: v }, insula: { t: v }, cerebellum: { t: Math.min(v, 0.9) }, brainstem: { t: Math.min(v, 0.85) } };
    if (v > 0.15 && !autoDeep && !App.state.layers.deep.on) { autoDeep = true; map.deep = { on: true }; map.ventricles = { on: true }; const ck = $('#pp-deep'); if (ck) ck.checked = true; }
    App.setLayers(map);
  }

  /* ---------------------------------------------------------------- enlaces y estado en la URL */
  let hashLock = false;
  function writeHash() {
    if (!ready || hashLock) return;
    const s = App.state, h = '#' + s.mode + (s.selected ? '/' + s.selected : '');
    if (location.hash !== h) try { history.replaceState(null, '', h); } catch (e) { /* file:// en algunos navegadores */ }
  }
  function applyHash() {
    const m = /^#([a-z]+)(?:\/([a-z0-9_]+))?$/.exec(location.hash || '');
    if (!m || !App.MODES[m[1]]) return false;
    hashLock = true;
    App.setMode(m[1]);
    if (m[2] && ENT[m[2]]) App.select(m[2]);
    hashLock = false;
    return true;
  }

  /* ---------------------------------------------------------------- eventos */
  function setExplorer(open) { $('#app').classList.toggle('ex-open', open); $('#btn-explorer').classList.toggle('on', open); }
  function setInfo(open) { $('#app').classList.toggle('info-closed', !open); $('#btn-info').classList.toggle('on', open); }
  UI.setInfo = setInfo; UI.setExplorer = setExplorer;
  function go(id) { if (UI.closeModal) UI.closeModal(); App.select(id); }
  UI.go = go;

  function bindApp() {
    App.on('mode', (m) => {
      $$('#rail .rail-btn').forEach((b) => b.classList.toggle('on', b.dataset.mode === m));
      autoDeep = false; legendCollapsed = null;
      renderModeCard(); renderLayers(); syncToolbar(); closePop(); writeHash();
    });
    App.on('select', (id) => {
      renderInfo();
      $$('#tree .tn.active').forEach((n) => n.classList.remove('active'));
      if (id) {
        const node = $('#tree .tn[data-id="' + id + '"]');
        if (node) {
          node.classList.add('active');
          let p = node.parentElement;
          while (p && p.id !== 'tree') { if (p.classList.contains('tn')) p.classList.add('open'); p = p.parentElement; }
          if ($('#app').classList.contains('ex-open')) node.querySelector('.tn-row').scrollIntoView({ block: 'nearest' });
        }
        if (!(UI.quiz && UI.quiz.active && window.innerWidth < 900)) setInfo(true);
      }
      writeHash();
    });
    App.on('state', () => { syncLayers(); syncToolbar(); if (App.state.mode === 'neurons' || App.state.mode === 'tracts') renderModeCard(); const a = $('#info [data-do=isolate]'); if (a) a.classList.toggle('on', App.state.isolate); });
    App.on('refresh', queueLegend);
    App.on('toast', (msg) => UI.toast(msg));
    const tip = $('#tooltip');
    App.on('hover', (id, ptr) => {
      if (!id || !ptr || (UI.quiz && UI.quiz.hideNames)) { tip.classList.remove('on'); return; }
      const e = ENT[id]; if (!e) { tip.classList.remove('on'); return; }
      if (tip.dataset.id !== id) {
        tip.dataset.id = id;
        const sel = App.state.selected;
        tip.innerHTML = '<i style="background:' + e.color + '"></i><div><b>' + esc(e.name) + '</b><span>' + CAT[e.cat] + (id === sel ? ' · seleccionado' : ' · clic para ver') + '</span></div>';
      }
      const r = $('#stage').getBoundingClientRect();
      let x = ptr.x - r.left + 16, y = ptr.y - r.top + 18;
      if (x + tip.offsetWidth > r.width - 8) x = ptr.x - r.left - tip.offsetWidth - 12;
      if (y + tip.offsetHeight > r.height - 8) y = ptr.y - r.top - tip.offsetHeight - 10;
      tip.style.transform = 'translate(' + x + 'px,' + y + 'px)';
      tip.classList.add('on');
    });
  }

  function bindDom() {
    $('#rail').addEventListener('click', (e) => { const b = e.target.closest('[data-mode]'); if (b) App.setMode(b.dataset.mode); });
    $('#brand').addEventListener('click', (e) => { e.preventDefault(); App.clearSelection(); App.resetView(); });
    $('#btn-explorer').addEventListener('click', () => setExplorer(!$('#app').classList.contains('ex-open')));
    $('#btn-info').addEventListener('click', () => setInfo($('#app').classList.contains('info-closed')));
    $('#btn-tour').addEventListener('click', () => UI.startTour && UI.startTour());
    $('#btn-quiz').addEventListener('click', () => UI.startQuiz && UI.startQuiz());
    $('#btn-data').addEventListener('click', () => UI.openData && UI.openData());
    $('#btn-help').addEventListener('click', () => UI.openHelp && UI.openHelp());

    // delegación: chips y acciones de la ficha
    document.addEventListener('click', (e) => {
      const g = e.target.closest('[data-go]');
      if (g) { go(g.dataset.go); return; }
      const d = e.target.closest('#info [data-do]');
      if (d) {
        const k = d.dataset.do;
        if (k === 'focus') App.focus();
        else if (k === 'isolate') App.setIsolate(!App.state.isolate);
        else if (k === 'clear') App.clearSelection();
        else if (k === 'fact') { factIdx++; const f = $('#info .fact'); if (f) f.outerHTML = factCard(); }
        else if (k === 'tour') UI.startTour && UI.startTour();
        else if (k === 'quiz') UI.startQuiz && UI.startQuiz();
        else if (k === 'data') UI.openData && UI.openData();
        return;
      }
      if (popOpen && !e.target.closest('#popover') && !e.target.closest('[data-pop]')) closePop();
      if (!e.target.closest('#search')) $('#search-results').classList.remove('on');
    });
    document.addEventListener('mouseover', (e) => { const c = e.target.closest('.chip[data-go], .lg-item'); if (c) App.hover(c.dataset.go || c.dataset.id); });
    document.addEventListener('mouseout', (e) => { const c = e.target.closest('.chip[data-go], .lg-item'); if (c) App.hover(null); });

    // explorador
    const ex = $('#explorer');
    ex.addEventListener('click', (e) => {
      const tab = e.target.closest('[data-tab]');
      if (tab) { $$('.tabs button', ex).forEach((b) => b.classList.toggle('on', b === tab)); $$('.ex-pane', ex).forEach((p) => { p.hidden = p.dataset.pane !== tab.dataset.tab; }); return; }
      if (e.target.closest('#ex-close')) return setExplorer(false);
      const caret = e.target.closest('.tn-caret');
      if (caret && caret.tagName === 'BUTTON') { caret.closest('.tn').classList.toggle('open'); return; }
      const lab = e.target.closest('.tn-label');
      if (lab) {
        const n = lab.closest('.tn');
        if (n.dataset.id) { n.classList.add('open'); App.select(n.dataset.id); if (window.innerWidth < 900) setExplorer(false); }
        else { n.classList.toggle('open'); if (n.dataset.mode) App.setMode(n.dataset.mode); }
      }
    });
    $('#tree-filter').addEventListener('input', (e) => {
      const q = norm(e.target.value).trim();
      const walk = (node) => {
        let any = false;
        $$(':scope > .tn-kids > .tn', node).forEach((k) => { if (walk(k)) any = true; });
        const hit = !q || node.dataset.key.includes(q) || any;
        node.style.display = hit ? '' : 'none';
        if (q) node.classList.toggle('open', any);
        return hit;
      };
      $$('#tree > .tn').forEach(walk);
    });
    $('#layers').addEventListener('input', (e) => {
      const row = e.target.closest('.ly'); if (!row) return;
      if (e.target.type === 'checkbox') App.setLayer(row.dataset.layer, { on: e.target.checked });
      else App.setLayer(row.dataset.layer, { t: parseFloat(e.target.value) });
    });

    // tarjeta de vista y leyenda
    $('#modecard').addEventListener('click', (e) => {
      const b = e.target.closest('.seg button'); if (!b) return;
      const k = b.parentElement.dataset.seg;
      if (k === 'neuronDist') App.setNeuronDist(b.dataset.v);
      if (k === 'tractColor') App.setTractColor(b.dataset.v);
    });
    $('#legend').addEventListener('click', (e) => {
      if (e.target.closest('.lg-head')) { legendCollapsed = !$('#legend').classList.contains('collapsed'); renderLegend(); return; }
      const it = e.target.closest('.lg-item');
      if (it) { if (it.dataset.id === App.state.selected) App.clearSelection(); else App.select(it.dataset.id); }
    });

    // barra de herramientas
    const tb = $('#toolbar');
    tb.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b || b.closest('#popover')) return;
      if (b.dataset.view) return App.viewPreset(b.dataset.view);
      if (b.dataset.hemi) return App.setHemi(b.dataset.hemi, !App.state.hemi[b.dataset.hemi]);
      if (b.dataset.pop) return openPop(b.dataset.pop, b);
      const a = b.dataset.act;
      if (a === 'reset') { App.clearSelection(); App.resetView(); }
      else if (a === 'labels') App.setLabels(!App.state.labels);
      else if (a === 'rotate') App.setAutoRotate(!App.state.autoRotate);
      else if (a === 'shot') {
        const link = document.createElement('a');
        link.href = App.screenshot(); link.download = 'cerebro-' + App.state.mode + (App.state.selected ? '-' + App.state.selected : '') + '.png';
        document.body.appendChild(link); link.click(); link.remove();
        UI.toast('Imagen guardada');
      } else if (a === 'full') {
        if (document.fullscreenElement) document.exitFullscreen(); else if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(() => {});
      }
    });
    const pop = $('#popover');
    pop.addEventListener('input', (e) => {
      const t = e.target, v = parseFloat(t.value);
      if (t.id === 'pp-op') surfaceT(v);
      else if (t.id === 'pp-deep') { autoDeep = true; App.setLayers({ deep: { on: t.checked }, ventricles: { on: t.checked } }); }
      else if (t.id === 'pp-ex') { App.setExplode(v); syncToolbar(); }
      else if (t.id === 'pp-cut') App.setClip({ on: t.checked });
      else if (t.id === 'pp-cpos') { const ck = $('#pp-cut'); if (ck) ck.checked = true; App.setClip({ on: true, pos: v }, true); }
    });
    pop.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.parentElement.dataset.seg === 'clipAxis') {
        const axis = b.dataset.v, r = App.clipRange(axis);
        App.setClip({ on: true, axis, pos: axis === 'x' ? 0 : (r[0] + r[1]) / 2 });
        popOpen = null; openPop('cut', $('#toolbar [data-pop=cut]'));
      } else if (b.id === 'pp-flip') App.setClip({ on: true, flip: !App.state.clip.flip });
      else if (b.id === 'pp-mid') { const r = App.clipRange(App.state.clip.axis), mid = App.state.clip.axis === 'x' ? 0 : (r[0] + r[1]) / 2; App.setClip({ on: true, pos: mid }); $('#pp-cpos').value = mid; $('#pp-cut').checked = true; }
    });

    // buscador
    const si = $('#search-input');
    si.addEventListener('input', () => { results = search(si.value); resIdx = 0; renderResults(); });
    si.addEventListener('focus', () => { if (si.value.trim()) renderResults(); });
    si.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') { e.preventDefault(); resIdx = Math.min(results.length - 1, resIdx + 1); renderResults(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); resIdx = Math.max(0, resIdx - 1); renderResults(); }
      else if (e.key === 'Enter') { e.preventDefault(); pickResult(resIdx); }
      else if (e.key === 'Escape') { si.value = ''; results = []; renderResults(); si.blur(); }
      e.stopPropagation();
    });
    $('#search-results').addEventListener('click', (e) => { const r = e.target.closest('.sr'); if (r) pickResult(+r.dataset.i); });

    // atajos de teclado
    document.addEventListener('keydown', (e) => {
      const t = e.target;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT') && t.type !== 'range' && t.type !== 'checkbox') return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const k = e.key;
      if (k === 'Escape') {
        if (UI.closeModal && UI.closeModal()) return;
        if (popOpen) return closePop();
        if (UI.quiz && UI.quiz.active) return UI.stopQuiz();
        if (UI.tourActive) return UI.stopTour();
        return App.clearSelection();
      }
      if ($('#modal') && !$('#modal').hidden) return;
      if (k >= '0' && k <= '9') { const m = MODE_ORDER[(+k + 9) % 10]; if (m) App.setMode(m); }
      else if (k === 'r' || k === 'R') { App.clearSelection(); App.resetView(); }
      else if (k === 'l' || k === 'L') App.setLabels(!App.state.labels);
      else if (k === ' ') { e.preventDefault(); App.setAutoRotate(!App.state.autoRotate); }
      else if (k === '/') { e.preventDefault(); si.focus(); si.select(); }
      else if (k === '?') UI.openHelp && UI.openHelp();
      else if (k === 'e' || k === 'E') setExplorer(!$('#app').classList.contains('ex-open'));
      else if (k === 'i' || k === 'I') setInfo($('#app').classList.contains('info-closed'));
      else if (k === 'f' || k === 'F') App.focus();
      else if (k === 'c' || k === 'C') App.setClip({ on: !App.state.clip.on });
      else if (k === 't' || k === 'T') UI.startTour && UI.startTour();
      else if (k === 'q' || k === 'Q') UI.startQuiz && UI.startQuiz();
      else if (k === 'd' || k === 'D') UI.openData && UI.openData();
      else if (k === 'ArrowRight' && UI.tourActive) UI.tourStep(1);
      else if (k === 'ArrowLeft' && UI.tourActive) UI.tourStep(-1);
    });
    window.addEventListener('hashchange', () => { if (ready) applyHash(); });

    // brújula de orientación
    const gz = $('#gz'), AX = [['x', 'I', '#ff6b6b'], ['y', 'S', '#6ea8ff'], ['z', 'A', '#5fe0a0']];
    let lastKey = '';
    const drawGizmo = () => {
      requestAnimationFrame(drawGizmo);
      const ax = App.axes(), key = ax.x.concat(ax.y, ax.z).map((v) => v.toFixed(2)).join();
      if (key === lastKey) return; lastKey = key;
      gz.innerHTML = AX.map((a) => ({ a, v: ax[a[0]] })).sort((p, q) => p.v[2] - q.v[2]).map((o) => {
        const x = o.v[0] * 22, y = -o.v[1] * 22, op = 0.45 + 0.55 * (o.v[2] * 0.5 + 0.5);
        return '<g opacity="' + op.toFixed(2) + '"><line x1="0" y1="0" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" stroke="' + o.a[2] + '" stroke-width="2.200" stroke-linecap="round"/><circle cx="' + (x * 1.32).toFixed(1) + '" cy="' + (y * 1.32).toFixed(1) + '" r="6.500" fill="' + o.a[2] + '"/><text x="' + (x * 1.32).toFixed(1) + '" y="' + (y * 1.32 + 2.9).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="700" fill="#0b1020">' + o.a[1] + '</text></g>';
      }).join('');
    };
    requestAnimationFrame(drawGizmo);
  }

  /* ---------------------------------------------------------------- arranque */
  UI.start = async function (o) {
    buildStatic();
    bindApp();
    const bar = $('#loading-bar'), msg = $('#loading-msg');
    await App.init({
      THREE: o.THREE, OrbitControls: o.OrbitControls, BVH: o.BVH, container: $('#viewport'), labelLayer: $('#labels'),
      onProgress: (p, m) => { bar.style.width = (p * 100).toFixed(0) + '%'; msg.textContent = m; },
    });
    bindDom();
    ready = true;
    setInfo(window.innerWidth >= 900);
    if (!applyHash()) renderInfo();
    syncToolbar();
    const ld = $('#loading');
    ld.classList.add('done');
    setTimeout(() => ld.remove(), 650);
    let seen = false;
    try { seen = localStorage.getItem('atlas-cerebro-visto') === '1'; localStorage.setItem('atlas-cerebro-visto', '1'); } catch (e) { /* almacenamiento no disponible */ }
    if (!seen) UI.toast('Arrastra para rotar · rueda para acercar · clic sobre una región para explorarla', 6000);
  };
  UI.fail = function (err) {
    const box = $('.loading-box'); if (!box) return;
    box.classList.add('error');
    $('#loading-msg').textContent = 'No se pudo iniciar el visor 3D.';
    $('#loading-note').innerHTML = 'El motor gráfico (three.js) se carga de la carpeta <code>web/vendor</code>: comprueba que está completa. También hace falta un navegador con WebGL.<br><code>' + esc(err && err.message ? err.message : err) + '</code>';
  };
})();
