# Red neuronal con la organización del encéfalo humano

Una red de **8.000.000 de neuronas de impulsos** que sigue el mapa del encéfalo documentado en este proyecto ([brain-map/](brain-map/README.md)): las mismas divisiones, los mismos núcleos, las vías que los comunican (con sus cruces) y los sistemas químicos que los modulan. Es una **prueba**, en el espíritu del conectoma de la mosca pero mucho menos real: no reproduce un cerebro concreto, sino una estructura genérica parecida a la humana, para ver cómo se comporta.

Lo que la define:

- **Se cablea sola.** El «genoma» no contiene ni una sinapsis: solo dice qué poblaciones existen y quién *puede* conectarse con quién. La red nace con 0 sinapsis y crea las suyas (173 millones) con crecimiento dependiente de la actividad, sobreproducción y poda.
- **Aprende con reglas biológicas.** Sin retropropagación ni función de coste: plasticidad hebbiana (STDP) abierta por la acetilcolina y la noradrenalina, aprendizaje por refuerzo de tres factores gobernado por la **dopamina** y modulado por la **serotonina**, aprendizaje supervisado por la fibra trepadora en el cerebelo, y homeostasis.
- **Reacciona a los químicos.** 13 sustancias (dopamina, serotonina, noradrenalina, acetilcolina, histamina, orexina, opioides, oxitocina, vasopresina, CRH, cortisol, melatonina, adenosina) que se liberan y difunden por regiones, 22 receptores repartidos según el tipo celular y 22 fármacos (cocaína, anfetamina, ISRS, levodopa, haloperidol, morfina, naloxona, cafeína, benzodiacepinas, alcohol, ketamina…).
- **Entradas y salidas documentadas una por una.** 14.616 neuronas receptoras y 4.152 efectoras: [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md).

| | |
|---|---:|
| Neuronas | 8.000.000 (1/10.750 de un encéfalo humano) |
| Poblaciones | 1.059, en 86 regiones del atlas del proyecto |
| Proyecciones permitidas por el genoma | 9.033 |
| Sinapsis creadas por la red | 173.344.183 |
| Memoria / velocidad | 2,3 GB · ≈ 14 s reales por segundo simulado (CPU de 12 hilos) |

## Inicio rápido

Hace falta Python 3.10 o posterior con `numpy`, `numba` y `matplotlib`:

```powershell
pip install numpy numba matplotlib
```

Todo se ejecuta desde la raíz del repositorio. Para comprobar en un par de minutos que la red funciona (usa la red del 5 %, 400.000 neuronas; si no está guardada, la desarrolla primero):

```powershell
python pruebas/prueba_rapida.py
```

Los experimentos. El primer argumento es la **escala**: `1.0` son los 8 millones; `0.05` es la misma red con 400.000 neuronas, que va casi en tiempo real y sirve para probar.

| Orden | Qué hace | 5 % | 8 millones |
|---|---|---:|---:|
| `python experimentos/desarrollo.py 1.0` | La red nace sin sinapsis, se cablea, madura y se guarda | ≈ 1 min | 11 min |
| `python experimentos/estimulos.py 1.0 4` | Batería de 32 estímulos: ¿llega la señal adonde dice la anatomía? | ≈ 7 min | ≈ 35 min |
| `python experimentos/farmacos.py 1.0 rapido` | Matriz fármaco × sistema, parkinsonismo, analgesia, recompensa | ≈ 6 min | 33 min |
| `python experimentos/farmacos.py 1.0 dosis` | Curvas dosis-respuesta de cuatro fármacos | ≈ 3 min | 15 min |
| `python experimentos/farmacos.py 1.0 beta` | Ritmo del subtalámico, sano y con la lesión de la sustancia negra | ≈ 1 min | 11 min |
| `python experimentos/aprendizaje.py 1.0 6` | Dopamina, serotonina, acetilcolina/noradrenalina y cerebelo | ≈ 8 min | 36 min |
| `python experimentos/hemisferios.py 1.0 8 3` | Qué mantiene acompasados los dos hemisferios | ≈ 5 min | 18 min |

Tiempos en un PC de 12 hilos. Los del 5 % son aproximados: se midieron con 2 o 3 hilos mientras la red completa ocupaba el resto. `farmacos.py` con `todos` en lugar de `rapido` prueba los 22 fármacos; `aprendizaje.py 1.0 6 C` repite solo la parte C (o la A, o la B) y conserva el resto del informe.

El desarrollo guarda el cerebro adulto en `resultados/estado_adulto_<escala>/` y los demás experimentos lo reutilizan (si no existe, lo desarrollan). Cada experimento escribe un informe `resultados/<experimento>_<escala>.md`.

### Usarla desde Python

```python
from cerebro import Cerebro

c = Cerebro(escala=0.05)           # 400.000 neuronas; escala=1.0 son los 8 millones
c.desarrollar(30)                  # 30 s de vida: de 0 sinapsis al cableado completo
c.madurar()                        # paso a la fisiología adulta

c.estimular('ent.gusto.*.ganglios', grupo='dulce')     # enciende receptores (aquí, el sabor dulce)
m = c.medir(500)                                        # avanza 500 ms y mide
m.tasa('gb.vta.*.DA')                                   # Hz de las neuronas de dopamina
m.nivel('DA', 'accumbens')                              # dopamina en el accumbens (1 = nivel tónico)
c.reposo()                                              # todas las entradas a su tasa basal

c.farmaco('cocaina')                                    # uno de los 22 fármacos
c.lesionar('gb.snc.*.DA', 0.9)                          # mata el 90 % de la sustancia negra
c.leer_salidas(500)                                     # {'sal.medular.D.motoneuronas:biceps': Hz, ...}
c.guardar('mi_cerebro'); c.cargar('mi_cerebro')
```

Los nombres de las poblaciones son `división.región.lado.población` (`ctx.v1.I.L4`: capa 4 de la corteza visual primaria izquierda) y admiten comodines. Están todos en [docs/POBLACIONES.md](docs/POBLACIONES.md).

