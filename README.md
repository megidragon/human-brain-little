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
| Poblaciones | 1.042, en 86 regiones del atlas del proyecto |
| Proyecciones permitidas por el genoma | 8.947 |
| Sinapsis creadas por la red | 173.397.699 |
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
| `python experimentos/desarrollo.py 1.0` | La red nace sin sinapsis, se cablea, madura y se guarda | 40 s | 12 min |
| `python experimentos/estimulos.py 1.0 4` | Batería de 27 estímulos: ¿llega la señal adonde dice la anatomía? | ≈ 6 min | ≈ 35 min |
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
├── pruebas/             pruebas rápidas de regresión (la red y la interfaz)
├── docs/                documentación
├── resultados/          informes, figuras y cerebros adultos guardados
└── brain-map/           base de conocimiento del encéfalo (01-anatomia … 05-recursos) y atlas 3D
```

## Los sistemas del encéfalo

| División | Neuronas | Qué incluye |
|---|---:|---|
| **Cerebelo** | 6.400.000 | 10 lóbulos por hemisferio con granulosas, Golgi, Purkinje e interneuronas moleculares; núcleos dentado, interpuesto y fastigio; oliva inferior |
| **Neocorteza** | 1.483.772 | 36 áreas por hemisferio; en cada una, capas 2/3, 4, 5 (IT y ET) y 6 más interneuronas PV, SST, VIP y Lamp5 |
| Tálamo | 21.400 | 13 núcleos de relevo, asociación e intralaminares, y el núcleo reticular |
| Ganglios basales | 21.500 | caudado, putamen y accumbens (vías directa D1 e indirecta D2), pálidos, subtalámico, sustancia negra y área tegmental ventral |
| Hipocampo y sistema olfatorio | 19.200 | giro dentado, CA3, CA1, subículo; bulbo olfatorio y corteza piriforme |
| Amígdala, claustro, habénula, prosencéfalo basal | 7.780 | núcleos basolateral y central; Ch4 (Meynert) y septum |
| Hipotálamo | 3.180 | hambre y saciedad, sed, temperatura, estrés, reloj circadiano, sueño y vigilia |
| Tronco del encéfalo | 24.400 | colículos, sustancia gris periacueductal, rafe, locus coeruleus, pedunculopontino, formación reticular, relevos sensoriales, generador del ritmo respiratorio |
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

## Qué se ha medido en la red de 8 millones

Todo lo que sigue se midió en la red completa; los informes con todas las tablas están en `resultados/`. Lo que no salió también está aquí, al final de cada apartado.

### 1. Se cablea sola

La red nace con **0 sinapsis**. En 20 s de vida simulada crea 208,7 millones (sobreproducción) y la poda las deja en **173,4 millones**: 105,8 en la corteza, 64,4 en el cerebelo y 3,1 en el resto. Nadie fija un solo peso: la homeostasis lleva cada sistema a su tasa de reposo.

![Sinaptogénesis, actividad y neuromoduladores durante el desarrollo](resultados/desarrollo_1.png)

El adulto, sin estímulos, mantiene una actividad irregular sin un ritmo dominante (la potencia se reparte sobre todo entre 4 y 13 Hz), los dos hemisferios acompasados (correlación +0,18) y los neuromoduladores cerca de su nivel tónico (entre 0,96 y 1,14):

| Sistema | Hz | | Sistema | Hz |
|---|---:|---|---|---:|
| Corteza · piramidales | 3,3 | | Neuronas de dopamina | 4,2 |
| Corteza · interneuronas | 7,2 | | Neuronas de serotonina | 1,6 |
| Tálamo · relevo | 9,0 | | Locus coeruleus | 2,2 |
| Estriado (vías directa e indirecta) | ≈ 1 | | Cerebelo · granulosas | 0,3 |
| Pálido externo · subtalámico · salida | 40 · 20 · 60 | | Cerebelo · Purkinje | 40 |
| Hipocampo | 1,8 | | Motoneuronas | 3,2 |

![Actividad espontánea del cerebro adulto](resultados/raster_1.png)

Informe: [resultados/desarrollo_1.md](resultados/desarrollo_1.md).

### 2. Las secciones se comunican como dice la anatomía

Batería de 27 pruebas ([resultados/estimulos_1.md](resultados/estimulos_1.md)). En cada una se enciende un grupo de receptores, o se inyecta corriente en un núcleo, y se comprueba con 4 ensayos si la actividad cambia donde la anatomía documentada dice que debe cambiar, y si se queda quieta donde no debe.

De 153 predicciones, **134 se cumplen** con significación estadística, 17 van en la dirección correcta sin alcanzarla y 2 fallan; los 21 controles se quedan quietos. Algunos ejemplos (tasa de disparo durante el estímulo respecto del reposo):

| Estímulo | Qué ocurre en la red |
|---|---|
| Campo visual izquierdo | geniculado lateral y V1 **derechos** ×2,5 y ×1,7; los izquierdos no cambian (×1,0) |
| Luz en el ojo izquierdo | se contraen las dos pupilas (Edinger-Westphal ×2,9 en cada lado); núcleo supraquiasmático ×2,5 y pineal ×0,17 |
| Tacto en la mano izquierda | cuneiforme izquierdo ×1,8 → VPL y S1 **derechos**, en la zona de la mano (×1,3 y ×1,4); la zona de la pierna y el otro lado apenas se mueven (×1,06 a ×1,12) |
| Dolor en el lado izquierdo | VPL ×1,7, intralaminares ×2,3 y sustancia gris periacueductal ×2,2 derechos; noradrenalina cortical ×1,2 |
| Sabor dulce | neuronas de dopamina ×1,6–2,0; dopamina del accumbens ×1,44 |
| Sabor amargo | habénula lateral ×2,0 → neuronas de dopamina ×0,58; dopamina del accumbens ×0,76 |
| Presión arterial alta | vago cardiaco ×2,2 y bulbo ventrolateral rostral (presor) ×0,82 (barorreflejo); la salida simpática baja a ×0,85, sin llegar a ser significativa |
| CO2 alto | generador del ritmo respiratorio ×2,0; motoneuronas del diafragma ×1,9; locus coeruleus ×2,0 |
| Hambre (grelina) | neuronas AgRP ×3,8, POMC ×0,80, orexina ×2,3 |
| Sed | vasopresina ×6,2 |
| Frío / calor en la piel | hipotálamo dorsomedial ×2,36 / ×0,71 |
| Orden en la corteza motora izquierda | motoneuronas **derechas** ×3,5; las izquierdas, ×1,2 |
| Vía directa de los ganglios basales | pálido interno ×0,51 → tálamo motor ×2,7 a ×6,2 (desinhibición) |
| Vía indirecta | pálido externo ×0,78, subtalámico ×1,21, pálido interno ×1,14 → tálamo motor ×0,66 |
| Fibras trepadoras (oliva izquierda) | células de Purkinje **derechas** ×1,21; las izquierdas no cambian |
| Corteza entorrinal izquierda | giro dentado ×2,6, CA3 ×2,2, CA1 ×2,3, subículo ×2,9 y cuerpos mamilares ×1,9: la vía trisináptica y el arranque del circuito de Papez |
| CA3 del hipocampo izquierdo | CA1 ×3,5 → subículo ×4,3 → cuerpos mamilares ×2,7 → tálamo anterior ×2,1; septum lateral ×3,1 y, por la comisura, CA1 **derecho** ×2,2 |
| Neuronas de orexina (vigilia) | locus coeruleus ×1,5, rafe ×1,7, tuberomamilar ×1,6, núcleo basal ×1,4; noradrenalina y acetilcolina de la corteza ×1,4 |
| Área preóptica ventrolateral (sueño) | se apagan el locus coeruleus, el rafe, el tuberomamilar, la orexina y la corteza (×0,00 a ×0,01) |

Lo que no sale:

- **Dolor y sistema autónomo.** El dolor no sube la salida simpática (×0,99). La única vía excitadora del modelo (sustancia gris periacueductal → bulbo ventrolateral rostral) es demasiado débil y la noradrenalina que libera el dolor frena algo a las neuronas preganglionares por sus receptores α2; falta el reflejo simpático de la médula. Tampoco llega a ser significativa la pausa de dopamina que el dolor debería provocar (área tegmental ventral ×0,94).
- **Amígdala y corteza prefrontal.** La amígdala basolateral no activa la corteza prefrontal ventromedial (×0,99).
- **Final del circuito de Papez.** Con la entrada entorrinal, el tálamo anterior sube ×1,6 pero se queda justo por debajo del umbral de significación (t = 2,4), y el subículo y los cuerpos mamilares lo pasan por poco (t = 2,8 y 2,9). La señal llega; lo que ocurre es que el hipocampo en reposo alterna ratos más activos y más callados (su tasa cambia entre un 25 y un 50 % de una ventana de medio segundo a la siguiente), y esa variación pesa más cuanto más lejos del estímulo se mide. Con 12 ensayos en lugar de 4, los seis eslabones responden con claridad (de ×2,4 en el giro dentado a ×1,3 en el tálamo anterior; t entre 3,2 y 9,3).
- **Respuestas débiles.** Van en la dirección correcta sin alcanzar la significación: V4 ante el estímulo visual (×1,13; V2/V3 y V5/MT sí responden), el tono extensor de la pierna con los otolitos (×1,20), el recto medial en el reflejo vestíbulo-ocular (×1,11), la salida simpática en el barorreflejo (×0,85) y la llegada del olfato a las cortezas entorrinal y orbitofrontal (×1,24 y ×1,27).
- **Bucle motor asimétrico.** El cerebro adulto se guardó en un momento en que el bucle motor del hemisferio derecho (corteza motora, putamen, cerebelo y tálamo ventral lateral) iba más activo que el del izquierdo. Con la homeostasis viva esa ventaja se borra en unos 10 s, pero los experimentos parten de esa instantánea con la homeostasis congelada, y ahí se queda: tálamo ventral lateral a 12 Hz frente a 9 y, como la vía corticoespinal cruza, motoneuronas izquierdas a 4,7 Hz frente a 2,6 en las derechas. En el cerebro adulto anterior la instantánea salió inclinada hacia el otro lado, y menos (4,3 frente a 3,6 Hz). Cada prueba mide el cambio respecto de su propia línea base, pero las tasas de reposo de un lado y del otro no son comparables.

### 3. Reacciona a los químicos

Informe: [resultados/farmacos_1.md](resultados/farmacos_1.md). El mismo cerebro adulto, desde el mismo instante, se simula sin fármaco y con cada fármaco; 6 simulaciones «placebo» (sin fármaco, con otro ruido de fondo) miden cuánto cambia la red por sí sola. Todo lo que aparece en esta tabla supera tres veces ese ruido:

| Fármaco | Qué hace en la red |
|---|---|
| Cocaína | dopamina del estriado +181 %, serotonina +76 % y noradrenalina +60 % en la corteza; vía directa del estriado +149 %, indirecta −59 % |
| Anfetamina | dopamina +479 %; vía directa +300 %; corteza +37 %, tálamo +70 % |
| ISRS | serotonina cortical +58 % y, por el autorreceptor, las neuronas del rafe −44 %; tálamo −20 %, amígdala −46 % |
| Reserpina | dopamina −82 %, serotonina −95 %, noradrenalina −89 %; la corteza cae un 79 % y las motoneuronas se callan (−98 %) |
| Haloperidol | vía indirecta del estriado +126 %; las neuronas de dopamina, sin su autorreceptor, +38 % |
| Cafeína | corteza +44 %, tálamo +69 %, acetilcolina cortical +57 %, histamina +30 % |
| Morfina | locus coeruleus −40 %, noradrenalina cortical −43 %, tálamo −31 % |
| Clonidina | locus coeruleus −38 %, noradrenalina cortical −39 %, corteza −23 %, salida simpática −23 % |
| Benzodiacepina | apaga la corteza (−97 %) |
| Psilocibina | piramidales de capa 5 +28 %, motoneuronas +106 % |

Tres pruebas funcionales:

- **Parkinsonismo.** Al destruir el 90 % de la sustancia negra compacta, la dopamina del putamen cae un 85 %, la vía directa un 80 % y la indirecta se multiplica por 4,3. Como predice el modelo clásico de los ganglios basales, baja el pálido externo (−7 %), sube la salida inhibidora (+5 %) y baja el tálamo motor (−20 %; la red varía por sí sola un 4,3 %). La levodopa devuelve la salida a su sitio (+1 %) y reactiva el tálamo motor (+14 %).
- **Analgesia.** La respuesta del tálamo al dolor (+6,6 Hz) baja a +3,3 Hz con morfina y vuelve a +8,1 Hz al añadir naloxona.
- **Recompensa bajo fármacos.** El sabor dulce sube la dopamina del accumbens de 1,12 a 1,62. Con cocaína parte de 3,46 y llega a 4,03. Con reserpina las neuronas de dopamina siguen disparando en ráfaga, pero casi no queda dopamina que liberar (de 0,20 a 0,26).

Y cuatro de esos fármacos a varias dosis ([resultados/dosis_1.md](resultados/dosis_1.md)): un cuarto, la mitad y el doble de la dosis de la tabla anterior. La escala de dosis es propia del modelo: multiplica linealmente el efecto del fármaco sobre su diana.

| Fármaco | Lectura | × 0,25 | × 0,5 | × 1 | × 2 |
|---|---|---:|---:|---:|---:|
| Cocaína | dopamina del estriado | +43 % | +90 % | +181 % | +375 % |
| Cocaína | vía directa del estriado | +48 % | +90 % | +149 % | +260 % |
| Haloperidol | vía indirecta del estriado | (+33 %) | +96 % | +126 % | +167 % |
| Cafeína | corteza | +18 % | +28 % | +44 % | +57 % |
| Cafeína | tálamo | +27 % | +43 % | +69 % | +91 % |
| Benzodiacepina | corteza | −34 % | −78 % | −97 % | −99 % |

Entre paréntesis, lo que no supera tres veces el ruido del placebo. La cocaína, el haloperidol y la cafeína dan una respuesta graduada: a más dosis, más efecto, sin saltos. La benzodiacepina se satura enseguida; se comenta a continuación.

Lo que no sale, o hay que leer con cuidado:

- **Los depresores apagan la red entera.** La benzodiacepina deja poco margen para la sedación: con un cuarto de la dosis la corteza pierde un tercio de su actividad y con la mitad, el 78 %, y con ella caen el tálamo (−83 %), el estriado y el locus coeruleus (−67 %). Es más una anestesia que una sedación. Interpretación, sin comprobar: la vigilia de la red es un estado que se sostiene a sí mismo (corteza, tálamo y núcleos de la vigilia se excitan entre sí) y, cuando la inhibición gana, se viene abajo entero. En la red del 5 % las mismas dosis dan una caída más gradual (−23, −45, −72 y −93 %): el margen entre despierta y apagada se estrecha al crecer la red, y no está estudiado por qué (las dos redes tienen las mismas sinapsis por neurona, unas 22).
- **Nicotina.** Baja la actividad de las piramidales de capa 5 (−17 %; el conjunto de la corteza, −10 %, dentro del ruido), al contrario que su efecto estimulante real.
- **Parkinsonismo incompleto.** El subtalámico apenas sube (+2 %) y las motoneuronas no se frenan de forma apreciable (−8 %, lo mismo que la red varía por sí sola). Tampoco aparece la oscilación beta exagerada ([resultados/beta_1.md](resultados/beta_1.md)): el subtalámico y el pálido externo ya oscilan a 27 Hz en la red sana y, con la lesión, ese ritmo no gana potencia (−10 % y −8 %, dentro de lo que varía de una repetición a otra). Lo que sí crece son las fluctuaciones lentas, por debajo de 13 Hz (en el subtalámico, de 2,2 a 7,2 Hz²).
- **Clonidina y dolor.** Apenas reduce la respuesta al dolor (de +6,6 a +6,1 Hz).
- **Tono opioide.** Con morfina y naloxona juntas la respuesta al dolor queda por encima de la normal (+8,1 frente a +6,6 Hz): la red tiene un tono opioide de fondo que la naloxona también bloquea. En una persona sana ese tono apenas se nota.

### 4. Aprende con reglas biológicas

Informe: [resultados/aprendizaje_1.md](resultados/aprendizaje_1.md). En todos los casos la sinapsis solo dispone de su propia actividad y de la química de su región.

**Dopamina (aprendizaje por refuerzo).** Se estimula la corteza motora y a continuación llega una consecuencia por las vías del gusto. Cambio del peso medio de las sinapsis corteza → estriado que acababan de estar activas, tras 6 ensayos:

| Consecuencia | Señal de refuerzo | Vía directa (D1) | Vía indirecta (D2) |
|---|---:|---:|---:|
| Recompensa (sabor dulce) | +0,20 | **+19,6 %** | **−12,2 %** |
| Ninguna | −0,03 | 0,0 % | +0,8 % |
| Castigo (sabor amargo) | −0,24 | −7,9 % | +12,7 % |
| Ráfaga de serotonina (se estimula el rafe dorsal) | −0,75 | −22,0 % | +44,9 % |
| Recompensa, pero sin neuronas de dopamina | −0,81 | −8,7 % | +56,7 % |

La recompensa refuerza la vía directa («hazlo otra vez») y debilita la indirecta; el castigo hace lo contrario. Sin neuronas de dopamina el dulce ya no refuerza nada: la falta de dopamina actúa como un castigo permanente. Estimular la corteza sin consecuencia alguna (fila «ninguna») apenas mueve los pesos.

**Serotonina.** Sus dos papeles son hipótesis del modelo:

- *Oponente aversivo*: una ráfaga de serotonina (×3,2 en el putamen) actúa como un castigo aunque las neuronas de dopamina no cambien su disparo (cuarta fila de la tabla).
- *Paciencia*: la serotonina alarga la vida de la traza de elegibilidad. Con el rafe intacto (traza de 1 s), una recompensa que llega 0,3 s tarde todavía enseña casi un tercio de lo que enseña una inmediata (+6,2 frente a +19,6 puntos). Si en la misma red solo se acorta la traza a los 180 ms que tendría sin serotonina, la recompensa enseña siete u ocho veces menos en las dos vías (+0,9 y +2,5 puntos). Lo que no se ve en este cerebro es que la recompensa retrasada pierda más que la inmediata: el cociente entre las dos queda igual (0,31 con la traza larga y 0,36 con la corta), mientras que en el cerebro adulto anterior caía de 0,49 a 0,13. Con cambios de menos de un punto en la vía retrasada, ese cociente es una medida poco fiable. Lesionar de verdad el rafe no sirve como prueba limpia: también desaparece el término aversivo, la señal de refuerzo casi se duplica y las sinapsis recién activas se refuerzan aunque no llegue ninguna consecuencia (+9,2 %).

**Cerebelo (aprendizaje supervisado).** Un contexto (fibras musgosas) emparejado con la señal de error de la oliva inferior en una mitad del cerebelo, y el mismo contexto sin error en la otra:

| Hemisferio cerebeloso | Peso fibra paralela → Purkinje | Respuesta de Purkinje al contexto | Respuesta del núcleo dentado |
|---|---:|---:|---:|
| Con error | **−30,4 %** | de +10,1 a +6,3 Hz | de +4,1 a +7,5 Hz |
| Sin error | −7,1 % | de +12,0 a +11,8 Hz | de −2,3 a +1,4 Hz |

Tras el aprendizaje, las células de Purkinje del lado con error responden menos a ese contexto y frenan menos al núcleo dentado, cuya respuesta crece. Esta última lectura no separa bien los dos lados: en este cerebro el dentado del lado sin error también responde más que antes.

**Acetilcolina y noradrenalina (la puerta).** Cuánto cambia la corteza auditiva al oír 6 tonos, comparado con la misma simulación con la puerta anulada: con más acetilcolina (fisostigmina) ×2,27; sin núcleo basal de Meynert ×0,47; sin locus coeruleus ×0,46.

Lo que no sale limpio: la consecuencia funcional del refuerzo (cuánto responde el putamen a un pulso de prueba después de entrenar) va en la dirección esperada en la vía recién estimulada, pero es pequeña y ruidosa. Y la recompensa no es del todo selectiva: las vías que no se habían estimulado también se refuerzan, cuatro veces menos (+5 %).

### 5. Un hallazgo: la vigilia de un solo hemisferio

En la primera versión, cada núcleo de la vigilia (locus coeruleus, tuberomamilar, orexina y pedunculopontino) liberaba su transmisor solo en su propio hemisferio. La red de 8 millones maduró entonces con una **vigilia de un solo hemisferio**: sin estímulos, los dos lados se alternaban cada pocos segundos (correlación de −0,40) y, al congelar la homeostasis para hacer un experimento, uno de los dos se apagaba (tálamo a 13,5 Hz en un lado y 0,8 Hz en el otro).

La causa no estaba en el cuerpo calloso sino en la química. Cada hemisferio cerraba su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), y el único freno lento, la adenosina, era común a los dos: estabilizaba la suma de los hemisferios, no su diferencia. Con la liberación bilateral la red queda acompasada.

El experimento hace la prueba al revés sobre la red actual: devuelve a esos núcleos su liberación ipsilateral, o corta el cuerpo calloso ([resultados/hemisferios_1.md](resultados/hemisferios_1.md)):

| Condición (8 s, con todo congelado; media de 3 repeticiones) | Asimetría media del tálamo | Correlación entre las dos cortezas |
|---|---:|---:|
| La red tal como es | 0,04 | +0,02 |
| Sin fibras callosas ni comisurales (2,8 millones de sinapsis cortadas) | 0,05 | −0,05 |
| Solo el locus coeruleus ipsilateral | 0,07 | +0,05 |
| Los cuatro núcleos ipsilaterales | 0,06 | +0,06 |
| Los cuatro ipsilaterales y sin fibras callosas | 0,07 | −0,03 |

La asimetría es |izquierdo − derecho| / (izquierdo + derecho): 0 significa hemisferios iguales. En el cerebro adulto actual la prueba apenas desequilibra los hemisferios: la asimetría pasa de 0,04 a 0,06, y solo en una de las tres repeticiones un lado se adelanta con claridad (tálamo a 11,3 Hz frente a 9,3; noradrenalina a 1,32 frente a 1,03). En el cerebro adulto anterior pasaba de 0,02 a 0,15.

Lo que separa a los dos cerebros es el componente lento que ahora tiene el hipocampo; es un efecto que no se buscaba. En seis cerebros desarrollados al 25 % de escala (el original, el actual y cuatro variantes del hipocampo ensayadas durante el diseño), la asimetría provocada queda entre 0,11 y 0,18 en los tres que no lo llevan y entre 0,05 y 0,09 en los tres que sí. El mecanismo no está identificado: cortar en ese momento las salidas del hipocampo, o apagar su componente lento, no devuelve el desequilibrio, así que la diferencia está en cómo madura la red. En la red del 5 % el desequilibrio sigue apareciendo (de 0,02 a 0,20, [resultados/hemisferios_0.05.md](resultados/hemisferios_0.05.md)).

Dos cosas más de la tabla. Cortar el cuerpo calloso sigue sin cambiar la asimetría. Y con todo congelado las dos cortezas de este cerebro dejan de ir acompasadas: la correlación, que al final del desarrollo era de +0,18, queda cerca de cero.

![Tasa del tálamo izquierdo y derecho en cada condición](resultados/hemisferios_1.png)

## Qué es aproximado

Esto es una prueba, no un modelo validado del cerebro.

- **Escala.** 8 millones de neuronas frente a 86.000 millones, y unas 22 sinapsis por neurona frente a miles. Los núcleos pequeños y las células de Purkinje están sobrerrepresentados.
- **Vías abreviadas.** Algunas cadenas se resumen en un salto (por ejemplo, sabor dulce → dopamina); están marcadas como «abreviada» en [docs/CONEXIONES.md](docs/CONEXIONES.md).
- **Parámetros del modelo.** Las magnitudes de la química (densidades de receptores, afinidades, constantes de tiempo), los pesos de los relevos sensoriales y la escala global de la excitación son valores elegidos, no medidos.
- **Hipótesis.** Los papeles de la serotonina en el aprendizaje (paciencia y oponente aversivo) y la forma de la puerta de la acetilcolina y la noradrenalina son hipótesis inspiradas en la literatura; no hay consenso sobre ellos.
- **Sistemas de vigilia bilaterales.** El locus coeruleus, el núcleo tuberomamilar, la orexina y el pedunculopontino liberan en los dos hemisferios por igual (ver el hallazgo de más arriba); en el encéfalo real predominan en su propio lado.
- **Componente lento del hipocampo.** Las vías de avance del hipocampo (de la corteza entorrinal al giro dentado, a CA3 y a CA1; de CA3 a CA1 y de CA1 al subículo) llevan, además de su sinapsis rápida, una proyección NMDA de peso fijo. Sin ella sus células solo respondían a las salvas síncronas de la entorrinal, y un aumento sostenido de su actividad no pasaba del primer eslabón. La base de conocimiento sitúa el receptor NMDA en la vía perforante y en las colaterales de Schaffer; extenderlo a las otras dos vías, el número de contactos y el peso son decisiones del modelo. Hay poco margen para subirlos: en la prueba que se hizo con un peso un 50 % mayor, el hipocampo en reposo se volvió biestable y la red, al congelar la homeostasis, se durmió. Y cambia algo que no se buscaba: la red que madura con él resiste mejor el desequilibrio entre hemisferios del apartado 5.
- **Medidas con la homeostasis congelada.** Los experimentos congelan la homeostasis para medir efectos agudos, y sin ella el interruptor sueño-vigilia, que la red viva mantiene en equilibrio, cae en un segundo del lado de la vigilia: la noradrenalina, la histamina y la serotonina quedan entre un 20 y un 45 % por encima de su nivel tónico. Cada medida se compara con una línea base tomada en ese mismo estado.
- **Red del 5 %.** Sirve para probar, no para medir. Sus núcleos son tan pequeños (entre 30 y 120 neuronas en cada parte del hipocampo) que la vigilia de la red entera oscila, y el hipocampo, ahora sensible a sus entradas, amplifica esos vaivenes: su tasa cambia alrededor de un 50 % entre ventanas de 2 s y ese ruido llega a lo que depende de él, como la dopamina del accumbens. Por eso la prueba rápida repite 16 veces su comprobación más ruidosa.
- **Cuerpo y mundo mínimos.** Los experimentos de este documento encienden receptores y leen efectores directamente. La interfaz ([docs/INTERFAZ.md](docs/INTERFAZ.md)) da a la red un cuerpo y un medio interno, pero simplificados y con parámetros elegidos; y la red actual no trae reflejo de retirada, ni generador de la marcha, ni mueve los ojos hacia lo que ve.
- **Efectos agudos.** Las simulaciones duran segundos o minutos: no hay tolerancia a los fármacos, ni memoria a largo plazo, ni sueño completo.
- **No modelado.** Glía, sinapsis eléctricas, endocannabinoides, óxido nítrico, glicina, cotransmisión y morfología dendrítica.

## Documentación

| Documento | Contenido |
|---|---|
| [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) | cómo está hecha: genoma, tipos de neurona, autocableado, homeostasis, plasticidad, motor |
| [docs/NEUROQUIMICA.md](docs/NEUROQUIMICA.md) | química por volumen, receptores, fármacos y aprendizaje modulado |
| [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md) | todas las neuronas receptoras y efectoras |
| [docs/INTERFAZ.md](docs/INTERFAZ.md) | el cuerpo, los sentidos, el medio interno y el protocolo para conectarla a un simulador o un juego |
| [docs/POBLACIONES.md](docs/POBLACIONES.md) | las 1.042 poblaciones y los tipos celulares |
| [docs/CONEXIONES.md](docs/CONEXIONES.md) | quién puede conectarse con quién (y `docs/proyecciones.csv`, las 8.947 proyecciones) |
| [docs/TABLAS_NEUROQUIMICA.md](docs/TABLAS_NEUROQUIMICA.md) | liberación, receptores por tipo celular y fármacos |
| `resultados/*.md` | informes de los experimentos |
