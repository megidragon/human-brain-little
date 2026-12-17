# Neuronas de entrada y neuronas de salida

> Documento generado por `python -m cerebro.documentar` a partir del genoma (`cerebro/genoma/entradas.py`, `salidas.py` y `tronco.py`). No lo edites a mano: cambia el genoma y vuelve a generarlo.

La red se comunica con el exterior **solo** por estas neuronas:

- **15.656 neuronas de entrada (receptoras)** en 37 poblaciones. Son fuentes de Poisson: no integran nada; el exterior fija su tasa de disparo.
- **4.152 neuronas de salida (efectoras)** en 49 poblaciones. Son neuronas dinámicas normales cuyo axón «sale» del sistema nervioso central; su tasa de disparo es la salida de la red.

Todo lo demás (1,6 millones de neuronas dinámicas y 6,4 millones de células granulosas del cerebelo) es interno.

## Convenciones

- **Nombre**: `ent.<modalidad>.<lado>.<población>` y `sal.<sistema>.<lado>.<población>`. En las tablas, `{h}` significa que existe una copia izquierda (`I`) y otra derecha (`D`).
- **Lado** (`I`, `D`, `M`): en las entradas y salidas es el **lado del cuerpo o del órgano**, no el hemisferio cerebral. Los cruces (quiasma óptico, decusación de las pirámides, lemnisco medial…) los hacen las proyecciones, como en la anatomía real: por eso el tacto de la mano izquierda llega a la corteza derecha.
- **Grupo**: subdivisión funcional de una población (un músculo, una banda de frecuencia, un sabor…). Todos los grupos de una población tienen el mismo número de neuronas.
- **Índice global**: posición de la neurona en los arrays de la simulación a **escala 1** (8.000.000 neuronas). A otra escala los índices cambian; se obtienen con `c.red.rango(nombre, grupo)`.

| Bloque | Índices globales | Neuronas |
|---|---|---:|
| Entradas (fuentes de Poisson) | 0 – 15.655 | 15.656 |
| Neuronas dinámicas (Izhikevich) | 15.656 – 1.633.279 | 1.617.624 |
| &nbsp;&nbsp;de ellas, salidas | 1.618.328 – 1.622.479 | 4.152 |
| Células granulosas del cerebelo (por eventos) | 1.633.280 – 7.999.999 | 6.366.720 |

### Cómo se usan

```python
from cerebro import Cerebro
c = Cerebro(escala=0.05); c.desarrollar(30); c.madurar()

c.estimular('ent.tacto.I.cuerpo', grupo='mano')            # toda la mano izquierda, a su tasa «activa»
c.estimular('ent.gusto.*', hz=60, grupo='dulce')            # tasa explícita en Hz, ambos lados
c.estimular('ent.retina.D.nasal', grupo='ON', centro=(0.5, 0.5), radio=0.2)   # un parche de la retina
c.estimular('ent.humoral.M.sensores', factor=4, grupo='grelina_hambre')       # múltiplo de la tasa basal
c.avanzar(500)                                              # 500 ms de simulación
salidas = c.leer_salidas(500)                               # {'sal.medular.D.motoneuronas:dedos_mano_flexor': Hz, ...}
c.reposo()                                                  # todas las entradas a su tasa basal
```

La **tasa basal** es la que tiene cada receptor en reposo; la **tasa activa** es la que usa `estimular` si no se le indica otra (`max(25 Hz, 4 × basal)`, con tope de 80 Hz).

## 1. Neuronas de entrada (receptoras)

| Modalidad | Población | Órgano / primera neurona | Nervio o vía | Neuronas (I + D) | Grupos | Basal (Hz) | Activa (Hz) |
|---|---|---|---|---:|---:|---:|---:|
| Olfato | `ent.olfato.{h}.orn` | neuronas receptoras olfativas de la mucosa nasal | cn1 | 1.600 | 16 | 3 | 25 |
| Visión | `ent.retina.{h}.nasal` | células ganglionares de la hemirretina nasal del ojo de ese lado | cn2 | 2.400 | 2 | 8 | 32 |
| Visión | `ent.retina.{h}.temporal` | células ganglionares de la hemirretina temporal | cn2 | 2.400 | 2 | 8 | 32 |
| Visión | `ent.retina.{h}.iprgc` | células ganglionares con melanopsina | cn2 | 128 | 1 | 2 | 25 |
| Audición | `ent.coclea.{h}.ganglio_espiral` | neuronas del ganglio espiral | cn8 | 1.200 | 12 | 10 | 40 |
| Equilibrio | `ent.vestibular.{h}.ganglio` | neuronas del ganglio vestibular | cn8 | 400 | 5 | 30 | 80 |
| Gusto | `ent.gusto.{h}.ganglios` | aferentes gustativos | cn7/cn9/cn10 | 400 | 5 | 0,3 | 25 |
| Tacto fino | `ent.tacto.{h}.cuerpo` | mecanorreceptores cutáneos | columna dorsal | 2.000 | 5 | 2 | 25 |
| Tacto fino | `ent.tacto.{h}.cara` | mecanorreceptores de la cara | cn5 | 900 | 3 | 2 | 25 |
| Propiocepción | `ent.propio.{h}.cuerpo` | husos musculares y órganos tendinosos | columna dorsal / espinocerebeloso | 800 | 5 | 10 | 40 |
| Propiocepción | `ent.propio.{h}.mandibula` | propioceptores de los músculos masticadores | cn5 | 120 | 1 | 10 | 40 |
| Dolor | `ent.dolor.{h}.cuerpo` | nociceptores del hemicuerpo | espinotalámico | 600 | 5 | 0,5 | 25 |
| Dolor | `ent.dolor.{h}.cara` | nociceptores de la cara | cn5 | 180 | 3 | 0,5 | 25 |
| Temperatura (calor) | `ent.calor.{h}.piel` | termorreceptores de calor de la piel | espinotalámico | 360 | 6 | 3 | 25 |
| Temperatura (frío) | `ent.frio.{h}.piel` | termorreceptores de frío de la piel | espinotalámico | 360 | 6 | 3 | 25 |
| Tacto afectivo (fibras C) | `ent.tacto_afectivo.{h}.piel` | aferentes C táctiles | espinotalámico (lámina I) | 240 | 4 | 1 | 25 |
| Sensibilidad visceral | `ent.visceral.{h}.vago` | aferentes viscerales generales | cn9/cn10 | 384 | 4 | 4 | 25 |
| Sensores humorales | `ent.humoral.M.sensores` | neuronas sensibles a señales de la sangre | sangre / LCR | 384 | 8 | 5 | 25 |
| Fuerza muscular (órganos tendinosos) | `ent.tendon.{h}.cuerpo` | órganos tendinosos de Golgi | columna dorsal / espinocerebeloso | 800 | 20 | 0,2 | 25 |
| | | | **Total** | **15.656** | | | |

Neuronas por modalidad: Olfato 1.600, Visión 4.928, Audición 1.200, Equilibrio 400, Gusto 400, Tacto fino 2.900, Propiocepción 920, Dolor 780, Temperatura (calor) 360, Temperatura (frío) 360, Tacto afectivo (fibras C) 240, Sensibilidad visceral 384, Sensores humorales 384, Fuerza muscular (órganos tendinosos) 800.

### `ent.olfato.{h}.orn` — olfato

Neuronas receptoras olfativas de la mucosa nasal; cada grupo es una clase de receptor que converge en un glomérulo del bulbo.

- **Neuronas**: 800 por población (izquierdo `ent.olfato.I.orn`, derecho `ent.olfato.D.orn`).
- **Nervio o vía de entrada**: cn1. **Región del atlas**: `olfactory_bulb`.
- **Tasa basal** 3 Hz · **tasa activa** 25 Hz.
- **Disposición**: 16 grupos de 50 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| g01 | 0 – 49 | 800 – 849 |
| g02 | 50 – 99 | 850 – 899 |
| g03 | 100 – 149 | 900 – 949 |
| g04 | 150 – 199 | 950 – 999 |
| g05 | 200 – 249 | 1.000 – 1.049 |
| g06 | 250 – 299 | 1.050 – 1.099 |
| g07 | 300 – 349 | 1.100 – 1.149 |
| g08 | 350 – 399 | 1.150 – 1.199 |
| g09 | 400 – 449 | 1.200 – 1.249 |
| g10 | 450 – 499 | 1.250 – 1.299 |
| g11 | 500 – 549 | 1.300 – 1.349 |
| g12 | 550 – 599 | 1.350 – 1.399 |
| g13 | 600 – 649 | 1.400 – 1.449 |
| g14 | 650 – 699 | 1.450 – 1.499 |
| g15 | 700 – 749 | 1.500 – 1.549 |
| g16 | 750 – 799 | 1.550 – 1.599 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `olf.bulbo.I.mitral` | mismo lado | 10 | 0,05 | fija | todos | cn1 |
| `olf.bulbo.I.granulo` | mismo lado | 4 | 0,03 | fija | todos | cn1 |

### `ent.retina.{h}.nasal` — visión

Células ganglionares de la hemirretina nasal del ojo de ese lado (ve el hemicampo temporal); sus axones CRUZAN en el quiasma. Grupos ON / OFF, cada uno una lámina retinotópica.

- **Neuronas**: 1.200 por población (izquierdo `ent.retina.I.nasal`, derecho `ent.retina.D.nasal`).
- **Nervio o vía de entrada**: cn2. **Región del atlas**: `retina`.
- **Tasa basal** 8 Hz · **tasa activa** 32 Hz.
- **Disposición**: 2 grupos de 600 neuronas; cada grupo es una lámina de 25 columnas × 24 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| ON | 1.600 – 2.199 | 2.800 – 3.399 |
| OFF | 2.200 – 2.799 | 3.400 – 3.999 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `tal.lgn.D.TC` | lado contrario | 6 | 0,15 | fija | ON, OFF | cn2: cruza en el quiasma óptico |
| `mes.cs.D.superficial` | lado contrario | 4 | 0,15 | fija | ON, OFF | vía retinotectal |

