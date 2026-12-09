# Atlas Julich-Brain (EBRAINS): citoarquitectura en el espacio MNI

> Última revisión: 2026-12-08. Los nombres, la jerarquía y los centroides de este documento se leyeron ese día de la API pública de *siibra* (EBRAINS) para **Julich-Brain v3.1** en el espacio **MNI ICBM 152 2009c no lineal asimétrico**; los centroides se redondean al milímetro. La descripción del método resume la publicación original (Amunts et al., 2020). Los detalles de versiones y de otras capas del visor se citan de memoria y conviene comprobarlos en la documentación de EBRAINS antes de citarlos formalmente.

Visor: <https://atlases.ebrains.eu/viewer/> · Conjunto de datos: [doi:10.25493/KNSN-XB4](https://doi.org/10.25493/KNSN-XB4)

## 1. Qué es y por qué importa

**Julich-Brain** es el atlas citoarquitectónico probabilístico del cerebro humano desarrollado en el Forschungszentrum Jülich y la Universidad de Düsseldorf (grupos de Katrin Amunts y Karl Zilles). Es el heredero moderno del mapa de Brodmann (véase [`01-anatomia/03-areas-de-brodmann.md`](../01-anatomia/03-areas-de-brodmann.md)), con tres diferencias de fondo:

| | Brodmann (1909) | Julich-Brain |
|---|---|---|
| Cerebros | Uno, descrito cualitativamente | Diez por área, de una colección de 23 cerebros *post mortem* |
| Límites | Trazados a ojo sobre dibujos | Detectados con un criterio estadístico sobre perfiles de densidad celular |
| Resultado | Un esquema 2D sin coordenadas | Mapas 3D **probabilísticos** en espacios estándar (MNI, BigBrain) |
| Variabilidad entre personas | No se representa | Es el propio contenido del mapa: probabilidad de encontrar el área en cada vóxel |
| Cobertura | Solo corteza | Corteza y núcleos subcorticales (amígdala, hipocampo, tálamo, prosencéfalo basal, cerebelo…) |

### Cómo se delimita un área

1. El cerebro se incluye en parafina y se corta en secciones de 20 µm; una de cada cierto número se tiñe para cuerpos celulares y se digitaliza.
2. En la corteza se miden **perfiles de índice de nivel de gris** (GLI, una estimación de la fracción de volumen ocupada por cuerpos celulares) que cruzan perpendicularmente las seis capas.
3. Una ventana deslizante compara la forma de los perfiles vecinos; donde la distancia entre ellos (de Mahalanobis) alcanza un máximo estadísticamente significativo y reproducible en secciones consecutivas, se marca un **límite citoarquitectónico**.
4. El área delimitada en cada uno de los diez cerebros se reconstruye en 3D y se registra de forma no lineal en un cerebro de referencia.
5. Superponiendo los diez se obtiene el **mapa probabilístico**: cada vóxel guarda en cuántos cerebros (0–100 %) cae dentro del área. De todos los mapas se deriva además un **mapa de máxima probabilidad** (MPM), que asigna cada vóxel al área más probable y ofrece una parcelación «dura» sin solapamientos.

La corteza que todavía no tiene mapa se agrupa en **GapMaps** («mapas de huecos»), de modo que el atlas siempre cubre toda la superficie; cada versión nueva convierte parte de esos huecos en áreas publicadas.

## 2. Contenido de la versión 3.1

La jerarquía consultada tiene **771 nodos** (grupos anatómicos y regiones, contando los dos hemisferios). De ellos, **207 regiones por hemisferio** tienen mapa propio:

| Grupo | Regiones con mapa | Ejemplos |
|---|---|---|
| Lóbulo frontal | 47 | 44, 45, 4a, 4p, 6d1–3, 6mp, 6ma, 8d1–2, 8v1–2, Fp1–2, Fo1–7, IFS1–4, IFJ1–2, Op5–10 |
| Lóbulo parietal | 31 | 1, 2, 3a, 3b, 5L, 5M, 5Ci, 7A, 7P, 7PC, 7M, PF, PFm, PGa, PGp, hIP1–8, Op1–4, hPO1 |
| Lóbulo temporal | 21 | Te 1.0–1.2, Te 2.1–2.2, Te 3, STS1–2, FG1–5, Ph1–3, TPJ |
| Lóbulo occipital | 10 | hOc1 (V1), hOc2 (V2), hOc3d, hOc3v, hOc4d, hOc4v, hOc4la, hOc4lp, hOc5, hOc6 |
| Lóbulo límbico | 19 | Cíngulo anterior (25, 33, p24ab, p24c, p32, s24, s32), EC, corteza olfatoria y piriforme, formación hipocampal (CA1–3, DG, subículo, HATA) |
| Ínsula | 16 | Ig1–3 (granular), Id1–10 (disgranular), Ia1–3 (agranular) |
| Núcleos cerebrales | 15 | Amígdala (LB, CM, SF…), estriado ventral (AcbM, AcbL), pálido ventral, prosencéfalo basal (Ch 1–3, Ch 4, BST) |
| Tálamo | 32 | Grupos anterior, medial, ventral, posterior (pulvinar), intralaminar, geniculados, reticular, zona incerta |
| Subtálamo | 1 | Núcleo subtalámico (STN) |
| Tegmento mesencefálico | 4 | Sustancia negra (SNC, SNR), núcleo rojo (NRp, NRm) |
| Cerebelo | 4 | Núcleos dentado (dorsal y ventral), interpuesto y fastigio |
| GapMaps | 7 | Frontal-I.1, Frontal-I.2, Frontal-II, Frontal-to-Temporal-I y -II, Frontal-to-Occipital, Temporal-to-Parietal |
| **Total** | **207** | 121 áreas corticales + 16 de la ínsula + 63 subcorticales (incluida la formación hipocampal) + 7 GapMaps |