## Qué hay dentro

```
.
├── cerebro/
│   ├── genoma/          qué poblaciones existen y qué puede conectarse con qué
│   │   ├── corteza.py       36 áreas × 2 hemisferios × 9 poblaciones laminares, fascículos, comisuras
│   │   ├── subcortical.py   tálamo, ganglios basales, hipocampo, amígdala, hipotálamo, olfato…
│   │   ├── tronco.py        mesencéfalo, protuberancia, bulbo, núcleos moduladores, vías largas
│   │   ├── cerebelo.py      10 lóbulos por lado, núcleos profundos, oliva inferior
│   │   ├── entradas.py      neuronas receptoras        salidas.py   neuronas efectoras
│   │   └── quimica.py       sustancias, receptores, fármacos
│   ├── red.py           construye la red a la escala pedida
│   ├── nucleo.py        motor numérico (numba, varios hilos)
│   ├── neuroquimica.py  química por volumen y señales de aprendizaje
│   ├── simulador.py     la clase Cerebro
│   ├── documentar.py    genera docs/ a partir del genoma
│   └── interfaz/        el cuerpo: órganos de los sentidos, músculos, medio interno y protocolo para mundos externos
├── experimentos/        desarrollo, estímulos, fármacos, aprendizaje, hemisferios
├── ejemplos/            un mundo con físicas y un juego conectados a la interfaz
├── minecraft-server/    servidor de Minecraft con el mod que da a cada cerebro un cuerpo de jugador
├── pruebas/             pruebas rápidas de regresión (la red y la interfaz)
├── docs/                documentación
├── resultados/          informes, figuras y cerebros adultos guardados
└── brain-map/           base de conocimiento del encéfalo (01-anatomia … 05-recursos) y atlas 3D
```

## Los sistemas del encéfalo

| División | Neuronas | Qué incluye |
|---|---:|---|
| **Cerebelo** | 6.400.000 | 10 lóbulos por hemisferio con granulosas, Golgi, Purkinje e interneuronas moleculares; núcleos dentado, interpuesto y fastigio; oliva inferior |
| **Neocorteza** | 1.481.632 | 36 áreas por hemisferio; en cada una, capas 2/3, 4, 5 (IT y ET) y 6 más interneuronas PV, SST, VIP y Lamp5 |
| Tálamo | 21.400 | 13 núcleos de relevo, asociación e intralaminares, y el núcleo reticular |
| Ganglios basales | 21.500 | caudado, putamen y accumbens (vías directa D1 e indirecta D2), pálidos, subtalámico, sustancia negra y área tegmental ventral |
| Hipocampo y sistema olfatorio | 19.200 | giro dentado, CA3, CA1, subículo; bulbo olfatorio y corteza piriforme |
| Amígdala, claustro, habénula, prosencéfalo basal | 7.780 | núcleos basolateral y central; Ch4 (Meynert) y septum |
| Hipotálamo | 3.260 | hambre y saciedad, sed, temperatura, estrés, reloj circadiano, sueño y vigilia |
| Tronco del encéfalo y médula | 26.460 | colículos, sustancia gris periacueductal, rafe, locus coeruleus, pedunculopontino, formación reticular, relevos sensoriales, generador del ritmo respiratorio; centro de la mirada horizontal, generador de la deglución, premotor simpático térmico e interneuronas de la médula (reflejo de retirada) |
| **Entradas** | 14.616 | olfato, visión, audición, equilibrio, gusto, tacto, propiocepción, dolor, temperatura, vísceras y sensores de la sangre |
| **Salidas** | 4.152 | motoneuronas (ojos, cara, lengua, cuello, médula), sistema autónomo, hormonas, respiración |

El reparto sigue la base de conocimiento (`brain-map/`): el cerebelo tiene el 80 % de las neuronas y la corteza el 19 %. Los núcleos pequeños están sobrerrepresentados a propósito (a esta escala el locus coeruleus tendría dos neuronas).

## Neuronas de entrada y de salida

La red solo se comunica con el exterior por ellas. Están documentadas a tres niveles:

- [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md): cada población, sus grupos (un sabor, una banda de frecuencia, un músculo…), su tasa, por qué nervio entra o sale y a qué se conecta dentro.
- `docs/entradas_neuronas.csv` (14.616 filas) y `docs/salidas_neuronas.csv` (4.152 filas): **una fila por neurona**, con su índice global, población, lado, grupo y posición.
- `docs/entradas_salidas.json`: lo mismo en formato legible por programas.

| Entradas (receptoras) | Neuronas | | Salidas (efectoras) | Neuronas |
|---|---:|---|---|---:|
| Visión (retina) | 4.928 | | Motoneuronas de la médula (brazos, tronco, piernas) | 1.600 |
| Tacto fino | 2.900 | | Movimientos oculares | 352 |
| Olfato | 1.600 | | Cara, masticación, lengua, faringe, cuello | 840 |
| Audición | 1.200 | | Sistema autónomo (simpático y parasimpático) | 720 |
| Propiocepción | 920 | | Neuroendocrino (hormonas) | 560 |
| Dolor | 780 | | Respiración | 80 |
| Temperatura (calor y frío) | 720 | | | |
| Equilibrio, gusto, vísceras, sensores de la sangre | 1.568 | | | |
| **Total** | **14.616** | | **Total** | **4.152** |

## Conectarla a un mundo: la interfaz

`cerebro/interfaz/` le da a la red un cuerpo y la deja vivir en un entorno ajeno: un simulador de físicas, un juego, un robot. El mundo entrega **magnitudes físicas** (una imagen por ojo, el sonido de cada oído, la concentración de cada olor y sabor, contactos sobre la piel, ángulos de las articulaciones, el giro de la cabeza) y la interfaz las convierte en la tasa de disparo de cada neurona receptora siguiendo la topografía con la que la red se cableó. A la vuelta, las espigas de las motoneuronas son la fuerza de 76 músculos y las de las neuronas autónomas y hormonales gobiernan un medio interno (energía, agua, temperatura, respiración, cansancio, enfermedad, dolor) que la red siente por sus sensores internos. No hay canal de recompensa: lo bueno y lo malo entran por los sentidos.