### `ent.retina.{h}.temporal` — visión

Células ganglionares de la hemirretina temporal (ve el hemicampo nasal); sus axones NO cruzan. Grupos ON / OFF retinotópicos.

- **Neuronas**: 1.200 por población (izquierdo `ent.retina.I.temporal`, derecho `ent.retina.D.temporal`).
- **Nervio o vía de entrada**: cn2. **Región del atlas**: `retina`.
- **Tasa basal** 8 Hz · **tasa activa** 32 Hz.
- **Disposición**: 2 grupos de 600 neuronas; cada grupo es una lámina de 25 columnas × 24 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| ON | 4.000 – 4.599 | 5.200 – 5.799 |
| OFF | 4.600 – 5.199 | 5.800 – 6.399 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `tal.lgn.I.TC` | mismo lado | 6 | 0,15 | fija | ON, OFF | cn2: no cruza |
| `mes.cs.I.superficial` | mismo lado | 2 | 0,15 | fija | ON, OFF | vía retinotectal |

### `ent.retina.{h}.iprgc` — visión

Células ganglionares con melanopsina (luminancia ambiental): reflejo pupilar y sincronización circadiana.

- **Neuronas**: 64 por población (izquierdo `ent.retina.I.iprgc`, derecho `ent.retina.D.iprgc`).
- **Nervio o vía de entrada**: cn2. **Región del atlas**: `retina`.
- **Tasa basal** 2 Hz · **tasa activa** 25 Hz.
- **Disposición**: 64 neuronas en línea, sin grupos.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 6.400 – 6.463 | 6.464 – 6.527 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `hpt.scn.I.GABA` | mismo lado | 6 | 0,06 | fija | todos | tracto retinohipotalámico |
| `hpt.scn.D.GABA` | lado contrario | 6 | 0,06 | fija | todos | tracto retinohipotalámico |
| `mes.pretecto.I.glu` | mismo lado | 5 | 0,06 | fija | todos | cn2 -> pretecto |
| `mes.pretecto.D.glu` | lado contrario | 5 | 0,06 | fija | todos | cn2 -> pretecto |

### `ent.coclea.{h}.ganglio_espiral` — audición

Neuronas del ganglio espiral (nervio coclear), ordenadas tonotópicamente.

- **Neuronas**: 600 por población (izquierdo `ent.coclea.I.ganglio_espiral`, derecho `ent.coclea.D.ganglio_espiral`).
- **Nervio o vía de entrada**: cn8. **Región del atlas**: `coclea`.
- **Tasa basal** 10 Hz · **tasa activa** 40 Hz.
- **Disposición**: 12 grupos de 50 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| f01 | 6.528 – 6.577 | 7.128 – 7.177 |
| f02 | 6.578 – 6.627 | 7.178 – 7.227 |
| f03 | 6.628 – 6.677 | 7.228 – 7.277 |
| f04 | 6.678 – 6.727 | 7.278 – 7.327 |
| f05 | 6.728 – 6.777 | 7.328 – 7.377 |
| f06 | 6.778 – 6.827 | 7.378 – 7.427 |
| f07 | 6.828 – 6.877 | 7.428 – 7.477 |
| f08 | 6.878 – 6.927 | 7.478 – 7.527 |
| f09 | 6.928 – 6.977 | 7.528 – 7.577 |
| f10 | 6.978 – 7.027 | 7.578 – 7.627 |
| f11 | 7.028 – 7.077 | 7.628 – 7.677 |
| f12 | 7.078 – 7.127 | 7.678 – 7.727 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `pon.coclear.I.glu` | mismo lado | 8 | 0,15 | fija | todos | cn8 |

### `ent.vestibular.{h}.ganglio` — equilibrio

Neuronas del ganglio vestibular (canales semicirculares y órganos otolíticos).

- **Neuronas**: 200 por población (izquierdo `ent.vestibular.I.ganglio`, derecho `ent.vestibular.D.ganglio`).
- **Nervio o vía de entrada**: cn8. **Región del atlas**: `coclea`.
- **Tasa basal** 30 Hz · **tasa activa** 80 Hz.
- **Disposición**: 5 grupos de 40 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| canal_horizontal | 7.728 – 7.767 | 7.928 – 7.967 |
| canal_anterior | 7.768 – 7.807 | 7.968 – 8.007 |
| canal_posterior | 7.808 – 7.847 | 8.008 – 8.047 |
| utriculo | 7.848 – 7.887 | 8.048 – 8.087 |
| saculo | 7.888 – 7.927 | 8.088 – 8.127 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `pon.vestibular.I.glu` | mismo lado | 8 | 0,15 | fija | todos | cn8 |
| `cbl.X.I.granulo` | mismo lado | 2 | 0,42 | fija | todos | fibras musgosas: vestibulocerebelosa primaria (cn8) |
| `cbl.X.I.golgi` | mismo lado | 10 | 0,025 | fija | todos | fibras musgosas: vestibulocerebelosa primaria (cn8) |

### `ent.gusto.{h}.ganglios` — gusto

Aferentes gustativos (cuerda del tímpano, glosofaríngeo y vago), una línea marcada por cualidad.

- **Neuronas**: 200 por población (izquierdo `ent.gusto.I.ganglios`, derecho `ent.gusto.D.ganglios`).
- **Nervio o vía de entrada**: cn7/cn9/cn10. **Región del atlas**: `periferia`.
- **Tasa basal** 0,3 Hz · **tasa activa** 25 Hz.
- **Disposición**: 5 grupos de 40 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| dulce | 8.128 – 8.167 | 8.328 – 8.367 |
| salado | 8.168 – 8.207 | 8.368 – 8.407 |
| acido | 8.208 – 8.247 | 8.408 – 8.447 |
| amargo | 8.248 – 8.287 | 8.448 – 8.487 |
| umami | 8.288 – 8.327 | 8.488 – 8.527 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `bul.nts.I.gustativo` | mismo lado | 8 | 0,15 | fija | todos | tracto solitario |
| `bul.deglucion.I.glu` | mismo lado | 6 | 0,15 | fija | dulce, salado, umami | tracto solitario -> generador |

### `ent.tacto.{h}.cuerpo` — tacto fino

Mecanorreceptores cutáneos (neuronas del ganglio de la raíz dorsal) del hemicuerpo de ese lado, con somatotopía.

- **Neuronas**: 1.000 por población (izquierdo `ent.tacto.I.cuerpo`, derecho `ent.tacto.D.cuerpo`).
- **Nervio o vía de entrada**: columna dorsal. **Región del atlas**: `periferia`.
- **Tasa basal** 2 Hz · **tasa activa** 25 Hz.
- **Disposición**: 5 grupos de 200 neuronas; cada grupo es una lámina de 20 columnas × 10 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| pie | 8.528 – 8.727 | 9.528 – 9.727 |
| pierna | 8.728 – 8.927 | 9.728 – 9.927 |
| tronco | 8.928 – 9.127 | 9.928 – 10.127 |
| brazo | 9.128 – 9.327 | 10.128 – 10.327 |
| mano | 9.328 – 9.527 | 10.328 – 10.527 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `bul.gracil.I.glu` | mismo lado | 8 | 0,15 | fija | pie, pierna, tronco (parcial) | fascículo grácil |
| `bul.cuneiforme.I.glu` | mismo lado | 8 | 0,15 | fija | tronco (parcial), brazo, mano | fascículo cuneiforme |
| `bul.oliva.D.IO` | lado contrario | 2 | 0,04 | fija | todos | espino-olivar (cruzada) |
| `bul.lrn.I.glu` | mismo lado | 3 | 0,05 | fija | todos | espinorreticular |

### `ent.tacto.{h}.cara` — tacto fino

Mecanorreceptores de la cara (ganglio del trigémino), tres ramas.

- **Neuronas**: 450 por población (izquierdo `ent.tacto.I.cara`, derecho `ent.tacto.D.cara`).
- **Nervio o vía de entrada**: cn5. **Región del atlas**: `periferia`.
- **Tasa basal** 2 Hz · **tasa activa** 25 Hz.
- **Disposición**: 3 grupos de 150 neuronas; cada grupo es una lámina de 15 columnas × 10 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| V1_oftalmica | 10.528 – 10.677 | 10.978 – 11.127 |
| V2_maxilar | 10.678 – 10.827 | 11.128 – 11.277 |
| V3_mandibular | 10.828 – 10.977 | 11.278 – 11.427 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `pon.trigemino.I.principal` | mismo lado | 8 | 0,15 | fija | todos | cn5 |

### `ent.propio.{h}.cuerpo` — propiocepción

Husos musculares y órganos tendinosos; llegan al tálamo por la columna dorsal y al cerebelo por los tractos espinocerebelosos.

