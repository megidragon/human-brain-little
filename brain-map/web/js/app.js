/* app.js — escena 3D del atlas: construcción de mallas, vistas, selección, cámara, cortes y etiquetas */
(function () {
  'use strict';
  const G = window.BrainGeo, A = window.BrainAnatomy, ENT = A.entities;
  const App = (window.BrainApp = {});
  let THREE, renderer, scene, camera, controls, raycaster, container, labelLayer;
  const meshes = [];
  const shared = { uTime: { value: 0 }, uClip: { value: null }, uClipOn: { value: 0 } };
  const CENTER = [0, 0.02, -0.03];
  const CELL = 0.0125;
  const hemiRaw = {};   // SDF de cada hemisferio en coordenadas del hemisferio derecho
  const listeners = {};
  App.on = function (ev, fn) { (listeners[ev] = listeners[ev] || []).push(fn); };
  function emit(ev, a, b) { (listeners[ev] || []).forEach((fn) => fn(a, b)); }

  /* ---------------------------------------------------------------- vistas */
  const L = (on, t) => ({ on: !!on, t: t || 0 });
  const SOLID = { cortex: L(1), insula: L(1), cerebellum: L(1), brainstem: L(1), deep: L(1), ventricles: L(1, 0.4), nerves: L(0), tracts: L(0), arteries: L(0), neuromod: L(0), neurons: L(0) };
  const mk = (o) => Object.assign({}, SOLID, o);
  const NEUROMOD_SET = new Set();
  A.neuromod.forEach((s) => { s.nuclei.forEach((n) => NEUROMOD_SET.add(n)); s.targets.forEach((n) => NEUROMOD_SET.add(n)); });
  const MODES = (App.MODES = {
    lobes: { surface: true, name: 'Lóbulos', desc: 'Los seis lóbulos de la corteza. Un clic acerca el lóbulo; un segundo clic entra en sus áreas funcionales.', layers: SOLID },
    areas: { surface: true, name: 'Áreas funcionales', desc: 'Áreas clásicas: motora, somatosensorial, visual, auditiva, del lenguaje y de asociación.', layers: SOLID },
    brodmann: { surface: true, name: 'Brodmann', desc: 'Mapa citoarquitectónico de Brodmann (1909), aproximado sobre el modelo.', layers: SOLID },
    cyto: { surface: true, name: 'Julich-Brain', desc: 'Atlas citoarquitectónico Julich-Brain v3.1 (EBRAINS): 137 áreas corticales situadas por su centroide en el espacio MNI152.', layers: SOLID },
    networks: { surface: true, name: 'Redes', desc: 'Redes intrínsecas en reposo (esquema de Yeo 7 más lenguaje). La asignación por parcela es aproximada.', layers: SOLID },
    deep: { name: 'Profundo', desc: 'Núcleos profundos, sistema límbico, ventrículos, tronco y pares craneales bajo una corteza translúcida.',
      layers: mk({ cortex: L(1, 0.9), insula: L(1, 0.9), cerebellum: L(1, 0.8), brainstem: L(1, 0.74), deep: L(1), ventricles: L(1, 0.45), nerves: L(1) }) },
    tracts: { name: 'Tractos', desc: 'Sustancia blanca: fibras de asociación, comisurales y de proyección (clasificación de Meynert).',
      layers: mk({ cortex: L(1, 0.93), insula: L(0), cerebellum: L(1, 0.86), brainstem: L(1, 0.8), tracts: L(1) }) },
    neurons: { name: 'Neuronas', desc: 'Nube de neuronas: la cinta cortical plegada, el cerebelo y los núcleos, con señales viajando por los axones largos.',
      layers: mk({ cortex: L(0), insula: L(0), cerebellum: L(0), brainstem: L(0), neurons: L(1) }) },
    neuromod: { name: 'Neuroquímica', desc: 'Dopamina, serotonina, noradrenalina, acetilcolina, histamina y orexina: núcleos de origen y proyecciones.', filter: NEUROMOD_SET,
      layers: mk({ cortex: L(1, 0.93), insula: L(0), cerebellum: L(1, 0.88), brainstem: L(1, 0.82), deep: L(1), neuromod: L(1) }) },
    vascular: { surface: true, name: 'Irrigación', desc: 'Territorios de las arterias cerebrales, zonas limítrofes y polígono de Willis.', layers: mk({ arteries: L(1) }) },
  });
  App.LAYERS = [['cortex', 'Corteza'], ['insula', 'Ínsula'], ['cerebellum', 'Cerebelo'], ['brainstem', 'Tronco del encéfalo'], ['deep', 'Núcleos profundos'],
    ['ventricles', 'Ventrículos'], ['nerves', 'Pares craneales'], ['tracts', 'Tractos'], ['arteries', 'Arterias'], ['neuromod', 'Vías neuromoduladoras'], ['neurons', 'Neuronas']];

  const state = (App.state = {
    mode: 'lobes', selected: null, hovered: null, isolate: false, layers: {}, hemi: { L: true, R: true }, labels: true,
    explode: 0, clip: { on: false, axis: 'x', pos: 0, flip: false }, autoRotate: false, neuronDist: 'visual', tractColor: 'tract', activeSide: null,
  });
  let selExtra = new Set();
  let autoHemi = null;
  let anySelG = false;
  const FADE = { deep: 1, ventricles: 1, nerves: 1, tracts: 1, arteries: 1, neuromod: 1, insula: 1 };

  /* ---------------------------------------------------------------- sombreadores */
  const VERT = `
#ifdef USE_VCOL
attribute vec3 aColor; varying vec3 vColor;
#endif
#ifdef USE_ALT
attribute vec3 aAltColor; attribute float aAltId; varying vec3 vAlt; varying float vAltId;
#endif
varying vec3 vN; varying vec3 vView; varying vec3 vWorld;
void main(){
  vec4 wp = modelMatrix * vec4(position, 1.0);
  vWorld = wp.xyz;
  vec4 mv = viewMatrix * wp;
  vView = mv.xyz;
  vN = normalMatrix * normal;
#ifdef USE_VCOL
  vColor = aColor;
#endif
#ifdef USE_ALT
  vAlt = aAltColor; vAltId = aAltId;
#endif
  gl_Position = projectionMatrix * mv;
}`;
  const FRAG = `
uniform vec3 uColor; uniform float uOpacity; uniform float uGlass; uniform float uEmph; uniform float uDim; uniform float uHover;
uniform float uTime; uniform float uClipOn; uniform vec4 uClip; uniform float uVColMix; uniform float uAltMix; uniform vec2 uAltSel; uniform vec2 uAltHover;
#ifdef USE_VCOL
varying vec3 vColor;
#endif
#ifdef USE_ALT
varying vec3 vAlt; varying float vAltId;
#endif
varying vec3 vN; varying vec3 vView; varying vec3 vWorld;
void main(){
  if (uClipOn > 0.5 && dot(vWorld, uClip.xyz) > uClip.w) discard;
  vec3 N = normalize(vN);
  if (!gl_FrontFacing) N = -N;
  vec3 V = normalize(-vView);
  float ndv = clamp(dot(N, V), 0.0, 1.0);
  float fres = pow(1.0 - ndv, 2.4);
  vec3 base = uColor; float emph = uEmph; float dim = uDim; float hov = uHover;
#ifdef USE_VCOL
  base = mix(base, vColor, uVColMix);
#endif
#ifdef USE_ALT
  if (uAltMix > 0.5) {
    base = vAlt;
    float id = floor(vAltId + 0.5);
    if (uAltSel.x > -0.5) { float m = step(uAltSel.x - 0.5, id) * step(id, uAltSel.y + 0.5); emph = m * 0.6; dim = 1.0 - m; }
    hov = (uAltHover.x > -0.5) ? step(uAltHover.x - 0.5, id) * step(id, uAltHover.y + 0.5) : 0.0;
  }
#endif
  vec3 Ld = normalize(vec3(0.4, 0.75, 0.6));
  float diff = max(dot(N, Ld), 0.0);
  float fill = max(dot(N, normalize(vec3(-0.6, 0.1, 0.5))), 0.0);
  vec3 col = base * (0.33 + 0.62 * diff + 0.22 * fill);
  vec3 H = normalize(Ld + V);
  col += vec3(1.0) * pow(max(dot(N, H), 0.0), 48.0) * 0.15;
  col += base * fres * 0.28;
  if (!gl_FrontFacing) col *= 0.5;
  float g = dot(col, vec3(0.3, 0.59, 0.11));
  col = mix(col, vec3(g) * 0.42, dim * 0.86);
  col += base * emph * (0.13 + 0.07 * sin(uTime * 3.2));
  col += vec3(1.0) * hov * 0.09 + base * hov * 0.14;
  float rim = 0.03 + 0.85 * pow(1.0 - ndv, 1.7);
  float alpha = uOpacity * (1.0 - uGlass) + uGlass * rim * clamp(uOpacity * 5.0, 0.12, 1.0);
  alpha *= mix(1.0, 0.6, dim * step(0.001, uGlass));
  gl_FragColor = vec4(col, alpha);
  #include <colorspace_fragment>
}`;
  const PVERT = `
attribute vec3 aColor; attribute float aSeed;
uniform float uSize; uniform float uPix; uniform float uTime; uniform float uTwinkle;
varying vec3 vCol; varying vec3 vWorld;
void main(){
  vec4 wp = modelMatrix * vec4(position, 1.0);
  vWorld = wp.xyz;
  vec4 mv = viewMatrix * wp;
  gl_Position = projectionMatrix * mv;
  float tw = 0.78 + 0.22 * sin(uTime * 1.7 + aSeed * 40.0);
  float fire = pow(max(0.0, sin(uTime * (0.5 + aSeed * 0.9) + aSeed * 90.0)), 26.0) * uTwinkle;
  gl_PointSize = max(1.0, uSize * uPix * (1.0 + fire * 1.7) / -mv.z);
  vCol = aColor * (tw + fire * 1.6);
}`;
  const PFRAG = `
uniform float uOpacity; uniform float uClipOn; uniform vec4 uClip;
varying vec3 vCol; varying vec3 vWorld;
void main(){
  if (uClipOn > 0.5 && dot(vWorld, uClip.xyz) > uClip.w) discard;
  float d = length(gl_PointCoord - 0.5);
  if (d > 0.5) discard;
  float a = smoothstep(0.5, 0.06, d);
  gl_FragColor = vec4(vCol * a, a * uOpacity);
  #include <colorspace_fragment>
}`;

  const tmpColor = () => new THREE.Color();
  function lin(hex) { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; }

  /* ---------------------------------------------------------------- registro de mallas */
  function treeChain(id) {
    const out = []; let e = ENT[id], guard = 0;
    while (e && guard++ < 8) { out.push(e.id); e = e.parent ? ENT[e.parent] : null; }
    return out;
  }
  function makeUD(o) {
    const ud = Object.assign({ layer: 'deep', hemi: null, side: null, parcel: null, entity: null }, o);
    if (ud.parcel) {
      const p = A.parcelInfo(ud.parcel, ud.side);
      ud.entity = p.area;
      ud.tree = [p.area, p.lobe, 'cortex'];
    } else {
      ud.tree = treeChain(ud.entity);
      const pp = []; let e = ENT[ud.entity];
      while (e && e.pickParent) { pp.push(e.pickParent); e = ENT[e.pickParent]; }
      pp.forEach((id) => { if (ud.tree.indexOf(id) < 0) ud.tree.push(id); treeChain(id).forEach((t) => { if (ud.tree.indexOf(t) < 0) ud.tree.push(t); }); });
    }
    ud.path = [ud.entity];
    return ud;
  }

  let BVH = null, bvhMs = 0;
  function addMesh(geo, ud, opts) {
    opts = opts || {};
    const P = geo.positions, n = P.length / 3;
    if (!n) return null;
    let cx = 0, cy = 0, cz = 0;
    for (let i = 0; i < P.length; i += 3) { cx += P[i]; cy += P[i + 1]; cz += P[i + 2]; }
    cx /= n; cy /= n; cz /= n;
    // ancla de la etiqueta: vértice próximo al centro y orientado como el conjunto de la pieza (una cresta, no la pared de un surco)
    const N = geo.normals;
    let ax = 0, ay = 0, az = 0;
    if (opts.surfaceAnchor) { for (let i = 0; i < N.length; i += 3) { ax += N[i]; ay += N[i + 1]; az += N[i + 2]; } const al = Math.hypot(ax, ay, az) || 1; ax /= al; ay /= al; az /= al; }
    let best = 1e9, bi = 0;
    for (let i = 0; i < P.length; i += 3) {
      P[i] -= cx; P[i + 1] -= cy; P[i + 2] -= cz;
      let d = Math.sqrt(P[i] * P[i] + P[i + 1] * P[i + 1] + P[i + 2] * P[i + 2]);
      if (opts.surfaceAnchor) d -= 0.1 * (N[i] * ax + N[i + 1] * ay + N[i + 2] * az);
      if (d < best) { best = d; bi = i; }
    }
    const bg = new THREE.BufferGeometry();
    bg.setAttribute('position', new THREE.BufferAttribute(P, 3));
    bg.setAttribute('normal', new THREE.BufferAttribute(geo.normals, 3));
    const defines = {};
    if (geo.colors) { bg.setAttribute('aColor', new THREE.BufferAttribute(geo.colors, 3)); defines.USE_VCOL = ''; }
    if (opts.alt) defines.USE_ALT = '';
    bg.setIndex(new THREE.BufferAttribute(geo.indices, 1));
    bg.computeBoundingSphere();
    const mat = new THREE.ShaderMaterial({
      vertexShader: VERT, fragmentShader: FRAG, defines, side: THREE.DoubleSide,
      uniforms: {
        uColor: { value: new THREE.Color('#888888') }, uOpacity: { value: 1 }, uGlass: { value: 0 }, uEmph: { value: 0 }, uDim: { value: 0 }, uHover: { value: 0 },
        uVColMix: { value: 0 }, uAltMix: { value: 0 }, uAltSel: { value: new THREE.Vector2(-1, -1) }, uAltHover: { value: new THREE.Vector2(-1, -1) },
        uTime: shared.uTime, uClip: shared.uClip, uClipOn: shared.uClipOn,
      },
    });
    const mesh = new THREE.Mesh(bg, mat);
    if (BVH) {   // jerarquía de volúmenes: los rayos (clic, etiquetas) dejan de recorrer todos los triángulos
      const t0 = performance.now();
      try { bg.boundsTree = new BVH.MeshBVH(bg, { indirect: true }); mesh.raycast = BVH.acceleratedRaycast; } catch (e) { BVH = null; }
      bvhMs += performance.now() - t0;
    }
    mesh.position.set(cx, cy, cz);
    ud.center = new THREE.Vector3(cx, cy, cz);
    ud.count = n;
    ud.radius = bg.boundingSphere.radius;
    if (opts.surfaceAnchor) {
      ud.anchor = new THREE.Vector3(P[bi], P[bi + 1], P[bi + 2]);
      ud.normal = new THREE.Vector3(geo.normals[bi], geo.normals[bi + 1], geo.normals[bi + 2]);
    } else ud.anchor = opts.anchor ? new THREE.Vector3(opts.anchor[0] - cx, opts.anchor[1] - cy, opts.anchor[2] - cz) : new THREE.Vector3();
    ud.explode = new THREE.Vector3();
    mesh.userData = ud;
    scene.add(mesh);
    meshes.push(mesh);
    return mesh;
  }

  function mirrorGeo(g) {
    const P = new Float32Array(g.positions), N = new Float32Array(g.normals), I = new Uint32Array(g.indices);
    for (let i = 0; i < P.length; i += 3) { P[i] = -P[i]; N[i] = -N[i]; }
    for (let t = 0; t < I.length; t += 3) { const b = I[t + 1]; I[t + 1] = I[t + 2]; I[t + 2] = b; }
    const out = { positions: P, normals: N, indices: I };
    if (g.colors) out.colors = new Float32Array(g.colors);
    return out;
  }

  /* ---------------------------------------------------------------- construcción */
  function buildHemisphere(side, seed) {
    const raw = A.cortex.makeHemisphere(seed);
    hemiRaw[side] = raw;
    const sgn = side === 'L' ? 1 : -1;
    const mn = A.cortex.min, mx = A.cortex.max;
    const shape = sgn > 0 ? { f: raw, min: mn, max: mx } : { f: (x, y, z) => raw(-x, y, z), min: [-mx[0], mn[1], mn[2]], max: [-mn[0], mx[1], mx[2]] };
    const m = G.mesh(shape, CELL);
    const parts = G.split(m, (x, y, z) => A.cortex.classify(sgn * x, y, z));
    Object.keys(parts).forEach((pid) => {
      addMesh(parts[pid], makeUD({ layer: 'cortex', hemi: side, side, parcel: pid }), { alt: true, surfaceAnchor: true });
    });
  }

  const sliceShapes = [];
  function buildStructures() {
    for (const s of A.structures) {
      const ext = Math.max(s.shape.max[0] - s.shape.min[0], s.shape.max[1] - s.shape.min[1], s.shape.max[2] - s.shape.min[2]);
      const cell = s.cell || G.clamp(ext / 40, 0.0045, 0.011);
      const m = G.mesh(s.shape, cell, { smooth: 1 });
      sliceShapes.push({ f: s.shape.f, min: s.shape.min, max: s.shape.max, bi: s.bi, entity: s.entity, layer: s.layer, parcel: !!s.parcel });
      let parts;
      if (typeof s.entity === 'function') {
        parts = G.split(m, (x, y, z) => {
          let k = s.entity(x, y, z);
          if (k && s.sideSplit) k += '|' + (Math.abs(x) < s.sideSplit ? 'M' : x > 0 ? 'L' : 'R');
          return k;
        });
      } else { parts = {}; parts[s.entity] = m; }
      Object.keys(parts).forEach((key) => {
        const kk = key.split('|'), ent = kk[0], sd = kk[1];
        const reg = (geo, hemi) => {
          const o = { layer: s.layer, hemi, side: hemi, alsoTracts: !!s.alsoTracts };
          if (s.parcel) o.parcel = ent; else o.entity = ent;
          addMesh(geo, makeUD(o), { alt: !!s.parcel, surfaceAnchor: !!s.parcel });
        };
        if (s.bi) { const gl = mirrorGeo(parts[key]); reg(parts[key], 'L'); reg(gl, 'R'); }
        else reg(parts[key], sd && sd !== 'M' ? sd : null);
      });
    }
    const pr = { ventricles: 0, deep: 1, insula: 1, brainstem: 2, cerebellum: 2 };
    sliceShapes.sort((a, b) => pr[a.layer] - pr[b.layer]);
  }

  function buildTubes() {
    for (const t of A.tubes) {
      const make = (sgn, hemi) => {
        const buf = { pos: [], nor: [], col: [], idx: [] };
        let anchor = null;
        t.paths.forEach((path, pi) => {
          const pts = path.map((p) => {
            const q = [p[0], p[1], p[2], p[3]];
            if (p[4]) { const pr = A.cortex.project(q, p[3] * 0.7); q[0] = pr[0]; q[1] = pr[1]; q[2] = pr[2]; }
            q[0] *= sgn;
            return q;
          });
          const sp = G.spline(pts, Math.max(10, pts.length * 8));
          if (pi === 0) { const mid = sp[Math.floor(sp.length * 0.55)]; anchor = [mid[0], mid[1], mid[2]]; }
          G.appendTube(buf, sp, (u) => sp[Math.round(u * (sp.length - 1))][3], 8);
        });
        const geo = { positions: new Float32Array(buf.pos), normals: new Float32Array(buf.nor), indices: new Uint32Array(buf.idx) };
        addMesh(geo, makeUD({ layer: t.layer, hemi, side: hemi, entity: t.entity }), { anchor });
      };
      if (t.bi) { make(1, 'L'); make(-1, 'R'); } else make(1, null);
    }
  }

  function randEll(r, rnd) {
    let x, y, z;
    do { x = rnd() * 2 - 1; y = rnd() * 2 - 1; z = rnd() * 2 - 1; } while (x * x + y * y + z * z > 1);
    return [x * r[0], y * r[1], z * r[2]];
  }
  function insideBrain(x, y, z) {
    const ax = Math.abs(x);
    return A.cortex.base(ax, y, z) < -0.012 || A.shapes.brainstem.f(x, y, z) < 0.004 || A.shapes.cbBase.f(x, y, z) < -0.004;
  }
  function streamlines(b, rnd, sgn, trim) {
    const center = G.spline(b.pts, b.samples || 40), n = center.length, out = [];
    const off = (r) => (typeof r === 'function' ? r(rnd) : r ? randEll(r, rnd) : [0, 0, 0]);
    const mr = b.mid || 0.01;
    for (let i = 0; i < b.n; i++) {
      const s0 = off(b.r0), s1 = off(b.r1), m = randEll([mr, mr, mr], rnd);
      let line = [];
      for (let k = 0; k < n; k++) {
        const t = k / (n - 1), w0 = Math.pow(1 - t, 2.4), w1 = Math.pow(t, 2.4), p = center[k];
        line.push([(p[0] + s0[0] * w0 + s1[0] * w1 + m[0]) * sgn, p[1] + s0[1] * w0 + s1[1] * w1 + m[1], p[2] + s0[2] * w0 + s1[2] * w1 + m[2]]);
      }
      if (trim) {
        let a = 0, e = n - 1; const lim = Math.floor(n * 0.4);
        while (a < lim && !insideBrain(line[a][0], line[a][1], line[a][2])) a++;
        while (e > n - 1 - lim && !insideBrain(line[e][0], line[e][1], line[e][2])) e--;
        line = line.slice(a, e + 1);
      }
      if (line.length > 3) out.push(line);
    }
    return out;
  }
  function dti(tx, ty, tz) {
    let r = Math.abs(tx), g = Math.abs(tz), b = Math.abs(ty);
    const m = Math.max(r, g, b) || 1;
    r = 0.12 + 0.88 * (r / m); g = 0.12 + 0.88 * (g / m); b = 0.12 + 0.88 * (b / m);
    return [Math.pow(r, 2.2), Math.pow(g, 2.2), Math.pow(b, 2.2)];
  }
  const tractLines = [];   // { lines, mesh }
  const modLines = [];
  function buildFiberSet(defs, layer, radius, store, trimAll) {
    const rnd = G.rng(layer === 'tracts' ? 7 : 11);
    for (const t of defs) {
      const make = (sgn, hemi) => {
        const buf = { pos: [], nor: [], col: [], idx: [] }, lines = [];
        const list = t.bundles || t.paths;
        list.forEach((b) => {
          const bb = Object.assign({ n: 8, mid: 0.006 }, b);
          const noTrim = !trimAll || t.entity === 'optic_radiation' || t.entity === 'cerebellar_peduncles' || t.entity === 'anterior_commissure';
          streamlines(bb, rnd, sgn, !noTrim).forEach((ln) => { lines.push(ln); G.appendTube(buf, ln, radius, 4, dti); });
        });
        const geo = { positions: new Float32Array(buf.pos), normals: new Float32Array(buf.nor), indices: new Uint32Array(buf.idx), colors: new Float32Array(buf.col) };
        const mid = lines[0][Math.floor(lines[0].length / 2)];
        const mesh = addMesh(geo, makeUD({ layer, hemi, side: hemi, entity: t.entity }), { anchor: mid });
        store.push({ lines, mesh });
      };
      if (t.bi !== false && (t.bi || layer === 'neuromod')) { make(1, 'L'); make(-1, 'R'); } else make(1, null);
    }
  }

  /* ----- neuronas: nubes de puntos, conexiones locales y pulsos ----- */
  const pointSets = [];
  let localLines = null, longLines = null, tractPulses = null, modPulses = null;
  function pointMaterial(size, opacity, twinkle) {
    return new THREE.ShaderMaterial({
      vertexShader: PVERT, fragmentShader: PFRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      uniforms: { uSize: { value: size }, uPix: { value: 600 }, uOpacity: { value: opacity }, uTwinkle: { value: twinkle ? 1 : 0 }, uTime: shared.uTime, uClip: shared.uClip, uClipOn: shared.uClipOn },
    });
  }
  function makePointSet(name, pos, key, keys, size, counts) {
    const n = pos.length / 3, geo = new THREE.BufferGeometry();
    const seed = new Float32Array(n), r = G.rng(n + 3);
    for (let i = 0; i < n; i++) seed[i] = r();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('aColor', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    geo.setAttribute('aSeed', new THREE.BufferAttribute(seed, 1));
    geo.computeBoundingSphere();
    const obj = new THREE.Points(geo, pointMaterial(size, 0.62, true));
    obj.frustumCulled = false; obj.renderOrder = 5; obj.visible = false;
    scene.add(obj);
    pointSets.push({ name, obj, key, keys, counts, n });
  }
  function buildNeurons() {
    const rnd = G.rng(99);
    // --- corteza: puntos en la cinta de sustancia gris (36.000; en modo "real" se dibujan 16.300)
    (function () {
      const N = 36000, pos = new Float32Array(N * 3), key = new Uint16Array(N), keys = [], idx = {};
      const mn = A.cortex.min, mx = A.cortex.max;
      let c = 0, guard = 0;
      while (c < N && guard++ < 6e6) {
        const side = c % 2 ? 'R' : 'L';
        const x = 0.013 + rnd() * (mx[0] - 0.013), y = mn[1] + rnd() * (mx[1] - mn[1]), z = mn[2] + rnd() * (mx[2] - mn[2]);
        const d = hemiRaw[side](x, y, z);
        if (d > -0.003 || d < -0.036) continue;
        const pid = A.cortex.classify(x, y, z);
        if (!pid) continue;
        const k = pid + '|' + side;
        if (idx[k] === undefined) { idx[k] = keys.length; keys.push(makeUD({ layer: 'cortex', hemi: side, side, parcel: pid })); }
        pos[c * 3] = side === 'L' ? x : -x; pos[c * 3 + 1] = y; pos[c * 3 + 2] = z; key[c] = idx[k]; c++;
      }
      makePointSet('cortex', pos, key, keys, 0.0095, { visual: N, real: 16300 });
      // conexiones locales entre vecinos
      const cs = 0.05, hash = new Map();
      const hk = (x, y, z) => Math.floor((x + 1) / cs) + 64 * Math.floor((y + 1) / cs) + 4096 * Math.floor((z + 1) / cs);
      for (let i = 0; i < N; i++) { const h = hk(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]); let a = hash.get(h); if (!a) hash.set(h, (a = [])); a.push(i); }
      const seg = []; let realSeg = 0;
      for (let i = 0; i < N; i++) {
        if (i === 16300) realSeg = seg.length / 3;
        if (rnd() > 0.55) continue;
        const x = pos[i * 3], y = pos[i * 3 + 1], z = pos[i * 3 + 2];
        let best = -1, bd = cs * cs;
        for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dzz = -1; dzz <= 1; dzz++) {
          const a = hash.get(hk(x + dx * cs, y + dy * cs, z + dzz * cs));
          if (!a) continue;
          for (let q = 0; q < a.length; q++) {
            const j = a[q];
            if (j === i || (pos[j * 3] > 0) !== (x > 0)) continue;
            const ex = pos[j * 3] - x, ey = pos[j * 3 + 1] - y, ez = pos[j * 3 + 2] - z, dd = ex * ex + ey * ey + ez * ez;
            if (dd < bd && dd > 0.0004 && (i < 16300) === (j < 16300 || i >= 16300)) { bd = dd; best = j; }
          }
        }
        if (best >= 0) seg.push(x, y, z, pos[best * 3], pos[best * 3 + 1], pos[best * 3 + 2]);
      }
      const lg = new THREE.BufferGeometry();
      lg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(seg), 3));
      localLines = new THREE.LineSegments(lg, new THREE.LineBasicMaterial({ color: 0x7fb6ff, transparent: true, opacity: 0.09, blending: THREE.AdditiveBlending, depthWrite: false }));
      localLines.userData = { all: seg.length / 3, real: realSeg }; localLines.visible = false; localLines.frustumCulled = false;
      scene.add(localLines);
    })();
    // --- cerebelo: 69.000 puntos (≈ 69.000 millones de neuronas reales)
    (function () {
      const N = 69000, f = A.shapes.cbBase.f, sh = A.shapes.cerebellum, split = A.structures.find((s) => s.key === 'cerebellum').entity;
      const pos = new Float32Array(N * 3), key = new Uint16Array(N), keys = [], idx = {};
      let c = 0, guard = 0;
      while (c < N && guard++ < 4e6) {
        const x = sh.min[0] + rnd() * (sh.max[0] - sh.min[0]), y = sh.min[1] + rnd() * (sh.max[1] - sh.min[1]), z = sh.min[2] + rnd() * (sh.max[2] - sh.min[2]);
        const d = f(x, y, z);
        if (d > -0.003 || d < -0.085) continue;
        const ent = split(x, y, z);
        if (idx[ent] === undefined) { idx[ent] = keys.length; keys.push(makeUD({ layer: 'cerebellum', entity: ent })); }
        pos[c * 3] = x; pos[c * 3 + 1] = y; pos[c * 3 + 2] = z; key[c] = idx[ent]; c++;
      }
      makePointSet('cerebellum', pos, key, keys, 0.0075, { visual: 15000, real: N });
    })();
    // --- resto del encéfalo: núcleos profundos y tronco
    (function () {
      const N = 6000, list = [], skip = { corpus_callosum: 1, fornix: 1, insula: 1, cerebellum: 1 };
      let tot = 0;
      A.structures.forEach((s) => {
        if (s.layer === 'ventricles' || skip[s.key]) return;
        const v = Math.pow((s.shape.max[0] - s.shape.min[0]) * (s.shape.max[1] - s.shape.min[1]) * (s.shape.max[2] - s.shape.min[2]), 0.75);
        list.push({ s, v }); tot += v;
      });
      const pts = [], kk = [], keys = [], idx = {};
      list.forEach((it) => {
        const s = it.s, n = Math.max(40, Math.round((N * it.v) / tot));
        const p = G.sampleInside(s.shape.f, s.shape.min, s.shape.max, n, rnd, -1, -0.002, n * 400);
        for (let i = 0; i < p.length; i += 3) {
          let x = p[i]; const y = p[i + 1], z = p[i + 2];
          const ent = typeof s.entity === 'function' ? s.entity(x, y, z) : s.entity;
          let hemi = null;
          if (s.bi) { hemi = rnd() < 0.5 ? 'L' : 'R'; if (hemi === 'R') x = -x; }
          const k = ent + '|' + hemi;
          if (idx[k] === undefined) { idx[k] = keys.length; keys.push(makeUD({ layer: s.layer, hemi, side: hemi, entity: ent })); }
          pts.push(x, y, z); kk.push(idx[k]);
        }
      });
      const n = kk.length, order = new Uint32Array(n);
      for (let i = 0; i < n; i++) order[i] = i;
      for (let i = n - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = order[i]; order[i] = order[j]; order[j] = t; }
      const pos = new Float32Array(n * 3), key = new Uint16Array(n);
      for (let i = 0; i < n; i++) { const o = order[i]; pos[i * 3] = pts[o * 3]; pos[i * 3 + 1] = pts[o * 3 + 1]; pos[i * 3 + 2] = pts[o * 3 + 2]; key[i] = kk[o]; }
      makePointSet('rest', pos, key, keys, 0.009, { visual: n, real: 700 });
    })();
    // --- axones largos: líneas tenues sobre las fibras de los tractos
    (function () {
      const seg = [];
      tractLines.forEach((t) => t.lines.forEach((ln, li) => { if (li % 2) return; for (let i = 0; i < ln.length - 1; i++) seg.push(ln[i][0], ln[i][1], ln[i][2], ln[i + 1][0], ln[i + 1][1], ln[i + 1][2]); }));
      const lg = new THREE.BufferGeometry();
      lg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(seg), 3));
      longLines = new THREE.LineSegments(lg, new THREE.LineBasicMaterial({ color: 0x9aa8ff, transparent: true, opacity: 0.03, blending: THREE.AdditiveBlending, depthWrite: false }));
      longLines.visible = false; longLines.frustumCulled = false;
      scene.add(longLines);
    })();
    tractPulses = makePulses(900, 0.015, 0.85);
    modPulses = makePulses(520, 0.024, 1.0);
  }
  function makePulses(count, size, opacity) {
    const geo = new THREE.BufferGeometry();
    const pos = new Float32Array(count * 3), col = new Float32Array(count * 3), seed = new Float32Array(count);
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('aColor', new THREE.BufferAttribute(col, 3));
    geo.setAttribute('aSeed', new THREE.BufferAttribute(seed, 1));
    const obj = new THREE.Points(geo, pointMaterial(size, opacity, false));
    obj.frustumCulled = false; obj.renderOrder = 6; obj.visible = false;
    scene.add(obj);
    return { obj, count, pos, col, line: new Array(count).fill(null), t: new Float32Array(count), sp: new Float32Array(count), lines: [], rnd: G.rng(count) };
  }
  function setPulseLines(ps, lines) {   // lines: [{ pts, color:[r,g,b] }]
    ps.lines = lines;
    for (let i = 0; i < ps.count; i++) { ps.line[i] = null; ps.t[i] = ps.rnd(); }
    if (!lines.length) { ps.pos.fill(0); ps.col.fill(0); ps.obj.geometry.attributes.position.needsUpdate = true; ps.obj.geometry.attributes.aColor.needsUpdate = true; }
  }
  function stepPulses(ps, dt) {
    if (!ps.obj.visible || !ps.lines.length) return;
    const P = ps.pos, C = ps.col; let colDirty = false;
    for (let i = 0; i < ps.count; i++) {
      let ln = ps.line[i];
      if (!ln || ps.t[i] >= 1) {
        ln = ps.line[i] = ps.lines[Math.floor(ps.rnd() * ps.lines.length)];
        ps.t[i] = ln === ps.line[i] && ps.t[i] < 1 ? ps.t[i] : 0;
        ps.sp[i] = (0.16 + ps.rnd() * 0.3) * (ps.rnd() < 0.5 ? 1 : 1.3);
        C[i * 3] = ln.color[0]; C[i * 3 + 1] = ln.color[1]; C[i * 3 + 2] = ln.color[2]; colDirty = true;
      }
      ps.t[i] += ps.sp[i] * dt;
      const pts = ln.pts, u = Math.min(ps.t[i], 0.9999) * (pts.length - 1), k = Math.floor(u), f = u - k, a = pts[k], b = pts[k + 1];
      P[i * 3] = a[0] + (b[0] - a[0]) * f; P[i * 3 + 1] = a[1] + (b[1] - a[1]) * f; P[i * 3 + 2] = a[2] + (b[2] - a[2]) * f;
    }
    ps.obj.geometry.attributes.position.needsUpdate = true;
    if (colDirty) ps.obj.geometry.attributes.aColor.needsUpdate = true;
  }

  function finalize() {
    // direcciones de la vista explosionada: los lóbulos se separan desde el centro
    const acc = {};
    meshes.forEach((m) => {
      const ud = m.userData; if (ud.layer !== 'cortex') return;
      const k = ud.tree[1] + ud.side, a = acc[k] || (acc[k] = { v: new THREE.Vector3(), n: 0 });
      a.v.addScaledVector(ud.center, ud.count); a.n += ud.count;
    });
    const C = new THREE.Vector3(CENTER[0], CENTER[1], CENTER[2]);
    meshes.forEach((m) => {
      const ud = m.userData, e = ud.explode;
      if (ud.layer === 'cortex') {
        const a = acc[ud.tree[1] + ud.side];
        e.copy(a.v).multiplyScalar(1 / a.n).sub(C).normalize().multiplyScalar(0.42);
        e.x += ud.side === 'L' ? 0.22 : -0.22;
        e.addScaledVector(new THREE.Vector3().copy(ud.center).sub(C).normalize(), 0.06);
      } else if (ud.layer === 'cerebellum') e.set(ud.side === 'L' ? 0.12 : ud.side === 'R' ? -0.12 : 0, -0.34, -0.3);
      else if (ud.layer === 'brainstem') e.set(0, -0.42, 0.02).addScaledVector(new THREE.Vector3(0, ud.center.y + 0.4, 0), 0.5);
      else if (ud.layer === 'deep' || ud.layer === 'insula' || ud.layer === 'ventricles') {
        e.copy(ud.center).sub(C); const l = e.length() || 1; e.multiplyScalar(0.2 / Math.max(l, 0.12));
        e.x += ud.side === 'L' ? 0.07 : ud.side === 'R' ? -0.07 : 0;
      }
    });
  }

  /* ---------------------------------------------------------------- mapas por vértice */
  // La irrigación y la citoarquitectura no siguen los límites de las parcelas: se pintan por vértice (atributos aAlt*).
  const ALT = { vascular: { ids: A.VASC, root: 'vascular' }, cyto: { ids: A.CYTO, root: 'julich' } };
  function altOf() { const a = ALT[state.mode]; return a && a.ids.length > 1 ? a : null; }
  function altRange(alt, id) {   // intervalo de índices del mapa que corresponde a una entidad (un área o un grupo)
    if (!alt || !id) return null;
    const e = ENT[id];
    if (alt === ALT.cyto) return e && e.cr ? e.cr : e && e.ci !== undefined ? [e.ci, e.ci] : null;
    const i = alt.ids.indexOf(id);
    return i >= 0 ? [i, i] : null;
  }
  function altIndex(alt, parcel, layer, side, ax, y, z) {
    if (alt === ALT.cyto) return A.cyto(parcel, side, ax, y, z);
    return layer === 'insula' ? 1 : A.cortex.vascular(ax, y, z);
  }
  const setV2 = (v, r) => { if (r) v.set(r[0], r[1]); else v.set(-1, -1); };

  /* ---------------------------------------------------------------- rutas de zoom y selección */
  function computePath(ud) {
    const mode = state.mode;
    if (ud.parcel) {
      const p = A.parcelInfo(ud.parcel, ud.side);
      if (mode === 'areas') return [p.area];
      if (mode === 'brodmann') return [p.ba];
      if (mode === 'networks') return [p.network];
      return [p.area, p.lobe];
    }
    if (mode === 'vascular' && ud.layer !== 'arteries') { const v = ENT[ud.entity].vasc; if (v) return [v]; }
    const path = [ud.entity]; let e = ENT[ud.entity];
    while (e && e.pickParent) { path.push(e.pickParent); e = ENT[e.pickParent]; }
    return path;
  }
  function ancestors(id) {
    const out = []; let e = ENT[id];
    if (!e) return out;
    if (e.cat === 'area') { if (state.mode !== 'areas') out.push(e.lobe); return out; }
    while (e && e.pickParent) { out.push(e.pickParent); e = ENT[e.pickParent]; }
    return out;
  }
  function resolve(path, sel) {
    const top = path[path.length - 1];
    if (!sel) return top;
    const i = path.indexOf(sel);
    if (i >= 0) return path[Math.max(i - 1, 0)];
    const anc = ancestors(sel);
    for (let k = 0; k < anc.length; k++) { const j = path.indexOf(anc[k]); if (j >= 0) return path[Math.max(j - 1, 0)]; }
    return top;
  }
  function isSel(ud, sel) {
    if (ud.path.indexOf(sel) >= 0 || ud.tree.indexOf(sel) >= 0) return true;
    if (selExtra.size) for (let i = 0; i < ud.tree.length; i++) if (selExtra.has(ud.tree[i])) return true;
    return false;
  }
  function layerVis(ud) {
    const ly = state.layers[ud.layer];
    let on = ly && ly.on;
    if (ud.alsoTracts && state.mode === 'tracts' && state.layers.tracts.on) on = true;
    if (!on) return false;
    if (ud.hemi && !state.hemi[ud.hemi]) return false;
    const mf = MODES[state.mode].filter;
    if (mf && ud.layer === 'deep' && !ud.tree.some((id) => mf.has(id))) return false;
    return true;
  }

  function refresh() {
    const sel = state.selected, hov = state.hovered, mode = state.mode;
    const alt = altOf(), altSel = altRange(alt, sel), altHov = altRange(alt, hov);
    const neuronsMode = mode === 'neurons';
    // primera pasada: qué mallas pertenecen a la selección y si toda ella es interna (ínsula, núcleos, ventrículos)
    let anySel = false, inner = true;
    for (const m of meshes) {
      const ud = m.userData;
      let s = false;
      if (sel) {
        s = alt && ud.parcel ? !!altSel || sel === alt.root || sel === 'cortex' : isSel(ud, sel);
        if (s && layerVis(ud)) { anySel = true; if (ud.layer !== 'insula' && ud.layer !== 'deep' && ud.layer !== 'ventricles') inner = false; }
      }
      ud.sel = s;
    }
    anySelG = anySel;
    const xray = anySel && inner;
    for (const m of meshes) {
      const ud = m.userData, u = m.material.uniforms;
      let vis = layerVis(ud);
      const perVertex = !!alt && !!ud.parcel;
      const selected = ud.sel;
      if (vis && state.isolate && anySel && !selected) vis = false;
      m.visible = vis;
      const disp = resolve(ud.path, sel);
      ud.disp = disp;
      ud.pickable = vis;
      if (neuronsMode && (ud.layer === 'cortex' || ud.layer === 'cerebellum' || ud.layer === 'brainstem') && (!ud.hemi || state.hemi[ud.hemi])) ud.pickable = true;
      if (!vis) { ud.ghost = false; continue; }
      const ly = state.layers[ud.layer] || { t: 0 };
      const t = ly.t || 0;
      let opacity = Math.max(0.035, 1 - t), glass = G.smoothstep(0.35, 0.8, t);
      let emph = 0, dim = 0;
      if (anySel) {
        if (selected) {
          if (disp === sel || ud.path[0] === sel || ud.entity === sel) emph = 1;
          if (glass > 0.3 || opacity < 0.9) { opacity = Math.max(opacity, 0.94); glass = 0; }
        } else {
          dim = 1;
          if (xray && ud.layer === 'cortex' && glass < 0.9) { opacity = 0.16; glass = 1; }
          else if (FADE[ud.layer] && glass < 0.5) opacity = Math.min(opacity, 0.2);   // lo no seleccionado se atenúa para no tapar la selección
        }
      }
      ud.ghost = glass > 0.5;
      if (ud.ghost && (ud.layer === 'cortex' || ud.layer === 'insula')) ud.pickable = false;
      u.uColor.value.set(ENT[disp] ? ENT[disp].color : '#888888');
      u.uOpacity.value = opacity; u.uGlass.value = glass; u.uEmph.value = emph; u.uDim.value = dim;
      u.uHover.value = hov && !perVertex && (disp === hov || isSel(ud, hov)) ? 1 : 0;
      u.uAltMix.value = perVertex ? 1 : 0; setV2(u.uAltSel.value, perVertex && altSel); setV2(u.uAltHover.value, perVertex && altHov);
      u.uVColMix.value = ud.layer === 'tracts' && state.tractColor === 'dti' ? 1 : 0;
      const transparent = opacity < 0.995 || glass > 0.001;
      if (m.material.transparent !== transparent) { m.material.transparent = transparent; m.material.depthWrite = !transparent; m.material.needsUpdate = true; }
      m.renderOrder = transparent ? 2 : 0;
    }
    updatePoints();
    updatePulseLines();
    labelsDirty = true;
    sliceDirty = true;
    emit('refresh');
  }
  function refreshHover() {
    const hov = state.hovered, alt = altOf(), ah = altRange(alt, hov);
    for (const m of meshes) {
      if (!m.visible) continue;
      const ud = m.userData, u = m.material.uniforms, pv = !!alt && !!ud.parcel;
      u.uHover.value = hov && !pv && (ud.disp === hov || isSel(ud, hov)) ? 1 : 0;
      setV2(u.uAltHover.value, pv && ah);
    }
  }

  function updatePoints() {
    const on = state.layers.neurons && state.layers.neurons.on;
    const sel = state.selected, real = state.neuronDist === 'real';
    for (const ps of pointSets) {
      ps.obj.visible = !!on;
      if (!on) continue;
      ps.obj.geometry.setDrawRange(0, real ? ps.counts.real : ps.counts.visual);
      const table = ps.keys.map((ud) => {
        ud.path = computePath(ud);
        const disp = resolve(ud.path, sel), c = lin(ENT[disp] ? ENT[disp].color : '#888888');
        let f = 1;
        if (sel && sel !== 'neurons' && !isSel(ud, sel)) f = 0.07;
        if (ud.hemi && !state.hemi[ud.hemi]) f = 0;
        return [c[0] * f, c[1] * f, c[2] * f];
      });
      const col = ps.obj.geometry.attributes.aColor, arr = col.array, key = ps.key;
      for (let i = 0; i < ps.n; i++) { const c = table[key[i]]; arr[i * 3] = c[0]; arr[i * 3 + 1] = c[1]; arr[i * 3 + 2] = c[2]; }
      col.needsUpdate = true;
    }
    if (localLines) {
      localLines.visible = !!on && state.hemi.L && state.hemi.R;
      localLines.geometry.setDrawRange(0, real ? localLines.userData.real : localLines.userData.all);
      longLines.visible = !!on;
    }
  }
  function updatePulseLines() {
    if (!tractPulses) return;
    const sel = state.selected;
    const tl = [], white = lin('#dfe6ff');
    const showT = state.layers.tracts.on || state.layers.neurons.on;
    if (showT) tractLines.forEach((t) => {
      const ud = t.mesh.userData;
      if (ud.hemi && !state.hemi[ud.hemi]) return;
      if (state.layers.tracts.on && sel && !ud.sel) return;
      const c = state.layers.tracts.on ? lin(ENT[ud.entity].color).map((v) => v * 0.6 + 0.4) : white;
      t.lines.forEach((pts) => tl.push({ pts, color: c }));
    });
    tractPulses.obj.visible = showT && tl.length > 0;
    setPulseLines(tractPulses, tl);
    const ml = [];
    if (state.layers.neuromod.on) modLines.forEach((t) => {
      const ud = t.mesh.userData;
      if (ud.hemi && !state.hemi[ud.hemi]) return;
      if (sel && !ud.sel) return;
      const c = lin(ENT[ud.entity].color);
      t.lines.forEach((pts) => ml.push({ pts, color: c }));
    });
    modPulses.obj.visible = ml.length > 0;
    setPulseLines(modPulses, ml);
  }

  /* ---------------------------------------------------------------- atributos de los mapas por vértice */
  const altBuilt = {}, ZERO = { x: 0, y: 0, z: 0 };
  const cytoAnchors = { L: [], R: [] };     // punto de etiqueta de cada área de Julich-Brain en cada hemisferio
  function buildAlt(mode) {
    const alt = ALT[mode];
    if (!alt || altBuilt[mode] || alt.ids.length < 2) return;
    altBuilt[mode] = true;
    const cols = alt.ids.map((id) => lin(ENT[id].color)), cyto = alt === ALT.cyto, nIds = alt.ids.length;
    const acc = { L: new Float64Array(nIds * 4), R: new Float64Array(nIds * 4) };
    const share = {};                          // vértices de cada área de Julich-Brain que caen en cada parcela del modelo
    const parcelMeshes = meshes.filter((m) => m.userData.parcel);
    parcelMeshes.forEach((m) => {
      const ud = m.userData, P = m.geometry.attributes.position.array, n = P.length / 3;
      const c = new Float32Array(n * 3), ids = new Float32Array(n), sg = ud.side === 'R' ? -1 : 1, ce = ud.center, a = acc[ud.side === 'R' ? 'R' : 'L'];
      for (let i = 0; i < n; i++) {
        const x = P[i * 3] + ce.x, y = P[i * 3 + 1] + ce.y, z = P[i * 3 + 2] + ce.z;
        const t = altIndex(alt, ud.parcel, ud.layer, ud.side, sg * x, y, z), k = cols[t];
        ids[i] = t; c[i * 3] = k[0]; c[i * 3 + 1] = k[1]; c[i * 3 + 2] = k[2];
        if (cyto) { a[t * 4] += x; a[t * 4 + 1] += y; a[t * 4 + 2] += z; a[t * 4 + 3]++; }
      }
      if (cyto) { const cnt = new Uint32Array(nIds); for (let i = 0; i < n; i++) cnt[ids[i]]++; for (let t = 0; t < nIds; t++) if (cnt[t]) { const key = t + '|' + ud.parcel; share[key] = (share[key] || 0) + cnt[t]; } }
      (ud.alt = ud.alt || {})[mode] = { c: new THREE.BufferAttribute(c, 3), id: new THREE.BufferAttribute(ids, 1) };
    });
    if (!cyto) return;
    // ancla de etiqueta: el vértice del territorio más próximo a su centro de gravedad
    const best = { L: new Float64Array(nIds).fill(1e9), R: new Float64Array(nIds).fill(1e9) };
    ['L', 'R'].forEach((s) => { for (let t = 0; t < nIds; t++) { const a = acc[s], w = a[t * 4 + 3]; if (w) { a[t * 4] /= w; a[t * 4 + 1] /= w; a[t * 4 + 2] /= w; } } cytoAnchors[s] = new Array(nIds).fill(null); });
    parcelMeshes.forEach((m) => {
      const ud = m.userData, s = ud.side === 'R' ? 'R' : 'L', a = acc[s], P = m.geometry.attributes.position.array, N = m.geometry.attributes.normal.array;
      const ids = ud.alt.cyto.id.array, ce = ud.center, n = ids.length;
      for (let i = 0; i < n; i += 3) {
        const t = ids[i]; if (t >= nIds - 1) continue;
        const x = P[i * 3] + ce.x, y = P[i * 3 + 1] + ce.y, z = P[i * 3 + 2] + ce.z;
        const d = (x - a[t * 4]) * (x - a[t * 4]) + (y - a[t * 4 + 1]) * (y - a[t * 4 + 1]) + (z - a[t * 4 + 2]) * (z - a[t * 4 + 2]);
        if (d < best[s][t]) {
          best[s][t] = d;
          const nv = new THREE.Vector3(N[i * 3], N[i * 3 + 1], N[i * 3 + 2]).normalize();
          cytoAnchors[s][t] = { position: ZERO, userData: { anchor: new THREE.Vector3(x, y, z).addScaledVector(nv, 0.016), normal: nv, side: s, disp: alt.ids[t], count: a[t * 4 + 3] } };
        }
      }
    });
    // referencias cruzadas con el mapa de áreas funcionales del modelo
    const tot = {}, byJ = {};
    Object.keys(share).forEach((key) => { const [t, pid] = key.split('|'); tot[t] = (tot[t] || 0) + share[key]; const ar = A.parcelInfo(pid, 'L').area; (byJ[t] = byJ[t] || {})[ar] = (byJ[t][ar] || 0) + share[key]; });
    A.jbModel = {}; A.jbOfArea = {}; A.jbCount = {};
    Object.keys(byJ).forEach((t) => {
      const id = alt.ids[+t], list = Object.keys(byJ[t]).map((ar) => [ar, byJ[t][ar] / tot[t]]).sort((p, q) => q[1] - p[1]);
      A.jbCount[id] = tot[t];
      if (+t >= nIds - 1) return;
      A.jbModel[id] = list.filter((l, i) => i === 0 || l[1] >= 0.2).map((l) => l[0]);
      list.forEach((l, i) => { if (i === 0 || l[1] >= 0.3) (A.jbOfArea[l[0]] = A.jbOfArea[l[0]] || []).push([id, byJ[t][l[0]]]); });
    });
    Object.keys(A.jbOfArea).forEach((ar) => { A.jbOfArea[ar] = A.jbOfArea[ar].sort((p, q) => q[1] - p[1]).map((l) => l[0]); });
  }
  function useAlt(mode) {
    buildAlt(mode);
    meshes.forEach((m) => { const a = m.userData.alt && m.userData.alt[mode]; if (a) { m.geometry.setAttribute('aAltColor', a.c); m.geometry.setAttribute('aAltId', a.id); } });
  }

  /* ---------------------------------------------------------------- corte anatómico */
  let capMesh = null, capTex = null, capCanvas = null, capIds = null, capKeys = [], capRes = 0, sliceDirty = false, sliceTimer = 0;
  const CAP = { x: { u: 'z', v: 'y' }, y: { u: 'x', v: 'z' }, z: { u: 'x', v: 'y' } };
  const RANGE = { x: [-0.76, 0.76], y: [-0.9, 0.74], z: [-0.96, 0.96] };
  App.clipRange = (axis) => RANGE[axis];
  function slicePoint(x, y, z) {   // → { parcel, side, entity, layer } | 'wm' | null
    const ax = Math.abs(x);
    for (let i = 0; i < sliceShapes.length; i++) {
      const s = sliceShapes[i], px = s.bi ? ax : x;
      if (px < s.min[0] || px > s.max[0] || y < s.min[1] || y > s.max[1] || z < s.min[2] || z > s.max[2]) continue;
      const d = s.f(px, y, z);
      if (d >= 0) continue;
      if (s.layer === 'cerebellum' && d < -0.045) return 'wm';
      const ent = typeof s.entity === 'function' ? s.entity(px, y, z) : s.entity;
      const side = s.bi ? (x >= 0 ? 'L' : 'R') : null;
      return s.parcel ? { parcel: ent, side, layer: s.layer } : { entity: ent, side, layer: s.layer };
    }
    if (ax < 0.012) return null;
    const side = x >= 0 ? 'L' : 'R', d = hemiRaw[side](ax, y, z);
    if (d >= 0) return null;
    if (d > -0.034) { const pid = A.cortex.classify(ax, y, z); if (pid) return { parcel: pid, side, layer: 'cortex' }; }
    return 'wm';
  }
  function buildSlice(res) {
    const c = state.clip, axis = c.axis, m = CAP[axis], ru = RANGE[m.u], rv = RANGE[m.v];
    const W = res, H = Math.round((res * (rv[1] - rv[0])) / (ru[1] - ru[0]));
    if (!capCanvas) capCanvas = document.createElement('canvas');
    capCanvas.width = W; capCanvas.height = H;
    const ctx = capCanvas.getContext('2d'), img = ctx.createImageData(W, H), D = img.data;
    capIds = new Uint16Array(W * H); capKeys = []; capRes = W;
    const cache = new Map(), sel = state.selected, p = { x: 0, y: 0, z: 0 };
    p[axis] = c.pos;
    const alt = altOf(), altSel = altRange(alt, sel);
    for (let j = 0; j < H; j++) {
      p[m.v] = rv[1] - ((j + 0.5) / H) * (rv[1] - rv[0]);
      for (let i = 0; i < W; i++) {
        p[m.u] = ru[0] + ((i + 0.5) / W) * (ru[1] - ru[0]);
        const r = slicePoint(p.x, p.y, p.z), o = (j * W + i) * 4;
        if (!r) continue;
        if (r === 'wm') { D[o] = 226; D[o + 1] = 221; D[o + 2] = 212; D[o + 3] = 255; continue; }
        const pv = alt && r.parcel, ai = pv ? altIndex(alt, r.parcel, r.layer, r.side, Math.abs(p.x), p.y, p.z) : -1;
        const k = pv ? 'alt|' + ai + '|' + r.side : (r.parcel || r.entity) + '|' + r.side;
        let e = cache.get(k);
        if (!e) {
          const ud = makeUD(r); ud.path = computePath(ud);
          let disp = resolve(ud.path, sel);
          if (pv) { disp = alt.ids[ai]; ud.altId = disp; }
          const col = new THREE.Color(ENT[disp] ? ENT[disp].color : '#888888');
          let f = r.layer === 'ventricles' ? 0.28 : 0.86;
          const off = pv ? altSel && (ai < altSel[0] || ai > altSel[1]) : sel && !isSel(ud, sel);
          if (off) { const g = (col.r + col.g + col.b) / 3; col.setRGB(g * 0.5 + 0.12, g * 0.5 + 0.12, g * 0.5 + 0.14); }
          const s = new THREE.Color().copy(col).convertLinearToSRGB();
          capKeys.push(ud);
          e = { rgb: [Math.round(s.r * 255 * f), Math.round(s.g * 255 * f), Math.round(s.b * 255 * f)], id: capKeys.length };
          cache.set(k, e);
        }
        D[o] = e.rgb[0]; D[o + 1] = e.rgb[1]; D[o + 2] = e.rgb[2]; D[o + 3] = 255; capIds[j * W + i] = e.id;
      }
    }
    ctx.putImageData(img, 0, 0);
    const mkTex = () => { const t = new THREE.CanvasTexture(capCanvas); t.colorSpace = THREE.SRGBColorSpace; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; t.userData = { w: W, h: H }; return t; };
    if (capMesh && (capTex.userData.w !== W || capTex.userData.h !== H)) { capTex.dispose(); capTex = mkTex(); capMesh.material.map = capTex; capMesh.material.needsUpdate = true; }
    if (!capMesh) {
      capTex = mkTex();
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(12), 3));
      g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([0, 0, 1, 0, 1, 1, 0, 1]), 2));
      g.setIndex([0, 1, 2, 0, 2, 3]);
      capMesh = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: capTex, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide }));
      capMesh.frustumCulled = false; capMesh.renderOrder = 1;
      scene.add(capMesh);
    }
    capTex.needsUpdate = true;
    const P = capMesh.geometry.attributes.position.array, q = { x: 0, y: 0, z: 0 };
    const off = (c.flip ? -1 : 1) * 0.0015;
    [[ru[0], rv[0]], [ru[1], rv[0]], [ru[1], rv[1]], [ru[0], rv[1]]].forEach((uv, i) => {
      q[axis] = c.pos + off; q[m.u] = uv[0]; q[m.v] = uv[1];
      P[i * 3] = q.x; P[i * 3 + 1] = q.y; P[i * 3 + 2] = q.z;
    });
    capMesh.geometry.attributes.position.needsUpdate = true;
    capMesh.geometry.computeBoundingSphere();
  }
  function applyClip(quick) {
    const c = state.clip, s = c.flip ? -1 : 1;
    const n = c.axis === 'x' ? [1, 0, 0] : c.axis === 'y' ? [0, 1, 0] : [0, 0, 1];
    shared.uClip.value.set(n[0] * s, n[1] * s, n[2] * s, c.pos * s);
    shared.uClipOn.value = c.on ? 1 : 0;
    if (capMesh) capMesh.visible = c.on && state.explode < 0.01;
    if (!c.on) return;
    buildSlice(quick ? 150 : 320);
    capMesh.visible = state.explode < 0.01;
    clearTimeout(sliceTimer);
    if (quick) sliceTimer = setTimeout(() => { if (state.clip.on) buildSlice(320); }, 180);
    labelsDirty = true;
  }
  function clipped(p) { const c = shared.uClip.value; return shared.uClipOn.value > 0.5 && p.x * c.x + p.y * c.y + p.z * c.z > c.w; }

  /* ---------------------------------------------------------------- selección por puntero */
  const ndc = { x: 0, y: 0 };
  function pick(cx, cy) {
    const r = renderer.domElement.getBoundingClientRect();
    ndc.x = ((cx - r.left) / r.width) * 2 - 1; ndc.y = -((cy - r.top) / r.height) * 2 + 1;
    raycaster.setFromCamera(ndc, camera);
    let capHit = null;
    if (capMesh && capMesh.visible) {
      const h = raycaster.intersectObject(capMesh, false)[0];
      if (h && h.uv) {
        const W = capRes, H = capCanvas.height, i = Math.min(W - 1, Math.floor(h.uv.x * W)), j = Math.min(H - 1, Math.floor((1 - h.uv.y) * H));
        const id = capIds[j * W + i];
        if (id) { const ud = capKeys[id - 1]; capHit = { id: ud.altId || resolve(ud.path, state.selected), side: ud.side, dist: h.distance, point: h.point, ud }; }
      }
    }
    const solid = [], soft = [];
    for (const m of meshes) { const ud = m.userData; if (!ud.pickable) continue; (ud.ghost ? soft : solid).push(m); }
    raycaster.firstHitOnly = !state.clip.on;   // con el corte activo hay que saltar los impactos de la parte retirada
    const first = (list) => {
      const hits = raycaster.intersectObjects(list, false);
      for (let i = 0; i < hits.length; i++) if (!clipped(hits[i].point)) return hits[i];
      return null;
    };
    let h = first(solid);
    if (capHit && (!h || capHit.dist < h.distance + 0.004)) return capHit;
    if (!h) h = first(soft);
    if (!h) return null;
    const ud = h.object.userData;
    let id = resolve(ud.path, state.selected);
    const alt = altOf();
    if (alt && ud.parcel && h.face) {
      const at = h.object.geometry.attributes.aAltId;
      if (at) id = alt.ids[Math.round(at.getX(h.face.a))];
    }
    return { id, side: ud.side, point: h.point, ud };
  }

  /* ---------------------------------------------------------------- cámara */
  let tween = null, started = false;
  const v1 = () => new THREE.Vector3();
  function flyTo(target, dir, dist, ms) {
    const fromDir = v1().copy(camera.position).sub(controls.target);
    const fromDist = fromDir.length();
    fromDir.normalize();
    tween = { t0: performance.now(), ms: ms || 900, fromT: controls.target.clone(), toT: target.clone(), fromDir, toDir: dir.clone().normalize(), fromDist, toDist: dist };
  }
  function stepTween(now) {
    if (!tween) return;
    let k = Math.min(1, (now - tween.t0) / tween.ms);
    k = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
    const q = new THREE.Quaternion().setFromUnitVectors(tween.fromDir, tween.toDir);
    const qk = new THREE.Quaternion().slerp(q, k);
    const dir = tween.fromDir.clone().applyQuaternion(qk);
    const dist = tween.fromDist + (tween.toDist - tween.fromDist) * k;
    controls.target.lerpVectors(tween.fromT, tween.toT, k);
    camera.position.copy(controls.target).addScaledVector(dir, dist);
    if (k >= 1) tween = null;
  }
  const HOME = { dir: [0.82, 0.26, 0.5] };
  function homeDist() {
    const fov = (camera.fov * Math.PI) / 180, half = Math.min(fov / 2, Math.atan(Math.tan(fov / 2) * camera.aspect));
    return G.clamp((1.0 / Math.sin(half)) * 1.1, 3.2, 11);
  }
  App.resetView = function () { flyTo(new THREE.Vector3(CENTER[0], CENTER[1] - 0.06, CENTER[2]), new THREE.Vector3().fromArray(HOME.dir), homeDist(), 900); };
  const PRESETS = { left: [1, 0.06, 0], right: [-1, 0.06, 0], top: [0, 1, -0.002], bottom: [0, -1, 0.002], front: [0, 0.08, 1], back: [0, 0.08, -1] };
  App.viewPreset = function (name) {
    const d = PRESETS[name]; if (!d) return;
    flyTo(new THREE.Vector3(CENTER[0], CENTER[1] - 0.06, CENTER[2]), new THREE.Vector3().fromArray(d), homeDist(), 900);
  };
  function fitDistance(radius, min) {
    const fov = (camera.fov * Math.PI) / 180, aspect = camera.aspect;
    const half = Math.min(fov / 2, Math.atan(Math.tan(fov / 2) * aspect));
    return G.clamp((radius / Math.sin(half)) * 1.45 + 0.35, min || 0.9, Math.max(homeDist(), 4));
  }
  function setAutoHemi(hide) {
    if (autoHemi && autoHemi === hide) return false;
    let ch = false;
    if (autoHemi) { state.hemi[autoHemi] = true; autoHemi = null; ch = true; }
    if (hide && state.hemi[hide] && state.hemi[hide === 'L' ? 'R' : 'L']) { state.hemi[hide] = false; autoHemi = hide; ch = true; }
    return ch;
  }
  function focusCyto(alt, ar) {   // territorio de un área (o de un lóbulo entero) de Julich-Brain
    let side = state.activeSide || (camera.position.x > 0 ? 'L' : 'R');
    if (!state.hemi[side]) side = side === 'L' ? 'R' : 'L';
    const pts = [];
    for (let t = ar[0]; t <= ar[1]; t++) {
      const an = cytoAnchors[side][t];
      if (an) pts.push([an.userData.anchor, an.userData.count]);
      else if (ar[0] === ar[1]) { const sd = A.cytoSeed(t, side); if (sd) pts.push([new THREE.Vector3(sd[0], sd[1], sd[2]), 1]); }
    }
    if (!pts.length || ar[1] - ar[0] > 60) return null;
    const c = v1(); let w = 0;
    pts.forEach((q) => { c.addScaledVector(q[0], q[1]); w += q[1]; });
    c.multiplyScalar(1 / w);
    let rad = 0.19;
    pts.forEach((q) => { rad = Math.max(rad, q[0].distanceTo(c) + 0.06); });
    return { c, rad, side };
  }
  function focus(id) {
    let list = meshes.filter((m) => m.visible && m.userData.sel);
    const alt = altOf(), ar = altRange(alt, id);
    const fc = ar && alt === ALT.cyto ? focusCyto(alt, ar) : null;
    if (ar && !fc) list = [];
    if (!list.length) { if (setAutoHemi(null)) { refresh(); emit('state'); } if (ar && alt === ALT.cyto) App.resetView(); return; }
    const cortical = !!fc || list.every((m) => m.userData.parcel && m.userData.layer === 'cortex');
    let side = null;
    if (cortical && !fc) {
      const hasL = list.some((m) => m.userData.side === 'L'), hasR = list.some((m) => m.userData.side === 'R');
      if (hasL && hasR) side = state.activeSide || (camera.position.x > 0 ? 'L' : 'R');
      else side = hasL ? 'L' : 'R';
      const only = list.filter((m) => m.userData.side === side);
      if (only.length) list = only;
    }
    const c = v1(); let w = 0, rad = 0;
    if (fc) { c.copy(fc.c); rad = fc.rad; side = fc.side; }
    else {
      list.forEach((m) => { c.addScaledVector(m.position, m.userData.count); w += m.userData.count; });
      c.multiplyScalar(1 / w);
      list.forEach((m) => { rad = Math.max(rad, m.position.distanceTo(c) + m.userData.radius); });
    }
    let dir = v1().copy(camera.position).sub(controls.target).normalize();
    let hide = null;
    if (cortical) {
      const medialish = Math.abs(c.x) < 0.115;
      if (medialish && state.explode < 0.05) {
        dir.set(side === 'L' ? -1 : 1, 0.12, 0.04);
        hide = side === 'L' ? 'R' : 'L';
      } else {
        dir.set(c.x - CENTER[0], c.y - CENTER[1], c.z - CENTER[2]).normalize();
        dir.y = G.clamp(dir.y, -0.75, 0.8); dir.normalize();
      }
    }
    if (setAutoHemi(hide)) { refresh(); emit('state'); if (hide) emit('toast', 'Vista medial: se oculta el hemisferio ' + (hide === 'L' ? 'izquierdo' : 'derecho')); }
    flyTo(c, dir, fitDistance(Math.max(rad, 0.08), cortical ? 1.7 : 0.95), 950);
  }
  App.focus = function () { if (state.selected) focus(state.selected); };

  /* ---------------------------------------------------------------- etiquetas */
  let labelsDirty = true, labelGroups = [];
  const labelEls = new Map();
  function rebuildLabels() {
    labelsDirty = false;
    const groups = new Map(), sel = state.selected, alt = altOf();
    if (state.labels) for (const m of meshes) {
      if (!m.visible) continue;
      const ud = m.userData;
      if (ud.ghost && (ud.layer === 'cortex' || ud.layer === 'insula')) continue;
      if (ud.layer === 'neuromod') continue;
      if (alt && ud.parcel) continue;
      if (anySelG && !ud.sel) continue;
      let g = groups.get(ud.disp);
      if (!g) groups.set(ud.disp, (g = { id: ud.disp, cands: [], weight: 0 }));
      g.cands.push(m); g.weight += ud.count;
    }
    const cytoLabels = state.labels && alt === ALT.cyto && state.layers.cortex.on && state.layers.cortex.t < 0.5 && state.explode < 0.01;
    if (cytoLabels) {   // una etiqueta por área, en el centro de su territorio
      const ar = altRange(alt, sel);
      ['L', 'R'].forEach((s) => { if (state.hemi[s]) cytoAnchors[s].forEach((an, t) => {
        if (!an || (ar && (t < ar[0] || t > ar[1]))) return;
        const id = alt.ids[t];
        let g = groups.get(id);
        if (!g) groups.set(id, (g = { id, cands: [], weight: 0 }));
        g.cands.push(an); g.weight += an.userData.count;
      }); });
    }
    occluders = meshes.filter((m) => m.visible && !m.userData.ghost && m.userData.layer !== 'tracts' && m.userData.layer !== 'neuromod');
    labelGroups = Array.from(groups.values());
    labelGroups.forEach((g) => { g.cands.sort((a, b) => b.userData.count - a.userData.count); g.cands = g.cands.slice(0, 8); g.pri = (g.id === sel ? 1e9 : 0) + g.weight; });
    labelGroups.sort((a, b) => b.pri - a.pri);
    labelGroups = labelGroups.slice(0, cytoLabels ? 150 : 70);
    const keep = new Set(labelGroups.map((g) => g.id));
    labelEls.forEach((el, id) => { if (!keep.has(id)) { el.remove(); labelEls.delete(id); } });
    labelGroups.forEach((g) => {
      if (labelEls.has(g.id)) return;
      const el = document.createElement('button');
      el.className = 'lbl'; el.type = 'button';
      el.innerHTML = '<i></i><span></span>';
      el.querySelector('span').textContent = A.label(g.id);
      el.querySelector('i').style.background = ENT[g.id] ? ENT[g.id].color : '#fff';
      el.addEventListener('click', (ev) => { ev.stopPropagation(); App.select(g.id, { side: el._side }); });
      el.addEventListener('pointerenter', () => App.hover(g.id));
      el.addEventListener('pointerleave', () => App.hover(null));
      el.style.display = 'none';
      labelLayer.appendChild(el); labelEls.set(g.id, el);
    });
  }
  const lv = { a: null, b: null, c: null };
  let occluders = [], occRay = null, occCursor = 0;
  const occQueue = [];
  function occlusionPass() {   // ¿hay otra estructura opaca delante del ancla de la etiqueta?
    const n = occQueue.length; if (!n) return;
    const cam = camera.position, a = lv.a, d = lv.b;
    // primero las anclas que aún no se han comprobado (su etiqueta espera oculta), después el resto por turnos
    const batch = [], budget = Math.min(BVH ? 28 : 3, n);
    occRay.firstHitOnly = !state.clip.on;
    for (let i = 0; i < n && batch.length < budget; i++) if (occQueue[i].userData.occ === undefined) batch.push(occQueue[i]);
    while (batch.length < budget) batch.push(occQueue[occCursor++ % n]);
    for (let k = 0; k < batch.length; k++) {
      const m = batch[k], ud = m.userData;
      a.copy(ud.anchor).add(m.position);
      d.copy(a).sub(cam); const dist = d.length(); d.multiplyScalar(1 / dist);
      occRay.set(cam, d); occRay.far = dist - 0.012;
      const hits = occRay.intersectObjects(occluders, false);
      let occ = false;
      for (let i = 0; i < hits.length; i++) { if (clipped(hits[i].point)) continue; occ = hits[i].object.userData.disp !== ud.disp; break; }
      ud.occ = occ;
    }
  }
  function updateLabels() {
    if (labelsDirty) rebuildLabels();
    occQueue.length = 0;
    if (!labelGroups.length) return;
    const w = container.clientWidth, h = container.clientHeight, placed = [], cam = camera.position;
    const a = lv.a || (lv.a = v1()), to = lv.b || (lv.b = v1()), bv = lv.c || (lv.c = v1());
    for (const g of labelGroups) {
      const el = labelEls.get(g.id);
      let best = null, bs = -1e9;
      for (const m of g.cands) {
        const ud = m.userData;
        a.copy(ud.anchor).add(m.position);
        if (clipped(a)) continue;
        let score = -a.distanceTo(cam);
        if (ud.normal) { to.copy(cam).sub(a).normalize(); const f = to.dot(ud.normal); if (f < 0.2) continue; score += f * 1.5; }
        occQueue.push(m);
        if (ud.occ !== false) continue;
        if (score > bs) { bs = score; best = m; bv.copy(a); }
      }
      let show = !!best;
      let sx = 0, sy = 0;
      if (show) {
        bv.project(camera);
        if (bv.z > 1 || Math.abs(bv.x) > 0.98 || Math.abs(bv.y) > 0.98) show = false;
        sx = (bv.x * 0.5 + 0.5) * w; sy = (-bv.y * 0.5 + 0.5) * h;
      }
      if (show) {
        const tw = el._w || (el._w = el.offsetWidth || 80), x0 = sx - tw / 2 - 4, x1 = sx + tw / 2 + 4, y0 = sy - 30, y1 = sy + 2;
        for (let i = 0; i < placed.length; i++) { const p = placed[i]; if (x0 < p[1] && x1 > p[0] && y0 < p[3] && y1 > p[2]) { show = false; break; } }
        if (show) placed.push([x0, x1, y0, y1]);
      }
      if (show) {
        el.style.display = '';
        el.style.transform = 'translate(' + sx.toFixed(1) + 'px,' + sy.toFixed(1) + 'px)';
        el._side = best.userData.side;
        el.classList.toggle('sel', g.id === state.selected);
        if (!el._w) el._w = el.offsetWidth;
      } else if (el.style.display !== 'none') el.style.display = 'none';
    }
    occlusionPass();
  }

  /* ---------------------------------------------------------------- API pública */
  App.setMode = function (mode, opts) {
    if (!MODES[mode]) return;
    opts = opts || {};
    state.mode = mode;
    const def = MODES[mode].layers;
    state.layers = {};
    Object.keys(def).forEach((k) => { state.layers[k] = { on: def[k].on, t: def[k].t }; });
    if (ALT[mode]) useAlt(mode);
    meshes.forEach((m) => { m.userData.path = computePath(m.userData); });
    if (!opts.keepSel) { state.selected = null; selExtra = new Set(); state.isolate = false; if (setAutoHemi(null)) emit('state'); }
    refresh();
    emit('mode', mode);
    if (!opts.keepSel) emit('select', null);
  };
  function canShow(id) {
    const surface = MODES[state.mode].surface;   // en las vistas de superficie, lo interno se enseña en su propia vista
    for (const m of meshes) {
      const ud = m.userData;
      if (surface && (ud.layer === 'deep' || ud.layer === 'ventricles')) continue;
      if ((layerVis(ud) || (state.mode === 'neurons' && ud.pickable)) && isSelPath(ud, id)) return true;
    }
    return false;
  }
  function isSelPath(ud, id) { return ud.path.indexOf(id) >= 0 || ud.tree.indexOf(id) >= 0; }
  App.select = function (id, opts) {
    opts = opts || {};
    if (!id) return App.clearSelection();
    if (!ENT[id]) return;
    const e = ENT[id];
    if (e.cat === 'special') { if (state.mode !== A.modeOf(id)) App.setMode(A.modeOf(id)); state.selected = id; selExtra = new Set(); refresh(); emit('select', id); return; }
    const vascTerr = A.VASC.indexOf(id) >= 0;
    if (e.cat === 'cyto' && state.mode !== 'cyto') App.setMode('cyto', { keepSel: true });
    const pathKind = e.cat === 'ba' || e.cat === 'network' || e.cat === 'lobe' || e.cat === 'area';
    let ok;
    if (e.cat === 'cyto') ok = true;
    else if (vascTerr || e.cat === 'vascular') ok = state.mode === 'vascular';
    else if (e.cat === 'neuromod') ok = state.mode === 'neuromod';
    else if (pathKind) ok = meshes.some((m) => m.userData.parcel && m.userData.path.indexOf(id) >= 0) && (state.layers.cortex.on && state.layers.cortex.t < 0.5 || state.mode === 'neurons');
    else ok = canShow(id);
    if (!ok) App.setMode(A.modeOf(id), { keepSel: true });
    state.selected = id;
    if (opts.side) state.activeSide = opts.side;
    selExtra = new Set();
    if (e.cat === 'neuromod') { const s = A.neuromod.find((n) => n.entity === id); if (s) { s.nuclei.forEach((n) => selExtra.add(n)); s.targets.forEach((n) => selExtra.add(n)); } }
    refresh();
    if (opts.fly !== false) focus(id);
    emit('select', id);
  };
  App.clearSelection = function () {
    if (!state.selected && !state.isolate) return;
    state.selected = null; selExtra = new Set(); state.isolate = false;
    if (setAutoHemi(null)) emit('state');
    refresh();
    emit('select', null);
  };
  App.hover = function (id) { if (state.hovered === id) return; state.hovered = id; refreshHover(); };
  App.setLayer = function (name, o) {
    const ly = state.layers[name]; if (!ly) return;
    if (o.on !== undefined) ly.on = !!o.on;
    if (o.t !== undefined) ly.t = o.t;
    refresh(); emit('state');
  };
  App.setLayers = function (map) {
    Object.keys(map).forEach((name) => { const ly = state.layers[name], o = map[name]; if (!ly) return; if (o.on !== undefined) ly.on = !!o.on; if (o.t !== undefined) ly.t = o.t; });
    refresh(); emit('state');
  };
  App.axes = function () { const e = camera.matrixWorldInverse.elements; return { x: [e[0], e[1], e[2]], y: [e[4], e[5], e[6]], z: [e[8], e[9], e[10]] }; };
  App.setHemi = function (side, on) {
    autoHemi = null;
    state.hemi[side] = !!on;
    if (!state.hemi.L && !state.hemi.R) state.hemi[side === 'L' ? 'R' : 'L'] = true;
    refresh(); emit('state');
  };
  App.setExplode = function (v) {
    state.explode = v;
    meshes.forEach((m) => { m.position.copy(m.userData.center).addScaledVector(m.userData.explode, v); });
    if (capMesh) capMesh.visible = state.clip.on && v < 0.01;
    labelsDirty = true;
  };
  App.setClip = function (o, quick) { Object.assign(state.clip, o); applyClip(quick); emit('state'); };
  App.setLabels = function (on) { state.labels = !!on; labelsDirty = true; emit('state'); };
  App.setAutoRotate = function (on) { state.autoRotate = !!on; controls.autoRotate = !!on; emit('state'); };
  App.setIsolate = function (on) { state.isolate = !!on; refresh(); emit('state'); };
  App.setNeuronDist = function (d) { state.neuronDist = d; updatePoints(); emit('state'); };
  App.setTractColor = function (c) { state.tractColor = c; refresh(); emit('state'); };
  App.legend = function () {
    const order = Object.keys(ENT), seen = new Set(), alt = altOf();
    if (alt === ALT.cyto) {   // lóbulos; el del área seleccionada se despliega con sus áreas
      const se = ENT[state.selected], grp = se && se.cat === 'cyto' ? (se.children ? se.id : se.parent) : null, out = [];
      ENT.julich.children.forEach((g) => {
        const kids = ENT[g].children || [];
        out.push({ id: g, name: A.label(g) + (kids.length ? ' · ' + kids.length : ''), color: ENT[g].color });
        if (g === grp) kids.forEach((id) => out.push({ id, name: ENT[id].name, color: ENT[id].color, sub: true }));
      });
      return out;
    }
    if (state.mode === 'vascular') A.VASC.forEach((id) => seen.add(id));
    if (state.mode === 'neuromod') A.neuromod.forEach((s) => seen.add(s.entity));
    const surface = MODES[state.mode].surface && state.layers.cortex.on && state.layers.cortex.t < 0.5;
    const src = state.mode === 'neurons' ? meshes.filter((m) => m.userData.pickable) : meshes.filter((m) => m.visible && !(m.userData.ghost && (m.userData.layer === 'cortex' || m.userData.layer === 'insula')) && !(surface && (m.userData.layer === 'deep' || m.userData.layer === 'ventricles')));
    src.forEach((m) => { if (!(alt && m.userData.parcel)) seen.add(resolve(m.userData.path, state.selected)); });
    return Array.from(seen).sort((a, b) => order.indexOf(a) - order.indexOf(b)).map((id) => ({ id, name: A.label(id), color: ENT[id] ? ENT[id].color : '#888' }));
  };
  App.screenshot = function () { renderer.render(scene, camera); return renderer.domElement.toDataURL('image/png'); };
  let interceptor = null;
  App.setPickInterceptor = function (fn) { interceptor = fn; };
  App.pickAt = pick;
  App.stats = function () {
    let tris = 0; meshes.forEach((m) => { tris += m.geometry.index.count / 3; });
    return { meshes: meshes.length, triangles: tris, points: pointSets.reduce((a, p) => a + p.n, 0) };
  };
  App.debug = { meshes, MODES, cam: () => ({ pos: camera.position.toArray().map((v) => +v.toFixed(3)), target: controls.target.toArray().map((v) => +v.toFixed(3)), dist: +camera.position.distanceTo(controls.target).toFixed(3), tween: !!tween }) };

  /* ---------------------------------------------------------------- arranque */
  // cede el hilo para pintar el progreso; el temporizador evita que la carga se detenga si la pestaña está en segundo plano
  const nextFrame = () => new Promise((r) => { let done = false; const go = () => { if (!done) { done = true; setTimeout(r, 0); } }; requestAnimationFrame(go); setTimeout(go, 90); });
  App.init = async function (o) {
    THREE = o.THREE; container = o.container; labelLayer = o.labelLayer;
    BVH = o.BVH && o.BVH.MeshBVH && o.BVH.acceleratedRaycast ? o.BVH : null;
    const progress = o.onProgress || function () {};
    shared.uClip.value = new THREE.Vector4(1, 0, 0, 0);
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: 'high-performance' });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setClearColor(0x070a12, 1);
    container.appendChild(renderer.domElement);
    scene = new THREE.Scene();
    camera = new THREE.PerspectiveCamera(32, 1, 0.05, 60);
    const hd = new THREE.Vector3().fromArray(HOME.dir).normalize();
    camera.position.set(CENTER[0], CENTER[1] - 0.06, CENTER[2]).addScaledVector(hd, 3.9);
    controls = new o.OrbitControls(camera, renderer.domElement);
    controls.target.set(CENTER[0], CENTER[1] - 0.06, CENTER[2]);
    controls.enableDamping = true; controls.dampingFactor = 0.09; controls.minDistance = 0.3; controls.maxDistance = 12;
    controls.rotateSpeed = 0.85; controls.zoomSpeed = 0.9; controls.autoRotateSpeed = 0.9; controls.screenSpacePanning = true;
    if ('zoomToCursor' in controls) controls.zoomToCursor = true;
    raycaster = new THREE.Raycaster();
    occRay = new THREE.Raycaster();

    const resize = () => {
      const w = container.clientWidth || 1, h = container.clientHeight || 1;
      renderer.setSize(w, h, false);
      renderer.domElement.style.width = w + 'px'; renderer.domElement.style.height = h + 'px';
      camera.aspect = w / h; camera.updateProjectionMatrix();
      const pix = (h * renderer.getPixelRatio()) / (2 * Math.tan((camera.fov * Math.PI) / 360));
      pointSets.forEach((p) => { p.obj.material.uniforms.uPix.value = pix; });
      [tractPulses, modPulses].forEach((p) => { if (p) p.obj.material.uniforms.uPix.value = pix; });
      labelsDirty = true;
      if (started) renderer.render(scene, camera);   // setSize borra el lienzo: se repinta sin esperar al siguiente fotograma
    };
    window.addEventListener('resize', resize);
    if (window.ResizeObserver) new ResizeObserver(resize).observe(container);

    const T0 = performance.now(); let tPrev = T0, tName = 'inicio'; App.timings = {};
    const step = async (p, msg) => { const n = performance.now(); App.timings[tName] = Math.round(n - tPrev); progress(p, msg); await nextFrame(); tPrev = performance.now(); tName = msg; };
    await step(0.04, 'Modelando el hemisferio derecho…');
    buildHemisphere('R', 1337);
    await step(0.28, 'Modelando el hemisferio izquierdo…');
    buildHemisphere('L', 4242);
    await step(0.52, 'Esculpiendo tronco, cerebelo y núcleos profundos…');
    buildStructures();
    await step(0.68, 'Trazando nervios y arterias…');
    buildTubes();
    await step(0.73, 'Tejiendo la sustancia blanca…');
    buildFiberSet(A.tracts, 'tracts', 0.0036, tractLines, true);
    await step(0.81, 'Conectando los sistemas neuromoduladores…');
    buildFiberSet(A.neuromod, 'neuromod', 0.003, modLines, false);
    await step(0.86, 'Sembrando neuronas…');
    buildNeurons();
    await step(0.93, 'Situando las áreas de Julich-Brain…');
    buildAlt('cyto');
    await step(0.97, 'Preparando la escena…');
    finalize();
    resize();
    camera.position.copy(controls.target).addScaledVector(hd, homeDist());
    App.setMode('lobes');

    /* --- eventos de puntero --- */
    const dom = renderer.domElement;
    let down = null, moved = false, ptr = null, ptrDirty = false, dragging = false;
    dom.addEventListener('pointerdown', (e) => { down = { x: e.clientX, y: e.clientY, t: performance.now() }; moved = false; dragging = true; tween = null; });
    dom.addEventListener('pointermove', (e) => {
      ptr = { x: e.clientX, y: e.clientY }; ptrDirty = true;
      if (down && Math.abs(e.clientX - down.x) + Math.abs(e.clientY - down.y) > 5) moved = true;
    });
    window.addEventListener('pointerup', (e) => {
      dragging = false;
      if (!down) return;
      const wasClick = !moved && e.target === dom;
      down = null;
      if (!wasClick || e.button !== 0) return;
      const h = pick(e.clientX, e.clientY);
      if (interceptor) { interceptor(h ? h.id : null, h); return; }
      if (h) App.select(h.id, { side: h.side }); else App.clearSelection();
    });
    dom.addEventListener('dblclick', (e) => { const h = pick(e.clientX, e.clientY); if (!h) App.resetView(); });
    dom.addEventListener('pointerleave', () => { ptr = null; if (state.hovered) { state.hovered = null; refreshHover(); emit('hover', null); } });
    dom.addEventListener('wheel', () => { tween = null; }, { passive: true });

    /* --- bucle --- */
    let last = performance.now(), frame = 0;
    const tick = (now) => {
      const dt = Math.min(0.05, (now - last) / 1000); last = now; frame++;
      shared.uTime.value = now / 1000;
      stepTween(now);
      controls.update();
      if (ptrDirty && ptr && !dragging && frame % 2 === 0) {
        ptrDirty = false;
        const h = pick(ptr.x, ptr.y), id = h ? h.id : null;
        dom.style.cursor = id ? 'pointer' : 'grab';
        if (id !== state.hovered) { state.hovered = id; refreshHover(); }
        emit('hover', id, ptr);
      }
      stepPulses(tractPulses, dt);
      stepPulses(modPulses, dt);
      updateLabels();
      renderer.render(scene, camera);
    };
    const loop = (now) => { requestAnimationFrame(loop); tick(now); };
    App.debug.frame = () => { tick(performance.now()); renderer.getContext().finish(); };   // un fotograma síncrono (pruebas)
    requestAnimationFrame(loop);
    started = true;
    App.timings[tName] = Math.round(performance.now() - tPrev); App.timings.total = Math.round(performance.now() - T0);
    App.timings.bvh = BVH ? Math.round(bvhMs) : -1;
    progress(1, 'Listo');
    emit('ready');
  };
})();