```python
from cerebro import Cerebro
from cerebro.interfaz import Cuerpo

c = Cerebro(escala=0.05); c.cargar('resultados/estado_adulto_0.05')
cuerpo = Cuerpo(c)
accion = cuerpo.paso({'vista': {'imagen': imagen}, 'gusto': {'dulce': 0.8}})   # el cerebro vive 20 ms
accion['articulaciones']['codo_D']['par']                                       # lo que aplica el motor de físicas
```

Para un mundo en otro lenguaje, `python -m cerebro.interfaz` sirve el mismo `paso` por TCP con mensajes JSON. Hay dos ejemplos (`ejemplos/arena.py`, un mundo con físicas, y `ejemplos/juego_lluvia.py`, un juego) y una batería de pruebas (`python pruebas/prueba_interfaz.py`). Todo, con lo que la red hace y no hace «de fábrica» con ese cuerpo, está en [docs/INTERFAZ.md](docs/INTERFAZ.md).

![Cómo le llega una escena a la red por cada sentido](resultados/interfaz_sentidos_1.png)

**En Minecraft.** `minecraft-server/` es un servidor de Minecraft con un mod que da a cada cerebro el cuerpo de un jugador simulado. Con él, el bot:

- ve el mundo con una retina de trazado de rayos;
- oye cada sonido del juego con su dirección;
- huele animales, comida y bloques, y saborea lo que come;
- siente el dolor de cada daño en la parte del cuerpo que lo recibe;
- mueve cada articulación por separado, hombro, codo y muñeca incluidos, y puede sostener a otro bot.

Minecraft pone la física, la vida y el hambre. Cada bot es un individuo (otra semilla) de la red del 2 %, de 160.930 neuronas, que vive al ritmo del juego. Todo está en [docs/MINECRAFT.md](docs/MINECRAFT.md).

## Qué se ha medido en la red de 8 millones

Todo lo que sigue se midió en la red completa; los informes con todas las tablas están en `resultados/`. Lo que no salió también está aquí, al final de cada apartado.

### 1. Se cablea sola

La red nace con **0 sinapsis**. En 20 s de vida simulada crea 208,5 millones (sobreproducción) y la poda las deja en **173,3 millones**: 105,7 en la corteza, 64,4 en el cerebelo y 3,2 en el resto. Nadie fija un solo peso: la homeostasis lleva cada sistema a su tasa de reposo.

![Sinaptogénesis, actividad y neuromoduladores durante el desarrollo](resultados/desarrollo_1.png)

El adulto, sin estímulos, mantiene una actividad irregular sin un ritmo dominante (la potencia se reparte sobre todo entre 4 y 13 Hz), los dos hemisferios acompasados (correlación +0,25) y los neuromoduladores cerca de su nivel tónico (entre 0,97 y 1,15):

| Sistema | Hz | | Sistema | Hz |
|---|---:|---|---|---:|
| Corteza · piramidales | 3,3 | | Neuronas de dopamina | 4,3 |
| Corteza · interneuronas | 7,3 | | Neuronas de serotonina | 1,7 |
| Tálamo · relevo | 8,9 | | Locus coeruleus | 2,2 |
| Estriado (vías directa e indirecta) | ≈ 1 | | Cerebelo · granulosas | 0,3 |
| Pálido externo · subtalámico · salida | 40 · 20 · 60 | | Cerebelo · Purkinje | 40 |
| Hipocampo | 1,7 | | Motoneuronas | 3,4 |

![Actividad espontánea del cerebro adulto](resultados/raster_1.png)

Informe: [resultados/desarrollo_1.md](resultados/desarrollo_1.md).

### 2. Las secciones se comunican como dice la anatomía

Batería de 32 pruebas ([resultados/estimulos_1.md](resultados/estimulos_1.md)). En cada una se enciende un grupo de receptores, o se inyecta corriente en un núcleo, y se comprueba con 4 ensayos si la actividad cambia donde la anatomía documentada dice que debe cambiar, y si se queda quieta donde no debe.

De 192 predicciones, **162 se cumplen** con significación estadística, 27 van en la dirección correcta sin alcanzarla y 3 fallan; de los 26 controles, 24 se quedan quietos. Algunos ejemplos (tasa de disparo durante el estímulo respecto del reposo):