- **Neuronas**: 400 por población (izquierdo `ent.propio.I.cuerpo`, derecho `ent.propio.D.cuerpo`).
- **Nervio o vía de entrada**: columna dorsal / espinocerebeloso. **Región del atlas**: `periferia`.
- **Tasa basal** 10 Hz · **tasa activa** 40 Hz.
- **Disposición**: 5 grupos de 80 neuronas; cada grupo es una lámina de 10 columnas × 8 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| pie | 11.428 – 11.507 | 11.828 – 11.907 |
| pierna | 11.508 – 11.587 | 11.908 – 11.987 |
| tronco | 11.588 – 11.667 | 11.988 – 12.067 |
| brazo | 11.668 – 11.747 | 12.068 – 12.147 |
| mano | 11.748 – 11.827 | 12.148 – 12.227 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `bul.gracil.I.glu` | mismo lado | 4 | 0,15 | fija | pie, pierna, tronco (parcial) | fascículo grácil |
| `bul.cuneiforme.I.glu` | mismo lado | 4 | 0,15 | fija | tronco (parcial), brazo, mano | fascículo cuneiforme |
| `sal.medular.I.motoneuronas` | mismo lado | 3 | 0,03 | fija | todos | reflejo miotático (arco medular) |
| `cbl.ant.I.granulo` | mismo lado | 1,5 | 0,42 | fija | todos | fibras musgosas: espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral) |
| `cbl.VIII.I.granulo` | mismo lado | 1,5 | 0,42 | fija | todos | fibras musgosas: espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral) |
| `cbl.verm_ant.I.granulo` | mismo lado | 2,5 | 0,42 | fija | todos | fibras musgosas: espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral) |
| `cbl.verm_ant.I.golgi` | mismo lado | 10 | 0,025 | fija | todos | fibras musgosas: espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral) |
| `cbl.verm_post.I.granulo` | mismo lado | 1 | 0,42 | fija | todos | fibras musgosas: espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral) |
| `cbl.interpuesto.I.glu` | mismo lado | 4 | 0,025 | fija | todos | colaterales musgosas |
| `cbl.fastigio.I.glu` | mismo lado | 4 | 0,025 | fija | todos | colaterales musgosas |
| `bul.oliva.D.IO` | lado contrario | 3 | 0,04 | fija | todos | espino-olivar (cruzada) |
| `bul.lrn.I.glu` | mismo lado | 6 | 0,05 | fija | todos | espinorreticular |
| `cbl.zonas.I.nucleo` | mismo lado | 4 | 0,025 | fija | todos | colaterales musgosas |

### `ent.propio.{h}.mandibula` — propiocepción

Propioceptores de los músculos masticadores (núcleo mesencefálico del V).

- **Neuronas**: 60 por población (izquierdo `ent.propio.I.mandibula`, derecho `ent.propio.D.mandibula`).
- **Nervio o vía de entrada**: cn5. **Región del atlas**: `periferia`.
- **Tasa basal** 10 Hz · **tasa activa** 40 Hz.
- **Disposición**: 60 neuronas en línea, sin grupos.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 12.228 – 12.287 | 12.288 – 12.347 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `pon.trigemino.I.principal` | mismo lado | 3 | 0,05 | fija | todos | cn5 |
| `sal.masticacion.I.V` | mismo lado | 4 | 0,04 | fija | todos | reflejo mandibular (monosináptico) |

### `ent.dolor.{h}.cuerpo` — dolor

Nociceptores del hemicuerpo; la población representa la neurona de proyección del asta dorsal, cuyo axón cruza en la médula.

- **Neuronas**: 300 por población (izquierdo `ent.dolor.I.cuerpo`, derecho `ent.dolor.D.cuerpo`).
- **Nervio o vía de entrada**: espinotalámico. **Región del atlas**: `periferia`.
- **Tasa basal** 0,5 Hz · **tasa activa** 25 Hz.
- **Disposición**: 5 grupos de 60 neuronas; cada grupo es una lámina de 10 columnas × 6 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| pie | 12.348 – 12.407 | 12.648 – 12.707 |
| pierna | 12.408 – 12.467 | 12.708 – 12.767 |
| tronco | 12.468 – 12.527 | 12.768 – 12.827 |
| brazo | 12.528 – 12.587 | 12.828 – 12.887 |
| mano | 12.588 – 12.647 | 12.888 – 12.947 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `tal.vpl.D.TC` | lado contrario | 3 | 0,15 | fija | todos | tracto espinotalámico |
| `tal.il.D.TC` | lado contrario | 4 | 0,06 | fija | todos | tracto espinotalámico (medial) |
| `mes.pag.D.glu` | lado contrario | 4 | 0,06 | fija | todos | espinomesencefálico |
| `pon.pb.D.glu` | lado contrario | 5 | 0,06 | fija | todos | espinoparabraquial |
| `bul.frb.D.glu` | lado contrario | 3 | 0,05 | fija | todos | espinorreticular |
| `bul.frb.I.glu` | mismo lado | 2 | 0,05 | fija | todos | espinorreticular |
| `mes.frm.D.glu` | lado contrario | 3 | 0,05 | fija | todos | espinorreticular |
| `med.asta.I.flexora` | mismo lado | 6 | 0,15 | fija | todos | aferentes nociceptivos (arco medular) |
| `bul.oliva.D.IO` | lado contrario | 2 | 0,04 | fija | todos | espino-olivar (cruzada) |

### `ent.dolor.{h}.cara` — dolor

Nociceptores de la cara (núcleo espinal del trigémino).

- **Neuronas**: 90 por población (izquierdo `ent.dolor.I.cara`, derecho `ent.dolor.D.cara`).
- **Nervio o vía de entrada**: cn5. **Región del atlas**: `periferia`.
- **Tasa basal** 0,5 Hz · **tasa activa** 25 Hz.
- **Disposición**: 3 grupos de 30 neuronas; cada grupo es una lámina de 6 columnas × 5 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| V1_oftalmica | 12.948 – 12.977 | 13.038 – 13.067 |
| V2_maxilar | 12.978 – 13.007 | 13.068 – 13.097 |
| V3_mandibular | 13.008 – 13.037 | 13.098 – 13.127 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `bul.trigemino.I.espinal` | mismo lado | 8 | 0,15 | fija | todos | cn5 (tracto espinal) |

### `ent.calor.{h}.piel` — temperatura (calor)

Termorreceptores de calor de la piel.

- **Neuronas**: 180 por población (izquierdo `ent.calor.I.piel`, derecho `ent.calor.D.piel`).
- **Nervio o vía de entrada**: espinotalámico. **Región del atlas**: `periferia`.
- **Tasa basal** 3 Hz · **tasa activa** 25 Hz.
- **Disposición**: 6 grupos de 30 neuronas; cada grupo es una lámina de 6 columnas × 5 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| pie | 13.128 – 13.157 | 13.308 – 13.337 |
| pierna | 13.158 – 13.187 | 13.338 – 13.367 |
| tronco | 13.188 – 13.217 | 13.368 – 13.397 |
| brazo | 13.218 – 13.247 | 13.398 – 13.427 |
| mano | 13.248 – 13.277 | 13.428 – 13.457 |
| cara | 13.278 – 13.307 | 13.458 – 13.487 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `hpt.mpo.D.glu` | lado contrario | 3 | 0,05 | fija | todos | parabraquio-preóptica (abreviada) |
| `pon.pb.D.glu` | lado contrario | 4 | 0,04 | fija | todos | espinoparabraquial |
| `tal.vpmpc.D.TC` | lado contrario | 3 | 0,05 | fija | todos | tracto espinotalámico |
| `hpt.mpo.D.GABA` | lado contrario | 3 | 0,05 | fija | todos | parabraquio-preóptica (abreviada) |

### `ent.frio.{h}.piel` — temperatura (frío)

Termorreceptores de frío de la piel.

- **Neuronas**: 180 por población (izquierdo `ent.frio.I.piel`, derecho `ent.frio.D.piel`).
- **Nervio o vía de entrada**: espinotalámico. **Región del atlas**: `periferia`.
- **Tasa basal** 3 Hz · **tasa activa** 25 Hz.
- **Disposición**: 6 grupos de 30 neuronas; cada grupo es una lámina de 6 columnas × 5 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| pie | 13.488 – 13.517 | 13.668 – 13.697 |
| pierna | 13.518 – 13.547 | 13.698 – 13.727 |
| tronco | 13.548 – 13.577 | 13.728 – 13.757 |
| brazo | 13.578 – 13.607 | 13.758 – 13.787 |
| mano | 13.608 – 13.637 | 13.788 – 13.817 |
| cara | 13.638 – 13.667 | 13.818 – 13.847 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `pon.pb.D.glu` | lado contrario | 5 | 0,06 | fija | todos | espinoparabraquial |
| `tal.vpmpc.D.TC` | lado contrario | 3 | 0,05 | fija | todos | tracto espinotalámico |
| `hpt.dmh.D.glu` | lado contrario | 3 | 0,05 | fija | todos | parabraquio-hipotalámica (abreviada) |

### `ent.tacto_afectivo.{h}.piel` — tacto afectivo (fibras c)

Aferentes C táctiles (CT) de la piel con vello: responden a la caricia lenta (1-10 cm/s) y suave, mejor a la temperatura de la piel; no las hay en la palma ni en la planta.

- **Neuronas**: 120 por población (izquierdo `ent.tacto_afectivo.I.piel`, derecho `ent.tacto_afectivo.D.piel`).
- **Nervio o vía de entrada**: espinotalámico (lámina I). **Región del atlas**: `periferia`.
- **Tasa basal** 1 Hz · **tasa activa** 25 Hz.
- **Disposición**: 4 grupos de 30 neuronas; cada grupo es una lámina de 6 columnas × 5 filas con topografía (`centro=(x, y)` de `estimular` se refiere a esa lámina).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| pierna | 13.848 – 13.877 | 13.968 – 13.997 |
| tronco | 13.878 – 13.907 | 13.998 – 14.027 |
| brazo | 13.908 – 13.937 | 14.028 – 14.057 |
| cara | 13.938 – 13.967 | 14.058 – 14.087 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `tal.vpmpc.D.TC` | lado contrario | 3 | 0,05 | fija | todos | tracto espinotalámico (lámina I -> VMpo -> ínsula posterior) |
| `gb.vta.D.DA` | lado contrario | 4 | 0,05 | fija | todos | caricia -> dopamina (abreviada) |
| `sal.endo.D.oxitocina` | lado contrario | 4 | 0,06 | fija | todos | caricia -> oxitocina del paraventricular (abreviada) |
| `hpt.arc.D.POMC` | lado contrario | 3 | 0,04 | fija | todos | caricia -> opioides endógenos (abreviada) |
| `hpt.mpo.D.compania` | lado contrario | 4 | 0,05 | fija | todos | el contacto sacia la necesidad social (abreviada) |

