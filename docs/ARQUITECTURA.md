# Arquitectura de la red

Este documento explica **cómo está hecha** la red: de dónde sale cada parte, cómo se cablea sola, cómo se simula y qué es una aproximación. La química y el aprendizaje modulado están en [NEUROQUIMICA.md](NEUROQUIMICA.md); el listado de neuronas de entrada y de salida, en [ENTRADAS_Y_SALIDAS.md](ENTRADAS_Y_SALIDAS.md).

## 1. La idea

Una red de **8.000.000 de neuronas de impulsos** (1/10.750 de un encéfalo humano) con la organización general del encéfalo documentado en este proyecto: las mismas grandes divisiones, los mismos núcleos, las mismas vías entre ellos con sus cruces, los mismos sistemas neuromoduladores. No pretende reproducir el detalle interno de cada región (como hace el conectoma de la mosca): es una red **genérica con forma humana**, pensada para ver cómo se comporta.

Tres decisiones de diseño lo determinan todo:

1. **El «genoma» no contiene ninguna sinapsis.** Solo declara qué poblaciones existen y qué proyecciones están permitidas (quién puede conectarse con quién, con cuántas entradas, con qué topografía y con qué regla de plasticidad). La red nace con cero sinapsis y **se cablea sola**.
2. **Las reglas de aprendizaje son locales y biológicas.** Cada sinapsis cambia con su propia actividad pre y postsináptica y con las sustancias que difunden por su región. No hay retropropagación ni función de coste.
3. **La química es un sistema aparte, por volumen.** Las neuronas moduladoras no hacen sinapsis rápidas: liberan su transmisor en las regiones que inervan y los receptores de cada tipo celular lo convierten en cambios de excitabilidad y de plasticidad.

## 2. Del conocimiento documentado al genoma

El genoma está en `cerebro/genoma/`. Cada módulo cita en su cabecera los documentos de la base de conocimiento de los que sale (las rutas `01-anatomia/…`, `02-celular/…` y `04-funcional/…` están dentro de [`brain-map/`](../brain-map/README.md)).

| Módulo | Contenido | Fuente en el proyecto |
|---|---|---|
| `base.py` | tipos celulares (parámetros de Izhikevich, signo, transmisor, tasa de reposo), estructuras `Poblacion` y `Proyeccion` | `02-celular/02` (tipos de neuronas) |
| `corteza.py` | 36 áreas × 2 hemisferios × 9 poblaciones laminares; microcircuito canónico; fascículos de asociación; comisuras | `02-celular/05`, `01-anatomia/06`, `04-funcional/02` |
| `subcortical.py` | tálamo (13 núcleos + reticular), ganglios basales, hipocampo, sistema olfatorio, amígdala, claustro, prosencéfalo basal, habénula, hipotálamo | `01-anatomia/04`, `04-funcional/03` |
| `tronco.py` | mesencéfalo, protuberancia y bulbo; relevos sensoriales; vías motoras; núcleos moduladores; conexión de entradas y salidas | `01-anatomia/05`, `01-anatomia/06`, `04-funcional/03` |
| `cerebelo.py` | 10 bloques por hemisferio (lóbulos), 3 núcleos profundos, oliva inferior | `01-anatomia/05` |
| `entradas.py`, `salidas.py` | neuronas receptoras y efectoras | `01-anatomia/05`, `04-funcional/03`, `01-anatomia/01` |
| `quimica.py` | sustancias, núcleos que las liberan, receptores, fármacos | `02-celular/04`, `01-anatomia/05` |

Los identificadores de región son los del atlas 3D (`web/js/data/SCHEMA.md`), de modo que cada población se puede situar en el modelo anatómico. Las coordenadas MNI de cada región fijan además los retardos de conducción.

### Reparto de las neuronas