| Estímulo | Qué ocurre en la red |
|---|---|
| Campo visual izquierdo | geniculado lateral y V1 **derechos** ×2,7 y ×2,0; los izquierdos apenas cambian (×1,1) |
| Luz en el campo visual izquierdo, sobre fondo oscuro | mirada refleja: colículo superior derecho ×2,5 → neuronas de ráfaga de la formación reticular pontina paramediana **izquierda** ×4,4 → recto lateral izquierdo ×2,0 y recto medial derecho ×1,9 (los dos ojos miran a la izquierda); sus antagonistas, ×0,73 y ×0,74 |
| Luz en el ojo izquierdo | se contraen las dos pupilas (Edinger-Westphal ×3,2 y ×3,5); núcleo supraquiasmático ×2,5 y pineal ×0,18 |
| Giro de la cabeza a la izquierda | reflejo vestíbulo-ocular: recto lateral derecho ×1,70 y recto medial izquierdo ×1,73 (los ojos van a la derecha) |
| Tacto en la mano izquierda | cuneiforme izquierdo ×1,8 → VPL y S1 **derechos**, en la zona de la mano (×1,24 y ×1,30); la zona de la pierna y el otro lado no se mueven (×0,95 a ×1,01) |
| Dolor en el lado izquierdo | VPL ×1,6, intralaminares ×2,3 y sustancia gris periacueductal ×2,3 derechos; noradrenalina cortical ×1,2 |
| Dolor en la mano o el pie izquierdos | reflejo de retirada, sin pasar por el encéfalo: flexores del hombro, el codo y la muñeca ×2,5 a ×2,6 y extensor del codo ×0,18; con el pie, flexores de la rodilla y la cadera ×4,0 y, en la otra pierna, extensor de la rodilla ×3,0 (extensión cruzada) |
| Sabor dulce | neuronas de dopamina ×1,4–1,5; dopamina del accumbens ×1,35; generador de la deglución ×7,8, faringe ×5,5 y retracción de la lengua ×2,9 |
| Sabor amargo | habénula lateral ×1,9 → neuronas de dopamina ×0,58; dopamina del accumbens ×0,70; no se dispara la deglución |
| Presión arterial alta | vago cardiaco ×2,1 y bulbo ventrolateral rostral (presor) ×0,81 (barorreflejo); la salida simpática baja a ×0,94, sin llegar a ser significativa |
| CO2 alto | generador del ritmo respiratorio ×5,1; motoneuronas del diafragma ×5,2; locus coeruleus ×2,3 |
| Hambre (grelina) | neuronas AgRP ×3,7, POMC ×0,71, orexina ×2,3 |
| Sed | vasopresina ×5,5 |
| Frío / calor en la piel | hipotálamo dorsomedial ×2,45 / ×0,24 → rafe pálido ×1,95 / ×0,03 → salida simpática de la termogénesis ×2,2 / ×0,00; con frío, también TRH ×2,1 |
| Temperatura central alta / baja | neuronas sensibles al calor del preóptico ×3,9 / ×0,18; rafe pálido ×0,00 / ×2,9; sudoración ×1,7 / ×0,50 |
| Orden en la corteza motora izquierda | motoneuronas **derechas** ×2,5; las izquierdas, ×0,74 |
| Vía directa de los ganglios basales | pálido interno ×0,51 → tálamo motor ×2,5 a ×6,5 (desinhibición) |
| Vía indirecta | pálido externo ×0,77, subtalámico ×1,32, pálido interno ×1,15 → tálamo motor ×0,69 |
| Fibras trepadoras (oliva izquierda) | células de Purkinje **derechas** ×1,18; las izquierdas no cambian |
| Corteza entorrinal izquierda | giro dentado ×2,9, CA3 ×2,5, CA1 ×2,1, subículo ×2,2 y cuerpos mamilares ×1,9: la vía trisináptica y el arranque del circuito de Papez (con 4 ensayos solo el giro dentado alcanza la significación; ver abajo) |
| CA3 del hipocampo izquierdo | CA1 de 0,8 a 7,6 Hz → subículo de 0,4 a 15,5 Hz → cuerpos mamilares de 0,8 a 12,9 Hz → tálamo anterior ×4,5; septum lateral ×6,0 y, por la comisura, CA1 **derecho** ×1,9 |
| Neuronas de orexina (vigilia) | locus coeruleus ×1,5, rafe ×1,8, tuberomamilar ×1,6, núcleo basal ×1,5; noradrenalina y acetilcolina de la corteza ×1,4 y ×1,5 |
| Área preóptica ventrolateral (sueño) | se apagan el locus coeruleus, el rafe, el tuberomamilar, la orexina y la corteza (×0,00 a ×0,01) |

Lo que no sale:

