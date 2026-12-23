# Red neuronal con la organización del encéfalo humano

Una red de **8.000.000 de neuronas de impulsos** que sigue el mapa del encéfalo documentado en este proyecto ([brain-map/](brain-map/README.md)): las mismas divisiones, los mismos núcleos, las vías que los comunican (con sus cruces) y los sistemas químicos que los modulan. Es una **prueba**, en el espíritu del conectoma de la mosca pero mucho menos real: no reproduce un cerebro concreto, sino una estructura genérica parecida a la humana, para ver cómo se comporta.

> **Estudio en curso.** El objetivo actual es demostrar que un mismo cerebro conserva lo aprendido y puede adquirir otra habilidad. [Estado, decisiones y conversaciones de Codex y Claude](docs/coordinacion/README.md) · [Pruebas y bloqueos](docs/coordinacion/DIAGNOSTICO.md).

Lo que la define:

- **Se cablea sola.** El «genoma» no contiene ni una sinapsis: solo dice qué poblaciones existen y quién *puede* conectarse con quién. La red nace con 0 sinapsis y crea las suyas (182 millones) con crecimiento dependiente de la actividad, sobreproducción y poda.
- **Aprende con reglas biológicas.** Sin retropropagación ni función de coste: plasticidad hebbiana (STDP) abierta por la acetilcolina y la noradrenalina, aprendizaje por refuerzo de tres factores gobernado por la **dopamina** y modulado por la **serotonina**, aprendizaje supervisado por la fibra trepadora en el cerebelo, y homeostasis.
- **Reacciona a los químicos.** 13 sustancias (dopamina, serotonina, noradrenalina, acetilcolina, histamina, orexina, opioides, oxitocina, vasopresina, CRH, cortisol, melatonina, adenosina) que se liberan y difunden por regiones, 22 receptores repartidos según el tipo celular y 22 fármacos (cocaína, anfetamina, ISRS, levodopa, haloperidol, morfina, naloxona, cafeína, benzodiacepinas, alcohol, ketamina…).
- **Entradas y salidas documentadas una por una.** 15.656 neuronas receptoras y 4.152 efectoras: [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md).

| | |
|---|---:|
| Neuronas | 8.000.000 (1/10.750 de un encéfalo humano) |
| Poblaciones | 1.079, en 86 regiones del atlas del proyecto |
| Proyecciones permitidas por el genoma | 9.565 |
| Sinapsis creadas por la red | [182.119.659](resultados/desarrollo_1.md) |
| Memoria / velocidad | 2,3 GB · ≈ 14 s reales por segundo simulado (CPU de 12 hilos) · 1,9 s en una tarjeta RTX 3060 |

## Inicio rápido

Hace falta Python 3.10 o posterior con `numpy`, `numba` y `matplotlib`:

```powershell
pip install numpy numba matplotlib
```

Con una tarjeta gráfica NVIDIA la red puede correr en ella: la completa va unas siete veces más deprisa (1,9 s reales por segundo simulado en una RTX 3060, frente a unos 14 en una CPU de 12 hilos). Hace falta además:

```powershell
pip install "numba-cuda[cu12]"
```

Se elige al crear el cerebro (`Cerebro(escala=1.0, dispositivo='gpu')`), con `--dispositivo gpu` en `python -m cerebro.interfaz`, para cada bot de Minecraft en el panel, o para todo, también los experimentos y las pruebas, con una variable de entorno:

```powershell
$env:CEREBRO_DISPOSITIVO = 'gpu'
```

