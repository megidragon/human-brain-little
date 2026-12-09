/* sdf.js — utilidades geométricas del atlas
   Ruido, campos de distancia con signo (SDF), mallado por "surface nets",
   muestreo de puntos en volúmenes y construcción de tubos para fibras. */
(function () {
  'use strict';
  const G = (window.BrainGeo = {});

  /* ---------- números aleatorios y ruido ---------- */
  G.rng = function (seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  };

  G.makeNoise = function (seed) {
    const perm = new Uint8Array(256);
    for (let i = 0; i < 256; i++) perm[i] = i;
    const r = G.rng(seed);
    for (let i = 255; i > 0; i--) {
      const j = Math.floor(r() * (i + 1));
      const t = perm[i]; perm[i] = perm[j]; perm[j] = t;
    }
    const p = new Uint8Array(512);
    for (let i = 0; i < 512; i++) p[i] = perm[i & 255];
    const fade = (t) => t * t * t * (t * (t * 6 - 15) + 10);
    const lerp = (t, a, b) => a + t * (b - a);
    const grad = (h, x, y, z) => {
      const hh = h & 15;
      const u = hh < 8 ? x : y;
      const v = hh < 4 ? y : hh === 12 || hh === 14 ? x : z;
      return ((hh & 1) ? -u : u) + ((hh & 2) ? -v : v);
    };
    return function (x, y, z) {
      let X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z);
      x -= X; y -= Y; z -= Z; X &= 255; Y &= 255; Z &= 255;
      const u = fade(x), v = fade(y), w = fade(z);
      const A = p[X] + Y, AA = p[A] + Z, AB = p[A + 1] + Z;
      const B = p[X + 1] + Y, BA = p[B] + Z, BB = p[B + 1] + Z;
      return lerp(w,
        lerp(v, lerp(u, grad(p[AA], x, y, z), grad(p[BA], x - 1, y, z)),
                lerp(u, grad(p[AB], x, y - 1, z), grad(p[BB], x - 1, y - 1, z))),
        lerp(v, lerp(u, grad(p[AA + 1], x, y, z - 1), grad(p[BA + 1], x - 1, y, z - 1)),
                lerp(u, grad(p[AB + 1], x, y - 1, z - 1), grad(p[BB + 1], x - 1, y - 1, z - 1))));
    };
  };

  /* ---------- operadores ---------- */
  const smin = (G.smin = function (a, b, k) {
    const h = Math.max(k - Math.abs(a - b), 0) / k;
    return Math.min(a, b) - h * h * k * 0.25;
  });
  G.smax = (a, b, k) => -smin(-a, -b, k);
  G.clamp = (x, a, b) => (x < a ? a : x > b ? b : x);
  G.smoothstep = function (e0, e1, x) {
    const t = Math.min(1, Math.max(0, (x - e0) / (e1 - e0)));
    return t * t * (3 - 2 * t);
  };

  function rotMat(deg) {
    const rx = (deg[0] * Math.PI) / 180, ry = (deg[1] * Math.PI) / 180, rz = (deg[2] * Math.PI) / 180;
    const cx = Math.cos(rx), sx = Math.sin(rx), cy = Math.cos(ry), sy = Math.sin(ry), cz = Math.cos(rz), sz = Math.sin(rz);
    // R = Rz · Ry · Rx (fila mayor)
    return [
      cz * cy, cz * sy * sx - sz * cx, cz * sy * cx + sz * sx,
      sz * cy, sz * sy * sx + cz * cx, sz * sy * cx - cz * sx,
      -sy, cy * sx, cy * cx,
    ];
  }

  /* ---------- primitivas: devuelven { f(x,y,z), min, max } ---------- */
  G.ell = function (c, r, rot) {
    const cx = c[0], cy = c[1], cz = c[2];
    const ax = 1 / (r[0] * r[0]), ay = 1 / (r[1] * r[1]), az = 1 / (r[2] * r[2]);
    const minr = Math.min(r[0], r[1], r[2]);
    const m = rot ? rotMat(rot) : null;
    const R = rot ? Math.max(r[0], r[1], r[2]) : 0;
    const f = function (x, y, z) {
      x -= cx; y -= cy; z -= cz;
      if (m) {
        const X = m[0] * x + m[3] * y + m[6] * z;
        const Y = m[1] * x + m[4] * y + m[7] * z;
        const Z = m[2] * x + m[5] * y + m[8] * z;
        x = X; y = Y; z = Z;
      }
      const k0 = Math.sqrt(x * x * ax + y * y * ay + z * z * az);
      if (k0 < 1e-6) return -minr;
      const k1 = Math.sqrt(x * x * ax * ax + y * y * ay * ay + z * z * az * az);
      return (k0 * (k0 - 1)) / k1;
    };
    const e = rot ? [R, R, R] : r;
    return { f, min: [cx - e[0], cy - e[1], cz - e[2]], max: [cx + e[0], cy + e[1], cz + e[2]], c: c.slice(), r: r.slice() };
  };

  // Catmull-Rom uniforme para puntos de cualquier dimensión
  G.spline = function (pts, samples) {
    const n = pts.length, dim = pts[0].length, out = [];
    if (n < 3) {
      for (let s = 0; s < samples; s++) {
        const t = s / (samples - 1), q = [];
        for (let d = 0; d < dim; d++) q.push(pts[0][d] + (pts[n - 1][d] - pts[0][d]) * t);
        out.push(q);
      }
      return out;
    }
    for (let s = 0; s < samples; s++) {
      const u = (s / (samples - 1)) * (n - 1);
      let i = Math.min(Math.floor(u), n - 2);
      const t = u - i;
      const p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, n - 1)];
      const q = [];
      for (let d = 0; d < dim; d++) {
        q.push(0.5 * (2 * p1[d] + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t * t * t));
      }
      out.push(q);
    }
    return out;
  };

  // Tubo de radio variable: pts = [[x,y,z,r], ...]
  G.tube = function (pts, samples) {
    const P = samples === 0 ? pts : G.spline(pts, samples || Math.max(8, pts.length * 5));
    const segs = [];
    const min = [1e9, 1e9, 1e9], max = [-1e9, -1e9, -1e9];
    for (let i = 0; i < P.length; i++) {
      const p = P[i];
      for (let d = 0; d < 3; d++) {
        min[d] = Math.min(min[d], p[d] - p[3]);
        max[d] = Math.max(max[d], p[d] + p[3]);
      }
      if (i < P.length - 1) {
        const q = P[i + 1];
        const dx = q[0] - p[0], dy = q[1] - p[1], dz = q[2] - p[2];
        const l2 = dx * dx + dy * dy + dz * dz || 1e-12;
        segs.push([p[0], p[1], p[2], dx, dy, dz, 1 / l2, p[3], q[3] - p[3]]);
      }
    }
    const f = function (x, y, z) {
      let d = 1e9;
      for (let i = 0; i < segs.length; i++) {
        const s = segs[i];
        const px = x - s[0], py = y - s[1], pz = z - s[2];
        let t = (px * s[3] + py * s[4] + pz * s[5]) * s[6];
        t = t < 0 ? 0 : t > 1 ? 1 : t;
        const ex = px - s[3] * t, ey = py - s[4] * t, ez = pz - s[5] * t;
        const dd = Math.sqrt(ex * ex + ey * ey + ez * ez) - (s[7] + s[8] * t);
        if (dd < d) d = dd;
      }
      return d;
    };
    return { f, min, max, path: P };
  };

  G.union = function (shapes, k) {
    const min = [1e9, 1e9, 1e9], max = [-1e9, -1e9, -1e9];
    for (const s of shapes) for (let d = 0; d < 3; d++) { min[d] = Math.min(min[d], s.min[d]); max[d] = Math.max(max[d], s.max[d]); }
    const fs = shapes.map((s) => s.f);
    const f = function (x, y, z) {
      let d = fs[0](x, y, z);
      for (let i = 1; i < fs.length; i++) { const e = fs[i](x, y, z); d = k ? smin(d, e, k) : Math.min(d, e); }
      return d;
    };
    return { f, min, max };
  };

  G.mirror = function (s) {
    return { f: (x, y, z) => s.f(-x, y, z), min: [-s.max[0], s.min[1], s.min[2]], max: [-s.min[0], s.max[1], s.max[2]] };
  };

  // Alarga una forma a lo largo de X (para estructuras de línea media con anchura)
  G.elongX = function (s, w) {
    return {
      f: (x, y, z) => s.f(x > w ? x - w : x < -w ? x + w : 0, y, z),
      min: [s.min[0] - w, s.min[1], s.min[2]], max: [s.max[0] + w, s.max[1], s.max[2]],
    };
  };

  G.custom = function (f, min, max) { return { f, min, max }; };

  /* ---------- mallado: surface nets ---------- */
  const EA = [0, 0, 0, 1, 1, 2, 2, 3, 4, 4, 5, 6];
  const EB = [1, 2, 4, 3, 5, 3, 6, 7, 5, 6, 7, 7];

  function computeNormals(P, I) {
    const N = new Float32Array(P.length);
    for (let t = 0; t < I.length; t += 3) {
      const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
      const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      N[a] += nx; N[a + 1] += ny; N[a + 2] += nz;
      N[b] += nx; N[b + 1] += ny; N[b + 2] += nz;
      N[c] += nx; N[c + 1] += ny; N[c + 2] += nz;
    }
    for (let i = 0; i < N.length; i += 3) {
      const l = Math.sqrt(N[i] * N[i] + N[i + 1] * N[i + 1] + N[i + 2] * N[i + 2]) || 1;
      N[i] /= l; N[i + 1] /= l; N[i + 2] /= l;
    }
    return N;
  }
  G.computeNormals = computeNormals;

  function surfaceNets(g, nx, ny, nz, min, cell) {
    const sy = nx, sz = nx * ny;
    const R = [1, sy, sz];
    const vid = new Int32Array(nx * ny * nz).fill(-1);
    const pos = [], idx = [];
    const c = new Float32Array(8);
    const p3 = [0, 0, 0];
    for (let k = 0; k < nz - 1; k++) {
      for (let j = 0; j < ny - 1; j++) {
        for (let i = 0; i < nx - 1; i++) {
          const o = i + sy * j + sz * k;
          c[0] = g[o]; c[1] = g[o + 1]; c[2] = g[o + sy]; c[3] = g[o + 1 + sy];
          c[4] = g[o + sz]; c[5] = g[o + 1 + sz]; c[6] = g[o + sy + sz]; c[7] = g[o + 1 + sy + sz];
          let mask = 0;
          for (let m = 0; m < 8; m++) if (c[m] < 0) mask |= 1 << m;
          if (mask === 0 || mask === 255) continue;
          let px = 0, py = 0, pz = 0, n = 0;
          for (let e = 0; e < 12; e++) {
            const a = EA[e], b = EB[e], va = c[a], vb = c[b];
            if (va < 0 !== vb < 0) {
              const t = va / (va - vb);
              const ax = a & 1, ay = (a >> 1) & 1, az = (a >> 2) & 1;
              px += ax + ((b & 1) - ax) * t;
              py += ay + (((b >> 1) & 1) - ay) * t;
              pz += az + (((b >> 2) & 1) - az) * t;
              n++;
            }
          }
          vid[o] = pos.length / 3;
          pos.push(min[0] + (i + px / n) * cell, min[1] + (j + py / n) * cell, min[2] + (k + pz / n) * cell);
          p3[0] = i; p3[1] = j; p3[2] = k;
          for (let d = 0; d < 3; d++) {
            const v0 = c[0], v1 = c[1 << d];
            if (v0 < 0 === v1 < 0) continue;
            const u = (d + 1) % 3, v = (d + 2) % 3;
            if (p3[u] === 0 || p3[v] === 0) continue;
            const a = vid[o], b = vid[o - R[u]], cc = vid[o - R[u] - R[v]], dd = vid[o - R[v]];
            if (v0 < 0) idx.push(a, b, cc, a, cc, dd);
            else idx.push(a, cc, b, a, dd, cc);
          }
        }
      }
    }
    const P = new Float32Array(pos), I = new Uint32Array(idx);
    return { positions: P, indices: I, normals: computeNormals(P, I) };
  }

  // Suavizado laplaciano ligero (reduce el escalonado de la rejilla)
  G.smooth = function (mesh, iters, lambda) {
    const P = mesh.positions, I = mesh.indices, nv = P.length / 3;
    const acc = new Float32Array(P.length), cnt = new Uint16Array(nv);
    for (let it = 0; it < iters; it++) {
      acc.fill(0); cnt.fill(0);
      for (let t = 0; t < I.length; t += 3) {
        for (let e = 0; e < 3; e++) {
          const a = I[t + e], b = I[t + ((e + 1) % 3)];
          acc[a * 3] += P[b * 3]; acc[a * 3 + 1] += P[b * 3 + 1]; acc[a * 3 + 2] += P[b * 3 + 2]; cnt[a]++;
          acc[b * 3] += P[a * 3]; acc[b * 3 + 1] += P[a * 3 + 1]; acc[b * 3 + 2] += P[a * 3 + 2]; cnt[b]++;
        }
      }
      for (let v = 0; v < nv; v++) {
        if (!cnt[v]) continue;
        const k = v * 3;
        P[k] += (acc[k] / cnt[v] - P[k]) * lambda;
        P[k + 1] += (acc[k + 1] / cnt[v] - P[k + 1]) * lambda;
        P[k + 2] += (acc[k + 2] / cnt[v] - P[k + 2]) * lambda;
      }
    }
    mesh.normals = computeNormals(P, I);
    return mesh;
  };

  G.mesh = function (shape, cell, opts) {
    opts = opts || {};
    const pad = cell * 2.5;
    const min = [shape.min[0] - pad, shape.min[1] - pad, shape.min[2] - pad];
    const max = [shape.max[0] + pad, shape.max[1] + pad, shape.max[2] + pad];
    if (opts.clipMin) for (let d = 0; d < 3; d++) if (opts.clipMin[d] != null) min[d] = Math.max(min[d], opts.clipMin[d]);
    if (opts.clipMax) for (let d = 0; d < 3; d++) if (opts.clipMax[d] != null) max[d] = Math.min(max[d], opts.clipMax[d]);
    const nx = Math.ceil((max[0] - min[0]) / cell) + 1;
    const ny = Math.ceil((max[1] - min[1]) / cell) + 1;
    const nz = Math.ceil((max[2] - min[2]) / cell) + 1;
    const g = new Float32Array(nx * ny * nz);
    const f = shape.f;
    let o = 0;
    for (let k = 0; k < nz; k++) {
      const z = min[2] + k * cell;
      for (let j = 0; j < ny; j++) {
        const y = min[1] + j * cell;
        for (let i = 0; i < nx; i++) g[o++] = f(min[0] + i * cell, y, z);
      }
    }
    const m = surfaceNets(g, nx, ny, nz, min, cell);
    if (opts.smooth) G.smooth(m, opts.smooth, 0.5);
    return m;
  };

  // Divide una malla en grupos según la clasificación del centro de cada triángulo
  G.split = function (mesh, classify) {
    const P = mesh.positions, N = mesh.normals, I = mesh.indices;
    const groups = new Map();
    for (let t = 0; t < I.length; t += 3) {
      const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3;
      const key = classify((P[a] + P[b] + P[c]) / 3, (P[a + 1] + P[b + 1] + P[c + 1]) / 3, (P[a + 2] + P[b + 2] + P[c + 2]) / 3);
      if (key == null) continue;
      let gr = groups.get(key);
      if (!gr) { gr = { map: new Map(), pos: [], nor: [], idx: [] }; groups.set(key, gr); }
      for (let e = 0; e < 3; e++) {
        const v = I[t + e];
        let nv = gr.map.get(v);
        if (nv === undefined) {
          nv = gr.pos.length / 3; gr.map.set(v, nv);
          gr.pos.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]);
          gr.nor.push(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]);
        }
        gr.idx.push(nv);
      }
    }
    const out = {};
    groups.forEach((gr, key) => {
      out[key] = { positions: new Float32Array(gr.pos), normals: new Float32Array(gr.nor), indices: new Uint32Array(gr.idx) };
    });
    return out;
  };

  /* ---------- muestreo de puntos dentro de un volumen ---------- */
  G.sampleInside = function (f, min, max, n, rnd, lo, hi, maxTries) {
    const out = new Float32Array(n * 3);
    let c = 0, tries = 0;
    const lim = maxTries || n * 600;
    const sx = max[0] - min[0], sy = max[1] - min[1], sz = max[2] - min[2];
    while (c < n && tries < lim) {
      tries++;
      const x = min[0] + rnd() * sx, y = min[1] + rnd() * sy, z = min[2] + rnd() * sz;
      const d = f(x, y, z);
      if (d < hi && d > lo) { out[c * 3] = x; out[c * 3 + 1] = y; out[c * 3 + 2] = z; c++; }
    }
    return c === n ? out : out.slice(0, c * 3);
  };

  /* ---------- tubos para fibras (líneas de corriente) ---------- */
  // buf = { pos:[], nor:[], col:[], idx:[] } ; pts = [[x,y,z], ...]
  G.appendTube = function (buf, pts, radius, sides, colorFn) {
    const n = pts.length;
    if (n < 2) return;
    const base = buf.pos.length / 3;
    let nx = 0, ny = 0, nz = 0;
    for (let i = 0; i < n; i++) {
      const p = pts[i], a = pts[Math.max(i - 1, 0)], b = pts[Math.min(i + 1, n - 1)];
      let tx = b[0] - a[0], ty = b[1] - a[1], tz = b[2] - a[2];
      const tl = Math.sqrt(tx * tx + ty * ty + tz * tz) || 1;
      tx /= tl; ty /= tl; tz /= tl;
      if (i === 0) {
        // normal inicial: cualquier perpendicular
        if (Math.abs(ty) < 0.9) { nx = -tz; ny = 0; nz = tx; } else { nx = 0; ny = tz; nz = -ty; }
      }
      const dp = nx * tx + ny * ty + nz * tz;
      nx -= tx * dp; ny -= ty * dp; nz -= tz * dp;
      const nl = Math.sqrt(nx * nx + ny * ny + nz * nz) || 1;
      nx /= nl; ny /= nl; nz /= nl;
      const bx = ty * nz - tz * ny, by = tz * nx - tx * nz, bz = tx * ny - ty * nx;
      const col = colorFn ? colorFn(tx, ty, tz, i / (n - 1)) : null;
      const r = typeof radius === 'function' ? radius(i / (n - 1)) : radius;
      for (let s = 0; s < sides; s++) {
        const ang = (s / sides) * Math.PI * 2, ca = Math.cos(ang), sa = Math.sin(ang);
        const dx = ca * nx + sa * bx, dy = ca * ny + sa * by, dz = ca * nz + sa * bz;
        buf.pos.push(p[0] + dx * r, p[1] + dy * r, p[2] + dz * r);
        buf.nor.push(dx, dy, dz);
        if (col) buf.col.push(col[0], col[1], col[2]);
      }
    }
    for (let i = 0; i < n - 1; i++) {
      for (let s = 0; s < sides; s++) {
        const a = base + i * sides + s, b = base + i * sides + ((s + 1) % sides);
        const c = a + sides, d = b + sides;
        buf.idx.push(a, b, c, b, d, c);
      }
    }
  };
})();