| División | Neuronas | % |
|---|---:|---:|
| Cerebelo | 6.400.000 | 80,0 |
| Neocorteza | 1.481.632 | 18,5 |
| Todo lo demás (tálamo, ganglios basales, límbico, hipotálamo, tronco, interneuronas de la médula) | 99.600 | 1,2 |
| Entradas (receptoras) | 14.856 | 0,19 |
| Salidas (efectoras) | 4.152 | 0,05 |

El reparto sigue la base de conocimiento (el cerebelo tiene 69 de los 86 mil millones de neuronas; la corteza, 16). La tabla completa, población por población, está en [POBLACIONES.md](POBLACIONES.md).

## 3. Tres clases de neurona

| Clase | Cuántas | Modelo |
|---|---:|---|
| **Dinámicas** | 1.613.064 | Izhikevich (`v' = 0,04v² + 5v + 140 − u + I`, `u' = a(bv − u)`), paso de 1 ms, sinapsis de conductancia. Más de 50 tipos celulares con sus parámetros (disparo regular, ráfagas, disparo rápido, umbral bajo, talamocortical, marcapasos…) |
| **Por eventos** | 6.372.320 | Células granulosas del cerebelo: integrador con fuga (τ = 8 ms) que solo se actualiza cuando le llega una espiga. Cada una admite 4 entradas excitadoras (sus ~4 dendritas) y dispara cuando coinciden unas 3 |
| **Fuentes** | 14.856 | Neuronas receptoras: procesos de Poisson cuya tasa fija el exterior |

Simular las granulosas por eventos es lo que permite llegar a 8 millones: son el 80 % de las neuronas, disparan a 0,3 Hz y casi nunca hay que tocarlas.

Cuatro canales sinápticos: AMPA (τ = 5 ms), NMDA (100 ms; acompaña a cada sinapsis excitadora en una proporción fijada por tipo celular y, en las vías de avance del hipocampo, tiene además proyecciones propias de peso fijo), GABA_A (6 ms) y GABA_B (150 ms), más la fibra trepadora del cerebelo. Los retardos axonales salen de la distancia entre regiones (6 mm/ms, máximo 40 ms). Cada neurona dinámica recibe además un bombardeo de fondo (200 eventos/s de conductancia pequeña) que mantiene la actividad espontánea.

## 4. La red se cablea sola

Al nacer hay **0 sinapsis**. Cada 200 ms de desarrollo (`nucleo.crecer`):

1. Cada neurona de origen con huecos libres lanza intentos de contacto hacia las poblaciones que el genoma le permite.
2. El punto de destino se elige con una **topografía gaussiana** alrededor de la posición correspondiente (retinotopía, somatotopía, tonotopía…), o al azar si la vía no tiene mapa.
3. El contacto se acepta si la neurona de destino tiene sitio (cada tipo celular tiene un número máximo de entradas excitadoras e inhibidoras) y, en las vías con crecimiento hebbiano, con cuatro veces más probabilidad si **las dos neuronas han disparado en los últimos 150 ms** («las que disparan juntas se conectan»).

Y cada segundo (`nucleo.podar`): se eliminan las sinapsis cuyo peso ha caído por debajo de un umbral, hay un recambio al azar (durante el desarrollo, el 0,2 % de las sinapsis plásticas en cada poda, y la mitad en las inhibitorias) y, cuando una vía tiene más sinapsis que su objetivo, se retira el exceso **empezando por las débiles**.

Durante la primera parte del desarrollo el objetivo de cada vía plástica se infla un 35 % (**sobreproducción**) y después vuelve a su valor (**poda**), como en el desarrollo real. Mientras tanto la «experiencia» son parches aleatorios de receptores que se encienden y se apagan, la plasticidad está acelerada y el ruido espontáneo decae.

Resultado medido en la red completa (`resultados/desarrollo_1.md`):

| | |
|---|---:|
| Sinapsis al nacer | 0 |
| Máximo durante la sobreproducción | 208.413.285 |
| Sinapsis del adulto | 174.372.037 (99,6 % del objetivo del genoma) |
| de ellas, en la corteza | 106.736.205 |
| de ellas, en el cerebelo | 64.429.422 |
| Tiempo simulado | 30 s de desarrollo + 12 s de maduración |