Varias áreas llevan además subdivisiones sin mapa independiente (por ejemplo, las partes de la corteza piriforme o del complejo subicular); aparecen como «subdivisiones» en las fichas del modelo 3D.

### Jerarquía

```
telencéfalo
├── corteza cerebral
│   ├── lóbulo frontal ── giros frontales superior, medio e inferior · giro precentral · corteza orbitofrontal · polo frontal · opérculo frontal · surcos
│   ├── lóbulo parietal ── giro poscentral · lóbulo parietal superior e inferior · surco intraparietal · opérculo parietal · surco parietooccipital
│   ├── lóbulo temporal ── giro de Heschl · giro temporal superior · surco temporal superior · giro fusiforme · giro parahipocampal · surcos colateral y occipitotemporal
│   ├── lóbulo occipital ── corteza occipital (estriada y extraestriada dorsal, ventral y lateral)
│   ├── lóbulo límbico ── giro cingulado anterior · corteza entorrinal · corteza olfatoria y piriforme · formación hipocampal
│   └── ínsula ── granular · disgranular · agranular
└── núcleos cerebrales ── amígdala · ganglios basales (estriado y pálido ventrales) · prosencéfalo basal
diencéfalo ── tálamo dorsal (grupos anterior, medial, ventral, posterior, intralaminar, geniculados) · tálamo ventral (reticular, zona incerta) · subtálamo
mesencéfalo ── tegmento (sustancia negra, núcleo rojo)
metencéfalo ── cerebelo (núcleos cerebelosos)
```

## 3. Cómo leer los códigos de las áreas

| Código | Significado | Equivalencia aproximada |
|---|---|---|
| **4a, 4p** | Corteza motora primaria, parte anterior y posterior | Área 4 de Brodmann (M1) |
| **3a, 3b, 1, 2** | Corteza somatosensorial primaria, de la profundidad del surco central hacia atrás | Áreas 3, 1 y 2 (S1) |
| **6d, 6v, 6r** / **6mp, 6ma** | Premotora dorsal, ventral y rostral / SMA y pre-SMA | Área 6 |
| **8d, 8v** | Área 8 dorsal y ventral | Área 8 (región de los campos oculares frontales) |
| **44, 45** | *Pars opercularis* y *pars triangularis* del giro frontal inferior | Región de Broca |
| **Fp1, Fp2** | Polo frontal lateral y medial | Área 10 |
| **Fo1–Fo7** | Corteza orbitofrontal (*frontal orbital*) | Áreas 11, 13 y 47 |
| **SFG, MFG, SFS, IFS, IFJ** | Giros frontales superior y medio, surcos frontales superior e inferior, unión frontal inferior | Corteza prefrontal dorsolateral (9, 46) |
| **Op1–Op4** | Opérculo parietal | Corteza somatosensorial secundaria (SII) |
| **Op5–Op10** | Opérculo frontal | — |
| **5L, 5M, 5Ci** / **7A, 7P, 7PC, 7M** | Lóbulo parietal superior | Áreas 5 y 7 |
| **PF, PFt, PFop, PFm, PFcm** / **PGa, PGp** | Lóbulo parietal inferior: giro supramarginal / giro angular (nomenclatura de von Economo) | Áreas 40 y 39 |
| **hIP1–hIP8** | Surco intraparietal humano (*human intraparietal*) | — |
| **hOc1–hOc6** | Corteza occipital humana (*human occipital*): hOc1 = V1, hOc2 = V2, hOc3 = V3, hOc4v ≈ V4, hOc5 ≈ V5/MT+ | Áreas 17, 18 y 19 |
| **FG1–FG5** | Giro fusiforme | Área 37 |
| **Te 1.0, 1.1, 1.2** / **Te 2.1, 2.2** / **Te 3** | Corteza auditiva primaria (giro de Heschl) / secundaria / de asociación | Áreas 41, 42 y 22 |
| **STS1, STS2 · TPJ** | Surco temporal superior · unión temporoparietal | — |
| **Ig, Id, Ia** | Ínsula granular, disgranular y agranular (gradiente de posterior a anterior) | — |
| **p24, s24, p32, s32, 25, 33** | Cíngulo anterior: **p** = pregenual, **s** = subgenual | Áreas 24, 32, 25 y 33 |
| **EC** | Corteza entorrinal | Área 28 |
| **CA1–CA3, DG, Subc, HATA** | Subcampos del hipocampo, giro dentado, complejo subicular, área de transición hipocampo-amígdala | — |
| **LB, CM, SF** | Grupos laterobasal, centromedial y superficial de la amígdala | — |
| **Ch 1–3, Ch 4** | Grupos colinérgicos del prosencéfalo basal; Ch 4 = núcleo basal de Meynert | — |
| **AV, MD, VLA, VPL, PUm, CGL…** | Núcleos del tálamo (anteroventral, mediodorsal, ventral lateral anterior, ventral posterolateral, pulvinar medial, cuerpo geniculado lateral…) | — |

## 4. Espacios de referencia y acceso