- **Dolor y sistema autónomo.** El dolor no sube la salida simpática (×1,02). La única vía excitadora del modelo (sustancia gris periacueductal → bulbo ventrolateral rostral) es demasiado débil y la noradrenalina que libera el dolor frena algo a las neuronas preganglionares por sus receptores α2; falta el reflejo simpático de la médula. Tampoco llega a ser significativa la pausa de dopamina que el dolor debería provocar (área tegmental ventral ×0,84).
- **Sudoración con frío.** El frío también excita el bulbo ventrolateral rostral (×1,18), cuya descarga llega por igual a todos los grupos simpáticos; la termogénesis y la vasoconstricción tienen además su vía propia (rafe pálido), pero la sudoración sube con ellas (×1,56), cuando debería quedarse quieta. Es uno de los dos controles que fallan.
- **Tálamo motor del otro lado.** Con la vía directa del estriado izquierdo, el tálamo ventral lateral derecho, que hace de control, sube ×1,65. Ya subía en el cerebro adulto anterior (×1,29), sin llegar a la significación. Es el otro control que falla; no está estudiado por qué camino llega.
- **El centro de la mirada del otro lado.** Las neuronas de ráfaga de la formación reticular pontina paramediana derecha deberían frenarse cuando las izquierdas llevan los ojos a la izquierda, y no lo hacen (×1,06): reposan a 1,8 Hz y la inhibición cruzada no las baja. Los músculos antagonistas sí se relajan.
- **Olfato y corteza.** El olor no llega a las cortezas entorrinal y orbitofrontal (×0,94 y ×0,96; en el cerebro adulto anterior, ×1,24 y ×1,27 sin significación). Las dos fallan.
- **Amígdala y corteza prefrontal.** La amígdala basolateral apenas activa la corteza prefrontal ventromedial (×1,08). En este cerebro, además, sus efectos sobre el accumbens (×3,9), la orexina (×1,11) y el tálamo mediodorsal (×1,40) son del mismo tamaño que en el anterior, pero varían más de un ensayo a otro y no alcanzan la significación.
- **Final del circuito de Papez.** Con la entrada entorrinal y 4 ensayos solo el giro dentado pasa el umbral de significación (×2,9, t = 2,7): CA3, CA1, el subículo y los cuerpos mamilares suben entre ×1,9 y ×2,5 sin alcanzarlo, y el tálamo anterior, ×1,35. Repetida con 12 ensayos, la respuesta es menor y se apaga a lo largo de la cadena: pasan el giro dentado (×2,2, t = 5,8) y CA1 (×1,45, t = 2,7), CA3 se queda justo por debajo (×1,58) y el subículo (×1,44), los cuerpos mamilares (×1,25) y el tálamo anterior (×1,06) no llegan. Parte es ruido: el hipocampo en reposo alterna ratos más activos y más callados (su tasa cambia entre un 25 y un 50 % de una ventana de medio segundo a la siguiente), y esa variación pesa más cuanto más lejos del estímulo se mide. Pero en este cerebro la señal entorrinal llega además más débil al final del circuito que en el anterior, donde con 12 ensayos respondían con claridad los seis eslabones (de ×2,4 a ×1,3; t entre 3,2 y 9,3). Activado desde CA3, el circuito sí se recorre entero (tabla de arriba).
- **Respuestas débiles.** Van en la dirección correcta sin alcanzar la significación: las capas 2/3 de S1 con el tacto (×1,21; la capa 4 sí responde), la CRH con el dolor (×1,05), la relajación del extensor de la rodilla del mismo lado en la retirada del pie (×0,43, t = −2,4), los núcleos vestibulares con el giro de la cabeza (×1,06; los músculos de los ojos sí responden), el tono extensor de la pierna con los otolitos (×1,19), la salida simpática con el CO2 (×1,20) y con la presión alta (×0,94), la sudoración con calor en la piel (×1,06), la termogénesis y la vasoconstricción con la temperatura central baja (×1,16 y ×1,25, aunque el rafe pálido sube ×2,9), el cerebelo y el putamen con la orden motora (células de Golgi ×1,39, núcleo interpuesto ×1,07, vía directa del putamen ×1,36) y con las fibras musgosas (núcleo interpuesto ×1,08), el tálamo motor con la vía indirecta (×0,69, t = −2,1) y la corteza con la orexina (×1,09). Dos que en el cerebro adulto anterior eran débiles ahora pasan: V4 ante el estímulo visual (×1,33) y el reflejo vestíbulo-ocular (×1,7, desde que su vía pesa como la de la mirada).
- **Bucle motor: los dos lados no reposan igual.** Con la homeostasis congelada, como en los experimentos, las tasas de reposo del bucle motor (corteza motora, putamen, tálamo ventral lateral y motoneuronas) difieren de un lado a otro entre un 10 y un 40 %, y la diferencia cambia de un momento a otro: al empezar, el tálamo ventral lateral va a 7,0 Hz en el lado izquierdo y a 8,1 en el derecho, y las motoneuronas a 2,5 y 2,6; 5 s después, a 6,1 y 7,4, y a 2,1 y 1,6; en la prueba de la orden motora de la batería, las motoneuronas izquierdas reposaban a 3,1 Hz y las derechas a 2,1. Con la homeostasis viva, al cabo de 20 s los dos lados quedan a menos de un 10 % (salvo la vía directa del putamen, ×1,3). A diferencia de los dos cerebros adultos anteriores, en este no hay un lado que vaya siempre más activo. Cada prueba mide el cambio respecto de su propia línea base, pero las tasas de reposo de un lado y del otro no son comparables.

### 3. Reacciona a los químicos

Informe: [resultados/farmacos_1.md](resultados/farmacos_1.md). El mismo cerebro adulto, desde el mismo instante, se simula sin fármaco y con cada fármaco; 6 simulaciones «placebo» (sin fármaco, con otro ruido de fondo) miden cuánto cambia la red por sí sola. Todo lo que aparece en esta tabla supera tres veces ese ruido:

| Fármaco | Qué hace en la red |
|---|---|
| Cocaína | dopamina del estriado +171 %, serotonina +85 % y noradrenalina +63 % en la corteza; vía directa del estriado +163 %, indirecta −66 % |
| Anfetamina | dopamina +457 %; vía directa +390 %; corteza +41 %, tálamo +80 % |
| ISRS | serotonina cortical +53 % y, por el autorreceptor, las neuronas del rafe −52 %; tálamo −37 %, amígdala −71 % |
| Reserpina | dopamina −79 %, serotonina −96 %, noradrenalina −89 %; la corteza cae un 82 % y las motoneuronas, un 86 % |
| Haloperidol | vía indirecta del estriado +141 %; las neuronas de dopamina, sin su autorreceptor, +41 % |
| Cafeína | corteza +49 %, tálamo +81 %, acetilcolina cortical +70 %, histamina +37 % |
| Morfina | locus coeruleus −48 %, noradrenalina cortical −44 %, tálamo −43 % |
| Clonidina | locus coeruleus −44 %, noradrenalina cortical −40 %, corteza −37 %, salida simpática −23 % |
| Benzodiacepina | apaga la corteza (−97 %) |
| Psilocibina | piramidales de capa 5 +31 %, motoneuronas +116 % |

Tres pruebas funcionales:

- **Parkinsonismo.** Al destruir el 90 % de la sustancia negra compacta, la dopamina del putamen cae un 84 %, la vía directa un 77 % y la indirecta se multiplica por 6,3. Como predice el modelo clásico de los ganglios basales, baja el pálido externo (−8 %) y sube la salida inhibidora (+4 %). La levodopa devuelve la salida a su sitio (+0 %) y reactiva el tálamo motor (+27 %).
- **Analgesia.** La respuesta del tálamo al dolor (+6,3 Hz) baja a +3,0 Hz con morfina y vuelve a +8,2 Hz al añadir naloxona.
- **Recompensa bajo fármacos.** El sabor dulce sube la dopamina del accumbens de 1,06 a 1,47. Con cocaína parte de 3,17 y llega a 3,73. Con reserpina las neuronas de dopamina siguen disparando en ráfaga, pero casi no queda dopamina que liberar (de 0,18 a 0,26).

Y cuatro de esos fármacos a varias dosis ([resultados/dosis_1.md](resultados/dosis_1.md)): un cuarto, la mitad y el doble de la dosis de la tabla anterior. La escala de dosis es propia del modelo: multiplica linealmente el efecto del fármaco sobre su diana.