El cableado concreto (qué neurona con cuál) depende de la semilla, de la actividad y de la experiencia; el genoma solo fija la estadística. El resumen de quién puede hablar con quién está en [CONEXIONES.md](CONEXIONES.md), y las 9.055 proyecciones, una por una, en `proyecciones.csv`.

**En el adulto, las sinapsis reforzadas se quedan.** En la corteza real las espinas pequeñas aparecen y desaparecen en horas o días, y las grandes duran meses o años (Kasai y otros, 2003; Holtmaat y otros, 2005). La probabilidad de que una espina desaparezca baja con su tamaño (Yasumatsu y otros, 2008), y el tamaño sigue a la fuerza de la sinapsis (Matsuzaki y otros, 2004). Algunas de las que se forman al aprender duran toda la vida (Yang, Pan y Gan, 2009). Por eso, en el adulto, el recambio al azar depende de la fuerza de cada sinapsis:

- la que no se ha reforzado (con el peso con que nació, o menos) vive de media un día;
- reforzarla alarga su vida de forma exponencial, hasta un año cuando llega al peso máximo;
- las inhibitorias viven el doble.

Esos días son del reloj lento: el del cuerpo si la red tiene uno (la `compresion` de la [interfaz](INTERFAZ.md); en Minecraft, 72 s del cuerpo por segundo de red, así que un día del mundo son 20 minutos de red) y el real si no. Los dos valores, un día y un año, están en `cerebro/simulador.py` (`VIDA_DEBIL_S` y `K_ESTABLE`). Los experimentos de `resultados/` no lo notan, porque congelan el cableado. Lo notan solo los 10 s de actividad adulta de los informes de desarrollo, que ya están rehechos con esta regla: el desarrollo sale idéntico, y en esos 10 s ya no se renuevan sinapsis al azar, así que la red completa acaba con 174,4 millones en vez de 173,3.

Antes el adulto conservaba el recambio del desarrollo, igual para todas. Una sinapsis plástica vivía así unos 8 minutos de red, y los bebés de Minecraft se recableaban varias veces al día. En el cerebro de Ana, tras 18 días del mundo, las sinapsis que siguen al cabo de uno y de diez días son:

| Sinapsis | Antes, al día siguiente | Ahora, al día siguiente | Ahora, a los diez días |
|---|---:|---:|---:|
| Hebbianas | 8 % | 79 % | 40 % |
| Inhibitorias | 30 % | 96 % | 86 % |
| Del estriado (dopamina) | 9–11 % | 65–78 % | 6–22 % |

Las del estriado duran menos porque la dopamina todavía apenas las ha reforzado. Medido después en Ana y en Beto, al cabo de su primer día del mundo con la regla: siguen el 78–79 % de las hebbianas, el 97 % de las inhibitorias y el 70–83 % de las del estriado.

## 5. Homeostasis

Ninguna tasa de disparo está impuesta: cada neurona la regula sola hacia la tasa de reposo de su tipo celular.

- **Escalado sináptico** (neuronas gobernadas por sus entradas: piramidales, interneuronas, tálamo, estriado…): un factor multiplicativo sobre toda su excitación.
- **Excitabilidad intrínseca** (marcapasos: pálido, subtalámico, Purkinje, núcleos moduladores…): una corriente de sesgo.
- **Plasticidad inhibitoria** (regla de Vogels): las sinapsis GABA sobre una neurona se refuerzan si esta dispara por encima de su objetivo.
- **Homeostasis lenta o ninguna.** En el adulto la homeostasis devuelve cada neurona a su tasa objetivo en alrededor de un minuto, y con eso borra cualquier respuesta sostenida. Las poblaciones que defienden la temperatura (preóptico medial, dorsomedial, rafe pálido y preganglionares simpáticas) no la tienen en el adulto (parámetro `homeostasis` de la población a 0): el desarrollo calibra su punto de trabajo y el adulto lo conserva, para poder sostener durante horas la respuesta al frío o a la fiebre. Con una homeostasis 20 veces más lenta se acostumbraban a una cama caliente: subía su punto de consigna, el cuerpo dejaba de sudar y se recalentaba. La aclimatación real al calor tarda días y va en sentido contrario: se empieza a sudar antes (Périard 2015). La necesidad social del preóptico sí la tiene, 20 veces más lenta, porque una soledad dura horas. Durante el desarrollo todas van al mismo ritmo.