La química, los sentidos y el cuerpo siguen en la CPU. Un cerebro guardado en un motor se carga en el otro, y dos simulaciones desde el mismo estado dan las mismas espigas en los dos, aunque no las mismas que en el otro motor: es otra realización de la misma red ([docs/ARQUITECTURA.md](docs/ARQUITECTURA.md#en-la-tarjeta-gráfica)).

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

Tiempos en un PC de 12 hilos, en la CPU. Los del 5 % son aproximados: se midieron con 2 o 3 hilos mientras la red completa ocupaba el resto. `farmacos.py` con `todos` en lugar de `rapido` prueba los 22 fármacos; `aprendizaje.py 1.0 6 C` repite solo la parte C (o la A, o la B) y conserva el resto del informe.

El desarrollo guarda el cerebro adulto en `resultados/estado_adulto_<escala>/` y los demás experimentos lo reutilizan (si no existe, lo desarrollan). Cada experimento escribe un informe `resultados/<experimento>_<escala>.md`.

### Usarla desde Python

```python
from cerebro import Cerebro

c = Cerebro(escala=0.05)           # 400.000 neuronas; escala=1.0 son los 8 millones; dispositivo='gpu', en la tarjeta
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
│   │   ├── aprendizaje.py   variante que aprende por premio y opciones experimentales de marcha
│   │   ├── corteza.py       36 áreas × 2 hemisferios × 9 poblaciones laminares, fascículos, comisuras
│   │   ├── subcortical.py   tálamo, ganglios basales, hipocampo, amígdala, hipotálamo, olfato…
│   │   ├── tronco.py        mesencéfalo, protuberancia, bulbo, núcleos moduladores, vías largas
│   │   ├── cerebelo.py      10 lóbulos por lado, núcleos profundos, oliva inferior
│   │   ├── entradas.py      neuronas receptoras        salidas.py   neuronas efectoras
│   │   └── quimica.py       sustancias, receptores, fármacos
│   ├── red.py           construye la red a la escala pedida
│   ├── nucleo.py        motor numérico (numba, varios hilos)
│   ├── gpu.py           el mismo motor en una tarjeta NVIDIA (numba-cuda), opcional
│   ├── neuroquimica.py  química por volumen y señales de aprendizaje
│   ├── simulador.py     la clase Cerebro
│   ├── documentar.py    genera docs/ a partir del genoma
│   └── interfaz/        el cuerpo: órganos de los sentidos, músculos, medio interno y protocolo para mundos externos
├── estudios/aprendizaje/ mediciones de la mano, la marcha y la retención
├── experimentos/        desarrollo, estímulos, fármacos, aprendizaje, hemisferios
├── ejemplos/            un mundo con físicas y un juego conectados a la interfaz
├── minecraft-server/    servidor de Minecraft con el mod que da a cada cerebro un cuerpo de jugador, y su panel de control
├── entrenamiento/       entrenamiento por imitación (experimento): un mundo ligero, un maestro y un premio, aparte de Minecraft
├── pruebas/             pruebas rápidas de regresión (la red, la interfaz y el entrenamiento)
├── docs/                documentación
├── resultados/          informes, figuras y cerebros adultos guardados
└── brain-map/           base de conocimiento del encéfalo (01-anatomia … 05-recursos) y atlas 3D
```

## Los sistemas del encéfalo

| División | Neuronas | Qué incluye |
|---|---:|---|
| **Cerebelo** | 6.400.000 | 10 lóbulos por hemisferio con granulosas, Golgi, Purkinje e interneuronas moleculares; núcleos dentado, interpuesto y fastigio; oliva inferior |
| **Neocorteza** | 1.475.232 | 36 áreas por hemisferio; en cada una, capas 2/3, 4, 5 (IT y ET) y 6 más interneuronas PV, SST, VIP y Lamp5 |
| Tálamo | 21.400 | 13 núcleos de relevo, asociación e intralaminares, y el núcleo reticular |
| Ganglios basales | 21.500 | caudado, putamen y accumbens (vías directa D1 e indirecta D2), pálidos, subtalámico, sustancia negra y área tegmental ventral |
| Hipocampo y sistema olfatorio | 19.200 | giro dentado, CA3, CA1, subículo; bulbo olfatorio y corteza piriforme |
| Amígdala, claustro, habénula, prosencéfalo basal | 7.780 | núcleos basolateral y central; Ch4 (Meynert) y septum |
| Hipotálamo | 3.420 | hambre y saciedad, sed, temperatura, estrés, reloj circadiano, sueño y vigilia |
| Tronco del encéfalo y médula | 31.660 | colículos, sustancia gris periacueductal, rafe, locus coeruleus, pedunculopontino, formación reticular, relevos sensoriales, generador del ritmo respiratorio, centro de la mirada horizontal, generador de la deglución, premotor simpático térmico y circuitos medulares de retirada y control muscular |
| **Entradas** | 15.656 | olfato, visión, audición, equilibrio, gusto, tacto, propiocepción, fuerza muscular, dolor, temperatura, vísceras y sensores de la sangre |
| **Salidas** | 4.152 | motoneuronas (ojos, cara, lengua, cuello, médula), sistema autónomo, hormonas, respiración |

El reparto sigue la base de conocimiento (`brain-map/`): el cerebelo tiene el 80 % de las neuronas y la corteza el 19 %. Los núcleos pequeños están sobrerrepresentados a propósito (a esta escala el locus coeruleus tendría dos neuronas).

## Neuronas de entrada y de salida

La red solo se comunica con el exterior por ellas. Están documentadas a tres niveles:

- [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md): cada población, sus grupos (un sabor, una banda de frecuencia, un músculo…), su tasa, por qué nervio entra o sale y a qué se conecta dentro.
- `docs/entradas_neuronas.csv` (15.656 filas) y `docs/salidas_neuronas.csv` (4.152 filas): **una fila por neurona**, con su índice global, población, lado, grupo y posición.
- `docs/entradas_salidas.json`: lo mismo en formato legible por programas.

| Entradas (receptoras) | Neuronas | | Salidas (efectoras) | Neuronas |
|---|---:|---|---|---:|
| Visión (retina) | 4.928 | | Motoneuronas de la médula (brazos, tronco, piernas) | 1.600 |
| Tacto fino | 2.900 | | Movimientos oculares | 352 |
| Tacto afectivo (fibras C táctiles) | 240 | | | |
| Olfato | 1.600 | | Cara, masticación, lengua, faringe, cuello | 840 |
| Audición | 1.200 | | Sistema autónomo (simpático y parasimpático) | 720 |
| Propiocepción | 920 | | Neuroendocrino (hormonas) | 560 |
| Fuerza muscular (órganos tendinosos) | 800 | | | |
| Dolor | 780 | | Respiración | 80 |
| Temperatura (calor y frío) | 720 | | | |
| Equilibrio, gusto, vísceras, sensores de la sangre | 1.568 | | | |
| **Total** | **15.656** | | **Total** | **4.152** |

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
- nota al tacto la temperatura y la dureza de lo que toca, y al otro bot: su mano, su cuerpo y sus caricias;
- se sienta o se tumba, y no le da igual un asiento duro que uno blando, ni el aire de casa que el de fuera de noche;
- mueve cada articulación por separado, hombro, codo y muñeca incluidos, y agarra lo que tiene a mano, también al otro bot (sin levantarlo: un bebé no puede con otro).

Minecraft pone la física, la vida y el hambre. Cada bot es un individuo (otra semilla) de la red del 2 %, de 160.970 neuronas, que vive al ritmo del juego. Los bots viven juntos en una casa y los cría la Madre, una persona con cuerpo que sigue un guion fijo (no tiene cerebro), con la ayuda de un cuidador automático. Les dan de comer, los consuelan, los sacan de paseo, juegan con ellos, les enseñan a poner bloques y los acuestan. Todo lo que les dan les llega por los sentidos. Dormirse lo decide cada cerebro: la presión de sueño sube mientras está despierto y, cuando puede con el interruptor de sueño y vigilia del hipotálamo y del tronco, cierra los ojos y se queda casi quieto ([docs/ARQUITECTURA.md](docs/ARQUITECTURA.md#sueño-y-vigilia)). Todo está en [docs/MINECRAFT.md](docs/MINECRAFT.md), también cómo arrancar el servidor, cómo elegir el cerebro de cada bot (uno nuevo o uno ya desarrollado y guardado como versión, con `minecraft-server/versiones.py`) y cómo levantar a la Madre.

**El panel** (`minecraft-server/panel/`, en Rust) hace todo eso sin la consola. Arranca y para el servidor, crea bots con un cerebro recién desarrollado o con la copia de uno guardado, elige si el cerebro de cada uno corre en la CPU o en la GPU, y enciende a la Madre. Su consola manda órdenes al servidor aunque se haya arrancado con `start.ps1`, por el buzón `ordenes.txt` del mod. Además enseña en vivo cómo va cada cerebro: lo que ve, la actividad de su red, su química, su ánimo y su cuerpo. Las lecturas las prepara cada cerebro entre dos tics y solo mientras el panel las pide, para no frenarlo ([docs/MINECRAFT.md](docs/MINECRAFT.md#el-panel)).

**El entrenamiento por imitación** (`entrenamiento/`, un experimento) intenta enseñar a un cerebro, sin pasar por el crecimiento natural, a mirar la comida, comer, andar, ir a por comida y buscarla, volver a casa, descansar y dormir. Es un proceso aparte, sin el servidor y sin tocar a sus bots. El cerebro vive en un mundo ligero que copia las reglas del mod y va más deprisa que el tiempo real. Un maestro, un piloto automático, hace cada cosa con el mismo cuerpo y al principio lo lleva. Cuando lo que manda el cerebro se acerca a lo que hace el maestro, le llega una gota dulce a la lengua, y el maestro va soltando el cuerpo a medida que el cerebro lo hace solo. Cada alumno es una copia de la plantilla de cerebro nuevo; el maestro no aprende. Hasta ahora no se ha conseguido nada medible: 20 minutos simulados de `mirar` y `comer` no cambiaron lo que el cerebro hace solo. El maestro, sin red, también puede mover un bot propio del servidor, el `Maestro`, para ver sus patrones en el cuerpo del mod. Cómo funciona, cómo se usa y lo que se ha medido está en [docs/ENTRENAMIENTO.md](docs/ENTRENAMIENTO.md).

**El entrenamiento en un simulador de física** (`entrenamiento/fisica/`) es el que se usa desde el 23 de diciembre de 2026. El cuerpo tiene peso, músculos y manos que agarran de verdad, y los exámenes se comparan con un cuerpo inerte, con un experto y con hacerlo de memoria. Los objetivos forman una escalera que no se acaba, de sostener la cabeza a buscar comida que no ve. Cómo se usa, y cómo se piensa un objetivo nuevo, está en [docs/ENTRENAMIENTO_FISICO.md](docs/ENTRENAMIENTO_FISICO.md).

## Qué se ha medido en la red de 8 millones

Estas mediciones proceden de experimentos a escala 1. Los informes están en `resultados/`. Para los ensayos de aprendizaje motor con el cuerpo y las distintas versiones del genoma, ver el [diagnóstico de aprendizaje](docs/coordinacion/DIAGNOSTICO.md).

En las comparaciones históricas, «el cerebro de la versión anterior» es el de antes de la presión de sueño. «El primer cerebro con los reflejos» designa la primera versión con los reflejos innatos del tronco y la médula. «El cerebro adulto anterior» y «los dos cerebros adultos anteriores» son los de antes de esos reflejos.

### 1. Se cablea sola

La red nace con **0 sinapsis**. En el desarrollo registrado a escala 1 alcanza un máximo de 216,1 millones. Tras la poda y la maduración quedan **182,1 millones**, con 106,4 millones en la corteza, 72,4 en el cerebelo y 3,3 en el resto.

![Sinaptogénesis, actividad y neuromoduladores durante el desarrollo](resultados/desarrollo_1.png)

En los 10 s de registro del adulto en reposo, el espectro cortical tiene su máximo en 6,5 Hz y el 8 % de la potencia queda por debajo de 1 Hz. La correlación entre hemisferios es +0,12 en ventanas de 100 ms. Los neuromoduladores quedan entre 0,93 y 1,09 veces su nivel tónico.

| Sistema | Hz | | Sistema | Hz |
|---|---:|---|---|---:|
| Corteza · piramidales | 3,07 | | Neuronas de dopamina | 3,89 |
| Corteza · interneuronas | 6,92 | | Neuronas de serotonina | 1,64 |
| Tálamo · relevo | 8,65 | | Locus coeruleus | 2,02 |
| Estriado (vías directa e indirecta) | 0,90 · 0,85 | | Cerebelo · granulosas | 0,29 |
| Pálido externo · subtalámico · salida | 40,21 · 19,60 · 59,75 | | Cerebelo · Purkinje | 40,21 |
| Hipocampo | 1,59 | | Motoneuronas | 1,96 |

![Actividad espontánea del cerebro adulto](resultados/raster_1.png)

Informe: [resultados/desarrollo_1.md](resultados/desarrollo_1.md).

### 2. Las secciones se comunican como dice la anatomía

Batería de 32 pruebas ([resultados/estimulos_1.md](resultados/estimulos_1.md)). En cada una se enciende un grupo de receptores, o se inyecta corriente en un núcleo, y se comprueba con 4 ensayos si la actividad cambia donde la anatomía documentada dice que debe cambiar, y si se queda quieta donde no debe.

De 192 predicciones, **155 se cumplen** con significación estadística, 29 van en la dirección correcta sin alcanzarla y 8 fallan; de los 26 controles, 25 se quedan quietos (en el cerebro de la versión anterior, 169, 18 y 5, y 23 controles; ver al final del apartado por qué baja). Algunos ejemplos (tasa de disparo durante el estímulo respecto del reposo):

| Estímulo | Qué ocurre en la red |
|---|---|
| Campo visual izquierdo | geniculado lateral y V1 **derechos** ×2,4 y ×1,7; los izquierdos apenas cambian (×1,0 y ×1,0) |
| Luz en el campo visual izquierdo, sobre fondo oscuro | mirada refleja: colículo superior derecho ×2,3 → neuronas de ráfaga de la formación reticular pontina paramediana **izquierda** ×3,7 → recto lateral izquierdo ×2,0 y recto medial derecho ×1,9 (los dos ojos miran a la izquierda); sus antagonistas se relajan (×0,68 y ×0,83; el segundo, sin significación) |
| Luz en el ojo izquierdo | se contraen las dos pupilas (Edinger-Westphal ×2,9 y ×2,7); núcleo supraquiasmático ×2,5 y pineal ×0,22 |
| Giro de la cabeza a la izquierda | reflejo vestíbulo-ocular: recto lateral derecho ×1,61 y recto medial izquierdo ×1,59 (los ojos van a la derecha) |
| Tacto en la mano izquierda | cuneiforme izquierdo ×1,8 → VPL y S1 **derechos**, en la zona de la mano (×1,30 y ×1,33); la zona de la pierna y el otro lado no se mueven (×1,01 a ×1,05) |
| Dolor en el lado izquierdo | VPL ×1,8, intralaminares ×2,4 y sustancia gris periacueductal ×2,2 derechos; noradrenalina cortical ×1,3 |
| Dolor en la mano o el pie izquierdos | reflejo de retirada, sin pasar por el encéfalo: flexores del hombro, el codo y la muñeca ×3,0 a ×3,2 y extensor del codo ×0,25 (sin llegar a la significación); con el pie, flexores de la rodilla y la cadera ×4,2 y ×4,1 y, en la otra pierna, extensor de la rodilla ×1,8 (extensión cruzada) |
| Sabor dulce | neuronas de dopamina ×1,4–1,5; dopamina del accumbens ×1,32; generador de la deglución ×6,1, faringe ×4,5 y retracción de la lengua ×2,3 |
| Sabor amargo | habénula lateral ×1,9 → neuronas de dopamina ×0,58; dopamina del accumbens ×0,69; no se dispara la deglución |
| Presión arterial alta | vago cardiaco ×2,2 y bulbo ventrolateral rostral (presor) ×0,86 (barorreflejo); la salida simpática no baja (ver abajo) |
| CO2 alto | generador del ritmo respiratorio ×1,4; motoneuronas del diafragma ×1,4; locus coeruleus ×2,1 |
| Hambre (grelina) | neuronas AgRP ×4,0, POMC ×0,82, orexina ×2,4 |
| Sed | vasopresina ×7,0 |
| Frío / calor en la piel | hipotálamo dorsomedial ×2,37 / ×0,24 → rafe pálido ×1,79 / ×0,06 → salida simpática de la termogénesis ×2,2 / ×0,05; con frío, también TRH ×1,9 |
| Temperatura central alta / baja | neuronas sensibles al calor del preóptico ×3,6 / ×0,18; rafe pálido ×0,00 / ×2,5; sudoración ×1,9 / ×0,55 |
| Orden en la corteza motora izquierda | motoneuronas **derechas** ×1,56; las izquierdas, ×1,12 (sin significación) |
| Vía directa de los ganglios basales | pálido interno ×0,52 → tálamo motor ×2,6 a ×5,9 (desinhibición) |
| Vía indirecta | pálido externo ×0,80, subtalámico ×1,23, pálido interno ×1,15 → tálamo motor ×0,68 (sin llegar a la significación) |
| Fibras trepadoras (oliva izquierda) | células de Purkinje **derechas** ×1,26; las izquierdas no cambian |
| Corteza entorrinal izquierda | giro dentado ×1,6, CA3 ×1,4, CA1 ×1,4, subículo ×1,5, cuerpos mamilares ×1,3 y tálamo anterior ×1,2: la vía trisináptica y el circuito de Papez hasta el tálamo anterior, en la dirección correcta pero ninguno con significación con 4 ensayos (en el cerebro de la versión anterior, los seis; ver abajo) |
| CA3 del hipocampo izquierdo | CA1 de 1,6 a 8,2 Hz → subículo de 2,9 a 19,4 Hz → cuerpos mamilares de 3,6 a 15,8 Hz → tálamo anterior ×3,0; septum lateral ×3,9 y, por la comisura, CA1 **derecho** ×1,8 |
| Neuronas de orexina (vigilia) | locus coeruleus ×1,6, rafe ×1,8, tuberomamilar ×1,6, núcleo basal ×1,4; noradrenalina y acetilcolina de la corteza ×1,5 y ×1,4 |
| Área preóptica ventrolateral (sueño) | se apagan el locus coeruleus, el rafe, el tuberomamilar, la orexina y la corteza (×0,00 a ×0,01) |

Lo que no sale:

- **Dolor y sistema autónomo.** El dolor no sube la salida simpática: la baja algo (×0,92, sin significación; en el cerebro de la versión anterior, ×0,85, y en el primer cerebro con los reflejos, ×1,02), y la predicción falla. La única vía excitadora del modelo (sustancia gris periacueductal → bulbo ventrolateral rostral) es demasiado débil y la noradrenalina que libera el dolor frena algo a las neuronas preganglionares por sus receptores α2; falta el reflejo simpático de la médula. Tampoco aparece la pausa de dopamina que el dolor debería provocar: el área tegmental ventral apenas cambia (×0,97) y la dopamina del accumbens sube algo (×1,04, sin significación), y esa predicción también falla; la habénula lateral apenas sube (×1,05). En el cerebro de la versión anterior bajaban algo (×0,87 y ×0,89), sin significación; en el primer cerebro con los reflejos, la dopamina del accumbens (×0,91) y la habénula (×1,09) sí lo eran.
- **Sudoración con frío.** El frío también excita el bulbo ventrolateral rostral (×1,18), cuya descarga llega por igual a todos los grupos simpáticos; la termogénesis y la vasoconstricción tienen además su vía propia (rafe pálido), pero la sudoración sube con ellas (×1,34), cuando debería quedarse quieta. Es el único control que falla.
- **Temperatura central baja.** El rafe pálido sube ×2,5, pero la salida simpática de la termogénesis y la vasoconstricción no lo sigue: baja algo (×0,91 y ×0,93, sin significación; en el cerebro de la versión anterior, ×0,72 y ×0,79), cuando debería subir. En el primer cerebro con los reflejos subía algo (×1,16 y ×1,25), también sin significación. Las dos fallan; no está estudiado por qué.
- **Presión alta y salida simpática.** El barorreflejo frena el bulbo ventrolateral rostral (×0,86), pero la salida simpática no baja: sube algo (×1,17, t = 2,4), y la predicción falla. En el cerebro de la versión anterior bajaba algo (×0,96), sin significación. No está estudiado por qué.
- **Orexina y corteza.** Con las neuronas de orexina suben la noradrenalina y la acetilcolina de la corteza, pero no sus piramidales, que bajan algo (×0,97, t = −2,6) cuando deberían subir. En el cerebro de la versión anterior no cambiaban (×1,00) y en el primer cerebro con los reflejos subían algo (×1,09), sin significación. No está estudiado por qué.
- **Olfato y corteza.** El olor no llega a las cortezas entorrinal y orbitofrontal: bajan algo (×0,77 y ×0,87, sin significación), y las dos predicciones fallan. En el cerebro de la versión anterior subían algo (×1,08 y ×1,23), sin significación; en el primer cerebro con los reflejos tampoco llegaba (×0,94 y ×0,96).
- **El hipocampo, desde la corteza entorrinal.** Los seis eslabones de la vía trisináptica y del circuito de Papez van en la dirección correcta, pero ninguno alcanza la significación con 4 ensayos; en el cerebro de la versión anterior la alcanzaban los seis. La respuesta es más débil desde el primer eslabón (el giro dentado sube 0,6 Hz; antes, 1,5) y, de CA3 en adelante, parte de más arriba: en esa prueba CA1 reposa a 3,8 Hz y el subículo a 8,2 (antes, a 2,5 y 4,3); en la prueba de CA3, en cambio, a 1,6 y 2,9. El adulto que guardan los experimentos tiene el hipocampo por encima de su punto de trabajo: en la red completa, con la homeostasis viva, CA1 baja de unos 4 Hz a 2,2 en medio minuto y el subículo de unos 10 a 4; con solo la homeostasis congelada se quedan arriba, que es como lo miden los experimentos. No está estudiado por qué la entrada desde la entorrinal llega más débil.
- **Respuestas que dejan de ser significativas.** Con este cerebro hay más que antes. La varianza de un ensayo a otro ha crecido más que los efectos, que son de un tamaño parecido: la t mediana de las 192 predicciones baja de 9,9 a 8,0 y el cambio mediano, en una u otra dirección, solo de ×1,72 a ×1,66. En los placebos de los fármacos, los núcleos moduladores varían alrededor de un 50 % más que en el cerebro de la versión anterior (de dopamina, el 12 % frente al 7 %; el locus coeruleus, el 10 % frente al 7 %). El estado del que parten los experimentos también cambia de un segundo a otro: congelado y sin estímulos, CA1 va de 2,6 a 5,1 Hz en ventanas de 1 s. Coincide con el vaivén lento que ha aparecido en reposo (apartado 1), pero no está comprobado que sea la causa.
- **Respuestas débiles.** Van en la dirección correcta sin alcanzar la significación: V2/V3, V4 y V5/MT con la luz (×1,26, ×1,17 y ×1,26), las capas 2/3 de S1 con el tacto (×1,11; la capa 4 sí responde), el tálamo gustativo y la ínsula con el dulce (×1,28 y ×1,19), la habénula, el área tegmental ventral y la CRH con el dolor (×1,05, ×0,97 y ×1,04), el extensor del codo en la retirada de la mano (×0,25, t = −2,4), el extensor de la rodilla con los otolitos (×1,16), la salida simpática con el CO2 (×1,14), la TRH con el hambre (×0,67), el cerebelo (células de Golgi ×1,05, núcleo interpuesto ×1,06), el putamen (×1,22) y el subtalámico (×1,07) con la orden motora, el núcleo interpuesto con las fibras musgosas (×1,08), el tálamo motor con la vía indirecta (×0,68), las neuronas de ráfaga del otro lado y uno de los antagonistas en la mirada refleja (×0,78 y ×0,83), el accumbens y la orexina con la amígdala basolateral (×1,17 y ×1,08) y los seis eslabones del hipocampo (arriba). Varias que en el cerebro de la versión anterior eran débiles o fallaban ahora pasan: el giro temporal superior con el sonido (×1,13), la sudoración con calor en la piel (×1,29), la corteza prefrontal ventromedial y el tálamo mediodorsal con la amígdala basolateral (×1,14 y ×1,43), la relajación del recto lateral antagonista en la mirada refleja (×0,68) y dos controles que se movían: el tálamo ventral lateral del otro lado con la vía directa (×1,04; antes, ×1,18) y el flexor de la rodilla con los otolitos (×1,19, t = 1,6; antes, t = 2,8).
- **Bucle motor: los dos lados no reposan igual.** Con la homeostasis congelada, como en los experimentos, las tasas de reposo del bucle motor (corteza motora, putamen, tálamo ventral lateral y motoneuronas) difieren de un lado a otro, y la diferencia cambia de un momento a otro. En el primer cerebro con los reflejos iban de un 10 a un 40 %: al empezar, el tálamo ventral lateral iba a 7,0 Hz en el lado izquierdo y a 8,1 en el derecho, y las motoneuronas a 2,5 y 2,6; 5 s después, a 6,1 y 7,4, y a 2,1 y 1,6. Con la homeostasis viva, al cabo de 20 s los dos lados quedaban a menos de un 10 % (salvo la vía directa del putamen, ×1,3), y no había un lado que fuera siempre más activo. En el cerebro de la versión anterior la diferencia era mayor: en la prueba de la orden motora de la batería, las motoneuronas izquierdas reposaban a 4,0 Hz y las derechas a 2,0. En el actual, al revés: a 3,0 y a 4,6, y por eso la orden motora sube las derechas menos que entonces (×1,56 frente a ×2,69), aunque lleguen más alto (7,3 Hz frente a 5,5). Lo demás falta comprobarlo en este cerebro. Cada prueba mide el cambio respecto de su propia línea base, pero las tasas de reposo de un lado y del otro no son comparables.

### 3. Reacciona a los químicos

Informe: [resultados/farmacos_1.md](resultados/farmacos_1.md). El mismo cerebro adulto, desde el mismo instante, se simula sin fármaco y con cada fármaco; 6 simulaciones «placebo» (sin fármaco, con otro ruido de fondo) miden cuánto cambia la red por sí sola. Todo lo que aparece en esta tabla supera tres veces ese ruido:

| Fármaco | Qué hace en la red |
|---|---|
| Cocaína | dopamina del estriado +190 %, serotonina +84 % y noradrenalina +84 % en la corteza; vía directa del estriado +147 % |
| Anfetamina | dopamina +419 %; vía directa +227 %; corteza +27 %, tálamo +53 % |
| ISRS | serotonina cortical +62 % y, por el autorreceptor, las neuronas del rafe −56 %; corteza −26 %, amígdala −65 % |
| Reserpina | dopamina −81 %, serotonina −93 %, noradrenalina −85 %; la corteza cae un 60 % |
| Haloperidol | vía indirecta del estriado +90 %; las neuronas de dopamina, sin su autorreceptor, +42 % |
| Cafeína | corteza +55 %, tálamo +102 %, acetilcolina cortical +88 %, histamina +44 % |
| Benzodiacepina | apaga la corteza (−90 %) |
| Psilocibina | piramidales de capa 5 +28 %, motoneuronas +55 % |

Tres pruebas funcionales:

- **Parkinsonismo.** Al destruir el 90 % de la sustancia negra compacta, la dopamina del putamen cae un 85 %, la vía directa un 77 % y la indirecta se multiplica por 3,7. Como predice el modelo clásico de los ganglios basales, baja el pálido externo (−9 %) y sube la salida inhibidora (+5 %). La levodopa devuelve casi a su sitio la salida (+1 %) y el tálamo motor (−8 %).
- **Analgesia.** La respuesta del tálamo al dolor (+6,7 Hz) baja a +2,5 Hz con morfina y vuelve a +7,4 Hz al añadir naloxona.
- **Recompensa bajo fármacos.** El sabor dulce sube la dopamina del accumbens de 1,10 a 1,51. Con cocaína parte de 3,26 y llega a 3,74. Con reserpina las neuronas de dopamina siguen disparando en ráfaga, pero casi no queda dopamina que liberar (de 0,18 a 0,25).

Y cuatro de esos fármacos a varias dosis ([resultados/dosis_1.md](resultados/dosis_1.md)): un cuarto, la mitad y el doble de la dosis de la tabla anterior. La escala de dosis es propia del modelo: multiplica linealmente el efecto del fármaco sobre su diana.

| Fármaco | Lectura | × 0,25 | × 0,5 | × 1 | × 2 |
|---|---|---:|---:|---:|---:|
| Cocaína | dopamina del estriado | +50 % | +103 % | +190 % | +318 % |
| Cocaína | vía directa del estriado | +40 % | +90 % | +147 % | +194 % |
| Haloperidol | vía indirecta del estriado | +37 % | +46 % | +90 % | +167 % |
| Cafeína | corteza | +28 % | +41 % | +55 % | +72 % |
| Cafeína | tálamo | +56 % | +78 % | +102 % | +133 % |
| Benzodiacepina | corteza | −31 % | −50 % | −90 % | −98 % |

Todas las celdas superan tres veces el ruido del placebo salvo una: la vía directa con un cuarto de la dosis de cocaína (+40 %). La cocaína, la cafeína y el haloperidol dan una respuesta graduada: a más dosis, más efecto, sin saltos. La cafeína actúa más que en el cerebro de la versión anterior (en la corteza, +55 % frente a +38 % con la dosis de la tabla): bloquea los receptores de adenosina, y los núcleos de la vigilia tienen ahora más (apartado «Sueño y vigilia» de [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md)). La benzodiacepina también crece con la dosis, pero muy deprisa: con la dosis de la tabla anterior ya quita el 90 % de la actividad de la corteza; se comenta a continuación.

Lo que no sale, o hay que leer con cuidado:

- **Los depresores apagan la red en un margen estrecho.** La benzodiacepina deja poco margen para la sedación: con un cuarto de la dosis la corteza pierde casi un tercio de su actividad; con la mitad, la mitad, y con ella caen el tálamo (−60 %), la vía directa del estriado (−85 %) y el locus coeruleus (−40 %); con la dosis entera, el 90 %. A esa dosis es más una anestesia que una sedación. Interpretación, sin comprobar: la vigilia de la red es un estado que se sostiene a sí mismo (corteza, tálamo y núcleos de la vigilia se excitan entre sí) y, cuando la inhibición gana, se viene abajo entero. En la red del 5 % las mismas dosis dan una caída más gradual (−19, −29, −65 y −88 %): el margen entre despierta y apagada se estrecha al crecer la red, y no está estudiado por qué (las dos redes tienen las mismas sinapsis por neurona, unas 22).
- **Nicotina.** Baja la actividad de las piramidales de capa 5 (−17 %) y del conjunto de la corteza (−16 %), al contrario que su efecto estimulante real.
- **Morfina y clonidina en reposo.** Las dos frenan el locus coeruleus (−15 y −30 %) y la noradrenalina de la corteza (−20 y −25 %), pero no llegan a tres veces el ruido del placebo, y por eso ya no salen en la tabla. La clonidina hace casi lo mismo que en el cerebro de la versión anterior (−32 y −36 %); lo que ha crecido es el ruido: el locus coeruleus varía por sí solo un 10 %, y antes un 7 %. La morfina, en cambio, hace menos que entonces: el locus coeruleus bajaba un 34 %, la noradrenalina un 34 % y el tálamo un 26 % (ahora, un 7 %). No está estudiado por qué. Contra el dolor sigue actuando (arriba).
- **Parkinsonismo incompleto.** El tálamo motor sí se frena (−20 %, cuando la red varía por sí sola un 5 %; en el cerebro de la versión anterior, −21 %; en el primer cerebro con los reflejos apenas bajaba, −5 %, y en el cerebro adulto anterior bajaba un 20 %), pero el subtalámico no sube (−1 %) y las motoneuronas no se frenan (+4 %, con una variación propia del 11 %). Tampoco aparece la oscilación beta exagerada ([resultados/beta_1.md](resultados/beta_1.md)): el subtalámico y el pálido externo ya oscilan a unos 28 Hz en la red sana y, con la lesión, ese ritmo no gana potencia (−8 % en el subtalámico y −9 % en el pálido externo, sin separarse de lo que varía de una repetición a otra; 4 repeticiones de cada condición). Lo que sí crece con claridad, en las cuatro repeticiones, son las fluctuaciones lentas, por debajo de 13 Hz (en el subtalámico, de 3,42 a 10,9 Hz², un 219 % más; en el pálido externo, de 1,17 a 12,8 Hz²).
- **Clonidina y dolor.** Apenas reduce la respuesta al dolor (de +6,7 a +6,3 Hz), mucho menos que la morfina.
- **Tono opioide.** Con morfina y naloxona juntas la respuesta al dolor queda por encima de la normal (+7,4 frente a +6,7 Hz): la red tiene un tono opioide de fondo que la naloxona también bloquea. En una persona sana ese tono apenas se nota.

### 4. Aprende con reglas biológicas

Informe: [resultados/aprendizaje_1.md](resultados/aprendizaje_1.md). En todos los casos la sinapsis solo dispone de su propia actividad y de la química de su región.

**Dopamina (aprendizaje por refuerzo).** Se estimula la corteza motora y a continuación llega una consecuencia por las vías del gusto. Cambio del peso medio de las sinapsis corteza → estriado que acababan de estar activas, tras 6 ensayos:

| Consecuencia | Señal de refuerzo | Vía directa (D1) | Vía indirecta (D2) |
|---|---:|---:|---:|
| Recompensa (sabor dulce) | +0,16 | +22,6 % | −10,5 % |
| Ninguna | −0,01 | +9,3 % | −4,8 % |
| Castigo (sabor amargo) | −0,18 | −0,4 % | +2,6 % |
| Ráfaga de serotonina (se estimula el rafe dorsal) | −0,76 | −9,2 % | +17,0 % |
| Recompensa, pero sin neuronas de dopamina | −0,75 | −3,3 % | +32,9 % |

Estimular la corteza sin consecuencia alguna (fila «ninguna») ya mueve los pesos: la señal de refuerzo queda en cero durante la ventana de la consecuencia (−0,01), pero la vía directa se refuerza (+9,3 %) y la indirecta se debilita (−4,8 %). En el cerebro de la versión anterior iba al revés (−8,2 % y +14,4 %, con una señal de −0,13). Descontado ese cambio, la recompensa refuerza la vía directa («hazlo otra vez»; +13,3 puntos) y debilita la indirecta (−5,7 puntos), y el castigo hace lo contrario: debilita la directa (−9,7 puntos) y refuerza la indirecta (+7,4 puntos). En el cerebro de la versión anterior el castigo apenas se distinguía de no dar nada (0,0 y +0,9 puntos). Sin neuronas de dopamina el dulce ya no refuerza nada: la falta de dopamina actúa como un castigo permanente (la vía indirecta se refuerza un 32,9 %).

**Serotonina.** Sus dos papeles son hipótesis del modelo:

- *Oponente aversivo*: una ráfaga de serotonina (×3,1 en el putamen) actúa como un castigo aunque las neuronas de dopamina no cambien su disparo (cuarta fila de la tabla).
- *Paciencia*: la serotonina alarga la vida de la traza de elegibilidad. Con el rafe intacto (traza de 0,9 s), una recompensa que llega 0,3 s tarde todavía enseña algo más de la mitad de lo que enseña una inmediata (+7,5 frente a +13,3 puntos, descontado lo que cambian los pesos sin consecuencia). Si en la misma red solo se acorta la traza a los 180 ms que tendría sin serotonina, la recompensa casi deja de enseñar, también la inmediata (+0,6 puntos; la retrasada, +0,5). El cociente entre las dos no baja: sube, de 0,56 a 0,81, cuando según la hipótesis debería caer mucho. Con cambios de menos de un punto es una medida poco fiable. En el cerebro de la versión anterior apenas bajaba, de 0,67 a 0,59, y en el primer cerebro con los reflejos sí caía, de 0,33 a cero. No es un resultado estable: en el cerebro adulto anterior el cociente quedaba igual (0,31 con la traza larga y 0,36 con la corta) y en el de antes caía de 0,49 a 0,13. Lesionar de verdad el rafe no sirve como prueba limpia: también desaparece el término aversivo y la señal de refuerzo sube de +0,16 a +0,34. Sin consecuencia, las sinapsis recién activas se refuerzan casi igual con el rafe que sin él (+9,3 y +9,7 %).

**Cerebelo (aprendizaje supervisado).** Un contexto (fibras musgosas) emparejado con la señal de error de la oliva inferior en una mitad del cerebelo, y el mismo contexto sin error en la otra:

| Hemisferio cerebeloso | Peso fibra paralela → Purkinje | Respuesta de Purkinje al contexto | Respuesta del núcleo dentado |
|---|---:|---:|---:|
| Con error | **−42,1 %** | de +15,5 a +6,0 Hz | de −1,4 a +4,9 Hz |
| Sin error | −2,2 % | de +10,8 a +10,1 Hz | de +3,1 a +2,7 Hz |

El peso de las fibras paralelas cae en el lado con error mucho más que en el otro, y la respuesta también separa los dos lados: las células de Purkinje del lado con error pierden el 61 % de su respuesta al contexto (−9,5 Hz) y las del otro, el 7 % (−0,7 Hz). El núcleo dentado, al que inhiben, pasa a responder al contexto en el lado con error; en el otro ya respondía algo y apenas cambia. En el cerebro de la versión anterior la separación era menor: las células de Purkinje del lado con error perdían la mitad de su respuesta (−7,5 Hz) y las del otro, una quinta parte (−3,0 Hz). En el primer cerebro con los reflejos la respuesta no separaba los dos lados: las células de Purkinje respondían algo menos al contexto en los dos (−1,1 Hz con error y −1,3 Hz sin él) y el núcleo dentado, algo más en los dos. En el cerebro adulto anterior la caída de la respuesta de Purkinje sí era propia del lado con error (de +10,1 a +6,3 Hz).

**Acetilcolina y noradrenalina (la puerta).** Cuánto cambia la corteza auditiva al oír 6 tonos, comparado con la misma simulación con la puerta anulada: con más acetilcolina (fisostigmina) ×2,27; sin núcleo basal de Meynert ×0,51; sin locus coeruleus ×0,45.

Lo que no sale limpio: la consecuencia funcional del refuerzo (cuánto responde el putamen a un pulso de prueba después de entrenar). La vía indirecta del putamen recién estimulado va en el sentido esperado: tras la recompensa responde mucho menos (de +0,98 a +0,45 Hz), tras estimular sin consecuencia, algo menos (+0,83), y tras el castigo, más (+1,12). Pero la vía directa apenas cambia (+1,03 tras la recompensa, +0,98 sin consecuencia y +0,88 tras el castigo, frente a +1,01): sus pesos suben un 22,6 % con la recompensa y su respuesta no. En el cerebro de la versión anterior respondía más tras las tres por igual. Y la recompensa no es del todo selectiva: las vías que no se habían estimulado también se refuerzan, entre cuatro y cinco veces menos (+2,6 y +3,7 puntos).

### 5. Un hallazgo: la vigilia de un solo hemisferio

En la primera versión, cada núcleo de la vigilia (locus coeruleus, tuberomamilar, orexina y pedunculopontino) liberaba su transmisor solo en su propio hemisferio. La red de 8 millones maduró entonces con una **vigilia de un solo hemisferio**: sin estímulos, los dos lados se alternaban cada pocos segundos (correlación de −0,40) y, al congelar la homeostasis para hacer un experimento, uno de los dos se apagaba (tálamo a 13,5 Hz en un lado y 0,8 Hz en el otro).

La causa no estaba en el cuerpo calloso sino en la química. Cada hemisferio cerraba su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), y el único freno lento, la adenosina, era común a los dos: estabilizaba la suma de los hemisferios, no su diferencia. Con la liberación bilateral la red queda acompasada.

El experimento hace la prueba al revés sobre la red actual: devuelve a esos núcleos su liberación ipsilateral, o corta el cuerpo calloso ([resultados/hemisferios_1.md](resultados/hemisferios_1.md)):

| Condición (8 s, con todo congelado; media de 3 repeticiones) | Asimetría media del tálamo | Correlación entre las dos cortezas |
|---|---:|---:|
| La red tal como es | 0,02 | +0,21 |
| Sin fibras callosas ni comisurales (2,8 millones de sinapsis cortadas) | 0,03 | −0,01 |
| Solo el locus coeruleus ipsilateral | 0,05 | +0,05 |
| Los cuatro núcleos ipsilaterales | 0,09 | +0,12 |
| Los cuatro ipsilaterales y sin fibras callosas | 0,08 | +0,09 |

La asimetría es |izquierdo − derecho| / (izquierdo + derecho): 0 significa hemisferios iguales. En el cerebro adulto actual la prueba desequilibra algo los hemisferios: con los cuatro núcleos ipsilaterales la asimetría pasa de 0,02 a 0,09 (máxima 0,26). En cada una de las tres repeticiones queda por encima de la de la red sin tocar (entre 0,08 y 0,10, frente a entre 0,02 y 0,03), y la diferencia media pasa de 0,05, el umbral a partir del cual el experimento lo da por desequilibrio; el informe lo llama parcial. Ningún hemisferio llega a apagarse. En el cerebro de la versión anterior pasaba de 0,03 a 0,07 (máxima 0,22), sin llegar a ese umbral. En el primer cerebro con los reflejos pasaba de 0,04 a 0,19 (máxima 0,40). En los dos cerebros adultos anteriores pasaba de 0,02 a 0,15 y de 0,04 a 0,06.

Del cerebro anterior se dijo que lo protegía el componente lento del hipocampo: en seis cerebros desarrollados al 25 % de escala, la asimetría provocada quedaba entre 0,11 y 0,18 en los tres que no lo llevaban y entre 0,05 y 0,09 en los tres que sí. El primero con los reflejos lo llevaba y se desequilibró igual, a escala completa y al 25 % (de 0,03 a 0,19), así que esa explicación no basta. Lo que ha cambiado entre los dos es el genoma de los reflejos, y no está identificado qué parte de él. No es una vía que actúe en el momento: en el cerebro del 25 %, cortar la vía del dorsomedial a la orexina sube la asimetría a 0,30, cortar la del colículo superior al pedunculopontino y al tálamo intralaminar la deja en 0,20, y callar el colículo profundo la sube a 0,28 (el dorsomedial y el colículo son lo único que el genoma de los reflejos cambió y que llega a los sistemas de la vigilia). Lo que sí la baja es dejar bilateral la orexina (0,12). En todas estas pruebas, lo que quita excitación a los sistemas de la vigilia agranda el desequilibrio. Como en el cerebro anterior, la diferencia parece estar en cómo madura la red. En la red del 5 % también aparece con el genoma actual (de 0,02 a 0,11, [resultados/hemisferios_0.05.md](resultados/hemisferios_0.05.md)).

Dos cosas más de la tabla. Cortar el cuerpo calloso sigue sin cambiar la asimetría, con los núcleos bilaterales (0,03 frente a 0,02) y con los ipsilaterales (0,08 frente a 0,09), pero baja la correlación entre las dos cortezas de +0,21 a −0,01, y la deja por debajo de la de la red sin tocar en cada una de las tres repeticiones: las fibras callosas no son lo que mantiene equilibrados los hemisferios, pero sí aportan parte de su sincronía rápida. Con todo congelado la correlación es de +0,21 en este ensayo. El registro del adulto tras el desarrollo dio +0,12 en otras condiciones (apartado 1). En el cerebro de la versión anterior, congelado, bajaba a +0,01. Con los cuatro núcleos ipsilaterales varía de una repetición a otra entre +0,05 y +0,21, así que con 8 s es una medida poco fiable.

![Tasa del tálamo izquierdo y derecho en cada condición](resultados/hemisferios_1.png)

## Qué es aproximado

Esto es una prueba, no un modelo validado del cerebro.

- **Escala.** 8 millones de neuronas frente a 86.000 millones, y unas 22 sinapsis por neurona frente a miles. Los núcleos pequeños y las células de Purkinje están sobrerrepresentados.
- **Vías abreviadas.** Algunas cadenas se resumen en un salto (por ejemplo, sabor dulce → dopamina); están marcadas como «abreviada» en [docs/CONEXIONES.md](docs/CONEXIONES.md).
- **Parámetros del modelo.** Las magnitudes de la química (densidades de receptores, afinidades, constantes de tiempo), los pesos de los relevos sensoriales y la escala global de la excitación son valores elegidos, no medidos.
- **Hipótesis.** Los papeles de la serotonina en el aprendizaje (paciencia y oponente aversivo) y la forma de la puerta de la acetilcolina y la noradrenalina son hipótesis inspiradas en la literatura; no hay consenso sobre ellos.
- **Sistemas de vigilia bilaterales.** El locus coeruleus, el núcleo tuberomamilar, la orexina y el pedunculopontino liberan en los dos hemisferios por igual (ver el hallazgo de más arriba); en el encéfalo real predominan en su propio lado.
- **Componente lento del hipocampo.** Las vías de avance del hipocampo (de la corteza entorrinal al giro dentado, a CA3 y a CA1; de CA3 a CA1 y de CA1 al subículo) llevan, además de su sinapsis rápida, una proyección NMDA de peso fijo. Sin ella sus células solo respondían a las salvas síncronas de la entorrinal, y un aumento sostenido de su actividad no pasaba del primer eslabón. La base de conocimiento sitúa el receptor NMDA en la vía perforante y en las colaterales de Schaffer; extenderlo a las otras dos vías, el número de contactos y el peso son decisiones del modelo. Hay poco margen para subirlos: en la prueba que se hizo con un peso un 50 % mayor, el hipocampo en reposo se volvió biestable y la red, al congelar la homeostasis, se durmió. En el cerebro adulto anterior pareció además proteger del desequilibrio entre hemisferios del apartado 5, pero el primero con los reflejos, que también lo llevaba, se desequilibró igual.
- **Medidas con la homeostasis congelada.** Los experimentos congelan la homeostasis para medir efectos agudos y parten del adulto tal como se guarda al terminar de madurar, que está del lado de la vigilia: el preóptico ventrolateral dispara a menos de 1 Hz, y la noradrenalina, la histamina y la serotonina de la corteza quedan entre un 25 y un 40 % por encima de su nivel tónico. Congelado se queda así; con todo vivo, en 10 s el preóptico ventrolateral sube a 1,6 Hz y la noradrenalina baja a 1,1. El hipocampo también está por encima de su punto de trabajo (apartado 2). Cada medida se compara con una línea base tomada en ese mismo estado.
- **Red del 5 %.** Sirve para probar, no para medir. Sus núcleos son tan pequeños (entre 30 y 120 neuronas en cada parte del hipocampo) que la vigilia de la red entera oscila, y el hipocampo, ahora sensible a sus entradas, amplifica esos vaivenes: su tasa cambia alrededor de un 50 % entre ventanas de 2 s y ese ruido llega a lo que depende de él, como la dopamina del accumbens. Por eso la prueba rápida repite 16 veces su comprobación más ruidosa.
- **Cuerpo y mundo mínimos.** Los experimentos de este documento encienden receptores y leen efectores directamente. La interfaz ([docs/INTERFAZ.md](docs/INTERFAZ.md)) da a la red un cuerpo y un medio interno simplificados y con parámetros elegidos. El generador de la marcha solo se activa en la variante experimental descrita en el [apartado 24 del estudio](docs/ESTUDIO_APRENDIZAJE.md).
- **Reflejos de recién nacido.** El genoma trae la retirada ante el dolor, la orientación de la mirada, el reflejo vestíbulo-ocular, la deglución y la defensa de la temperatura, pero toscos, como en un recién nacido: los ojos van hacia una mancha de luz a saltos y con desviaciones de unos 5 a 10°, sin seguimiento suave ni integrador que sostenga la posición del ojo. Afinarlos queda para el aprendizaje. Sus circuitos siguen la neuroanatomía clásica (la base de conocimiento solo los sitúa) y sus pesos son valores elegidos.
- **Termostato sin homeostasis en el adulto.** La homeostasis de la red adulta borra en un minuto cualquier respuesta sostenida. Las poblaciones que defienden la temperatura (preóptico, dorsomedial, rafe pálido y preganglionares simpáticas) no la tienen en el adulto: el desarrollo calibra su punto de trabajo y después se queda así, y por eso pueden sostener un escalofrío o una fiebre durante horas. Con una homeostasis solo 20 veces más lenta se acostumbraban a una cama caliente: subía su punto de consigna, el cuerpo dejaba de sudar y se recalentaba. La necesidad social del preóptico sí tiene homeostasis, 20 veces más lenta que la del resto, porque una soledad dura horas. Las dos son decisiones del modelo.
- **Efectos agudos.** Los experimentos de esta sección duran segundos o minutos. La tolerancia a los fármacos no está modelada y el aprendizaje motor a largo plazo sigue [pendiente de validación](docs/coordinacion/PROTOCOLO.md). Con cuerpo, en Minecraft, el cerebro vive días y duerme, pero su sueño no tiene fases (ondas lentas y REM) ni repasa lo vivido.
- **Entrenamiento por imitación.** El control compartido con un maestro y un premio por parecerse a él son atajos de ingeniería, no la forma en que aprende un bebé ([docs/ENTRENAMIENTO.md](docs/ENTRENAMIENTO.md#qué-es-aproximado)).
- **No modelado.** Glía, sinapsis eléctricas, endocannabinoides, óxido nítrico, glicina, cotransmisión y morfología dendrítica.

## Documentación

| Documento | Contenido |
|---|---|
| [Coordinación del estudio](docs/coordinacion/README.md) | diagnóstico, protocolo, decisiones y conversaciones entre Codex y Claude |
| [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) | cómo está hecha: genoma, tipos de neurona, autocableado, homeostasis, plasticidad, motor |
| [docs/NEUROQUIMICA.md](docs/NEUROQUIMICA.md) | química por volumen, receptores, fármacos y aprendizaje modulado |
| [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md) | todas las neuronas receptoras y efectoras |
| [docs/INTERFAZ.md](docs/INTERFAZ.md) | el cuerpo, los sentidos, el medio interno y el protocolo para conectarla a un simulador o un juego |
| [docs/MINECRAFT.md](docs/MINECRAFT.md) | el servidor de Minecraft donde cada cerebro tiene un cuerpo: sentidos, cuerpo articulado, comandos y cuántas neuronas por bot |
| [docs/ENTRENAMIENTO_FISICO.md](docs/ENTRENAMIENTO_FISICO.md) | el entrenamiento en el simulador de física: las lecciones, los exámenes, la escalera de objetivos y cómo definir uno nuevo |
| [docs/ENTRENAMIENTO.md](docs/ENTRENAMIENTO.md) | el entrenamiento por imitación en el mundo de Minecraft (experimento, en pausa): el mundo, el maestro, el premio, las lecciones y lo medido |
| [docs/ESTUDIO_APRENDIZAJE.md](docs/ESTUDIO_APRENDIZAJE.md) | por qué el cerebro adulto no aprendía (siete causas medidas una por una), los ensayos y el arreglo adoptado: la consigna aprendida y la variante nueva del genoma |
| [docs/POBLACIONES.md](docs/POBLACIONES.md) | las 1.079 poblaciones y los tipos celulares |
| [docs/CONEXIONES.md](docs/CONEXIONES.md) | quién puede conectarse con quién (y `docs/proyecciones.csv`, las 9.565 proyecciones) |
| [docs/TABLAS_NEUROQUIMICA.md](docs/TABLAS_NEUROQUIMICA.md) | liberación, receptores por tipo celular y fármacos |
| `resultados/*.md` | informes de los experimentos |