| Fármaco | Lectura | × 0,25 | × 0,5 | × 1 | × 2 |
|---|---|---:|---:|---:|---:|
| Cocaína | dopamina del estriado | +42 % | +93 % | +171 % | +354 % |
| Cocaína | vía directa del estriado | +47 % | +110 % | +163 % | +314 % |
| Haloperidol | vía indirecta del estriado | +63 % | +67 % | +141 % | +231 % |
| Cafeína | corteza | +18 % | +34 % | +49 % | +57 % |
| Cafeína | tálamo | +27 % | +61 % | +81 % | +92 % |
| Benzodiacepina | corteza | −28 % | −74 % | −97 % | −99 % |

Todas las celdas superan tres veces el ruido del placebo. La cocaína y la cafeína dan una respuesta graduada: a más dosis, más efecto, sin saltos; el haloperidol también crece con la dosis, pero un cuarto y la mitad dan casi lo mismo (+63 y +67 %). La benzodiacepina se satura enseguida; se comenta a continuación.

Lo que no sale, o hay que leer con cuidado:

- **Los depresores apagan la red entera.** La benzodiacepina deja poco margen para la sedación: con un cuarto de la dosis la corteza pierde algo más de la cuarta parte de su actividad y con la mitad, el 74 %, y con ella caen el tálamo (−81 %), el estriado (−85 a −96 %) y el locus coeruleus (−61 %). Es más una anestesia que una sedación. Interpretación, sin comprobar: la vigilia de la red es un estado que se sostiene a sí mismo (corteza, tálamo y núcleos de la vigilia se excitan entre sí) y, cuando la inhibición gana, se viene abajo entero. En la red del 5 % las mismas dosis dan una caída más gradual (−21, −37, −51 y −85 %): el margen entre despierta y apagada se estrecha al crecer la red, y no está estudiado por qué (las dos redes tienen las mismas sinapsis por neurona, unas 22).
- **Nicotina.** Baja la actividad de las piramidales de capa 5 (−17 %; el conjunto de la corteza, −12 %, dentro del ruido), al contrario que su efecto estimulante real.
- **Parkinsonismo incompleto.** El tálamo motor apenas baja (−5 %, cuando la red varía por sí sola un 10,6 %; en el cerebro adulto anterior bajaba un 20 %), el subtalámico sube poco (+4 %) y las motoneuronas no se frenan (+40 %, con una variación propia del 30 %). Tampoco aparece con claridad la oscilación beta exagerada ([resultados/beta_1.md](resultados/beta_1.md)): el subtalámico y el pálido externo ya oscilan a 27 Hz en la red sana y, con la lesión, ese ritmo gana poca potencia (+16 % y +13 %, dentro de lo que varía de una repetición a otra). Lo que sí crece son las fluctuaciones lentas, por debajo de 13 Hz (en el subtalámico, de 2,0 a 8,4 Hz²).
- **Clonidina y dolor.** Reduce poco la respuesta al dolor (de +6,3 a +4,7 Hz), menos que la morfina.
- **Tono opioide.** Con morfina y naloxona juntas la respuesta al dolor queda por encima de la normal (+8,2 frente a +6,3 Hz): la red tiene un tono opioide de fondo que la naloxona también bloquea. En una persona sana ese tono apenas se nota.

### 4. Aprende con reglas biológicas

Informe: [resultados/aprendizaje_1.md](resultados/aprendizaje_1.md). En todos los casos la sinapsis solo dispone de su propia actividad y de la química de su región.

**Dopamina (aprendizaje por refuerzo).** Se estimula la corteza motora y a continuación llega una consecuencia por las vías del gusto. Cambio del peso medio de las sinapsis corteza → estriado que acababan de estar activas, tras 6 ensayos:

| Consecuencia | Señal de refuerzo | Vía directa (D1) | Vía indirecta (D2) |
|---|---:|---:|---:|
| Recompensa (sabor dulce) | +0,12 | **+11,0 %** | **−5,8 %** |
| Ninguna | −0,04 | +2,4 % | −1,1 % |
| Castigo (sabor amargo) | −0,24 | −2,6 % | +4,9 % |
| Ráfaga de serotonina (se estimula el rafe dorsal) | −0,80 | −18,0 % | +29,9 % |
| Recompensa, pero sin neuronas de dopamina | −0,82 | −3,8 % | +43,6 % |

La recompensa refuerza la vía directa («hazlo otra vez») y debilita la indirecta; el castigo hace lo contrario. Sin neuronas de dopamina el dulce ya no refuerza nada: la falta de dopamina actúa como un castigo permanente. Estimular la corteza sin consecuencia alguna (fila «ninguna») mueve poco los pesos (+2,4 %).

**Serotonina.** Sus dos papeles son hipótesis del modelo:

- *Oponente aversivo*: una ráfaga de serotonina (×3,3 en el putamen) actúa como un castigo aunque las neuronas de dopamina no cambien su disparo (cuarta fila de la tabla).
- *Paciencia*: la serotonina alarga la vida de la traza de elegibilidad. Con el rafe intacto (traza de 1 s), una recompensa que llega 0,3 s tarde todavía enseña un tercio de lo que enseña una inmediata (+2,8 frente a +8,6 puntos, descontado lo que cambian los pesos sin consecuencia). Si en la misma red solo se acorta la traza a los 180 ms que tendría sin serotonina, la recompensa inmediata enseña cinco veces menos (+1,7 puntos) y la retrasada, nada (−0,05): el cociente entre las dos cae de 0,33 a cero, como predice la hipótesis. No es un resultado estable: en el cerebro adulto anterior el cociente quedaba igual (0,31 con la traza larga y 0,36 con la corta) y en el de antes caía de 0,49 a 0,13. Con cambios de menos de un punto en la vía retrasada es una medida poco fiable. Lesionar de verdad el rafe no sirve como prueba limpia: también desaparece el término aversivo, la señal de refuerzo casi se triplica (+0,33 frente a +0,12) y las sinapsis recién activas se refuerzan aunque no llegue ninguna consecuencia (+5,5 %).