Con eso la red adulta de 8 millones queda, sin estímulos, en: piramidales 3,5 Hz, interneuronas 7,9, tálamo 9,3, estriado 1,2 y 1,3 (vías directa e indirecta), pálido externo 40, subtalámico 21, salida de los ganglios basales 60, dopamina 4,1, serotonina 1,6, locus coeruleus 2,3, Purkinje 40, granulosas 0,3 Hz. La actividad cortical fluctúa (coeficiente de variación 0,46) sin un ritmo dominante —la potencia se reparte sobre todo entre 4 y 13 Hz—, y los dos hemisferios están activos a la vez, sin alternarse, aunque casi sin correlación entre ellos: +0,02. En 10 s es una medida ruidosa: antes de rehacer el informe salía +0,16, y el experimento de los hemisferios mide +0,01.

## 6. Reglas de plasticidad

| Regla | Sinapsis (adulto) | Dónde | Qué hace |
|---|---:|---|---|
| Hebbiana (STDP) | 74,6 M | corteza, tálamo-corteza, hipocampo, amígdala | pre antes que post potencia (τ = 17 ms); post antes que pre deprime (τ = 34 ms). Su velocidad la abren la acetilcolina y la noradrenalina |
| Fija | 55,2 M | relevos sensoriales, tronco, ganglios basales internos, fibras musgosas, componente lento (NMDA) del hipocampo | vías innatas |
| Inhibitoria homeostática | 23,5 M | interneuronas → principales | equilibra excitación e inhibición |
| Cerebelosa | 19,2 M | fibra paralela → Purkinje | se deprime si la fibra trepadora (error) llega poco después |
| Tres factores (dopamina) | 0,87 M | corteza, hipocampo, amígdala y bulbo olfatorio → estriado | la coincidencia deja una traza de elegibilidad; la dopamina decide el signo |

La hebbiana, la cerebelosa y la de tres factores se ponen a prueba en `resultados/aprendizaje_1.md`.

## 7. Cómo se comunican las partes

Las vías largas están en el genoma con su lateralidad real. La batería de `experimentos/estimulos.py` (32 pruebas) las pone a prueba una por una: en la red de 8 millones se cumplen 169 de sus 192 predicciones, otras 18 van en la dirección correcta sin alcanzar la significación y 5 fallan; 23 de los 26 controles se quedan quietos (`resultados/estimulos_1.md`; lo que falla está resumido en el [README](../README.md)). Algunas de las vías que se comprueban:

- **Visión**: retina → cuerpo geniculado lateral → V1, con el cruce parcial del quiasma (cada hemisferio ve el campo visual contrario); reflejo pupilar bilateral por el pretecto; vía retinohipotalámica al núcleo supraquiasmático.
- **Audición**: tonotopía desde la cóclea; bilateral desde la oliva superior.
- **Tacto y dolor**: columna dorsal–lemnisco medial y vía espinotalámica, cruzadas, con somatotopía hasta S1.
- **Gusto, olfato, vestibular, visceral y humoral** (barorreceptores, CO2, grelina, leptina, osmolaridad, temperatura).
- **Motor**: corteza motora → tracto corticoespinal (88 % cruzado) → motoneuronas; bucle corteza–puente–cerebelo–tálamo; reflejo vestíbulo-ocular.
- **Ganglios basales**: vías directa, indirecta e hiperdirecta; cinco bucles corticoestriatales.
- **Límbico**: vía trisináptica del hipocampo, circuito de Papez, amígdala y sus salidas. La entrada entorrinal recorre la cadena giro dentado → CA3 → CA1 → subículo → cuerpos mamilares → tálamo anterior gracias al componente lento (NMDA) de las vías de avance del hipocampo. Sin él, sus células principales solo respondían a las salvas síncronas de la entorrinal: un aumento sostenido de la tasa no las movía, porque los impulsos sueltos no coinciden en los 5 ms de la sinapsis rápida y la inhibición anticipada, que sí sigue a cada impulso, lo cancelaba. La respuesta pierde fuerza de un eslabón al siguiente (giro dentado ×2,6, CA3 ×2,1, CA1 ×1,9, subículo ×2,1, cuerpos mamilares ×1,7 y tálamo anterior ×1,3), pero en el cerebro adulto actual los seis la muestran con significación con 4 ensayos; en el anterior, aun con 12 ensayos, solo el giro dentado y CA1.
- **Hipotálamo**: hambre y saciedad, sed, temperatura, estrés (eje con cortisol), sueño y vigilia. La temperatura tiene sus dos defensas: contra el frío, preóptico –| dorsomedial → rafe pálido → simpático de la termogénesis y la vasoconstricción (y TRH); contra el calor, preóptico → simpático de la sudoración.
- **Reflejos del tronco y la médula**: retirada ante el dolor (interneuronas del asta → flexores del miembro dolorido, inhibición recíproca de sus extensores y extensión cruzada de la otra pierna); orientación de la mirada (colículo superior → neuronas de ráfaga de la formación reticular pontina paramediana del otro lado → abducens y, por el fascículo longitudinal medial, recto medial del ojo contrario, con neuronas omnipausa e inhibidoras de ráfaga); deglución (sabores apetecibles y tacto de la boca → generador del bulbo → faringe de los dos lados, lengua y mandíbula, con una pausa de la respiración). Son reflejos de recién nacido: existen y tienen el signo correcto, pero son toscos.

## 8. El motor

`cerebro/nucleo.py`, en Python compilado con **numba** (CPU, varios hilos). Hay otro igual para la tarjeta gráfica: ver «En la tarjeta gráfica», más abajo.

- Las sinapsis se guardan por proyección, en filas de capacidad fija por neurona de origen. Cada espiga presináptica se visita dos veces: al llegar (entrega su conductancia) y unos milisegundos después (plasticidad, leyendo la historia de espigas de 64 ms de la neurona destino).
- El reparto se hace en paralelo por grupos de poblaciones destino disjuntas, sin carreras de escritura.
- El azar no tiene estado: es una función de (neurona, instante, semilla), así que el resultado no depende del número de hilos.
- La hora de las dos trazas que decaen con el tiempo, la de enseñanza de la fibra trepadora y el potencial de las granulosas, se guarda en float32 módulo 2^24 ms (≈ 4,66 h). Hasta ese valor float32 la representa exacta. Cada 70 minutos simulados, un barrido pone a cero las trazas que ya no cuentan: así ninguna de hace horas pasa por reciente. El barrido no cambia la dinámica, porque el núcleo ya las lee como cero. Antes la hora se guardaba entera, y pasadas 4,66 h simuladas float32 la redondeaba a 2, 4, 8… ms. Las granulosas decaían mal y, a los 8 días simulados, disparaban un 55 % más. Los estados guardados con la hora entera se convierten al cargarlos.

Medido en un PC de 12 hilos: **≈ 14 s reales por segundo simulado** en la red completa (2,3 GB de memoria); la red al 5 % (400.000 neuronas) va casi en tiempo real.

### En la tarjeta gráfica

`cerebro/gpu.py` es el mismo motor para una tarjeta NVIDIA con CUDA, escrito con **numba-cuda** (`pip install "numba-cuda[cu12]"`). Se elige al crear el cerebro y no cambia nada más:

- desde Python, `Cerebro(escala=1.0, dispositivo='gpu')`;
- en la interfaz, `python -m cerebro.interfaz --dispositivo gpu`;
- en Minecraft, para cada bot, en el panel o en `config/cerebro.json` ([MINECRAFT.md](MINECRAFT.md));
- para todo lo demás (experimentos, ejemplos y pruebas), con la variable de entorno `CEREBRO_DISPOSITIVO=gpu`.

La red entera vive en la tarjeta: neuronas, sinapsis, historias de espigas y anillo. La química, los sentidos, el cuerpo y la homeostasis de las granulosas siguen en la CPU. Cada 10 ms la CPU sube a la tarjeta los parámetros de cada población, que es lo que decide la química, y baja el número de espigas de cada población y de las neuronas de los nervios de salida. Lo demás (pesos, conductancias, el estado para guardar) solo se baja cuando alguien lo lee. El estado guardado es el mismo en los dos motores: un cerebro guardado en la GPU se carga en la CPU y al revés.

Cómo reparte el trabajo:

- **Un núcleo por ciclo.** Cada ciclo de 10 ms es un único núcleo cooperativo. En cada milisegundo, todos los hilos entregan las espigas que llegan, se sincronizan, aplican la plasticidad de las que llegaron hace unos milisegundos, se vuelven a sincronizar y actualizan las neuronas. Como en la CPU, la entrega lee el peso de antes de la plasticidad del mismo paso.
- **Tareas de 16 hilos.** El reparto se divide en tareas: cada una es un tramo de las espigas de una población por una proyección, y la hace un grupo de 16 hilos. Las proyecciones con muchas sinapsis por espiga, como las fibras musgosas y las de Golgi sobre las granulosas (de 1.000 a 2.000), se trocean además por sinapsis.
- **Solo las tareas con trabajo.** En las redes pequeñas, en cada milisegundo solo tiene espigas que repartir una de cada tres a ocho tareas (en la completa, tres de cada cuatro). Antes de repartir, los hilos apuntan en una lista las tareas que tienen trabajo y luego se reparten solo esas. Si la lista no ahorra (más de la mitad de las tareas activas), el motor deja de hacerla y cada 500 ciclos prueba otra vez; las espigas salen idénticas con lista y sin ella.
- **Granulosas de 8 en 8.** Solo un 7 % de las granulosas recibe algo en cada paso. Cada hilo mira ocho a la vez y pide de una vez el estado de las que recibieron algo, para no esperar a la memoria una por una.
- **Poco trabajo fuera del núcleo.** Cada ciclo se lanza y copia sus parámetros y espigas directamente con el controlador de CUDA, con los argumentos preparados una sola vez: unos 0,15 ms por ciclo en lugar de 0,25.
- **Sumas en coma fija.** Las entradas de cada paso se suman con escrituras atómicas sobre enteros en coma fija, con una resolución de 10⁻⁶; en la CPU se reparten por grupos de poblaciones destino disjuntas. La suma entera no depende del orden en que llegan las espigas, así que dos simulaciones desde el mismo estado dan exactamente las mismas espigas, igual que en la CPU.
- **Un tramo de anillo por población.** El anillo de espigas tiene un tramo por población con sitio para toda ella en cada milisegundo: en la corteza, una ráfaga sincrónica llega al 30 % de una población en 1 ms. Las granulosas tienen sitio para un octavo de la suya.
- **También el resto.** El crecimiento, la poda, la consolidación de la dopamina y la homeostasis corren en la tarjeta.

El azar es la misma función de (neurona, instante, semilla), pero las sumas se redondean de otra manera, así que la GPU no repite al bit la simulación de la CPU: es otra realización de la misma red. Desde el mismo cerebro adulto coinciden con la CPU dentro de lo que la red varía por sí sola: las tasas de los 27 sistemas en 10 s, el número de sinapsis y el peso medio de cada regla. En la red completa ningún sistema se separa más de un 3,5 % del informe del desarrollo. En las redes del 2 y el 5 %, que varían mucho más por sí solas, las diferencias son del orden de lo que cambia la propia CPU de una ventana de 5 s a la siguiente (hasta un 15 o 20 % en el hipocampo y el tálamo). La prueba rápida y la de la interfaz pasan enteras en la GPU.