- **Espacios**: los mapas se ofrecen en MNI ICBM 152 2009c no lineal asimétrico (el usado aquí), MNI Colin 27, la superficie *fsaverage* y **BigBrain** (el volumen histológico de 20 µm de un solo cerebro; véase [`03-conectomica/04-atlas-celulares-y-moleculares.md`](../03-conectomica/04-atlas-celulares-y-moleculares.md)).
- **Visor** (*siibra-explorer*): <https://atlases.ebrains.eu/viewer/>. Permite escoger espacio y parcelación, seleccionar una región, ver su mapa probabilístico y consultar datos asociados (densidades de receptores y de células, conectividad, etc.). El atlas humano multinivel de EBRAINS incluye, además de Julich-Brain, mapas de haces de fibras y atlas funcionales.
- **Acceso por programa**: la biblioteca [siibra-python](https://siibra-python.readthedocs.io) y la API REST `https://siibra-api-stable.apps.hbp.eu/v3_0`. Para este proyecto se leyó, de cada región, el campo `hasAnnotation.bestViewPoint` (centroide del mapa en el espacio pedido) y el color con que la muestra el visor. No se descargaron los volúmenes NIfTI.

```python
# Esquema orientativo con siibra-python (comprobar los nombres exactos en su documentación)
import siibra
region = siibra.get_region("julich 3.1", "Area 44 (IFG) left")
mapa = siibra.get_map(parcellation="julich 3.1", space="mni152", maptype="statistical")
```

## 5. Regiones y centroides (MNI152, mm)

Convención MNI: **x** negativa = hemisferio izquierdo, **y** positiva = anterior, **z** positiva = superior; el origen está cerca de la comisura anterior. El centroide resume la posición de un mapa probabilístico: no indica su tamaño ni su forma.

### 5.1 Lóbulo frontal (47)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **Fo4** | Area Fo4 (OFC) | corteza orbitofrontal lateral | -29, 53, -15 | 32, 55, -15 |
| **Fo5** | Area Fo5 (OFC) | corteza orbitofrontal lateral | -39, 58, -11 | 40, 57, -11 |
| **Fo6** | Area Fo6 (OFC) | corteza orbitofrontal lateral | -45, 43, -15 | 47, 42, -14 |
| **Fo7** | Area Fo7 (OFC) | corteza orbitofrontal lateral | -36, 38, -14 | 35, 39, -14 |
| **Fo1** | Area Fo1 (OFC) | corteza orbitofrontal medial | -8, 42, -26 | 6, 43, -26 |
| **Fo2** | Area Fo2 (OFC) | corteza orbitofrontal medial | -9, 21, -22 | 7, 21, -22 |
| **Fo3** | Area Fo3 (OFC) | corteza orbitofrontal medial | -23, 33, -21 | 22, 35, -20 |
| **44** | Area 44 (IFG) | giro frontal inferior | -53, 16, 12 | 54, 16, 11 |
| **45** | Area 45 (IFG) | giro frontal inferior | -53, 30, 12 | 52, 31, 11 |
| **8v1** | Area 8v1 (MFG) | giro frontal medio | -35, 24, 51 | 35, 22, 53 |
| **8v2** | Area 8v2 (MFG) | giro frontal medio | -37, 28, 37 | 36, 28, 40 |
| **MFG1** | Area MFG1 (MFG) | giro frontal medio | -38, 53, 19 | 40, 52, 20 |
| **MFG4** | Area MFG4 (MFG) | giro frontal medio | -40, 40, 28 | 37, 40, 30 |
| **MFG5** | Area MFG5 (MFG, IFG) | giro frontal medio y surco frontal inferior | -44, 37, 17 | 46, 35, 27 |
| **8d1** | Area 8d1 (SFG) | giro frontal superior | -15, 29, 58 | 14, 27, 60 |
| **8d2** | Area 8d2 (SFG) | giro frontal superior | -24, 27, 44 | 23, 29, 45 |
| **SFG2** | Area SFG2 (SFG) | giro frontal superior | -10, 52, 40 | 13, 51, 41 |
| **SFG4** | Area SFG4 (SFG) | giro frontal superior | -24, 44, 37 | 26, 43, 37 |
| **6ma** | Area 6ma (preSMA, mesial SFG) | giro frontal superior medial posterior | -6, 6, 56 | 6, 6, 56 |
| **4a** | Area 4a (PreCG) | giro precentral | -7, -26, 67 | 21, -23, 62 |
| **4p** | Area 4p (PreCG) | giro precentral | -36, -19, 50 | 37, -18, 47 |
| **6d1** | Area 6d1 (PreCG) | giro precentral dorsal | -21, -13, 68 | 18, -11, 69 |
| **6d2** | Area 6d2 (PreCG) | giro precentral dorsal | -15, 7, 68 | 14, 7, 69 |
| **6mp** | Area 6mp (SMA, mesial SFG) | giro precentral mesial | -5, -12, 58 | 5, -11, 57 |
| **6r1** | Area 6r1 (PreCG) | giro precentral ventral | -56, 6, 15 | 58, 7, 15 |
| **6v1** | Area 6v1 (PreCG) | giro precentral ventral | -38, -2, 58 | 36, -2, 58 |
| **6v2** | Area 6v2 (PreCG) | giro precentral ventral | -45, 2, 44 | 46, 5, 41 |
| **6v3** | Area 6v3 (PreCG) | giro precentral ventral | -55, 3, 32 | 56, 6, 32 |
| **Op10** | Area Op10 (Frontal Operculum) | opérculo frontal | -35, 28, 6 | 35, 29, 4 |
| **Op5** | Area Op5 (Frontal Operculum) | opérculo frontal | -46, -6, 12 | 46, -0, 10 |
| **Op6** | Area Op6 (Frontal Operculum) | opérculo frontal | -52, 5, 4 | 53, 7, 2 |
| **Op7** | Area Op7 (Frontal Operculum) | opérculo frontal | -40, 9, 10 | 37, 13, 11 |
| **Op8** | Area Op8 (Frontal Operculum) | opérculo frontal | -41, 18, 6 | 43, 16, 4 |
| **Op9** | Area Op9 (Frontal Operculum) | opérculo frontal | -47, 27, 1 | 45, 27, 0 |
| **Fp1** | Area Fp1 (FPole) | polo frontal | -19, 64, -1 | 16, 65, -1 |
| **Fp2** | Area Fp2 (FPole) | polo frontal | -6, 60, -3 | 5, 61, -3 |
| **IFJ1** | Area IFJ1 (IFS, PreCS) | surco frontal inferior | -38, 15, 31 | 41, 15, 26 |
| **IFJ2** | Area IFJ2 (IFS, PreCS) | surco frontal inferior | -39, 8, 29 | 43, 10, 23 |
| **IFS1** | Area IFS1 (IFS) | surco frontal inferior | -41, 26, 21 | 45, 26, 25 |
| **IFS2** | Area IFS2 (IFS) | surco frontal inferior | -46, 23, 19 | 45, 22, 21 |
| **IFS3** | Area IFS3 (IFS) | surco frontal inferior | -46, 24, 27 | 37, 27, 34 |
| **IFS4** | Area IFS4 (IFS) | surco frontal inferior | -43, 19, 23 | 47, 19, 32 |
| **6d3** | Area 6d3 (SFS) | surco frontal superior | -24, 6, 53 | 25, 4, 55 |
| **SFG3** | Area SFG3 (SFG) | surco frontal superior | -20, 56, 26 | 20, 57, 28 |
| **SFS1** | Area SFS1 (SFS) | surco frontal superior | -27, 50, 22 | 25, 54, 21 |
| **SFS2** | Area SFS2 (SFS) | surco frontal superior | -31, 48, 27 | 29, 51, 22 |
| **MFG2** | Area MFG2 (MFG) | surco frontomarginal | -27, 54, 16 | 33, 56, 10 |

### 5.2 Lóbulo parietal (31)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **1** | Area 1 (PostCG) | giro poscentral | -46, -25, 59 | 50, -19, 53 |
| **2** | Area 2 (PostCS) | giro poscentral | -40, -33, 53 | 37, -32, 54 |
| **3a** | Area 3a (PostCG) | giro poscentral | -38, -19, 41 | 42, -11, 34 |
| **3b** | Area 3b (PostCG) | giro poscentral | -44, -18, 47 | 48, -13, 39 |
| **PF** | Area PF (IPL) | lóbulo parietal inferior | -62, -36, 38 | 64, -31, 33 |
| **PFcm** | Area PFcm (IPL) | lóbulo parietal inferior | -51, -37, 23 | 51, -29, 25 |
| **PFm** | Area PFm (IPL) | lóbulo parietal inferior | -56, -52, 41 | 57, -43, 42 |
| **PFop** | Area PFop (IPL) | lóbulo parietal inferior | -63, -24, 24 | 61, -17, 26 |
| **PFt** | Area PFt (IPL) | lóbulo parietal inferior | -57, -25, 38 | 55, -23, 41 |
| **PGa** | Area PGa (IPL) | lóbulo parietal inferior | -50, -63, 39 | 55, -53, 34 |
| **PGp** | Area PGp (IPL) | lóbulo parietal inferior | -44, -75, 31 | 48, -68, 35 |
| **5Ci** | Area 5Ci (SPL) | lóbulo parietal superior | -14, -34, 44 | 13, -36, 47 |
| **5L** | Area 5L (SPL) | lóbulo parietal superior | -18, -44, 68 | 14, -47, 72 |
| **5M** | Area 5M (SPL) | lóbulo parietal superior | -8, -39, 58 | 7, -44, 60 |
| **7A** | Area 7A (SPL) | lóbulo parietal superior | -20, -60, 63 | 23, -59, 62 |
| **7M** | Area 7M (SPL) | lóbulo parietal superior | -2, -75, 40 | 4, -74, 41 |
| **7P** | Area 7P (SPL) | lóbulo parietal superior | -7, -73, 52 | 14, -73, 55 |
| **7PC** | Area 7PC (SPL) | lóbulo parietal superior | -38, -46, 62 | 31, -45, 64 |
| **Op1** | Area Op1 (POperc) | opérculo parietal | -51, -23, 19 | 51, -19, 18 |
| **Op2** | Area Op2 (POperc) | opérculo parietal | -36, -24, 19 | 36, -21, 19 |
| **Op3** | Area Op3 (POperc) | opérculo parietal | -42, -14, 19 | 41, -10, 19 |
| **Op4** | Area Op4 (POperc) | opérculo parietal | -60, -10, 14 | 60, -7, 14 |
| **hIP1** | Area hIP1 (IPS) | surco intraparietal | -38, -48, 43 | 39, -46, 42 |
| **hIP2** | Area hIP2 (IPS) | surco intraparietal | -47, -42, 46 | 45, -39, 51 |
| **hIP3** | Area hIP3 (IPS) | surco intraparietal | -34, -48, 48 | 35, -46, 48 |
| **hIP4** | Area hIP4 (IPS) | surco intraparietal | -29, -81, 24 | 36, -78, 24 |
| **hIP5** | Area hIP5 (IPS) | surco intraparietal | -28, -74, 38 | 33, -71, 39 |
| **hIP6** | Area hIP6 (IPS) | surco intraparietal | -31, -67, 48 | 37, -63, 46 |
| **hIP7** | Area hIP7 (IPS) | surco intraparietal | -25, -81, 28 | 31, -79, 27 |
| **hIP8** | Area hIP8 (IPS) | surco intraparietal | -18, -73, 46 | 25, -71, 43 |
| **hPO1** | Area hPO1 (POS) | surco parietooccipital | -15, -81, 37 | 22, -83, 40 |

### 5.3 Lóbulo temporal (21)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **Te 1.0** | Area Te 1.0 (HESCHL) | giro de Heschl | -47, -19, 9 | 50, -12, 6 |
| **Te 1.1** | Area Te 1.1 (HESCHL) | giro de Heschl | -40, -28, 13 | 40, -24, 12 |
| **Te 1.2** | Area Te 1.2 (HESCHL) | giro de Heschl | -53, -7, 3 | 55, -2, 0 |
| **FG1** | Area FG1 (FusG) | giro fusiforme | -29, -67, -13 | 33, -64, -13 |
| **FG2** | Area FG2 (FusG) | giro fusiforme | -43, -69, -15 | 45, -67, -15 |
| **FG3** | Area FG3 (FusG) | giro fusiforme | -31, -47, -15 | 31, -43, -20 |
| **FG4** | Area FG4 (FusG) | giro fusiforme | -40, -45, -20 | 44, -45, -21 |
| **FG5** | Area FG5 (FusG) | giro fusiforme | -40, -24, -27 | 37, -24, -29 |
| **Ph1** | Area Ph1 (PhG) | giro parahipocampal | -24, -55, -6 | 26, -54, -10 |
| **Ph2** | Area Ph2 (PhG) | giro parahipocampal | -27, -39, -13 | 31, -39, -13 |
| **Ph3** | Area Ph3 (PhG) | giro parahipocampal | -16, -52, -7 | 19, -51, -9 |
| **Te 2.1** | Area Te 2.1 (STG) | giro temporal superior | -54, -18, 6 | 57, -11, 3 |
| **Te 2.2** | Area Te 2.2 (STG) | giro temporal superior | -52, -30, 11 | 53, -23, 12 |
| **Te 3** | Area Te 3 (STG) | giro temporal superior | -64, -10, 1 | 64, -8, -1 |
| **CoS1** | Area CoS1 (CoS) | surco colateral | -42, -28, -20 | 35, -26, -21 |
| **OTS1** | Area OTS1 (OTS) | surco occipitotemporal | -47, -29, -21 | 45, -29, -22 |
| **STS1** | Area STS1 (STS) | surco temporal superior | -55, -20, -5 | 54, -19, -5 |
| **STS2** | Area STS2 (STS) | surco temporal superior | -58, -7, -15 | 58, -9, -15 |
| **TPJ** | Area TPJ (STG, SMG) | unión temporoparietal | -62, -40, 18 | 62, -28, 16 |
| **TI** | Area TI (STG) | ínsula temporal | -47, -2, -11 | 46, 1, -13 |
| **TeI** | Area TeI (STG) | ínsula temporal | -50, -3, -4 | 49, 1, -6 |

### 5.4 Lóbulo occipital (10)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **hOc1** | Area hOc1 (V1, 17, CalcS) | corteza occipital | -8, -86, 1 | 12, -82, 3 |
| **hOc2** | Area hOc2 (V2, 18) | corteza occipital | -10, -96, 13 | 13, -86, 4 |
| **hOc3d** | Area hOc3d (Cuneus) | corteza occipital dorsal | -14, -92, 24 | 15, -88, 25 |
| **hOc4d** | Area hOc4d (Cuneus) | corteza occipital dorsal | -21, -90, 27 | 23, -88, 26 |
| **hOc6** | Area hOc6 (POS) | corteza occipital dorsal | -16, -72, 11 | 18, -69, 20 |
| **hOc4la** | Area hOc4la (LOC) | corteza occipital lateral | -47, -79, 2 | 48, -75, -2 |
| **hOc4lp** | Area hOc4lp (LOC) | corteza occipital lateral | -35, -90, 8 | 38, -86, 7 |
| **hOc5** | Area hOc5 (LOC) | corteza occipital lateral | -43, -75, 1 | 48, -65, 4 |
| **hOc3v** | Area hOc3v (LingG) | corteza occipital ventral | -17, -83, -9 | 24, -82, -10 |
| **hOc4v** | Area hOc4v (LingG) | corteza occipital ventral | -27, -79, -13 | 33, -78, -13 |

### 5.5 Lóbulo límbico (19)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **Tu** | Tu (Basal Forebrain, Tuberculum) | corteza olfatoria | -10, 6, -15 | 9, 7, -15 |
| **TuTi** | TuTi (Basal Forebrain, Terminal islands) | corteza olfatoria | -14, 5, -14 | 14, 6, -14 |
| **PirT** | Area PirT (PiriformCortexMesial, temporal) | corteza piriforme | -31, 6, -24 | 24, 7, -26 |
| **PirTB** | Area PirTB (PiriformCortexMesial, temporobasal) | corteza piriforme | -29, 3, -18 | 28, 5, -19 |
| **CA1** | CA1 (Hippocampus) | formación hipocampal | -29, -21, -19 | 30, -17, -20 |
| **CA2** | CA2 (Hippocampus) | formación hipocampal | -22, -14, -19 | 30, -18, -14 |
| **CA3** | CA3 (Hippocampus) | formación hipocampal | -27, -16, -18 | 28, -21, -12 |
| **DG** | DG (Hippocampus) | formación hipocampal | -28, -16, -20 | 30, -27, -12 |
| **EC** | Area EC (Hippocampal Region, Entorhinal Cortex) | formación hipocampal | -23, -15, -32 | 21, -4, -32 |
| **HATA** | HATA (Hippocampus) | formación hipocampal | -15, -10, -22 | 14, -10, -21 |
| **Subc** | Subc (Hippocampus, Subicular complex) | formación hipocampal | -22, -23, -19 | 23, -21, -19 |
| **TrS** | TrS (Hippocampus, Transsubiculum) | formación hipocampal | -16, -43, -6 | 17, -36, -10 |
| **25** | Area 25 (sACC) | giro cingulado anterior | -5, 14, -12 | 3, 12, -11 |
| **33** | Area 33 (ACC) | giro cingulado anterior | -4, 13, 25 | 4, 24, 19 |
| **p24ab** | Area p24ab (pACC) | giro cingulado anterior | -4, 38, 4 | 4, 39, 9 |
| **p24c** | Area p24c (pACC) | giro cingulado anterior | -10, 42, 9 | 10, 43, 11 |
| **p32** | Area p32 (pACC) | giro cingulado anterior | -7, 49, 10 | 6, 51, 10 |
| **s24** | Area s24 (sACC) | giro cingulado anterior | -5, 25, -11 | 3, 25, -10 |
| **s32** | Area s32 (sACC) | giro cingulado anterior | -6, 36, -16 | 4, 35, -16 |

### 5.6 Ínsula (16)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **Ia1** | Area Ia1 (Insula) | ínsula agranular | -41, -3, -8 | 40, -0, -8 |
| **Ia2** | Area Ia2 (Insula) | ínsula agranular | -42, 1, -21 | 40, 3, -21 |
| **Ia3** | Area Ia3 (Insula) | ínsula agranular | -39, 1, -14 | 38, 4, -15 |
| **Id1** | Area Id1 (Insula) | ínsula disgranular | -40, -19, -4 | 40, -17, -4 |
| **Id10** | Area Id10 (Insula) | ínsula disgranular | -29, 17, -14 | 29, 20, -14 |
| **Id2** | Area Id2 (Insula) | ínsula disgranular | -41, -12, 5 | 41, -10, 4 |
| **Id3** | Area Id3 (Insula) | ínsula disgranular | -40, -9, -7 | 40, -7, -9 |
| **Id4** | Area Id4 (Insula) | ínsula disgranular | -38, -4, 12 | 38, -3, 11 |
| **Id5** | Area Id5 (Insula) | ínsula disgranular | -39, -5, 1 | 40, -2, 1 |
| **Id6** | Area Id6 (Insula) | ínsula disgranular | -37, 10, 3 | 36, 12, 4 |
| **Id7** | Area Id7 (Insula) | ínsula disgranular | -31, 24, 4 | 32, 28, 3 |
| **Id8** | Area Id8 (Insula) | ínsula disgranular | -35, 19, -6 | 36, 22, -4 |
| **Id9** | Area Id9 (Insula) | ínsula disgranular | -41, 7, -9 | 41, 11, -8 |
| **Ig1** | Area Ig1 (Insula) | ínsula granular | -34, -25, 9 | 34, -23, 10 |
| **Ig2** | Area Ig2 (Insula) | ínsula granular | -37, -19, 5 | 37, -17, 6 |
| **Ig3** | Area Ig3 (Insula) | ínsula granular | -38, -14, 14 | 38, -13, 14 |

### 5.7 Núcleos cerebrales (15)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **CM Amygdala** | CM (Amygdala) | grupos amigdalinos | -22, -5, -14 | 22, -4, -13 |
| **LB** | LB (Amygdala) | grupos amigdalinos | -26, -3, -24 | 26, -1, -25 |
| **SF** | SF (Amygdala) | grupos amigdalinos | -16, -4, -21 | 16, -3, -20 |
| **IF** | IF (Amygdala) | masas de fibras | -29, -2, -19 | 27, 0, -19 |
| **MF** | MF (Amygdala) | masas de fibras | -18, -9, -16 | 19, -8, -16 |
| **VTM** | VTM (Amygdala) | masas de fibras | -26, -10, -18 | 24, -9, -19 |
| **Astr** | Astr (Amygdala) | zona de transición amigdaloestriatal | -29, -7, -14 | 28, -6, -14 |
| **AcbL** | AcbL (Ventral Striatum, Lateral Accumbens) | estriado ventral | -12, 11, -12 | 11, 12, -12 |
| **AcbM** | AcbM (Ventral Striatum, Medial Accumbens) | estriado ventral | -7, 8, -8 | 6, 9, -7 |
| **FuCd** | FuCd (Ventral Striatum, Fundus of Caudate Nucleus) | estriado ventral | -12, 16, -5 | 11, 17, -5 |
| **FuP** | FuP (Ventral Striatum, Fundus of Putamen) | estriado ventral | -22, 8, -9 | 22, 9, -9 |
| **VP** | VP (Ventral Pallidum) | pálido ventral | -13, 2, -9 | 13, 3, -8 |
| **Ch 123** | Ch 123 (Basal Forebrain) | grupo magnocelular | -4, 4, -9 | 4, 5, -9 |
| **BST** | BST (Basal Forebrain, Bed Nucleus) | núcleo del lecho de la estría terminal | -6, 1, -3 | 6, 2, -2 |
| **Ch 4** | Ch 4 (Basal Forebrain) | prosencéfalo basal sublenticular | -21, -4, -10 | 19, -1, -11 |

### 5.8 Tálamo (32)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **CGL** | CGL (Metathalamus) | cuerpo geniculado lateral | -24, -24, -8 | 23, -23, -8 |
| **CGM** | CGM (Metathalamus) | cuerpo geniculado medial | -16, -27, -6 | 16, -26, -7 |
| **AM** | AM (Thalamus, anteromedial Nucleus) | grupo anterior | -4, -5, 8 | 3, -4, 8 |
| **AV** | AV (Thalamus, anteroventral Nucleus) | grupo anterior | -6, -10, 15 | 5, -8, 14 |
| **LD** | LD (Thalamus, lateral dorsal Nucleus) | grupo anterior | -9, -22, 16 | 9, -21, 16 |
| **CL** | CL (Thalamus, anterior intralaminar nuclei) | grupo intralaminar | -8, -17, 5 | 8, -17, 6 |
| **CM Thalamus** | CM (Thalamus, centromedian Nucleus) | grupo intralaminar | -11, -23, -2 | 10, -22, -1 |
| **Pf** | Pf (Thalamus, parafascicular Nucleus) | grupo intralaminar | -6, -22, -2 | 5, -21, -2 |
| **sPf** | sPf (Thalamus, subparafascicular Nucleus) | grupo intralaminar | -6, -19, -5 | 5, -19, -6 |
| **MD** | MD (Thalamus, mediodorsal Nucleus) | grupo medial | -6, -19, 7 | 6, -18, 8 |
| **MV** | MV (Thalamus, medioventral Nucleus) | grupo medial | -4, -8, -2 | 2, -8, -1 |
| **Pv** | Pv (Thalamus, paraventricular Nucleus) | grupo medial | -3, -7, 6 | 2, -4, 5 |
| **LP** | LP (Thalamus, lateral posterior Nucleus) | grupo posterior | -17, -29, 12 | 18, -27, 13 |
| **Li** | Li (Thalamus, limitans Nucleus) | grupo posterior | -8, -27, -3 | 7, -28, -3 |
| **PUa** | PUa (Thalamus, anterior pulvinar) | grupo posterior | -15, -27, 3 | 14, -26, 4 |
| **PUi** | PUi (Thalamus, inferior pulvinar) | grupo posterior | -22, -30, -5 | 21, -29, -4 |
| **PUl** | PUl (Thalamus, lateral pulvinar) | grupo posterior | -21, -33, 2 | 21, -31, 3 |
| **PUm** | PUm (Thalamus, medial pulvinar) | grupo posterior | -13, -32, 4 | 13, -31, 4 |
| **Po** | Po (Thalamus, posterior Nucleus) | grupo posterior | -14, -28, -3 | 14, -28, -3 |
| **Sg** | Sg (Thalamus, suprageniculate Nucleus) | grupo posterior | -12, -26, -7 | 10, -27, -7 |
| **VA** | VA (Thalamus, ventral anterior Nucleus (ventral)) | grupo ventral | -11, -6, 6 | 11, -6, 5 |
| **VAmc** | VAmc (Thalamus, ventral anterior Nucleus, magnocellular part) | grupo ventral | -9, -9, 7 | 9, -8, 8 |
| **VIM** | VIM (Thalamus, ventral intermediate Nucleus) | grupo ventral | -16, -18, 0 | 14, -16, 0 |
| **VLA** | VLA (Thalamus, ventral lateral anterior Nucleus) | grupo ventral | -15, -11, 0 | 14, -11, -1 |
| **VLP** | VLP (Thalamus, ventral lateral posterior Nucleus) | grupo ventral | -15, -17, 12 | 15, -16, 11 |
| **VM** | VM (Thalamus, ventral medial Nucleus) | grupo ventral | -10, -16, -4 | 8, -13, -4 |
| **VPL** | VPL (Thalamus, ventral posterior lateral Nucleus) | grupo ventral | -20, -26, 4 | 18, -24, 5 |
| **VPM** | VPM (Thalamus, ventral posterior medial Nucleus) | grupo ventral | -13, -22, -5 | 12, -21, -5 |
| **VPMpc** | VPMpc (Thalamus, ventral posterior medial Nucleus, parvocellular part) | grupo ventral | -10, -22, -6 | 10, -21, -6 |
| **VPi** | VPi (Thalamus, ventroposterior inferior Nucleus) | grupo ventral | -16, -23, -7 | 15, -22, -7 |
| **Rt** | Rt (Thalamus, reticular Nucleus) | tálamo ventral | -25, -24, 5 | 23, -22, 6 |
| **ZI** | ZI (Thalamus, zona incerta) | tálamo ventral | -11, -15, -6 | 11, -15, -7 |

### 5.9 Subtálamo (1)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **STN** | STN (Subthalamus) | subtálamo | -11, -13, -10 | 10, -13, -10 |

### 5.10 Tegmento mesencefálico (4)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **NRm** | NRm (Midbrain, Nucleus Ruber, magnocellular part) | núcleo rojo, parte magnocelular | -4, -25, -12 | 3, -28, -16 |
| **NRp** | NRp (Midbrain, Nucleus Ruber, parvocellular part) | núcleo rojo, parte parvocelular | -4, -19, -11 | 5, -18, -13 |
| **SNC** | SNC (Midbrain, Substantia Nigra pars compacta) | sustancia negra | -10, -23, -15 | 9, -23, -16 |
| **SNR** | SNR (Midbrain, Substantia Nigra pars reticulata) | sustancia negra | -9, -16, -16 | 9, -16, -16 |

### 5.11 Cerebelo (4)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **Ninterp** | Ninterp (Cerebellum, Interposed Nucleus) | núcleos cerebelosos | -9, -57, -30 | 6, -56, -31 |
| **Ndentd** | Ndentd (Cerebellum, Dorsal Dentate Nucleus) | núcleo dentado | -17, -58, -37 | 14, -60, -37 |
| **Ndentv** | Ndentv (Cerebellum, Ventral Dentate Nucleus) | núcleo dentado | -13, -58, -31 | 11, -58, -32 |
| **Nfast** | Nfast (Cerebellum, Fastigial Nucleus) | núcleo fastigio | -5, -55, -29 | 2, -55, -29 |

### 5.12 GapMaps (zonas aún sin mapa) (7)

| Área | Nombre oficial | Localización | Centroide izq. (x, y, z) | Centroide der. (x, y, z) |
|---|---|---|---|---|
| **Frontal-I.1** | Frontal-I.1 (GapMap) | corteza cerebral | -41, 49, 2 | 40, 50, 1 |
| **Frontal-I.2** | Frontal-I.2 (GapMap) | corteza cerebral | -5, 31, 44 | 5, 33, 44 |
| **Frontal-II** | Frontal-II (GapMap) | corteza cerebral | -47, 17, 39 | 42, 15, 39 |
| **Frontal-to-Occipital** | Frontal-to-Occipital (GapMap) | corteza cerebral | -8, -35, 31 | 8, -37, 33 |
| **Frontal-to-Temporal-I** | Frontal-to-Temporal-I (GapMap) | corteza cerebral | -42, 27, -10 | 39, 27, -14 |
| **Frontal-to-Temporal-II** | Frontal-to-Temporal-II (GapMap) | corteza cerebral | -28, -7, -16 | 25, 9, -17 |
| **Temporal-to-Parietal** | Temporal-to-Parietal (GapMap) | corteza cerebral | -50, -27, -16 | 47, -28, -14 |

## 6. Cómo usa este atlas el modelo 3D del proyecto

El atlas interactivo de [`web/`](../web/index.html) es un modelo procedimental (se genera en el navegador), no una reconstrucción de resonancia. Julich-Brain se usó para tres cosas:

1. **Calibración geométrica.** Se ajustó una transformación afín entre las coordenadas del modelo (x hacia la izquierda, y hacia arriba, z hacia delante; 1 unidad ≈ 10 cm) y el espacio MNI:
   `x_MNI = −105·x`, `y_MNI = 104·z − 16`, `z_MNI = 110·y + 6`.
   Comparando 55 estructuras del modelo con los centroides del atlas se recolocaron la convexidad frontal, la cisura de Silvio, el cuerpo calloso, el tálamo, los ganglios basales, el hipocampo, la amígdala y el cerebelo. El desajuste medio entre centroides bajó de **15,0 mm a 9,3 mm**; en las estructuras profundas queda entre 1 y 8 mm (núcleo dentado ≈ 1 mm, accumbens ≈ 1 mm, núcleo subtalámico ≈ 3 mm, hipocampo y amígdala ≈ 8 mm). Los desajustes mayores que quedan son de definición (por ejemplo, el modelo agrupa toda la premotora lateral en una pieza y Julich-Brain la divide en seis).
2. **Vista «Julich-Brain».** Cada una de las 137 áreas corticales y de la ínsula se sitúa por su centroide:
   - el centroide (que cae dentro de la cinta cortical plegada, de media unos 9 mm bajo la superficie externa) se proyecta radialmente sobre la superficie del modelo;
   - cada punto de la corteza recibe el área cuyo centroide proyectado queda más cerca;
   - un centroide de otro lóbulo se penaliza con 6 mm, para respetar los surcos central y lateral y el límite parietooccipital;
   - las áreas con equivalencia clara tienen 5 mm de ventaja en «su» zona del modelo (4a y 4p en el giro precentral, 3a, 3b, 1 y 2 en el poscentral, hOc1 en el surco calcarino, Te 1 en el giro de Heschl, 44 y 45 en el giro frontal inferior, etc.), de modo que comparten límites con los mapas de áreas funcionales y de Brodmann;
   - la corteza que queda a más de 17 mm de cualquier centroide se pinta en gris como **GapMap** (≈ 13 % de la superficie del modelo). El gris ocupa sobre todo el cíngulo medio y posterior y parte de la cara medial, donde el atlas aún no tiene áreas publicadas.
   - Los colores parten de los del visor de EBRAINS, con más saturación en los tonos apagados para que se distingan sobre el fondo oscuro.
3. **Fichas y tablas.** Cada área tiene ficha con su código, su jerarquía y sus centroides; las fichas de las áreas funcionales, de Brodmann y de los lóbulos enlazan con las áreas de Julich-Brain que caen en su zona; las del tálamo, la amígdala, el hipocampo, el accumbens, el prosencéfalo basal, la sustancia negra, el núcleo rojo y los núcleos del cerebelo listan las regiones subcorticales del atlas. La sección «Datos y glosario → Atlas Julich-Brain» contiene la tabla completa con buscador.

### Limitaciones de esa representación

- **Un centroide no es un mapa.** La extensión de cada área en el modelo es una celda de Voronoi alrededor de su centroide: sirve para saber *dónde está* y *qué tiene al lado*, no para medir su superficie ni su forma. Áreas alargadas como 3a o 3b, que en la realidad recorren todo el surco central, aparecen como parches.
- **Los surcos no se ven.** El modelo tiene una superficie con pliegues esquemáticos; las áreas que en un cerebro real quedan enterradas (fondo del surco central, opérculos, surco intraparietal) se muestran en el labio del surco correspondiente.
- **Variabilidad individual.** Incluso el atlas real es probabilístico: la posición de un área varía entre personas del orden de un centímetro. Para análisis cuantitativos hay que usar los mapas probabilísticos originales (visor, siibra o la *SPM Anatomy Toolbox*), no este esquema.
- **GapMaps aproximados.** El gris del modelo marca «lejos de todo centroide publicado», que coincide solo a grandes rasgos con los GapMaps oficiales.

## 7. Referencias

- Amunts K., Mohlberg H., Bludau S., Zilles K. (2020). Julich-Brain: a 3D probabilistic atlas of the human brain's cytoarchitecture. *Science* 369(6506):988–992. doi:10.1126/science.abb4588
- Amunts K. et al. (2013). BigBrain: an ultrahigh-resolution 3D human brain model. *Science* 340(6139):1472–1475. doi:10.1126/science.1235381
- Zilles K., Amunts K. (2010). Centenary of Brodmann's map — conception and fate. *Nature Reviews Neuroscience* 11:139–145. doi:10.1038/nrn2776
- Eickhoff S. B. et al. (2005). A new SPM toolbox for combining probabilistic cytoarchitectonic maps and functional imaging data. *NeuroImage* 25(4):1325–1335. doi:10.1016/j.neuroimage.2004.12.034
- Schleicher A. et al. (1999). Observer-independent method for microstructural parcellation of cerebral cortex: a quantitative approach to cytoarchitectonics. *NeuroImage* 9(1):165–177.
- Julich-Brain Cytoarchitectonic Atlas v3.1, EBRAINS. doi:10.25493/KNSN-XB4
- Visor del atlas humano de EBRAINS: <https://atlases.ebrains.eu/viewer/> · siibra-python: <https://siibra-python.readthedocs.io>

Véase también: [`01-parcelaciones-y-atlas.md`](01-parcelaciones-y-atlas.md) (comparativa de parcelaciones), [`../01-anatomia/03-areas-de-brodmann.md`](../01-anatomia/03-areas-de-brodmann.md) y [`../02-celular/05-citoarquitectura-capas-corticales.md`](../02-celular/05-citoarquitectura-capas-corticales.md).