**Cerebelo (aprendizaje supervisado).** Un contexto (fibras musgosas) emparejado con la señal de error de la oliva inferior en una mitad del cerebelo, y el mismo contexto sin error en la otra:

| Hemisferio cerebeloso | Peso fibra paralela → Purkinje | Respuesta de Purkinje al contexto | Respuesta del núcleo dentado |
|---|---:|---:|---:|
| Con error | **−20,3 %** | de +7,5 a +6,4 Hz | de +3,8 a +4,7 Hz |
| Sin error | −2,6 % | de +13,1 a +11,8 Hz | de −1,0 a +1,7 Hz |

El peso de las fibras paralelas cae en el lado con error mucho más que en el otro. La respuesta, en cambio, no separa los dos lados en este cerebro: las células de Purkinje responden algo menos al contexto en los dos (−1,1 Hz con error y −1,3 Hz sin él) y el núcleo dentado, algo más en los dos. En el cerebro adulto anterior la caída de la respuesta de Purkinje sí era propia del lado con error (de +10,1 a +6,3 Hz).

**Acetilcolina y noradrenalina (la puerta).** Cuánto cambia la corteza auditiva al oír 6 tonos, comparado con la misma simulación con la puerta anulada: con más acetilcolina (fisostigmina) ×2,19; sin núcleo basal de Meynert ×0,44; sin locus coeruleus ×0,42.

Lo que no sale limpio: la consecuencia funcional del refuerzo (cuánto responde el putamen a un pulso de prueba después de entrenar). Tras la recompensa, la vía indirecta del putamen recién estimulado responde menos (de +0,68 a +0,22 Hz), pero también lo hace tras estimular sin consecuencia (+0,31), y la vía directa no responde más (+0,56 frente a +0,68): el efecto no se distingue del de estimular sin más. Y la recompensa no es del todo selectiva: las vías que no se habían estimulado también se refuerzan, entre tres y cinco veces menos (+1,6 y +2,7 puntos).

### 5. Un hallazgo: la vigilia de un solo hemisferio

En la primera versión, cada núcleo de la vigilia (locus coeruleus, tuberomamilar, orexina y pedunculopontino) liberaba su transmisor solo en su propio hemisferio. La red de 8 millones maduró entonces con una **vigilia de un solo hemisferio**: sin estímulos, los dos lados se alternaban cada pocos segundos (correlación de −0,40) y, al congelar la homeostasis para hacer un experimento, uno de los dos se apagaba (tálamo a 13,5 Hz en un lado y 0,8 Hz en el otro).

La causa no estaba en el cuerpo calloso sino en la química. Cada hemisferio cerraba su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), y el único freno lento, la adenosina, era común a los dos: estabilizaba la suma de los hemisferios, no su diferencia. Con la liberación bilateral la red queda acompasada.

El experimento hace la prueba al revés sobre la red actual: devuelve a esos núcleos su liberación ipsilateral, o corta el cuerpo calloso ([resultados/hemisferios_1.md](resultados/hemisferios_1.md)):

| Condición (8 s, con todo congelado; media de 3 repeticiones) | Asimetría media del tálamo | Correlación entre las dos cortezas |
|---|---:|---:|
| La red tal como es | 0,04 | +0,06 |
| Sin fibras callosas ni comisurales (2,8 millones de sinapsis cortadas) | 0,04 | +0,24 |
| Solo el locus coeruleus ipsilateral | 0,08 | +0,14 |
| Los cuatro núcleos ipsilaterales | **0,19** | +0,09 |
| Los cuatro ipsilaterales y sin fibras callosas | 0,22 | +0,06 |

La asimetría es |izquierdo − derecho| / (izquierdo + derecho): 0 significa hemisferios iguales. En el cerebro adulto actual la prueba vuelve a desequilibrar los hemisferios: con los cuatro núcleos ipsilaterales la asimetría pasa de 0,04 a 0,19 (máxima 0,40) en las tres repeticiones, y al cabo de 8 s el tálamo va a 6,4 Hz en un lado y a 11,8 en el otro, con la noradrenalina a 0,96 frente a 1,26. Ningún hemisferio llega a apagarse. En los dos cerebros adultos anteriores pasaba de 0,02 a 0,15 y de 0,04 a 0,06.

Del cerebro anterior se dijo que lo protegía el componente lento del hipocampo: en seis cerebros desarrollados al 25 % de escala, la asimetría provocada quedaba entre 0,11 y 0,18 en los tres que no lo llevaban y entre 0,05 y 0,09 en los tres que sí. El actual lo lleva y se desequilibra igual, a escala completa y al 25 % (de 0,03 a 0,19), así que esa explicación no basta. Lo que ha cambiado entre los dos es el genoma de los reflejos, y no está identificado qué parte de él. No es una vía que actúe en el momento: en el cerebro del 25 %, cortar la vía del dorsomedial a la orexina sube la asimetría a 0,30, cortar la del colículo superior al pedunculopontino y al tálamo intralaminar la deja en 0,20, y callar el colículo profundo la sube a 0,28 (el dorsomedial y el colículo son lo único que el genoma de los reflejos cambió y que llega a los sistemas de la vigilia). Lo que sí la baja es dejar bilateral la orexina (0,12). En todas estas pruebas, lo que quita excitación a los sistemas de la vigilia agranda el desequilibrio. Como en el cerebro anterior, la diferencia parece estar en cómo madura la red. En la red del 5 % también aparece (de 0,03 a 0,13, [resultados/hemisferios_0.05.md](resultados/hemisferios_0.05.md)).

Dos cosas más de la tabla. Cortar el cuerpo calloso sigue sin cambiar la asimetría, con los núcleos bilaterales (0,04) y con los ipsilaterales (0,22 frente a 0,19). Y con todo congelado las dos cortezas van menos acompasadas que al final del desarrollo: la correlación, que entonces era de +0,25, queda en +0,06; de una repetición a otra varía entre −0,03 y +0,38, así que con 8 s es una medida poco fiable.

![Tasa del tálamo izquierdo y derecho en cada condición](resultados/hemisferios_1.png)

