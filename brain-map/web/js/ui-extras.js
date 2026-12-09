/* ui-extras.js — recorrido guiado, quiz, ventana de datos y glosario, ayuda */
(function () {
  'use strict';
  const A = window.BrainAnatomy, ENT = A.entities, App = window.BrainApp, UI = window.BrainUI;
  const INFO = window.BRAIN_INFO || {}, X = window.BRAIN_EXTRA || {};
  const $ = UI.$, $$ = UI.$$, esc = UI.esc, ic = UI.ic, norm = UI.norm;
  const fmt = (n) => (n == null ? '—' : Number(n).toLocaleString('es-ES'));

  /* ================================================================ ventana modal */
  let modalState = null;
  UI.openModal = function (o) {
    const m = $('#modal');
    modalState = o;
    m.innerHTML = '<div class="modal-box' + (o.small ? ' small' : '') + '" role="dialog" aria-modal="true" aria-label="' + esc(o.title) + '">' +
      '<div class="modal-head"><h2>' + esc(o.title) + '</h2><button type="button" class="ibtn" data-close aria-label="Cerrar">' + ic('close') + '</button></div>' +
      (o.tabs ? '<div class="modal-tabs">' + o.tabs.map((t) => '<button type="button" data-tab="' + t[0] + '">' + esc(t[1]) + '</button>').join('') + '</div>' : '') +
      '<div class="modal-body"></div></div>';
    m.hidden = false;
    if (o.tabs) setTab(o.tab || o.tabs[0][0], o.arg); else { $('.modal-body', m).innerHTML = o.render(); if (o.after) o.after($('.modal-body', m)); }
    const c = $('[data-close]', m); if (c) c.focus();
  };
  function setTab(id, arg) {
    const m = $('#modal'), o = modalState; if (!o) return;
    $$('.modal-tabs button', m).forEach((b) => b.classList.toggle('on', b.dataset.tab === id));
    const body = $('.modal-body', m);
    body.innerHTML = o.render(id, arg);
    body.scrollTop = 0;
    if (o.after) o.after(body, id, arg);
    const on = $('.modal-tabs button.on', m); if (on && on.scrollIntoView) on.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }
  UI.closeModal = function () {
    const m = $('#modal');
    if (m.hidden) return false;
    m.hidden = true; m.innerHTML = ''; modalState = null;
    return true;
  };
  $('#modal').addEventListener('click', (e) => {
    if (e.target.id === 'modal' || e.target.closest('[data-close]')) return UI.closeModal();
    const t = e.target.closest('.modal-tabs button');
    if (t) setTab(t.dataset.tab);
  });

  /* ================================================================ datos y glosario */
  const DATA_TABS = [['cifras', 'Cifras clave'], ['conectomas', 'Conectomas'], ['celulas', 'Tipos celulares'], ['capas', 'Capas corticales'], ['neurotransmisores', 'Neurotransmisores'],
    ['tecnicas', 'Técnicas'], ['circuitos', 'Circuitos'], ['soporte', 'Meninges, LCR y barrera'], ['cronologia', 'Cronología'], ['julich', 'Atlas Julich-Brain'], ['glosario', 'Glosario']];
  const CLS = { excitadora: 'exc', inhibidora: 'inh', moduladora: 'mod', 'glía': 'gli' };
  const kv = (rows) => '<dl class="kv">' + rows.filter((r) => r[1]).map((r) => '<dt>' + r[0] + '</dt><dd>' + esc(r[1]) + '</dd>').join('') + '</dl>';

  function chartConnectomes() {
    const rows = (X.connectomes || []).filter((c) => c.neurons).slice().sort((a, b) => a.neurons - b.neurons);
    const W = 940, rowH = 30, top = 34, left = 250, right = 120, H = top + rows.length * rowH + 12;
    const lo = 2, hi = 11, sx = (v) => left + ((Math.log10(v) - lo) / (hi - lo)) * (W - left - right);
    let g = '';
    for (let e = lo; e <= hi; e++) {
      const x = sx(Math.pow(10, e));
      g += '<line x1="' + x + '" y1="' + (top - 6) + '" x2="' + x + '" y2="' + (H - 8) + '" stroke="rgba(255,255,255,.07)"/><text x="' + x + '" y="' + (top - 12) + '" text-anchor="middle" font-size="11" fill="#7f8ba3">10' + '⁰¹²³⁴⁵⁶⁷⁸⁹'[Math.floor(e / 10)].replace('⁰', '') + '⁰¹²³⁴⁵⁶⁷⁸⁹'[e % 10] + '</text>';
    }
    rows.forEach((c, i) => {
      const y = top + i * rowH, human = c.neurons > 1e9, col = human ? '#ffb86b' : c.organism.indexOf('Humano') >= 0 ? '#ff8fab' : '#6ea8ff';
      g += '<text x="' + (left - 12) + '" y="' + (y + 15) + '" text-anchor="end" font-size="12.5" fill="#e8edf7" font-weight="600">' + esc(c.name) + (c.year ? ' <tspan fill="#7f8ba3" font-weight="400">' + c.year + '</tspan>' : '') + '</text>' +
        '<rect x="' + left + '" y="' + (y + 5) + '" width="' + Math.max(3, sx(c.neurons) - left) + '" height="14" rx="4" fill="' + col + '"' + (human ? ' fill-opacity=".85"' : '') + '><title>' + esc(c.organism + ' · ' + c.region) + '</title></rect>' +
        '<text x="' + (sx(c.neurons) + 8) + '" y="' + (y + 16) + '" font-size="12" fill="#c5cee0">' + fmt(c.neurons) + '</text>';
    });
    return '<div class="chart"><svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Neuronas reconstruidas por conectoma, escala logarítmica">' +
      '<text x="' + left + '" y="12" font-size="11.5" fill="#94a0b8">Neuronas reconstruidas (escala logarítmica)</text>' + g + '</svg></div>';
  }
  function chartTechniques() {
    const T = X.techniques || [], W = 940, H = 400, L = 70, R = 30, Tp = 20, B = 46;
    const xlo = -3.6, xhi = 2.8, ylo = -1.6, yhi = 1.6;
    const sx = (v) => L + ((Math.log10(v) - xlo) / (xhi - xlo)) * (W - L - R), sy = (v) => H - B - ((Math.log10(v) - ylo) / (yhi - ylo)) * (H - Tp - B);
    let g = '';
    [[0.001, '1 ms'], [0.01, '10 ms'], [0.1, '100 ms'], [1, '1 s'], [10, '10 s'], [100, '~2 min']].forEach((t) => {
      g += '<line x1="' + sx(t[0]) + '" y1="' + Tp + '" x2="' + sx(t[0]) + '" y2="' + (H - B) + '" stroke="rgba(255,255,255,.07)"/><text x="' + sx(t[0]) + '" y="' + (H - B + 18) + '" text-anchor="middle" font-size="11" fill="#7f8ba3">' + t[1] + '</text>';
    });
    [[0.05, '50 µm'], [0.1, '0,1 mm'], [1, '1 mm'], [10, '1 cm']].forEach((t) => {
      g += '<line x1="' + L + '" y1="' + sy(t[0]) + '" x2="' + (W - R) + '" y2="' + sy(t[0]) + '" stroke="rgba(255,255,255,.07)"/><text x="' + (L - 8) + '" y="' + (sy(t[0]) + 4) + '" text-anchor="end" font-size="11" fill="#7f8ba3">' + t[1] + '</text>';
    });
    const used = [];
    T.forEach((t) => {
      const x = sx(t.temporalS), y = sy(t.spatialMm), inv = /^No/.test(t.invasive) ? '#5fe0c8' : '#ffb86b';
      let dy = -10, guard = 0;
      while (used.some((u) => Math.abs(u[0] - x) < 120 && Math.abs(u[1] - (y + dy)) < 13) && guard++ < 8) dy += dy < 0 ? -13 : 13, dy = guard === 4 ? 20 : dy;
      used.push([x, y + dy]);
      g += '<circle cx="' + x + '" cy="' + y + '" r="6" fill="' + inv + '" fill-opacity=".9"><title>' + esc(t.name + ': ' + t.spatial + ' · ' + t.temporal) + '</title></circle>' +
        '<text x="' + x + '" y="' + (y + dy) + '" text-anchor="middle" font-size="11.5" fill="#e8edf7">' + esc(t.name.replace(/\s*\(.*\)/, '')) + '</text>';
    });
    return '<div class="chart"><svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Resolución espacial frente a temporal de las técnicas">' + g +
      '<text x="' + ((L + W - R) / 2) + '" y="' + (H - 6) + '" text-anchor="middle" font-size="11.5" fill="#94a0b8">Resolución temporal (más fina hacia la izquierda)</text>' +
      '<text transform="translate(16 ' + ((Tp + H - B) / 2) + ') rotate(-90)" text-anchor="middle" font-size="11.5" fill="#94a0b8">Resolución espacial (más fina hacia abajo)</text>' +
      '<circle cx="' + (W - 250) + '" cy="14" r="5" fill="#5fe0c8"/><text x="' + (W - 240) + '" y="18" font-size="11.5" fill="#c5cee0">No invasiva</text>' +
      '<circle cx="' + (W - 150) + '" cy="14" r="5" fill="#ffb86b"/><text x="' + (W - 140) + '" y="18" font-size="11.5" fill="#c5cee0">Invasiva o con radiación</text></svg></div>';
  }
  const LAYER_COL = ['#dfe7f7', '#a9c8ff', '#7fb3ff', '#5fe0c8', '#ffb86b', '#ff8fab'], LAYER_H = [34, 42, 70, 44, 66, 74];
  function layerDetail(i) {
    const l = X.layers[i];
    return '<div class="card"><h4>Capa ' + esc(l.id) + ' · ' + esc(l.name) + '</h4><p>' + esc(l.desc) + '</p>' + kv([['Células', l.cells], ['Entradas', l.inputs], ['Salidas', l.outputs]]) + '</div>';
  }
  function renderData(tab, arg) {
    if (tab === 'cifras') {
      return '<p class="intro">Las magnitudes que dan escala al encéfalo humano, con su fuente. Proceden de la base de conocimiento del proyecto (carpetas 01 a 03).</p><div class="grid">' +
        (X.facts || []).map((f) => '<div class="card"><div class="big">' + esc(f.value) + '</div><div class="sub">' + esc(f.label) + '</div><p>' + esc(f.detail) + '</p><small>' + esc(f.source || '') + '</small></div>').join('') + '</div>';
    }
    if (tab === 'conectomas') {
      const rows = (X.connectomes || []).slice().sort((a, b) => (a.year || 9999) - (b.year || 9999));
      return '<p class="intro">Del gusano <i>C. elegans</i> (302 neuronas, 1986) a un milímetro cúbico de corteza: lo reconstruido hasta hoy frente a los 86.000 millones de neuronas del encéfalo humano. La barra naranja es el objetivo, no un conectoma existente.</p>' +
        chartConnectomes() + '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Conectoma</th><th>Año</th><th>Organismo y región</th><th class="num">Neuronas</th><th class="num">Sinapsis</th><th>Datos y método</th><th>Referencia</th></tr></thead><tbody>' +
        rows.map((c) => '<tr><td>' + esc(c.name) + '</td><td>' + (c.year || '—') + '</td><td>' + esc(c.organism) + '<br><span style="color:#94a0b8">' + esc(c.region) + '</span></td><td class="num">' + fmt(c.neurons) + '</td><td class="num">' + fmt(c.synapses) + '</td><td>' + esc(c.dataSize) + '<br><span style="color:#94a0b8">' + esc(c.method) + '</span></td><td>' + esc(c.ref) + '<br><span style="color:#94a0b8">' + esc(c.note) + '</span></td></tr>').join('') +
        '</tbody></table></div>';
    }
    if (tab === 'celulas') {
      return '<p class="intro">Principales tipos de neuronas y de glía. Las neuronas excitadoras (glutamatérgicas) son en torno al 80 % de las corticales; las interneuronas inhibidoras (GABA), cerca del 20 %.</p><div class="grid wide">' +
        (X.cellTypes || []).map((c) => '<div class="card"><span class="pill ' + (CLS[c.cls] || '') + '">' + esc(c.cls) + '</span><h4>' + esc(c.name) + '</h4><p>' + esc(c.desc) + '</p>' + kv([['Transmisor', c.transmitter], ['Dónde', c.where]]) + '</div>').join('') + '</div>';
    }
    if (tab === 'capas') {
      return '<p class="intro">La neocorteza (≈ 90 % de la corteza) se organiza en seis capas con células, entradas y salidas distintas. Pulsa una capa para ver su detalle.</p><div class="cortex-fig"><div class="cortex-col">' +
        X.layers.map((l, i) => '<button type="button" data-layer="' + i + '" class="' + (i === 0 ? 'on' : '') + '" style="height:' + LAYER_H[i] + 'px;background:' + LAYER_COL[i] + '"><span>' + esc(l.id) + '</span><small>' + esc(l.name.replace(/\s*\(.*\)/, '')) + '</small></button>').join('') +
        '</div><div id="layer-detail">' + layerDetail(0) + '</div></div>';
    }
    if (tab === 'neurotransmisores') {
      return '<p class="intro">Transmisores rápidos (glutamato, GABA) y neuromoduladores de proyección difusa. Sus núcleos de origen pueden verse en la vista «Neuroquímica» del modelo.</p><div class="grid wide">' +
        (X.neurotransmitters || []).map((n) => '<div class="card"><h4>' + esc(n.name) + '</h4><small style="margin-top:2px">' + esc(n.type) + '</small><p>' + esc(n.role) + '</p>' + kv([['Receptores', n.receptors], ['Origen', n.origin]]) + '</div>').join('') + '</div>';
    }
    if (tab === 'tecnicas') {
      return '<p class="intro">Ninguna técnica lo ve todo: cada una ocupa una región distinta del compromiso entre resolución espacial, resolución temporal e invasividad. Los valores del gráfico son órdenes de magnitud representativos.</p>' + chartTechniques() +
        '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Técnica</th><th>Resolución espacial</th><th>Resolución temporal</th><th>Invasiva</th><th>Qué mide</th><th>Notas</th></tr></thead><tbody>' +
        (X.techniques || []).map((t) => '<tr><td>' + esc(t.name) + '</td><td>' + esc(t.spatial) + '</td><td>' + esc(t.temporal) + '</td><td>' + esc(t.invasive) + '</td><td>' + esc(t.measures) + '</td><td>' + esc(t.note) + '</td></tr>').join('') + '</tbody></table></div>';
    }
    if (tab === 'circuitos') {
      return '<p class="intro">Circuitos clásicos, paso a paso. Las etiquetas de colores llevan a cada estructura en el modelo 3D.</p><div class="grid wide">' +
        (X.circuits || []).map((c) => '<div class="card"><h4>' + esc(c.name) + '</h4><p>' + esc(c.desc) + '</p><div class="steps">' + c.steps.map((s) => '<span>' + esc(s) + '</span>').join('<i>→</i>') + '</div><div class="chips">' + (c.entities || []).map(UI.chip).join('') + '</div></div>').join('') + '</div>';
    }
    if (tab === 'soporte') {
      return '<p class="intro">Las estructuras que protegen, nutren y limpian el tejido nervioso.</p><div class="grid wide">' +
        (X.support || []).map((s) => '<div class="card"><h4>' + esc(s.name) + '</h4><p>' + esc(s.desc) + '</p>' + (s.points && s.points.length ? '<ul>' + s.points.map((p) => '<li>' + esc(p) + '</li>').join('') + '</ul>' : '') + '</div>').join('') + '</div>';
    }
    if (tab === 'julich') {
      const JB = A.julich;
      if (!JB) return '<p class="intro">No se han cargado los datos del atlas.</p>';
      const M = JB.meta, TYPE = { ctx: 'Corteza', ins: 'Ínsula', sub: 'Subcortical', gap: 'GapMap' };
      const order = { ctx: 0, ins: 1, sub: 2, gap: 3 };
      const rows = JB.areas.slice().sort((p, q) => order[p.t] - order[q.t] || (p.lobe < 0 ? 9 : p.lobe) - (q.lobe < 0 ? 9 : q.lobe) || p.path.join().localeCompare(q.path.join(), 'es') || p.k.localeCompare(q.k, 'es', { numeric: true }));
      return '<p class="intro">Las ' + M.areas + ' regiones con mapa propio de <b>' + esc(M.name) + ' v' + M.version + '</b> (EBRAINS), con el centroide de su mapa probabilístico en cada hemisferio (mm, espacio ' + esc(M.space) + '). ' +
        'Las áreas corticales pueden abrirse en el modelo, que está calibrado con estos mismos centroides. Fuente: <a href="https://doi.org/' + M.doi + '" target="_blank" rel="noopener">doi:' + M.doi + '</a> · <a href="' + M.viewer + '" target="_blank" rel="noopener">visor de EBRAINS</a>.</p>' +
        '<input class="gl-search" type="search" placeholder="Filtrar por código, nombre o región (p. ej. 44, hOc1, tálamo, ínsula)…" value="' + esc(arg || '') + '" autocomplete="off" spellcheck="false">' +
        '<div class="tbl-wrap"><table class="tbl jb-tbl"><thead><tr><th>Código</th><th>Nombre en el atlas</th><th>Región</th><th>Tipo</th><th class="num">MNI izquierdo</th><th class="num">MNI derecho</th></tr></thead><tbody>' +
        rows.map((a) => '<tr data-k="' + esc(norm(a.k + ' ' + a.n + ' ' + a.path.join(' ') + ' ' + TYPE[a.t])) + '"><td>' + (ENT[a.id] ? UI.chip(a.id) : esc(a.k)) + '</td><td>' + esc(a.n) + (a.s && a.s.length ? '<br><span style="color:#94a0b8">' + esc(a.s.join(', ')) + '</span>' : '') +
          '</td><td>' + esc(a.path.slice(-2).join(' › ')) + '</td><td>' + TYPE[a.t] + '</td><td class="num">' + UI.mni(a.L) + '</td><td class="num">' + UI.mni(a.R) + '</td></tr>').join('') +
        '</tbody></table></div><p class="intro" style="margin-top:12px" id="jb-count"></p>';
    }
    if (tab === 'cronologia') {
      return '<p class="intro">Hitos de la neuroanatomía y la conectómica recogidos en la base de conocimiento.</p><div class="timeline">' +
        (X.timeline || []).map((t) => '<div class="tl"><b>' + t.year + '</b><strong>' + esc(t.title) + '</strong><p>' + esc(t.desc) + '</p></div>').join('') + '</div>';
    }
    return '<input class="gl-search" type="search" placeholder="Buscar en el glosario (' + (X.glossary || []).length + ' términos)…" value="' + esc(arg || '') + '" autocomplete="off" spellcheck="false"><div class="gl">' +
      (X.glossary || []).map((g) => '<div data-k="' + esc(norm(g.term + ' ' + g.en + ' ' + g.def)) + '" data-t="' + esc(norm(g.term)) + '"><b>' + esc(g.term) + '</b><i>' + esc(g.en || '') + '</i><p>' + esc(g.def) + '</p></div>').join('') + '</div>';
  }
  function afterData(body, tab, arg) {
    if (tab === 'capas') {
      body.addEventListener('click', (e) => {
        const b = e.target.closest('[data-layer]'); if (!b) return;
        $$('[data-layer]', body).forEach((x) => x.classList.toggle('on', x === b));
        $('#layer-detail', body).innerHTML = layerDetail(+b.dataset.layer);
      });
    }
    if (tab === 'julich') {
      const inp = $('.gl-search', body); if (!inp) return;
      const run = () => {
        const q = norm(inp.value).trim().split(' ').filter(Boolean);
        let n = 0;
        $$('.jb-tbl tbody tr', body).forEach((r) => { const hit = q.every((w) => r.dataset.k.includes(w)); r.style.display = hit ? '' : 'none'; if (hit) n++; });
        $('#jb-count', body).textContent = n + ' regiones';
      };
      inp.addEventListener('input', run);
      run();
    }
    if (tab === 'glosario') {
      const inp = $('.gl-search', body);
      const run = () => {
        const q = norm(inp.value).trim();
        let first = null;
        $$('.gl > div', body).forEach((d) => { const hit = !q || d.dataset.k.includes(q); d.style.display = hit ? '' : 'none'; const exact = q && d.dataset.t === q; d.classList.toggle('hit', !!exact); if (exact && !first) first = d; });
        if (first) first.scrollIntoView({ block: 'nearest' });
      };
      inp.addEventListener('input', run);
      if (arg) run();
      inp.focus();
    }
  }
  UI.openData = function (tab, arg) {
    UI.openModal({ title: 'Datos y glosario', tabs: DATA_TABS, tab: tab || 'cifras', arg, render: renderData, after: afterData });
  };

  /* ================================================================ ayuda */
  UI.openHelp = function () {
    const row = (a, b) => '<div class="row"><span>' + a + '</span><span>' + b + '</span></div>';
    UI.openModal({
      title: 'Ayuda y atajos', small: true,
      render: () => '<div class="help-grid"><div><h4>Ratón y pantalla táctil</h4>' +
        row('Rotar', 'Arrastrar') + row('Acercar o alejar', 'Rueda · pellizco') + row('Desplazar', 'Botón derecho · dos dedos') + row('Seleccionar y acercar', 'Clic') + row('Entrar en subdivisiones', 'Clic de nuevo') + row('Vista general', 'Doble clic en el fondo') +
        '</div><div><h4>Teclado</h4>' +
        row('Cambiar de vista', '<kbd>1</kbd>–<kbd>9</kbd> · <kbd>0</kbd>') + row('Buscar', '<kbd>/</kbd>') + row('Quitar selección · cerrar', '<kbd>Esc</kbd>') + row('Vista general', '<kbd>R</kbd>') + row('Enfocar la selección', '<kbd>F</kbd>') + row('Etiquetas', '<kbd>L</kbd>') +
        row('Rotación automática', '<kbd>Espacio</kbd>') + row('Plano de corte', '<kbd>C</kbd>') + row('Explorador · ficha', '<kbd>E</kbd> · <kbd>I</kbd>') + row('Recorrido · quiz · datos', '<kbd>T</kbd> · <kbd>Q</kbd> · <kbd>D</kbd>') +
        '</div></div><p class="help-note"><b>Sobre el modelo.</b> La geometría es procedimental: se genera en el navegador a partir de la anatomía descrita en la base de conocimiento (lóbulos, surcos principales, tabla de Brodmann, núcleos, tractos y territorios vasculares). ' +
        'Posiciones y proporciones están calibradas con los centroides de las áreas del atlas Julich-Brain v3.1 (EBRAINS) en el espacio MNI152: el desajuste medio ronda los 9 mm. ' +
        'En la vista «Julich-Brain» cada área de ese atlas ocupa la corteza más próxima a su centroide, no su mapa probabilístico real. ' +
        'Es un esquema didáctico, no un atlas individual: los límites de las áreas son aproximados y los pliegues no reproducen un cerebro concreto. No debe usarse con fines clínicos. ' +
        'La orientación sigue la brújula de la esquina: <b style="color:#ff6b6b">I</b> izquierda, <b style="color:#6ea8ff">S</b> superior, <b style="color:#5fe0a0">A</b> anterior.</p>',
    });
  };

  /* ================================================================ recorrido guiado */
  const TOUR = [
    { title: 'El encéfalo humano', mode: 'lobes', view: 'home', text: 'Pesa entre 1,3 y 1,4 kg y contiene unos 86.000 millones de neuronas y un número parecido de células no neuronales. La corteza se reparte en seis lóbulos; el cerebelo y el tronco completan el encéfalo.' },
    { title: 'Lóbulo frontal', mode: 'lobes', select: 'frontal', side: 'L' },
    { title: 'Corteza motora primaria', mode: 'areas', select: 'm1', side: 'L', extra: 'Su mapa del cuerpo, el homúnculo, dedica mucha más corteza a la mano y a la cara que al tronco.' },
    { title: 'Área de Broca', mode: 'areas', select: 'broca', side: 'L' },
    { title: 'Área de Wernicke', mode: 'areas', select: 'wernicke', side: 'L' },
    { title: 'Corteza visual primaria', mode: 'areas', select: 'v1', side: 'L' },
    { title: 'El mapa de Brodmann', mode: 'brodmann', view: 'left', text: 'En 1909 Korbinian Brodmann dividió la corteza en áreas numeradas según su citoarquitectura, es decir, la forma y la densidad de sus células en las seis capas. Más de un siglo después sus números siguen siendo el idioma común de la neurociencia.' },
    { title: 'El atlas Julich-Brain', mode: 'cyto', view: 'left', text: 'El heredero moderno de Brodmann: más de doscientas áreas delimitadas al microscopio en diez cerebros y publicadas en EBRAINS como mapas probabilísticos. Aquí cada una aparece alrededor de su centroide en el espacio MNI152; en gris, la corteza aún sin cartografiar.' },
    { title: 'Redes en reposo', mode: 'networks', select: 'net_default', side: 'L' },
    { title: 'Bajo la corteza', mode: 'deep', view: 'home', text: 'Con la corteza translúcida aparecen los núcleos profundos: ganglios basales, tálamo, hipocampo y amígdala, alrededor de los ventrículos, y los doce pares craneales que salen del tronco.' },
    { title: 'El tálamo', mode: 'deep', select: 'thalamus' },
    { title: 'Ganglios basales', mode: 'deep', select: 'basal_ganglia' },
    { title: 'Hipocampo', mode: 'deep', select: 'hippocampus' },
    { title: 'Tronco del encéfalo', mode: 'deep', select: 'brainstem' },
    { title: 'El cerebelo', mode: 'deep', select: 'cerebellum' },
    { title: 'El cuerpo calloso', mode: 'tracts', select: 'corpus_callosum' },
    { title: 'Fascículo arqueado', mode: 'tracts', select: 'arcuate' },
    { title: '86.000 millones de neuronas', mode: 'neurons', select: 'neurons', extra: 'Prueba «Proporción real» en la tarjeta de la vista: un punto por cada millón de neuronas.' },
    { title: 'Neuroquímica: la dopamina', mode: 'neuromod', select: 'sys_dopamine' },
    { title: 'Irrigación: la arteria cerebral media', mode: 'vascular', select: 'art_mca' },
    { title: 'Un corte coronal', mode: 'areas', view: 'front', clip: { axis: 'z', pos: 0.02, flip: false }, text: 'El plano de corte deja ver la cinta de sustancia gris plegada, la sustancia blanca, los ventrículos y los núcleos profundos. Puedes moverlo, cambiar de eje e incluso hacer clic sobre la sección.' },
    { title: 'Sigue por tu cuenta', mode: 'lobes', view: 'home', text: 'Usa el buscador, el explorador de estructuras, el quiz o la sección «Datos y glosario». Cada ficha enlaza con los documentos de la base de conocimiento de los que procede.' },
  ];
  let tourI = 0;
  UI.tourActive = false;
  function tourRender() {
    const s = TOUR[tourI], inf = s.select ? INFO[s.select] || {} : {};
    const text = s.text || ((inf.short || '') + (s.extra ? ' ' + s.extra : ''));
    $('#tour').innerHTML = '<div class="card-top">' + ic('tour', 15) + 'Recorrido · ' + (tourI + 1) + ' de ' + TOUR.length + '<button type="button" class="ibtn sm" data-t="close" aria-label="Terminar el recorrido">' + ic('close', 15) + '</button></div>' +
      '<div class="card-body"><h3>' + esc(s.title) + '</h3><p>' + esc(text) + '</p></div>' +
      '<div class="card-foot"><div class="dots">' + TOUR.map((_, i) => '<i class="' + (i === tourI ? 'on' : i < tourI ? 'done' : '') + '"></i>').join('') + '</div>' +
      '<button type="button" class="btn" data-t="prev"' + (tourI === 0 ? ' disabled' : '') + '>Anterior</button><button type="button" class="btn primary" data-t="next">' + (tourI === TOUR.length - 1 ? 'Terminar' : 'Siguiente') + '</button></div>';
  }
  function tourApply() {
    const s = TOUR[tourI];
    if (App.state.clip.on && !s.clip) App.setClip({ on: false });
    if (App.state.mode !== s.mode) App.setMode(s.mode); else App.clearSelection();
    if (s.select) App.select(s.select, { side: s.side });
    if (s.view === 'home') App.resetView(); else if (s.view) App.viewPreset(s.view);
    if (s.clip) App.setClip(Object.assign({ on: true }, s.clip));
    tourRender();
  }
  UI.startTour = function () {
    if (UI.quiz.active) UI.stopQuiz();
    UI.closeModal();
    UI.tourActive = true; tourI = 0;
    $('#tour').hidden = false;
    tourApply();
  };
  UI.stopTour = function () {
    UI.tourActive = false; $('#tour').hidden = true;
    if (App.state.clip.on) App.setClip({ on: false });
  };
  UI.tourStep = function (d) {
    const n = tourI + d;
    if (n < 0) return;
    if (n >= TOUR.length) return UI.stopTour();
    tourI = n; tourApply();
  };
  $('#tour').addEventListener('click', (e) => {
    const b = e.target.closest('[data-t]'); if (!b) return;
    if (b.dataset.t === 'close') UI.stopTour(); else UI.tourStep(b.dataset.t === 'next' ? 1 : -1);
  });

  /* ================================================================ quiz */
  const LOCATE = {
    lobes: ['frontal', 'parietal', 'temporal', 'occipital', 'cerebellum', 'brainstem'],
    areas: ['m1', 's1', 'broca', 'wernicke', 'dlpfc', 'premotor', 'angular', 'smg', 'spl', 'stg', 'mtg', 'itg', 'temporal_pole', 'frontopolar', 'fef', 'v1', 'visual_assoc', 'vlpfc'],
    deep: ['thalamus', 'caudate', 'putamen', 'hippocampus', 'amygdala', 'corpus_callosum', 'lateral_ventricle', 'pons', 'medulla', 'midbrain', 'cerebellum', 'hypothalamus', 'fornix'],
  };
  const CHOICE_CATS = ['area', 'deep', 'nerve', 'tract', 'network', 'neuromod'];
  const ROUND = 10;
  const Q = (UI.quiz = { active: false, hideNames: false, i: 0, score: 0, cur: null, answered: false });
  const rnd = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const shuffle = (arr) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
  let asked = new Set();
  function mask(text, id) {
    let out = text;
    const names = [ENT[id].name, ENT[id].label, (INFO[id] || {}).en].filter(Boolean);
    names.forEach((n) => { const re = new RegExp(n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s*\(.*$/, ''), 'ig'); out = out.replace(re, '▢▢▢'); });
    return out;
  }
  function setNames(hide) {
    Q.hideNames = hide;
    document.body.classList.toggle('no-names', hide);
    if (UI.refreshLegend) UI.refreshLegend();
  }
  function nextQuestion() {
    if (Q.i >= ROUND) return quizEnd();
    Q.answered = false;
    const locate = Q.i % 5 !== 3 && Q.i % 5 !== 4 ? Math.random() < 0.75 : false;
    let guard = 0;
    if (locate) {
      const mode = rnd(['lobes', 'areas', 'areas', 'deep', 'deep']);
      let id; do { id = rnd(LOCATE[mode]); } while (asked.has(id) && guard++ < 30);
      asked.add(id);
      Q.cur = { type: 'locate', id, mode };
      if (App.state.clip.on) App.setClip({ on: false });
      setNames(true);
      UI.setInfo(false);
      App.setMode(mode);
      App.resetView();
      App.setPickInterceptor((pid, hit) => { if (hit) answerLocate(hit); });
    } else {
      const pool = Object.keys(ENT).filter((k) => CHOICE_CATS.indexOf(ENT[k].cat) >= 0 && INFO[k] && INFO[k].short && INFO[k].short.length > 40);
      let id; do { id = rnd(pool); } while (asked.has(id) && guard++ < 30);
      asked.add(id);
      const same = pool.filter((k) => k !== id && ENT[k].cat === ENT[id].cat);
      const opts = shuffle([id].concat(shuffle(same).slice(0, 3)));
      Q.cur = { type: 'choice', id, opts };
      App.setPickInterceptor(null);
      setNames(false);
      App.clearSelection();
    }
    quizRender();
  }
  function head() {
    return '<div class="card-top">' + ic('quiz', 15) + 'Quiz · ' + Math.min(Q.i + 1, ROUND) + ' de ' + ROUND + '<span class="qz-score">' + Q.score + ' acierto' + (Q.score === 1 ? '' : 's') + '</span><button type="button" class="ibtn sm" data-q="close" aria-label="Salir del quiz">' + ic('close', 15) + '</button></div>';
  }
  function quizRender(fb) {
    const c = Q.cur, box = $('#quiz');
    let body;
    if (c.type === 'locate') {
      body = '<p>Haz clic en el modelo sobre:</p><span class="qz-target">' + esc(ENT[c.id].name) + '</span>' +
        (fb ? '' : '<p style="color:#94a0b8;font-size:12.5px">Puedes rotar y acercar. Las etiquetas están ocultas.</p>');
    } else {
      body = '<p>¿A qué estructura corresponde esta descripción?</p><p style="color:#fff">«' + esc(mask(INFO[c.id].short, c.id)) + '»</p><div class="qz-opts">' +
        c.opts.map((o) => '<button type="button" class="qz-opt' + (fb ? (o === c.id ? ' ok' : o === fb.picked ? ' no' : '') : '') + '" data-opt="' + o + '"' + (fb ? ' disabled' : '') + '>' + esc(ENT[o].name) + '</button>').join('') + '</div>';
    }
    box.innerHTML = head() + '<div class="card-body">' + body + (fb ? '<div class="qz-fb ' + (fb.ok ? 'ok' : 'no') + '">' + fb.msg + '</div>' : '') + '</div>' +
      '<div class="card-foot"><div class="dots">' + Array.from({ length: ROUND }, (_, i) => '<i class="' + (i === Q.i ? 'on' : i < Q.i ? 'done' : '') + '"></i>').join('') + '</div>' +
      (fb ? '<button type="button" class="btn primary" data-q="next">' + (Q.i === ROUND - 1 ? 'Ver resultado' : 'Siguiente') + '</button>' : '<button type="button" class="btn" data-q="skip">No lo sé</button>') + '</div>';
  }
  function reveal(ok, msg, picked) {
    Q.answered = true;
    if (ok) Q.score++;
    App.setPickInterceptor(null);
    setNames(false);
    App.select(Q.cur.id);
    quizRender({ ok, msg, picked });
  }
  function answerLocate(hit) {
    if (Q.answered) return;
    const id = Q.cur.id, ud = hit.ud || {};
    const ok = (ud.tree && ud.tree.indexOf(id) >= 0) || (ud.path && ud.path.indexOf(id) >= 0) || hit.id === id;
    const short = (INFO[id] || {}).short || '';
    reveal(ok, ok ? '<b>¡Correcto!</b> ' + esc(short) : '<b>No exactamente.</b> Has marcado «' + esc(A.label(hit.id)) + '». La respuesta correcta queda resaltada en el modelo.');
  }
  function quizEnd() {
    App.setPickInterceptor(null); setNames(false);
    const pct = Q.score / ROUND;
    const msg = pct === 1 ? 'Pleno. Conoces el encéfalo como la palma de tu mano.' : pct >= 0.7 ? 'Muy buen resultado. Repasa las que fallaste con el explorador.' : pct >= 0.4 ? 'Buen comienzo. El recorrido guiado te ayudará a afianzar la anatomía.' : 'Hay margen de mejora: prueba el recorrido guiado y vuelve a intentarlo.';
    $('#quiz').innerHTML = '<div class="card-top">' + ic('quiz', 15) + 'Quiz · resultado<button type="button" class="ibtn sm" data-q="close" aria-label="Cerrar">' + ic('close', 15) + '</button></div>' +
      '<div class="card-body qz-final"><b>' + Q.score + ' / ' + ROUND + '</b><p>' + msg + '</p></div><div class="card-foot"><div class="dots"></div><button type="button" class="btn" data-q="close">Cerrar</button><button type="button" class="btn primary" data-q="again">Otra ronda</button></div>';
  }
  UI.startQuiz = function () {
    if (UI.tourActive) UI.stopTour();
    UI.closeModal();
    Q.active = true; Q.i = 0; Q.score = 0; asked = new Set();
    $('#quiz').hidden = false;
    nextQuestion();
  };
  UI.stopQuiz = function () {
    Q.active = false; $('#quiz').hidden = true;
    App.setPickInterceptor(null); setNames(false);
  };
  $('#quiz').addEventListener('click', (e) => {
    const o = e.target.closest('[data-opt]');
    if (o && !Q.answered) {
      const ok = o.dataset.opt === Q.cur.id;
      return reveal(ok, ok ? '<b>¡Correcto!</b> Se muestra en el modelo.' : '<b>No.</b> Era «' + esc(ENT[Q.cur.id].name) + '», resaltada ahora en el modelo.', o.dataset.opt);
    }
    const b = e.target.closest('[data-q]'); if (!b) return;
    const k = b.dataset.q;
    if (k === 'close') UI.stopQuiz();
    else if (k === 'again') UI.startQuiz();
    else if (k === 'skip') reveal(false, '<b>Era aquí.</b> ' + esc((INFO[Q.cur.id] || {}).short || ''));
    else if (k === 'next') { Q.i++; nextQuestion(); }
  });
})();