### `ent.visceral.{h}.vago` — sensibilidad visceral

Aferentes viscerales generales: presión arterial, oxígeno, distensión gástrica y malestar visceral.

- **Neuronas**: 192 por población (izquierdo `ent.visceral.I.vago`, derecho `ent.visceral.D.vago`).
- **Nervio o vía de entrada**: cn9/cn10. **Región del atlas**: `periferia`.
- **Tasa basal** 4 Hz · **tasa activa** 25 Hz.
- **Disposición**: 4 grupos de 48 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| barorreceptores | 14.088 – 14.135 | 14.280 – 14.327 |
| quimiorreceptores_O2 | 14.136 – 14.183 | 14.328 – 14.375 |
| distension_gastrica | 14.184 – 14.231 | 14.376 – 14.423 |
| nausea_visceral | 14.232 – 14.279 | 14.424 – 14.471 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `bul.nts.I.visceral` | mismo lado | 8 | 0,15 | fija | todos | tracto solitario |

### `ent.humoral.M.sensores` — sensores humorales

Neuronas sensibles a señales de la sangre: arcuato (grelina, leptina, glucosa), OVLT y órgano subfornical (osmolaridad, angiotensina), área preóptica (temperatura), área postrema (toxinas) y quimiorreceptores centrales del bulbo (CO2/pH).

- **Neuronas**: 384 por población (línea media `ent.humoral.M.sensores`).
- **Nervio o vía de entrada**: sangre / LCR. **Región del atlas**: `hypothalamus`.
- **Tasa basal** 5 Hz · **tasa activa** 25 Hz.
- **Disposición**: 8 grupos de 48 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado M |
|---|---|
| grelina_hambre | 14.472 – 14.519 |
| leptina_saciedad | 14.520 – 14.567 |
| glucosa | 14.568 – 14.615 |
| osmolaridad | 14.616 – 14.663 |
| angiotensina_volemia | 14.664 – 14.711 |
| temperatura_central | 14.712 – 14.759 |
| toxinas_sangre | 14.760 – 14.807 |
| CO2_pH | 14.808 – 14.855 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `hpt.arc.I.AgRP` | línea media | 6 | 0,06 | fija | grelina_hambre | eminencia media |
| `hpt.arc.D.AgRP` | línea media | 6 | 0,06 | fija | grelina_hambre | eminencia media |
| `hpt.lh.I.ORX` | línea media | 3 | 0,05 | fija | grelina_hambre | — |
| `hpt.lh.D.ORX` | línea media | 3 | 0,05 | fija | grelina_hambre | — |
| `sal.endo.I.GHRH` | línea media | 4 | 0,05 | fija | grelina_hambre | — |
| `sal.endo.D.GHRH` | línea media | 4 | 0,05 | fija | grelina_hambre | — |
| `hpt.arc.I.POMC` | línea media | 6 | 0,06 | fija | leptina_saciedad | eminencia media |
| `hpt.arc.D.POMC` | línea media | 6 | 0,06 | fija | leptina_saciedad | eminencia media |
| `hpt.arc.I.POMC` | línea media | 3 | 0,05 | fija | glucosa | — |
| `hpt.arc.D.POMC` | línea media | 3 | 0,05 | fija | glucosa | — |
| `hpt.vmh.I.glu` | línea media | 4 | 0,05 | fija | glucosa | — |
| `hpt.vmh.D.glu` | línea media | 4 | 0,05 | fija | glucosa | — |
| `sal.endo.I.somatostatina` | línea media | 3 | 0,05 | fija | glucosa | — |
| `sal.endo.D.somatostatina` | línea media | 3 | 0,05 | fija | glucosa | — |
| `hpt.mnpo.I.glu` | línea media | 6 | 0,06 | fija | osmolaridad, angiotensina_volemia | lámina terminal |
| `hpt.mnpo.D.glu` | línea media | 6 | 0,06 | fija | osmolaridad, angiotensina_volemia | lámina terminal |
| `sal.endo.I.vasopresina` | línea media | 4 | 0,06 | fija | osmolaridad | — |
| `sal.endo.D.vasopresina` | línea media | 4 | 0,06 | fija | osmolaridad | — |
| `hpt.mpo.I.GABA` | línea media | 10 | 0,06 | fija | temperatura_central | — |
| `hpt.mpo.D.GABA` | línea media | 10 | 0,06 | fija | temperatura_central | — |
| `hpt.mpo.I.glu` | línea media | 6 | 0,06 | fija | temperatura_central | — |
| `hpt.mpo.D.glu` | línea media | 6 | 0,06 | fija | temperatura_central | — |
| `bul.nts.I.visceral` | línea media | 4 | 0,06 | fija | toxinas_sangre | área postrema |
| `bul.nts.D.visceral` | línea media | 4 | 0,06 | fija | toxinas_sangre | área postrema |
| `bul.prebotzinger.I.ritmo` | línea media | 8 | 0,04 | fija | CO2_pH | quimiorreceptores centrales |
| `bul.prebotzinger.D.ritmo` | línea media | 8 | 0,04 | fija | CO2_pH | quimiorreceptores centrales |
| `bul.rvlm.I.glu` | línea media | 3 | 0,04 | fija | CO2_pH | — |
| `bul.rvlm.D.glu` | línea media | 3 | 0,04 | fija | CO2_pH | — |
| `pon.lc.I.NA` | línea media | 3 | 0,04 | fija | CO2_pH | — |
| `pon.lc.D.NA` | línea media | 3 | 0,04 | fija | CO2_pH | — |

### `ent.tendon.{h}.cuerpo` — fuerza muscular (órganos tendinosos)

Órganos tendinosos de Golgi (fibras Ib): la fuerza que soporta cada músculo; la que produce su
propia contracción se filtra en la médula (inhibición presináptica).

- **Neuronas**: 400 por población (izquierdo `ent.tendon.I.cuerpo`, derecho `ent.tendon.D.cuerpo`).
- **Nervio o vía de entrada**: columna dorsal / espinocerebeloso. **Región del atlas**: `periferia`.
- **Tasa basal** 0,2 Hz · **tasa activa** 25 Hz.
- **Disposición**: 20 grupos de 20 neuronas sin orden interno (cada grupo es un canal marcado).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| dedos_pie_flexor | 14.856 – 14.875 | 15.256 – 15.275 |
| dedos_pie_extensor | 14.876 – 14.895 | 15.276 – 15.295 |
| tobillo_flexor | 14.896 – 14.915 | 15.296 – 15.315 |
| tobillo_extensor | 14.916 – 14.935 | 15.316 – 15.335 |
| rodilla_flexor | 14.936 – 14.955 | 15.336 – 15.355 |
| rodilla_extensor | 14.956 – 14.975 | 15.356 – 15.375 |
| cadera_flexor | 14.976 – 14.995 | 15.376 – 15.395 |
| cadera_extensor | 14.996 – 15.015 | 15.396 – 15.415 |
| tronco_flexor | 15.016 – 15.035 | 15.416 – 15.435 |
| tronco_extensor | 15.036 – 15.055 | 15.436 – 15.455 |
| cuello_flexor | 15.056 – 15.075 | 15.456 – 15.475 |
| cuello_extensor | 15.076 – 15.095 | 15.476 – 15.495 |
| hombro_flexor | 15.096 – 15.115 | 15.496 – 15.515 |
| hombro_extensor | 15.116 – 15.135 | 15.516 – 15.535 |
| codo_flexor | 15.136 – 15.155 | 15.536 – 15.555 |
| codo_extensor | 15.156 – 15.175 | 15.556 – 15.575 |
| muneca_flexor | 15.176 – 15.195 | 15.576 – 15.595 |
| muneca_extensor | 15.196 – 15.215 | 15.596 – 15.615 |
| dedos_mano_flexor | 15.216 – 15.235 | 15.616 – 15.635 |
| dedos_mano_extensor | 15.236 – 15.255 | 15.636 – 15.655 |

**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad respecto del lado del receptor):

| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |
|---|---|---:|---:|---|---|---|
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | dedos_pie_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | dedos_pie_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | dedos_pie_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | tobillo_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | tobillo_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | tobillo_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | rodilla_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | rodilla_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | rodilla_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | cadera_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | cadera_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | cadera_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | tronco_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | tronco_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | tronco_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | cuello_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | cuello_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | cuello_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | hombro_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | hombro_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | hombro_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | codo_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | codo_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | codo_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | muneca_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | muneca_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | muneca_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | dedos_mano_extensor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | dedos_mano_extensor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | dedos_mano_extensor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | dedos_pie_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | dedos_pie_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | dedos_pie_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | tobillo_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | tobillo_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | tobillo_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | rodilla_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | rodilla_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | rodilla_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | cadera_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | cadera_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | cadera_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | tronco_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | tronco_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | tronco_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | cuello_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | cuello_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | cuello_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | hombro_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | hombro_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | hombro_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | codo_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | codo_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | codo_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | muneca_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | muneca_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | muneca_flexor | espino-olivar (cruzada): el error que la microzona corrige |
| `med.premotora.I.glu` | mismo lado | 6 | 0,15 | fija | dedos_mano_flexor | Ib: excita al antagonista del músculo cargado |
| `med.ia.I.GABA` | mismo lado | 6 | 0,15 | fija | dedos_mano_flexor | Ib: inhibición autógena del músculo cargado |
| `bul.oliva.D.zonas` | lado contrario | 4 | 0,075 | fija | dedos_mano_flexor | espino-olivar (cruzada): el error que la microzona corrige |

