# Bibliotecas incluidas

Copias locales para que el atlas funcione sin conexión. Descargadas de jsDelivr (paquetes de npm) el 2026-12-08.

| Archivo | Paquete y versión | Origen | Licencia |
|---|---|---|---|
| `three.min.js` | three 0.160.0 | `build/three.min.js` (sin modificar) | MIT, `LICENSE-three.txt` |
| `OrbitControls.js` | three 0.160.0 | `examples/jsm/controls/OrbitControls.js`, adaptado a script clásico (usa el `THREE` global) | MIT, `LICENSE-three.txt` |
| `three-mesh-bvh.umd.js` | three-mesh-bvh 0.7.8 | `build/index.umd.cjs` (sin modificar, solo renombrado) | MIT, `LICENSE-three-mesh-bvh.txt` |

three.js avisa en la consola de que `three.min.js` está obsoleto: es inofensivo; se usa esa compilación porque es la única que el navegador puede cargar desde `file://`.