## Qué es aproximado

Esto es una prueba, no un modelo validado del cerebro.

- **Escala.** 8 millones de neuronas frente a 86.000 millones, y unas 22 sinapsis por neurona frente a miles. Los núcleos pequeños y las células de Purkinje están sobrerrepresentados.
- **Vías abreviadas.** Algunas cadenas se resumen en un salto (por ejemplo, sabor dulce → dopamina); están marcadas como «abreviada» en [docs/CONEXIONES.md](docs/CONEXIONES.md).
- **Parámetros del modelo.** Las magnitudes de la química (densidades de receptores, afinidades, constantes de tiempo), los pesos de los relevos sensoriales y la escala global de la excitación son valores elegidos, no medidos.
- **Hipótesis.** Los papeles de la serotonina en el aprendizaje (paciencia y oponente aversivo) y la forma de la puerta de la acetilcolina y la noradrenalina son hipótesis inspiradas en la literatura; no hay consenso sobre ellos.
- **Sistemas de vigilia bilaterales.** El locus coeruleus, el núcleo tuberomamilar, la orexina y el pedunculopontino liberan en los dos hemisferios por igual (ver el hallazgo de más arriba); en el encéfalo real predominan en su propio lado.
- **Componente lento del hipocampo.** Las vías de avance del hipocampo (de la corteza entorrinal al giro dentado, a CA3 y a CA1; de CA3 a CA1 y de CA1 al subículo) llevan, además de su sinapsis rápida, una proyección NMDA de peso fijo. Sin ella sus células solo respondían a las salvas síncronas de la entorrinal, y un aumento sostenido de su actividad no pasaba del primer eslabón. La base de conocimiento sitúa el receptor NMDA en la vía perforante y en las colaterales de Schaffer; extenderlo a las otras dos vías, el número de contactos y el peso son decisiones del modelo. Hay poco margen para subirlos: en la prueba que se hizo con un peso un 50 % mayor, el hipocampo en reposo se volvió biestable y la red, al congelar la homeostasis, se durmió. En el cerebro adulto anterior pareció además proteger del desequilibrio entre hemisferios del apartado 5, pero el actual, que también lo lleva, se desequilibra igual.
- **Medidas con la homeostasis congelada.** Los experimentos congelan la homeostasis para medir efectos agudos, y sin ella el interruptor sueño-vigilia, que la red viva mantiene en equilibrio, cae en un segundo del lado de la vigilia: la noradrenalina, la histamina y la serotonina quedan entre un 15 y un 40 % por encima de su nivel tónico. Cada medida se compara con una línea base tomada en ese mismo estado.
- **Red del 5 %.** Sirve para probar, no para medir. Sus núcleos son tan pequeños (entre 30 y 120 neuronas en cada parte del hipocampo) que la vigilia de la red entera oscila, y el hipocampo, ahora sensible a sus entradas, amplifica esos vaivenes: su tasa cambia alrededor de un 50 % entre ventanas de 2 s y ese ruido llega a lo que depende de él, como la dopamina del accumbens. Por eso la prueba rápida repite 16 veces su comprobación más ruidosa.
- **Cuerpo y mundo mínimos.** Los experimentos de este documento encienden receptores y leen efectores directamente. La interfaz ([docs/INTERFAZ.md](docs/INTERFAZ.md)) da a la red un cuerpo y un medio interno, pero simplificados y con parámetros elegidos; y la red no trae generador de la marcha.
- **Reflejos de recién nacido.** El genoma trae la retirada ante el dolor, la orientación de la mirada, el reflejo vestíbulo-ocular, la deglución y la defensa de la temperatura, pero toscos, como en un recién nacido: los ojos van hacia una mancha de luz a saltos y con desviaciones de unos 5 a 10°, sin seguimiento suave ni integrador que sostenga la posición del ojo. Afinarlos queda para el aprendizaje. Sus circuitos siguen la neuroanatomía clásica (la base de conocimiento solo los sitúa) y sus pesos son valores elegidos.
- **Homeostasis lenta en la termorregulación.** La homeostasis de la red adulta borra en un minuto cualquier respuesta sostenida. Las poblaciones que defienden la temperatura (preóptico, dorsomedial, rafe pálido y preganglionares simpáticas) llevan una homeostasis 20 veces más lenta para poder sostener un escalofrío o una fiebre durante horas. Es una decisión del modelo.
- **Efectos agudos.** Las simulaciones duran segundos o minutos: no hay tolerancia a los fármacos, ni memoria a largo plazo, ni sueño completo.
- **No modelado.** Glía, sinapsis eléctricas, endocannabinoides, óxido nítrico, glicina, cotransmisión y morfología dendrítica.

## Documentación

| Documento | Contenido |
|---|---|
| [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) | cómo está hecha: genoma, tipos de neurona, autocableado, homeostasis, plasticidad, motor |
| [docs/NEUROQUIMICA.md](docs/NEUROQUIMICA.md) | química por volumen, receptores, fármacos y aprendizaje modulado |
| [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md) | todas las neuronas receptoras y efectoras |
| [docs/INTERFAZ.md](docs/INTERFAZ.md) | el cuerpo, los sentidos, el medio interno y el protocolo para conectarla a un simulador o un juego |
| [docs/MINECRAFT.md](docs/MINECRAFT.md) | el servidor de Minecraft donde cada cerebro tiene un cuerpo: sentidos, cuerpo articulado, comandos y cuántas neuronas por bot |
| [docs/POBLACIONES.md](docs/POBLACIONES.md) | las 1.059 poblaciones y los tipos celulares |
| [docs/CONEXIONES.md](docs/CONEXIONES.md) | quién puede conectarse con quién (y `docs/proyecciones.csv`, las 9.033 proyecciones) |
| [docs/TABLAS_NEUROQUIMICA.md](docs/TABLAS_NEUROQUIMICA.md) | liberación, receptores por tipo celular y fármacos |
| `resultados/*.md` | informes de los experimentos |