## 2. Neuronas de salida (efectoras)

Su tasa de disparo se interpreta así: en las **motoneuronas**, más disparo = más contracción del músculo de su grupo; en las **preganglionares autónomas**, más disparo = más actividad del efector (más constricción pupilar, más frecuencia cardiaca en el simpático, más frenado en el vago cardiaco…); en las **neuroendocrinas**, más disparo = más liberación de su hormona.

| Sistema | Población | Tipo | Nervio o vía de salida | Neuronas (I + D) | Grupos | Tasa de reposo (Hz) |
|---|---|---|---|---:|---:|---:|
| Movimientos oculares | `sal.ocular.{h}.III` | motoneurona inferior | cn3 | 240 | 5 | 6 |
| Movimientos oculares | `sal.ocular.{h}.IV` | motoneurona inferior | cn4 | 48 | 1 | 6 |
| Movimientos oculares | `sal.ocular.{h}.VI` | motoneurona inferior | cn6 | 64 | 1 | 6 |
| Masticación | `sal.masticacion.{h}.V` | motoneurona inferior | cn5 | 160 | 2 | 3 |
| Mímica facial | `sal.facial.{h}.VII` | motoneurona inferior | cn7 | 240 | 2 | 3 |
| Deglución y fonación | `sal.faringe.{h}.ambiguo` | motoneurona inferior | cn9/cn10 | 160 | 2 | 3 |
| Cuello y hombro | `sal.cuello.{h}.XI` | motoneurona inferior | cn11 | 120 | 2 | 3 |
| Lengua | `sal.lengua.{h}.XII` | motoneurona inferior | cn12 | 160 | 2 | 3 |
| Musculatura del cuerpo | `sal.medular.{h}.motoneuronas` | motoneurona inferior | cst | 1.600 | 20 | 3 |
| Respiración | `sal.respiracion.{h}.frenico` | motoneurona inferior | nervio frénico | 80 | 1 | 3 |
| Sistema nervioso autónomo | `sal.auto.{h}.edinger_westphal` | neurona preganglionar autónoma | cn3 | 64 | 2 | 3 |
| Sistema nervioso autónomo | `sal.auto.{h}.salivatorio` | neurona preganglionar autónoma | cn7/cn9 | 96 | 3 | 3 |
| Sistema nervioso autónomo | `sal.auto.{h}.vago_dorsal` | neurona preganglionar autónoma | cn10 | 160 | 2 | 3 |
| Sistema nervioso autónomo | `sal.auto.{h}.vago_cardiaco` | neurona preganglionar autónoma | cn10 | 64 | 1 | 3 |
| Sistema nervioso autónomo | `sal.auto.{h}.simpatico` | neurona preganglionar autónoma | columna intermediolateral | 288 | 6 | 3 |
| Sistema nervioso autónomo | `sal.auto.{h}.sacro` | neurona preganglionar autónoma | parasimpático sacro | 48 | 1 | 3 |
| Salida neuroendocrina | `sal.endo.{h}.CRH` | neurona parvocelular de CRH | eminencia media | 80 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.TRH` | neurona neuroendocrina | eminencia media | 48 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.GnRH` | neurona neuroendocrina | eminencia media | 48 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.GHRH` | neurona neuroendocrina | eminencia media | 48 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.somatostatina` | neurona neuroendocrina | eminencia media | 48 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.TIDA` | neurona neuroendocrina | eminencia media | 48 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.vasopresina` | neurona magnocelular | neurohipófisis | 96 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.{h}.oxitocina` | neurona magnocelular | neurohipófisis | 96 | 1 | 2 |
| Salida neuroendocrina | `sal.endo.M.pineal` | neurona neuroendocrina | glándula pineal | 48 | 1 | 2 |
| | | | **Total** | **4.152** | | |

Neuronas por sistema: Movimientos oculares 352, Masticación 160, Mímica facial 240, Deglución y fonación 160, Cuello y hombro 120, Lengua 160, Musculatura del cuerpo 1.600, Respiración 80, Sistema nervioso autónomo 720, Salida neuroendocrina 560.

### `sal.ocular.{h}.III` — movimientos oculares

Núcleo oculomotor: músculos extraoculares y elevador del párpado.

- **Neuronas**: 120 por población (izquierdo `sal.ocular.I.III`, derecho `sal.ocular.D.III`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 6 Hz.
- **Nervio o vía de salida**: cn3. **Región del atlas**: `midbrain`.
- **Disposición**: 5 grupos de 24 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| recto_superior | 1.618.328 – 1.618.351 | 1.618.448 – 1.618.471 |
| recto_inferior | 1.618.352 – 1.618.375 | 1.618.472 – 1.618.495 |
| recto_medial | 1.618.376 – 1.618.399 | 1.618.496 – 1.618.519 |
| oblicuo_inferior | 1.618.400 – 1.618.423 | 1.618.520 – 1.618.543 |
| elevador_parpado | 1.618.424 – 1.618.447 | 1.618.544 – 1.618.567 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.ocular.I.III`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `pon.frpp.D.exc` | lado contrario | 12 | excitadora (AMPA+NMDA) | 0,1 | fija | recto_medial | fascículo longitudinal medial |
| `pon.frpp.I.inh` | mismo lado | 8 | inhibidora (GABA-A) | 0,2 | fija | recto_medial | inhibición del antagonista |
| `mes.frm.I.glu` | mismo lado | 5 | excitadora (AMPA+NMDA) | 0,04 | fija | recto_superior, recto_inferior | mirada vertical |
| `mes.frm.I.glu` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | oblicuo_inferior, elevador_parpado | mirada vertical y párpado |
| `pon.vestibular.I.glu` (tramo 0–20 % del eje) | mismo lado | 10 | excitadora (AMPA+NMDA) | 0,1 | fija | recto_medial | reflejo vestíbulo-ocular |
| `pon.vestibular.D.glu` (tramo 20–60 % del eje) | lado contrario | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | recto_superior, recto_inferior | reflejo vestíbulo-ocular |

### `sal.ocular.{h}.IV` — movimientos oculares

Núcleo troclear: oblicuo superior (el nervio decusa: mueve el ojo contrario).