| Red | CPU | GPU (RTX 3060, 12 GB) |
|---|---:|---:|
| 2 % (160.970 neuronas) | 1,0 s por s simulado (2 hilos) | 0,13 s |
| 5 % (400.000) | casi tiempo real (12 hilos) | 0,20 s |
| completa (8 millones) | ≈ 14 s (12 hilos) | **1,9 s** (3,4 GB de la tarjeta) |

Varios cerebros pueden compartir la tarjeta, cada uno en su proceso: tres del 5 % a la vez van a 0,52 s cada uno ([MINECRAFT.md](MINECRAFT.md#en-la-gpu)).

| Archivo | Qué es |
|---|---|
| `cerebro/genoma/` | el genoma (sección 2) |
| `cerebro/red.py` | construye los arreglos de la red a partir del genoma, a la escala pedida |
| `cerebro/nucleo.py` | motor numérico |
| `cerebro/gpu.py` | el mismo motor en una tarjeta NVIDIA (opcional) |
| `cerebro/neuroquimica.py` | química por volumen, fármacos y señales de aprendizaje |
| `cerebro/simulador.py` | la clase `Cerebro`: estimular, avanzar, medir, lesionar, fármacos, guardar |
| `cerebro/documentar.py` | genera la documentación de `docs/` a partir del genoma |
| `experimentos/` | desarrollo, estímulos, fármacos, aprendizaje y equilibrio entre hemisferios |
| `pruebas/prueba_rapida.py` | comprobación de regresión en dos minutos |

## 9. Qué es aproximado

Esto es una prueba, no un modelo validado. Conviene tener presente:

- **Escala.** 8 millones frente a 86.000 millones. Los núcleos pequeños (locus coeruleus, rafe, sustancia negra, hipotálamo, tronco) están **sobrerrepresentados** a propósito: a 1/10.750 tendrían una o dos neuronas. También las células de Purkinje respecto de las granulosas (1 por cada 1.000 en lugar de 1 por cada varios miles) y el número de sinapsis por neurona es mucho menor que el real (22 de media frente a miles).
- **Vías abreviadas.** Varias cadenas se resumen en un solo salto (por ejemplo, gusto dulce → recompensa, o dolor → habénula); están marcadas como «abreviada» en el genoma y en `CONEXIONES.md`.
- **Pesos innatos de los relevos.** Las sinapsis «conductoras» de las vías sensoriales tienen un peso fijo elegido para que la señal no se atenúe al atravesar varias estaciones; ese valor es un ajuste del modelo, no un dato.
- **Escalas globales.** Una escala común de los pesos excitadores (`AJUSTE` en `red.py`) se ajustó a escala reducida para que la red no sea ni silenciosa ni epiléptica.
- **Componente lento del hipocampo.** Las vías de avance del hipocampo (entorrinal → giro dentado, CA3 y CA1; CA3 → CA1; CA1 → subículo) llevan, junto a su sinapsis rápida, una proyección NMDA de peso fijo (`W_LENTA` y sus contactos, en `cerebro/genoma/subcortical.py`). La base de conocimiento sitúa el receptor NMDA en la vía perforante y en las colaterales de Schaffer; extenderlo a la vía temporoamónica y a CA1 → subículo, el número de contactos y el peso son decisiones del modelo. Hace al hipocampo sensible a sus entradas, y también más variable en reposo: de una ventana de medio segundo a la siguiente, la tasa del subículo cambia un 50 % (un 27 % sin él) y la de CA1 un 38 % (un 24 %). Hay poco margen para subirlo: en la prueba que se hizo con un peso un 50 % mayor, el reposo se volvió biestable (ráfagas y silencios de segundos) y la red completa, al congelar la homeostasis, cayó hacia el sueño. En el cerebro adulto anterior pareció además proteger del desequilibrio entre hemisferios que provoca la liberación ipsilateral de los núcleos de la vigilia, pero el primero con los reflejos del tronco y la médula, que también lo llevaba, se desequilibró igual ([NEUROQUIMICA.md](NEUROQUIMICA.md#lateralidad-un-solo-estado-de-vigilia)).
- **Homeostasis congelada.** Los experimentos congelan el cableado, el aprendizaje y la homeostasis para medir efectos agudos. Sin la homeostasis, el interruptor sueño-vigilia, que la red viva mantiene en equilibrio, cae en un segundo del lado de la vigilia: la noradrenalina, la histamina y la serotonina quedan entre un 25 y un 60 % por encima de su nivel tónico (en el primer cerebro con los reflejos del tronco y la médula, el área preóptica ventrolateral bajaba además de 1,7 a 1,2 Hz; en el actual no se ha vuelto a medir). Por eso cada medida se compara con una línea base tomada en ese mismo estado. Congelar conserva además los desequilibrios pasajeros de la red: con la homeostasis congelada, las tasas de reposo del bucle motor de un lado y del otro difieren, y la diferencia cambia de un momento a otro. En el primer cerebro con los reflejos diferían entre un 10 y un 40 %, y con la homeostasis viva quedaban a menos de un 10 % al cabo de 20 s; en el actual la diferencia es mayor (en la prueba de la orden motora, las motoneuronas izquierdas reposan a 4,0 Hz y las derechas a 2,0).
- **Red reducida.** A escala 0,05 las poblaciones del hipocampo tienen entre 30 y 120 neuronas y la vigilia de toda la red oscila más que en la completa (con microepisodios de sueño de uno o dos segundos). El hipocampo amplifica esos vaivenes: viva, su tasa cambia alrededor de un 50 % entre ventanas de 2 s (un 20 % sin el componente lento), y el adulto que se guarda puede quedar por encima o por debajo de su tasa de reposo. Ese ruido alcanza a lo que cuelga del hipocampo, como la dopamina del accumbens.
- **Sistema de vigilia bilateral.** El locus coeruleus, el tuberomamilar, la orexina y el pedunculopontino liberan por igual en los dos hemisferios. Con liberación solo en su lado, la red caía en una «vigilia de un solo hemisferio» (un lado activo y el otro casi callado); el diagnóstico está en [NEUROQUIMICA.md](NEUROQUIMICA.md#lateralidad-un-solo-estado-de-vigilia).
- **Tasa de los núcleos lentos.** La homeostasis deja a los núcleos de tasa baja (rafe, locus coeruleus) algo por encima de su objetivo; la química se calibra con la tasa de reposo medida.
- **No modelado.** Endocannabinoides, óxido nítrico, glicina, sinapsis eléctricas, cotransmisión, glía, y toda la morfología dendrítica.
- **El recambio del adulto.** La fuerza de la sinapsis hace de tamaño de la espina. La vida de la sinapsis que no se ha reforzado (un día) y la de la reforzada al máximo (un año) son valores elegidos dentro de lo que se mide en espinas de ratón y de mono: en un cerebro humano vivo no se pueden seguir. En el recién nacido el recambio es mayor que en el adulto, y la red no lo distingue.
- **Reflejos.** La base de conocimiento sitúa los centros de los reflejos (formación reticular pontina paramediana para la mirada horizontal, columna lateral de la formación reticular para la deglución, dorsomedial para la termogénesis) pero no detalla sus circuitos; los del genoma siguen la neuroanatomía clásica, abreviada, con pesos elegidos.
- **Cuerpo y tarea.** Los experimentos de este documento estimulan receptores y leen efectores directamente. El cuerpo y el mundo los pone la interfaz ([INTERFAZ.md](INTERFAZ.md)).
- **Tiempo.** El reloj es de 1 ms y la simulación está pensada para minutos de vida, no para horas.