- **Neuronas**: 24 por población (izquierdo `sal.ocular.I.IV`, derecho `sal.ocular.D.IV`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 6 Hz.
- **Nervio o vía de salida**: cn4. **Región del atlas**: `midbrain`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.618.568 – 1.618.591 | 1.618.592 – 1.618.615 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.ocular.I.IV`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `mes.frm.I.glu` | mismo lado | 5 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | mirada vertical |
| `pon.vestibular.D.glu` (tramo 20–60 % del eje) | lado contrario | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | reflejo vestíbulo-ocular |

### `sal.ocular.{h}.VI` — movimientos oculares

Núcleo abducens: recto lateral (abducción del ojo de ese lado).

- **Neuronas**: 32 por población (izquierdo `sal.ocular.I.VI`, derecho `sal.ocular.D.VI`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 6 Hz.
- **Nervio o vía de salida**: cn6. **Región del atlas**: `pons`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.618.616 – 1.618.647 | 1.618.648 – 1.618.679 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.ocular.I.VI`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `pon.frpp.I.exc` | mismo lado | 14 | excitadora (AMPA+NMDA) | 0,1 | fija | todos | mirada horizontal |
| `pon.frpp.D.inh` | lado contrario | 10 | inhibidora (GABA-A) | 0,2 | fija | todos | inhibición del antagonista |
| `pon.vestibular.D.glu` (tramo 0–20 % del eje) | lado contrario | 12 | excitadora (AMPA+NMDA) | 0,1 | fija | todos | reflejo vestíbulo-ocular |

### `sal.masticacion.{h}.V` — masticación

Núcleo motor del trigémino: músculos de la masticación.

- **Neuronas**: 80 por población (izquierdo `sal.masticacion.I.V`, derecho `sal.masticacion.D.V`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn5. **Región del atlas**: `pons`.
- **Disposición**: 2 grupos de 40 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| cierre_mandibula | 1.618.680 – 1.618.719 | 1.618.760 – 1.618.799 |
| apertura_mandibula | 1.618.720 – 1.618.759 | 1.618.800 – 1.618.839 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.masticacion.I.V`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `ent.propio.I.mandibula` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | cierre_mandibula | reflejo mandibular (monosináptico) |
| `ctx.m1.I.L5_ET` (tramo 82–88 % del eje) | mismo lado | 6 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar (bilateral) |
| `ctx.m1.D.L5_ET` (tramo 82–88 % del eje) | lado contrario | 6 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar (bilateral) |
| `bul.frb.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | patrones orofaciales |
| `bul.deglucion.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | cierre_mandibula | deglución |

### `sal.facial.{h}.VII` — mímica facial

Núcleo motor del facial: mímica (la mitad superior recibe corteza bilateral).

- **Neuronas**: 120 por población (izquierdo `sal.facial.I.VII`, derecho `sal.facial.D.VII`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn7. **Región del atlas**: `pons`.
- **Disposición**: 2 grupos de 60 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| cara_superior | 1.618.840 – 1.618.899 | 1.618.960 – 1.619.019 |
| cara_inferior | 1.618.900 – 1.618.959 | 1.619.020 – 1.619.079 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.facial.I.VII`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `bul.trigemino.I.espinal` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | cara_superior | reflejo corneal |
| `bul.trigemino.D.espinal` | lado contrario | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | cara_superior | reflejo corneal (consensual) |
| `ctx.m1.D.L5_ET` (tramo 70–82 % del eje) | lado contrario | 10 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | cara_inferior | corticobulbar (cara inferior: solo contralateral) |
| `ctx.m1.D.L5_ET` (tramo 70–82 % del eje) | lado contrario | 6 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | cara_superior | corticobulbar (cara superior: bilateral) |
| `ctx.m1.I.L5_ET` (tramo 70–82 % del eje) | mismo lado | 6 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | cara_superior | corticobulbar (cara superior: bilateral) |
| `bul.frb.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | patrones orofaciales |
| `pon.frp.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | cara_superior | parpadeo / sobresalto |

### `sal.faringe.{h}.ambiguo` — deglución y fonación

Núcleo ambiguo: faringe y laringe (deglución y fonación).

- **Neuronas**: 80 por población (izquierdo `sal.faringe.I.ambiguo`, derecho `sal.faringe.D.ambiguo`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn9/cn10. **Región del atlas**: `medulla`.
- **Disposición**: 2 grupos de 40 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| faringe | 1.619.080 – 1.619.119 | 1.619.160 – 1.619.199 |
| laringe | 1.619.120 – 1.619.159 | 1.619.200 – 1.619.239 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.faringe.I.ambiguo`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `bul.prebotzinger.I.ritmo` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | laringe | — |
| `ctx.m1.I.L5_ET` (tramo 94–100 % del eje) | mismo lado | 6 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar (bilateral) |
| `ctx.m1.D.L5_ET` (tramo 94–100 % del eje) | lado contrario | 6 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar (bilateral) |
| `bul.frb.I.glu` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | patrones orofaciales |
| `bul.deglucion.I.glu` | mismo lado | 12 | excitadora (AMPA+NMDA) | 0,125 | fija | faringe | deglución |
| `bul.deglucion.D.glu` | lado contrario | 12 | excitadora (AMPA+NMDA) | 0,125 | fija | faringe | deglución |
| `mes.pag.I.glu` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | laringe | vocalización |

### `sal.cuello.{h}.XI` — cuello y hombro

Núcleo del accesorio: esternocleidomastoideo y trapecio.

- **Neuronas**: 60 por población (izquierdo `sal.cuello.I.XI`, derecho `sal.cuello.D.XI`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn11. **Región del atlas**: `medula_espinal`.
- **Disposición**: 2 grupos de 30 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| esternocleidomastoideo | 1.619.240 – 1.619.269 | 1.619.300 – 1.619.329 |
| trapecio | 1.619.270 – 1.619.299 | 1.619.330 – 1.619.359 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.cuello.I.XI`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `mes.cs.D.profundo` | lado contrario | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | tectoespinal (cruzado) |
| `pon.vestibular.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | vestibuloespinal medial |
| `pon.vestibular.D.glu` | lado contrario | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | vestibuloespinal medial |
| `ctx.m1.I.L5_ET` (tramo 35–42 % del eje) | mismo lado | 5 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar |
| `ctx.m1.D.L5_ET` (tramo 35–42 % del eje) | lado contrario | 3 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar |

### `sal.lengua.{h}.XII` — lengua

Núcleo del hipogloso: musculatura de la lengua.

- **Neuronas**: 80 por población (izquierdo `sal.lengua.I.XII`, derecho `sal.lengua.D.XII`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn12. **Región del atlas**: `medulla`.
- **Disposición**: 2 grupos de 40 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| protrusion | 1.619.360 – 1.619.399 | 1.619.440 – 1.619.479 |
| retraccion | 1.619.400 – 1.619.439 | 1.619.480 – 1.619.519 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.lengua.I.XII`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `bul.prebotzinger.I.ritmo` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | protrusion | — |
| `ctx.m1.D.L5_ET` (tramo 88–94 % del eje) | lado contrario | 8 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar (predominio contralateral) |
| `ctx.m1.I.L5_ET` (tramo 88–94 % del eje) | mismo lado | 2 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | corticobulbar |
| `bul.frb.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | patrones orofaciales |
| `bul.deglucion.I.glu` | mismo lado | 6 | excitadora (AMPA+NMDA) | 0,075 | fija | retraccion | deglución |

### `sal.medular.{h}.motoneuronas` — musculatura del cuerpo

Motoneuronas alfa del asta anterior, un par flexor/extensor por segmento corporal, en orden somatotópico.

- **Neuronas**: 800 por población (izquierdo `sal.medular.I.motoneuronas`, derecho `sal.medular.D.motoneuronas`).
- **Tipo celular**: `MOTO_S` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Homeostasis**: ninguna en el adulto (el desarrollo calibra su punto de trabajo y se queda así), para que pueda sostener durante horas el tono que le piden (frío, fiebre).
- **Nervio o vía de salida**: cst. **Región del atlas**: `medula_espinal`.
- **Disposición**: 20 grupos de 40 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| dedos_pie_flexor | 1.619.520 – 1.619.559 | 1.620.320 – 1.620.359 |
| dedos_pie_extensor | 1.619.560 – 1.619.599 | 1.620.360 – 1.620.399 |
| tobillo_flexor | 1.619.600 – 1.619.639 | 1.620.400 – 1.620.439 |
| tobillo_extensor | 1.619.640 – 1.619.679 | 1.620.440 – 1.620.479 |
| rodilla_flexor | 1.619.680 – 1.619.719 | 1.620.480 – 1.620.519 |
| rodilla_extensor | 1.619.720 – 1.619.759 | 1.620.520 – 1.620.559 |
| cadera_flexor | 1.619.760 – 1.619.799 | 1.620.560 – 1.620.599 |
| cadera_extensor | 1.619.800 – 1.619.839 | 1.620.600 – 1.620.639 |
| tronco_flexor | 1.619.840 – 1.619.879 | 1.620.640 – 1.620.679 |
| tronco_extensor | 1.619.880 – 1.619.919 | 1.620.680 – 1.620.719 |
| cuello_flexor | 1.619.920 – 1.619.959 | 1.620.720 – 1.620.759 |
| cuello_extensor | 1.619.960 – 1.619.999 | 1.620.760 – 1.620.799 |
| hombro_flexor | 1.620.000 – 1.620.039 | 1.620.800 – 1.620.839 |
| hombro_extensor | 1.620.040 – 1.620.079 | 1.620.840 – 1.620.879 |
| codo_flexor | 1.620.080 – 1.620.119 | 1.620.880 – 1.620.919 |
| codo_extensor | 1.620.120 – 1.620.159 | 1.620.920 – 1.620.959 |
| muneca_flexor | 1.620.160 – 1.620.199 | 1.620.960 – 1.620.999 |
| muneca_extensor | 1.620.200 – 1.620.239 | 1.621.000 – 1.621.039 |
| dedos_mano_flexor | 1.620.240 – 1.620.279 | 1.621.040 – 1.621.079 |
| dedos_mano_extensor | 1.620.280 – 1.620.319 | 1.621.080 – 1.621.119 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.medular.I.motoneuronas`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `mes.cs.D.profundo` | lado contrario | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | cuello_flexor, cuello_extensor | tectoespinal (cruzado) |
| `ent.propio.I.cuerpo` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | reflejo miotático (arco medular) |
| `pon.vestibular.I.glu` (tramo 60–100 % del eje) | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,03 | fija | dedos_pie_extensor, tobillo_extensor, rodilla_extensor, cadera_extensor, tronco_extensor, cuello_extensor, hombro_extensor, codo_extensor, muneca_extensor, dedos_mano_extensor | vestibuloespinal lateral |
| `ctx.premotor.D.L5_ET` (tramo 0–70 % del eje) | lado contrario | 3,5 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (cruzado en la decusación piramidal) |
| `ctx.premotor.I.L5_ET` (tramo 0–70 % del eje) | mismo lado | 0,5 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (directo, no cruzado) |
| `ctx.sma.D.L5_ET` (tramo 0–70 % del eje) | lado contrario | 3,5 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (cruzado en la decusación piramidal) |
| `ctx.sma.I.L5_ET` (tramo 0–70 % del eje) | mismo lado | 0,5 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (directo, no cruzado) |
| `ctx.s1.D.L5_ET` (tramo 0–70 % del eje) | lado contrario | 1,8 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (cruzado en la decusación piramidal) |
| `ctx.s1.I.L5_ET` (tramo 0–70 % del eje) | mismo lado | 0,2 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (directo, no cruzado) |
| `ctx.spl.D.L5_ET` (tramo 0–70 % del eje) | lado contrario | 0,9 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (cruzado en la decusación piramidal) |
| `ctx.spl.I.L5_ET` (tramo 0–70 % del eje) | mismo lado | 0,1 | excitadora (AMPA+NMDA) | 0,04 | hebbiana (STDP) | todos | cst (directo, no cruzado) |
| `mes.rojo.D.magno` | lado contrario | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | codo_flexor, muneca_flexor, dedos_mano_flexor | rubroespinal (cruzado) |
| `pon.frp.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | cadera_extensor, tronco_extensor, cuello_extensor, hombro_extensor | reticuloespinal pontino |
| `pon.frp.D.glu` | lado contrario | 2 | excitadora (AMPA+NMDA) | 0,03 | fija | cadera_extensor, tronco_extensor, cuello_extensor, hombro_extensor | reticuloespinal pontino |
| `bul.frb.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | cadera_flexor, tronco_flexor, cuello_flexor, hombro_flexor | reticuloespinal bulbar |
| `bul.frb.D.glu` | lado contrario | 2 | excitadora (AMPA+NMDA) | 0,03 | fija | cadera_flexor, tronco_flexor, cuello_flexor, hombro_flexor | reticuloespinal bulbar |
| `med.asta.I.flexora` (tramo 0–36 % del eje) | mismo lado | 10 | excitadora (AMPA+NMDA) | 0,188 | fija | tobillo_flexor, rodilla_flexor, cadera_flexor | reflejo flexor de retirada |
| `med.asta.I.inhibidora` (tramo 0–36 % del eje) | mismo lado | 8 | inhibidora (GABA-A) | 0,2 | fija | tobillo_extensor, rodilla_extensor, cadera_extensor | inhibición recíproca |
| `med.asta.I.flexora` (tramo 64–100 % del eje) | mismo lado | 10 | excitadora (AMPA+NMDA) | 0,188 | fija | hombro_flexor, codo_flexor, muneca_flexor | reflejo flexor de retirada |
| `med.asta.I.inhibidora` (tramo 64–100 % del eje) | mismo lado | 8 | inhibidora (GABA-A) | 0,2 | fija | hombro_extensor, codo_extensor, muneca_extensor | inhibición recíproca |
| `med.asta.D.flexora` (tramo 0–36 % del eje) | lado contrario | 6 | excitadora (AMPA+NMDA) | 0,15 | fija | rodilla_extensor, cadera_extensor | reflejo de extensión cruzada |
| `med.premotora.I.glu` (dedos_pie_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | dedos_pie_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (dedos_pie_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | dedos_pie_extensor | inhibición recíproca |
| `med.premotora.I.glu` (tobillo_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | tobillo_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (tobillo_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | tobillo_extensor | inhibición recíproca |
| `med.premotora.I.glu` (rodilla_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | rodilla_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (rodilla_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | rodilla_extensor | inhibición recíproca |
| `med.premotora.I.glu` (cadera_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | cadera_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (cadera_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | cadera_extensor | inhibición recíproca |
| `med.premotora.I.glu` (tronco_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | tronco_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (tronco_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | tronco_extensor | inhibición recíproca |
| `med.premotora.I.glu` (cuello_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | cuello_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (cuello_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | cuello_extensor | inhibición recíproca |
| `med.premotora.I.glu` (hombro_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | hombro_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (hombro_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | hombro_extensor | inhibición recíproca |
| `med.premotora.I.glu` (codo_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | codo_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (codo_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | codo_extensor | inhibición recíproca |
| `med.premotora.I.glu` (muneca_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | muneca_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (muneca_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | muneca_extensor | inhibición recíproca |
| `med.premotora.I.glu` (dedos_mano_flexor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | dedos_mano_flexor | premotora -> su músculo |
| `med.ia.I.GABA` (dedos_mano_flexor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | dedos_mano_extensor | inhibición recíproca |
| `med.premotora.I.glu` (dedos_pie_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | dedos_pie_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (dedos_pie_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | dedos_pie_flexor | inhibición recíproca |
| `med.premotora.I.glu` (tobillo_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | tobillo_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (tobillo_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | tobillo_flexor | inhibición recíproca |
| `med.premotora.I.glu` (rodilla_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | rodilla_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (rodilla_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | rodilla_flexor | inhibición recíproca |
| `med.premotora.I.glu` (cadera_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | cadera_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (cadera_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | cadera_flexor | inhibición recíproca |
| `med.premotora.I.glu` (tronco_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | tronco_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (tronco_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | tronco_flexor | inhibición recíproca |
| `med.premotora.I.glu` (cuello_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | cuello_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (cuello_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | cuello_flexor | inhibición recíproca |
| `med.premotora.I.glu` (hombro_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | hombro_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (hombro_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | hombro_flexor | inhibición recíproca |
| `med.premotora.I.glu` (codo_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | codo_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (codo_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | codo_flexor | inhibición recíproca |
| `med.premotora.I.glu` (muneca_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | muneca_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (muneca_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | muneca_flexor | inhibición recíproca |
| `med.premotora.I.glu` (dedos_mano_extensor) | mismo lado | 20 | excitadora (AMPA+NMDA) | 0,125 | fija | dedos_mano_extensor | premotora -> su músculo |
| `med.ia.I.GABA` (dedos_mano_extensor) | mismo lado | 6 | inhibidora (GABA-A) | 0,2 | fija | dedos_mano_flexor | inhibición recíproca |

### `sal.respiracion.{h}.frenico` — respiración

Motoneuronas frénicas (diafragma).

- **Neuronas**: 40 por población (izquierdo `sal.respiracion.I.frenico`, derecho `sal.respiracion.D.frenico`).
- **Tipo celular**: `MOTO` — motoneurona inferior (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: nervio frénico. **Región del atlas**: `medula_espinal`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.621.120 – 1.621.159 | 1.621.160 – 1.621.199 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.respiracion.I.frenico`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `bul.prebotzinger.I.ritmo` | mismo lado | 10 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | bulboespinal respiratoria |
| `bul.prebotzinger.D.ritmo` | lado contrario | 10 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | bulboespinal respiratoria |

### `sal.auto.{h}.edinger_westphal` — sistema nervioso autónomo

Núcleo de Edinger-Westphal (parasimpático): pupila y cristalino.

- **Neuronas**: 32 por población (izquierdo `sal.auto.I.edinger_westphal`, derecho `sal.auto.D.edinger_westphal`).
- **Tipo celular**: `PREGANG` — neurona preganglionar autónoma (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn3. **Región del atlas**: `midbrain`.
- **Disposición**: 2 grupos de 16 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| constriccion_pupilar | 1.621.200 – 1.621.215 | 1.621.232 – 1.621.247 |
| acomodacion | 1.621.216 – 1.621.231 | 1.621.248 – 1.621.263 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.auto.I.edinger_westphal`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `mes.pretecto.I.glu` | mismo lado | 8 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | reflejo fotomotor (directo y consensual) |
| `mes.pretecto.D.glu` | lado contrario | 8 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | reflejo fotomotor (directo y consensual) |

### `sal.auto.{h}.salivatorio` — sistema nervioso autónomo

Núcleos salivatorios superior e inferior (parasimpático).

- **Neuronas**: 48 por población (izquierdo `sal.auto.I.salivatorio`, derecho `sal.auto.D.salivatorio`).
- **Tipo celular**: `PREGANG` — neurona preganglionar autónoma (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn7/cn9. **Región del atlas**: `pons`.
- **Disposición**: 3 grupos de 16 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| lagrimal | 1.621.264 – 1.621.279 | 1.621.312 – 1.621.327 |
| salival_submandibular | 1.621.280 – 1.621.295 | 1.621.328 – 1.621.343 |
| salival_parotida | 1.621.296 – 1.621.311 | 1.621.344 – 1.621.359 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.auto.I.salivatorio`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `hpt.lh.I.glu` | mismo lado | 2 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `bul.trigemino.I.espinal` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | lagrimal | lagrimeo reflejo |
| `bul.nts.I.gustativo` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,05 | fija | salival_submandibular, salival_parotida | reflejo salival |

### `sal.auto.{h}.vago_dorsal` — sistema nervioso autónomo

Núcleo motor dorsal del vago (parasimpático visceral).

- **Neuronas**: 80 por población (izquierdo `sal.auto.I.vago_dorsal`, derecho `sal.auto.D.vago_dorsal`).
- **Tipo celular**: `PREGANG` — neurona preganglionar autónoma (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn10. **Región del atlas**: `medulla`.
- **Disposición**: 2 grupos de 40 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| motilidad_gastrica | 1.621.360 – 1.621.399 | 1.621.440 – 1.621.479 |
| secrecion_digestiva | 1.621.400 – 1.621.439 | 1.621.480 – 1.621.519 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.auto.I.vago_dorsal`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `amg.cem.I.GABA` | mismo lado | 3 | inhibidora (GABA-A) | 0,08 | fija | todos | — |
| `hpt.lh.I.glu` | mismo lado | 2 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | fase cefálica |
| `hpt.pvn.I.preauto` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `bul.nts.I.visceral` (tramo 50–75 % del eje) | mismo lado | 6 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | reflejo vago-vagal |

### `sal.auto.{h}.vago_cardiaco` — sistema nervioso autónomo

Neuronas cardioinhibidoras del núcleo ambiguo (bradicardia).

- **Neuronas**: 32 por población (izquierdo `sal.auto.I.vago_cardiaco`, derecho `sal.auto.D.vago_cardiaco`).
- **Tipo celular**: `PREGANG` — neurona preganglionar autónoma (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: cn10. **Región del atlas**: `medulla`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.621.520 – 1.621.551 | 1.621.552 – 1.621.583 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.auto.I.vago_cardiaco`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `bul.nts.I.visceral` (tramo 0–25 % del eje) | mismo lado | 8 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | barorreflejo |

### `sal.auto.{h}.simpatico` — sistema nervioso autónomo

Neuronas preganglionares simpáticas de la médula toracolumbar.

- **Neuronas**: 144 por población (izquierdo `sal.auto.I.simpatico`, derecho `sal.auto.D.simpatico`).
- **Tipo celular**: `PREGANG` — neurona preganglionar autónoma (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Homeostasis**: ninguna en el adulto (el desarrollo calibra su punto de trabajo y se queda así), para que pueda sostener durante horas el tono que le piden (frío, fiebre).
- **Nervio o vía de salida**: columna intermediolateral. **Región del atlas**: `medula_espinal`.
- **Disposición**: 6 grupos de 24 neuronas (un grupo por efector).

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| dilatacion_pupilar | 1.621.584 – 1.621.607 | 1.621.728 – 1.621.751 |
| cardioacelerador | 1.621.608 – 1.621.631 | 1.621.752 – 1.621.775 |
| vasoconstriccion | 1.621.632 – 1.621.655 | 1.621.776 – 1.621.799 |
| sudoracion | 1.621.656 – 1.621.679 | 1.621.800 – 1.621.823 |
| medula_adrenal | 1.621.680 – 1.621.703 | 1.621.824 – 1.621.847 |
| termogenesis | 1.621.704 – 1.621.727 | 1.621.848 – 1.621.871 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.auto.I.simpatico`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `hpt.mpo.I.glu` | mismo lado | 8 | excitadora (AMPA+NMDA) | 0,06 | fija | sudoracion | vía sudomotora (abreviada) |
| `hpt.pvn.I.preauto` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | hipotálamo-espinal |
| `bul.rvlm.I.glu` | mismo lado | 10 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | bulboespinal |
| `bul.rafe_palido.I.glu` | mismo lado | 14 | excitadora (AMPA+NMDA) | 0,1 | fija | termogenesis | bulboespinal: termogénesis |
| `bul.rafe_palido.I.glu` | mismo lado | 12 | excitadora (AMPA+NMDA) | 0,09 | fija | vasoconstriccion | bulboespinal: vasoconstricción cutánea |

### `sal.auto.{h}.sacro` — sistema nervioso autónomo

Neuronas preganglionares sacras (micción y defecación).

- **Neuronas**: 24 por población (izquierdo `sal.auto.I.sacro`, derecho `sal.auto.D.sacro`).
- **Tipo celular**: `PREGANG` — neurona preganglionar autónoma (salida). Tasa de reposo que busca la homeostasis: 3 Hz.
- **Nervio o vía de salida**: parasimpático sacro. **Región del atlas**: `medula_espinal`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.621.872 – 1.621.895 | 1.621.896 – 1.621.919 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.auto.I.sacro`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `pon.frp.I.glu` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | centro pontino de la micción |

### `sal.endo.{h}.CRH` — salida neuroendocrina

Neuronas parvocelulares de CRH del núcleo paraventricular: eje hipotálamo-hipófiso-adrenal (cortisol).

- **Neuronas**: 40 por población (izquierdo `sal.endo.I.CRH`, derecho `sal.endo.D.CRH`).
- **Tipo celular**: `CRH` — neurona parvocelular de CRH (eje del estrés). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: eminencia media. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.621.920 – 1.621.959 | 1.621.960 – 1.621.999 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.CRH`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `prb.bnst.I.GABA` | mismo lado | 8 | inhibidora (GABA-A) | 0,12 | fija | todos | estría terminal |
| `hpt.arc.I.POMC` | mismo lado | 2 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | — |
| `hpt.mpo.I.social` | mismo lado | 2 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | estrés del aislamiento |
| `bul.nts.I.visceral` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | haz noradrenérgico ascendente |
| `pon.pb.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `hpt.dmh.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `hpt.mnpo.I.glu` | mismo lado | 2 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | — |

### `sal.endo.{h}.TRH` — salida neuroendocrina

Neuronas de TRH (eje tiroideo).

- **Neuronas**: 24 por población (izquierdo `sal.endo.I.TRH`, derecho `sal.endo.D.TRH`).
- **Tipo celular**: `NEUROEND` — neurona neuroendocrina (salida). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: eminencia media. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.000 – 1.622.023 | 1.622.024 – 1.622.047 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.TRH`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `hpt.arc.I.AgRP` | mismo lado | 4 | inhibidora (GABA-A) | 0,12 | fija | todos | — |
| `hpt.arc.I.POMC` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `hpt.dmh.I.glu` | mismo lado | 4 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | frío -> eje tiroideo |

### `sal.endo.{h}.GnRH` — salida neuroendocrina

Neuronas de GnRH del área preóptica (eje gonadal).

- **Neuronas**: 24 por población (izquierdo `sal.endo.I.GnRH`, derecho `sal.endo.D.GnRH`).
- **Tipo celular**: `NEUROEND` — neurona neuroendocrina (salida). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: eminencia media. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.048 – 1.622.071 | 1.622.072 – 1.622.095 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.GnRH`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `amg.come.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,03 | fija | todos | — |
| `hpt.arc.I.AgRP` | mismo lado | 2 | inhibidora (GABA-A) | 0,12 | fija | todos | — |

### `sal.endo.{h}.GHRH` — salida neuroendocrina

Neuronas de GHRH del arcuato (hormona del crecimiento).

- **Neuronas**: 24 por población (izquierdo `sal.endo.I.GHRH`, derecho `sal.endo.D.GHRH`).
- **Tipo celular**: `NEUROEND` — neurona neuroendocrina (salida). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: eminencia media. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.096 – 1.622.119 | 1.622.120 – 1.622.143 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.GHRH`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `ent.humoral.M.sensores` (grelina_hambre) | línea media | 4 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | — |

### `sal.endo.{h}.somatostatina` — salida neuroendocrina

Neuronas de somatostatina periventriculares (frenan la GH).

- **Neuronas**: 24 por población (izquierdo `sal.endo.I.somatostatina`, derecho `sal.endo.D.somatostatina`).
- **Tipo celular**: `NEUROEND` — neurona neuroendocrina (salida). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: eminencia media. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.144 – 1.622.167 | 1.622.168 – 1.622.191 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.somatostatina`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `ent.humoral.M.sensores` (glucosa) | línea media | 3 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | — |

### `sal.endo.{h}.TIDA` — salida neuroendocrina

Neuronas dopaminérgicas tuberoinfundibulares (A12): inhiben la prolactina.

- **Neuronas**: 24 por población (izquierdo `sal.endo.I.TIDA`, derecho `sal.endo.D.TIDA`).
- **Tipo celular**: `NEUROEND` — neurona neuroendocrina (salida). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: eminencia media. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.192 – 1.622.215 | 1.622.216 – 1.622.239 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.TIDA`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|

### `sal.endo.{h}.vasopresina` — salida neuroendocrina

Neuronas magnocelulares de vasopresina (supraóptico y paraventricular).

- **Neuronas**: 48 por población (izquierdo `sal.endo.I.vasopresina`, derecho `sal.endo.D.vasopresina`).
- **Tipo celular**: `MAGNO` — neurona magnocelular (oxitocina / vasopresina). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: neurohipófisis. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.240 – 1.622.287 | 1.622.288 – 1.622.335 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.vasopresina`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `ent.humoral.M.sensores` (osmolaridad) | línea media | 4 | excitadora (AMPA+NMDA) | 0,06 | fija | todos | — |
| `hpt.mnpo.I.glu` | mismo lado | 8 | excitadora (AMPA+NMDA) | 0,05 | fija | todos | — |

### `sal.endo.{h}.oxitocina` — salida neuroendocrina

Neuronas magnocelulares de oxitocina (supraóptico y paraventricular).

- **Neuronas**: 48 por población (izquierdo `sal.endo.I.oxitocina`, derecho `sal.endo.D.oxitocina`).
- **Tipo celular**: `MAGNO` — neurona magnocelular (oxitocina / vasopresina). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: neurohipófisis. **Región del atlas**: `hypothalamus`.

| Grupo | Índices lado I | Índices lado D |
|---|---|---|
| (población completa) | 1.622.336 – 1.622.383 | 1.622.384 – 1.622.431 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.I.oxitocina`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `hpt.mnpo.I.glu` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `bul.nts.I.visceral` | mismo lado | 3 | excitadora (AMPA+NMDA) | 0,04 | fija | todos | — |
| `ent.tacto_afectivo.D.piel` | lado contrario | 4 | excitadora (AMPA+NMDA) | 0,06 | fija | todos | caricia -> oxitocina del paraventricular (abreviada) |

### `sal.endo.M.pineal` — salida neuroendocrina

Salida pineal (melatonina); activa en oscuridad.

- **Neuronas**: 48 por población (línea media `sal.endo.M.pineal`).
- **Tipo celular**: `NEUROEND` — neurona neuroendocrina (salida). Tasa de reposo que busca la homeostasis: 2 Hz.
- **Nervio o vía de salida**: glándula pineal. **Región del atlas**: `pineal`.

| Grupo | Índices lado M |
|---|---|
| (población completa) | 1.622.432 – 1.622.479 |

**Aferencias** (qué poblaciones pueden gobernar a `sal.endo.M.pineal`; lateralidad respecto del lado de la salida):

| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |
|---|---|---:|---|---:|---|---|---|
| `hpt.scn.I.GABA` | línea media | 8 | inhibidora (GABA-A) | 0,15 | fija | todos | SCN-PVN-simpático-pineal (abreviada) |
| `hpt.scn.D.GABA` | línea media | 8 | inhibidora (GABA-A) | 0,15 | fija | todos | SCN-PVN-simpático-pineal (abreviada) |

## 3. Salidas químicas internas (no son neuronas de salida)

Las neuronas moduladoras (dopamina, serotonina, noradrenalina, acetilcolina, histamina, orexina, péptidos) tampoco hacen sinapsis rápidas: liberan su transmisor «por volumen» sobre regiones enteras. No salen del encéfalo, así que no cuentan como salidas, pero su nivel se puede leer con `c.q.nivel('DA', 'accumbens')` o `c.q.niveles()`. Están descritas en `NEUROQUIMICA.md` y `TABLAS_NEUROQUIMICA.md`. Algunas neuronas de salida neuroendocrinas cierran además un bucle humoral: la CRH eleva el cortisol (`CORT`), la pineal la melatonina (`MEL`), y la oxitocina y la vasopresina tienen también liberación central.

## 4. Ficheros por neurona

- `entradas_neuronas.csv`: 15.656 filas, una por neurona receptora (índice global, población, lado, modalidad, grupo, columna, fila, posición x-y dentro del grupo, tasas, vía).
- `salidas_neuronas.csv`: 4.152 filas, una por neurona de salida (índice global, población, lado, sistema, grupo, posición en el grupo, tipo, tasa de reposo, vía).
- `entradas_salidas.json`: las mismas poblaciones con sus grupos, rangos de índices, destinos y aferencias.
