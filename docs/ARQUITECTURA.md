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

Esos días son del reloj lento: el del cuerpo si la red tiene uno (la `compresion` de la [interfaz](INTERFAZ.md); en Minecraft, 18 s del cuerpo por segundo de red, así que un día del mundo son 80 minutos de red) y el real si no. Los dos valores, un día y un año, están en `cerebro/simulador.py` (`VIDA_DEBIL_S` y `K_ESTABLE`). Los experimentos de `resultados/` no lo notan, porque congelan el cableado. Lo notan solo los 10 s de actividad adulta de los informes de desarrollo, que ya están rehechos con esta regla: el desarrollo sale idéntico, y en esos 10 s ya no se renuevan sinapsis al azar, así que la red completa acaba con 174,4 millones en vez de 173,3.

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
- **Homeostasis lenta o ninguna.** En el adulto la homeostasis devuelve cada neurona a su tasa objetivo en alrededor de un minuto, y con eso borra cualquier respuesta sostenida. Las poblaciones que defienden la temperatura (preóptico medial, dorsomedial, rafe pálido y preganglionares simpáticas) no la tienen en el adulto (parámetro `homeostasis` de la población a 0): el desarrollo calibra su punto de trabajo y el adulto lo conserva, para poder sostener durante horas la respuesta al frío o a la fiebre. Con una homeostasis 20 veces más lenta se acostumbraban a una cama caliente: subía su punto de consigna, el cuerpo dejaba de sudar y se recalentaba. La aclimatación real al calor tarda días y va en sentido contrario: se empieza a sudar antes (Périard 2015). La necesidad social del preóptico sí la tiene, 20 veces más lenta, porque una soledad dura horas. Tampoco tienen homeostasis en el adulto los núcleos del interruptor sueño-vigilia, porque deshacía cada cambio de estado (apartado «Sueño y vigilia»). Durante el desarrollo todas van al mismo ritmo.

Con eso la red adulta de 8 millones queda, sin estímulos, en: piramidales 3,4 Hz, interneuronas 7,9, tálamo 9,9, estriado 1,3 y 1,3 (vías directa e indirecta), pálido externo 40, subtalámico 21, salida de los ganglios basales 60, dopamina 4,3, serotonina 1,9, locus coeruleus 2,5, Purkinje 40, granulosas 0,3 Hz. La actividad cortical fluctúa (coeficiente de variación 0,47) con un vaivén lento: el pico del espectro está en 0,3 Hz y el 11 % de la potencia queda por debajo de 1 Hz; el resto se reparte sobre todo entre 4 y 13 Hz. Los dos hemisferios están activos a la vez, sin alternarse, y comparten ese vaivén: la correlación entre ellos es de +0,21. En el cerebro anterior a la presión de sueño no había vaivén lento (el 5 % de la potencia por debajo de 1 Hz) y la correlación era de +0,02. En 10 s es una medida ruidosa: en aquel cerebro salía +0,16 antes de rehacer el informe, y el experimento de los hemisferios medía +0,01. En el actual, ese experimento, con todo congelado, mide lo mismo que el desarrollo: +0,21.

## 6. Reglas de plasticidad

| Regla | Sinapsis (adulto) | Dónde | Qué hace |
|---|---:|---|---|
| Hebbiana (STDP) | 75,4 M | corteza, tálamo-corteza, hipocampo, amígdala | pre antes que post potencia (τ = 17 ms); post antes que pre deprime (τ = 34 ms). Su velocidad la abren la acetilcolina y la noradrenalina |
| Fija | 55,3 M | relevos sensoriales, tronco, ganglios basales internos, fibras musgosas, componente lento (NMDA) del hipocampo | vías innatas |
| Inhibitoria homeostática | 23,6 M | interneuronas → principales | equilibra excitación e inhibición |
| Cerebelosa | 19,2 M | fibra paralela → Purkinje | se deprime si la fibra trepadora (error) llega poco después |
| Tres factores (dopamina) | 0,88 M | corteza, hipocampo, amígdala y bulbo olfatorio → estriado | la coincidencia deja una traza de elegibilidad; la dopamina decide el signo |

La hebbiana, la cerebelosa y la de tres factores se ponen a prueba en `resultados/aprendizaje_1.md`.

### El genoma que aprende y el anterior

Desde el 15 de diciembre de 2026 el genoma tiene dos variantes. `construir_genoma()` da la nueva, la que aprende; `construir_genoma(aprende=False)` da la anterior, intacta. La diferencia está reunida y explicada en `cerebro/genoma/aprendizaje.py`:

- **La vía del premio calla en reposo.** Las fibras del gusto descargan a 0,3 Hz y lo dulce pesa el triple sobre el hipotálamo lateral y el pedunculopontino: una gota destaca sobre el ruido de la dopamina.
- **El movimiento nace en la corteza.** M1 ya no llega directa a las motoneuronas: pasa por una capa premotora de la médula con dos mapas, uno para flexores y otro para extensores, con inhibición recíproca Ia. Las neuronas de salida de M1 disparan en ráfagas, la cadena medular no tiene homeostasis en el adulto, y los reflejos de retirada y de deglución están reajustados para callar en reposo.
- **La consigna aprendida.** Cada neurona de salida de M1 tiene una consigna que multiplica la tasa objetivo de su homeostasis. Cuando la neurona dispara por encima de su tasa lenta deja una marca (0,15 s) que pasa a una traza (0,6 s); si después llega dopamina fásica a su compartimento, la consigna sube, y baja con una pausa. Está acotada entre un cuarto y cuatro veces, y cada 10 s se reparte para que la media de la población siga en 1. Es aprendizaje operante por excitabilidad intrínseca (Brembs 2002; Mozzachiodi 2008): la neurona que precedió al premio queda más dispuesta a disparar. Está en `nucleo.consigna` y en la GPU.
- **La memoria.** Un cerebro de esta variante enciende al madurar, o al cargarse, `Cerebro.activar_memoria` con los valores de `aprendizaje.MEMORIA`: peso lento que guarda lo consolidado, permiso de consolidación global dado por la dopamina y resta del premio esperado.

Un estado guardado lleva su variante en `meta.txt` (`variante=aprende`). Los que no la llevan son del genoma anterior y se cargan con él: así siguen funcionando, sin cambio, los cerebros que ya vivían en el servidor. Las plantillas del genoma anterior están en `resultados/genoma_anterior/`. Las medidas están en [ESTUDIO_APRENDIZAJE.md](ESTUDIO_APRENDIZAJE.md).

### Aprender a tensar: opciones de ensayo, apagadas de fábrica

Sostener la cabeza o el tronco pide tensar a la vez los dos músculos contrarios, y la regla del cerebelo de fábrica no puede aprenderlo: lo que gana un músculo lo pierde el otro. Estas opciones lo permiten. Con ellas apagadas, el cerebro es el de siempre, espiga a espiga. Cómo se llegó a ellas y qué dan está en el [apartado 27 del estudio](ESTUDIO_APRENDIZAJE.md#27-sostenerse-el-circuito-y-la-regla-que-lo-aprenden-24-de-diciembre-de-2026).

De la regla, en `Cerebro.activar_memoria` (variable `CEREBRO_MEMORIA`); se pueden cambiar en un cerebro ya criado:

| Opción | De fábrica | En la receta | Qué hace |
|---|---:|---:|---|
| `coac_cb` | −1 | −0,5 | Cuánto le enseña a cada músculo el error de su contrario. Con −1, lo mismo que el suyo y al revés: tensar los dos a la vez no se puede aprender. Con 0, nada: los dos se tensan hasta el límite y manda el más fuerte. En medio se tensan los dos, y el que se pasa cede |
| `afloja_cb` | 0 | 0,02 | Lo que afloja cada espiga de una fibra paralela, haya error o no. Sin esto acaba tenso todo el cuerpo, también lo que no se practica |
| `homeo_oliva` | 1 | 0 | Cuánto se acostumbra la oliva al error. Con 1 deja de avisar en un par de minutos aunque el error siga |
| `bloque_cb` | 5 | 5 | Cuántas veces su descarga de fondo tiene que alcanzar una oliva para que cuente como aviso |
| `postura_cb` | 0 | 2 | Con 1, `coac_cb` y `afloja_cb` valen solo para el cuello y el tronco; con 2, también para las piernas, que cargan con el peso. Los brazos siguen con la regla de siempre. Pide un genoma con `pft` |

Del genoma (variable `CEREBRO_GUIA`; piden un cerebro nuevo). La receta entera es [sostenerse.toml](../entrenamiento/fisica/recetas/sostenerse.toml):

| Opción | Qué hace |
|---|---|
| `mio`, `gam` | Un reflejo de estiramiento propio en el cuello y el tronco: el músculo que se estira tira en contra, y más cuanto más tenso está |
| `bsal`, `tsal`, `psal` | Cuánto manda el cerebelo sobre los músculos del cuello y el brazo, sobre los del tronco y sobre los de las piernas. Es el techo de fuerza: si no llega, no hay fuerza que aprender, y si se pasa, los músculos se quedan al límite y el reflejo no puede corregir |
| `pft` | Da al cuello y al tronco sus propias fibras paralelas. Son las mismas sinapsis, repartidas en más grupos, para que `postura_cb` pueda tratarlas aparte |
| `pren`, `prenk` | El reflejo de prensión: lo que toca la palma cierra los dedos |
| `paso` | Cuánto mueve las piernas el generador de pasos de la médula. Con muy poco, un recién nacido ya da pasos si lo sostienen de pie |
| `resp`, `quim` | Respirar según el esfuerzo. Al nervio del diafragma le llegan la orden que mueve el cuerpo (`resp`) y el CO₂ que hay en la sangre (`quim`). Sin esto respira siempre como en reposo, y un minuto de esfuerzo lo deja con la quinta parte de la fuerza |
| `miop` | El reflejo de estiramiento también en las piernas. Probado y sin usar: no ayuda a tenerse de pie |
| `brec` | 0 quita la recurrencia del grupo premotor del cuello y el brazo, que a media fuerza lo encendía y lo apagaba |
| `mli` | Cuánto frenan las interneuronas a las Purkinje. Con menos, la orden tiembla menos |

### Guardar, cargar y congelar

**Un cerebro guardado es el mismo cerebro.** Cargarlo y seguir da las mismas espigas, los mismos pesos y las mismas acciones del cuerpo que no haber parado, en la CPU y en la GPU (`pruebas/prueba_recarga.py`). Para eso el estado lleva, además de la red, todo lo que cuenta de un ciclo al siguiente: los filtros de la dopamina, la ventana de consolidación, las trazas de la consigna, la exploración motora en curso, y del cuerpo la tasa de los músculos, la boca y la adaptación de cada sentido (`cuerpo.npz`). Lo marca `"formato": 2` en `cerebro.json`; los estados anteriores se cargan como siempre, con esos filtros a cero.

- **Se escribe de una vez** (`cerebro/guardado.py`). Todo va primero a la subcarpeta `.guardando` y pasa a su sitio cuando está entero en el disco. Si el proceso muere escribiendo, queda el estado anterior; si muere pasando los archivos, quien lo cargue termina de pasarlos.
- **Cargar borra lo anterior.** El objeto queda igual que uno nuevo, también con lo aprendido y con lo que hubiera en la tarjeta.
- **Congelar es una intervención del experimento**, no parte del cerebro. Con `congelar(aprendizaje=True)` no cambia ningún peso, tampoco el lento ni la consigna, y un cerebro guardado congelado vuelve vivo. Tampoco se guardan las corrientes externas ni los fármacos.

Hasta el 23 de diciembre de 2026 no era así: un cerebro «congelado» seguía cambiando el 10 % de sus sinapsis, guardarlo así lo dejaba para siempre sin homeostasis, cargar dos veces en el mismo proceso mezclaba dos cerebros (en la GPU, 761.251 de 4.094.286 pesos), y el recién madurado vivía sin las reglas de memoria hasta que se guardaba y se volvía a cargar.

## 7. Cómo se comunican las partes

Las vías largas están en el genoma con su lateralidad real. La batería de `experimentos/estimulos.py` (32 pruebas) las pone a prueba una por una: en la red de 8 millones se cumplen 155 de sus 192 predicciones, otras 29 van en la dirección correcta sin alcanzar la significación y 8 fallan; 25 de los 26 controles se quedan quietos (`resultados/estimulos_1.md`; lo que falla está resumido en el [README](../README.md)). Algunas de las vías que se comprueban:

- **Visión**: retina → cuerpo geniculado lateral → V1, con el cruce parcial del quiasma (cada hemisferio ve el campo visual contrario); reflejo pupilar bilateral por el pretecto; vía retinohipotalámica al núcleo supraquiasmático.
- **Audición**: tonotopía desde la cóclea; bilateral desde la oliva superior.
- **Tacto y dolor**: columna dorsal–lemnisco medial y vía espinotalámica, cruzadas, con somatotopía hasta S1.
- **Gusto, olfato, vestibular, visceral y humoral** (barorreceptores, CO2, grelina, leptina, osmolaridad, temperatura).
- **Motor**: corteza motora → tracto corticoespinal (88 % cruzado) → motoneuronas; bucle corteza–puente–cerebelo–tálamo; reflejo vestíbulo-ocular.
- **Ganglios basales**: vías directa, indirecta e hiperdirecta; cinco bucles corticoestriatales.
- **Límbico**: vía trisináptica del hipocampo, circuito de Papez, amígdala y sus salidas. La entrada entorrinal recorre la cadena giro dentado → CA3 → CA1 → subículo → cuerpos mamilares → tálamo anterior gracias al componente lento (NMDA) de las vías de avance del hipocampo. Sin él, sus células principales solo respondían a las salvas síncronas de la entorrinal: un aumento sostenido de la tasa no las movía, porque los impulsos sueltos no coinciden en los 5 ms de la sinapsis rápida y la inhibición anticipada, que sí sigue a cada impulso, lo cancelaba. La respuesta pierde fuerza de un eslabón al siguiente. En el cerebro de la versión anterior los seis la mostraban con significación con 4 ensayos (giro dentado ×2,6, CA3 ×2,1, CA1 ×1,9, subículo ×2,1, cuerpos mamilares ×1,7 y tálamo anterior ×1,3). En el actual, cuyo hipocampo reposa más alto, van en la dirección correcta sin alcanzarla (×1,6, ×1,4, ×1,4, ×1,5, ×1,3 y ×1,2). Antes del componente lento, aun con 12 ensayos, solo la alcanzaban el giro dentado y CA1.
- **Hipotálamo**: hambre y saciedad, sed, temperatura, estrés (eje con cortisol), sueño y vigilia. La temperatura tiene sus dos defensas: contra el frío, preóptico –| dorsomedial → rafe pálido → simpático de la termogénesis y la vasoconstricción (y TRH); contra el calor, preóptico → simpático de la sudoración.
- **Reflejos del tronco y la médula**: retirada ante el dolor (interneuronas del asta → flexores del miembro dolorido, inhibición recíproca de sus extensores y extensión cruzada de la otra pierna); orientación de la mirada (colículo superior → neuronas de ráfaga de la formación reticular pontina paramediana del otro lado → abducens y, por el fascículo longitudinal medial, recto medial del ojo contrario, con neuronas omnipausa e inhibidoras de ráfaga); deglución (sabores apetecibles y tacto de la boca → generador del bulbo → faringe de los dos lados, lengua y mandíbula, con una pausa de la respiración). Son reflejos de recién nacido: existen y tienen el signo correcto, pero son toscos.

### Sueño y vigilia

El interruptor es de neuronas. El preóptico ventrolateral (VLPO) inhibe a los núcleos de la vigilia (locus coeruleus, rafe dorsal, tuberomamilar, orexina, pedunculopontino y parabraquial) por la vía «flip-flop sueño-vigilia» del genoma, y la noradrenalina, la serotonina y la acetilcolina lo frenan a él por sus receptores (Saper y otros, 2010). En el adulto, los núcleos del interruptor no tienen homeostasis (`INTERRUPTOR` en `cerebro/genoma/subcortical.py`): la de la red, de un minuto, deshacía cada cambio de estado en cuanto se producía.

`cerebro/sueno.py` añade, en el adulto, lo que esas neuronas no hacen solas (la presión de sueño, solo con cuerpo; el desarrollo no cambia):

- **La presión de sueño**, el proceso S de Borbély (1982). Sube despierto y baja dormido, en horas del reloj del cuerpo. Baja con la constante del adulto, 4,2 h (Daan, Beersma y Borbély, 1984). Sube con una de 2 h, mucho más deprisa que en el adulto (18,2 h): es un valor elegido para que despierto aguante una hora o dos, como un recién nacido. Llega a la red como adenosina, de la mitad de su nivel tónico (descansado) a cuatro veces (agotado). La adenosina frena por receptores A1 al prosencéfalo basal, el tuberomamilar, la orexina, el locus coeruleus y el pedunculopontino, y excita por A2A al VLPO (las densidades y sus referencias, en `cerebro/genoma/quimica.py`). Con la mitad de esas densidades, el interruptor apenas dependía de ella, y en la mitad de los cerebros nuevos el sueño no llegaba ni con la presión al máximo. La presión se guarda con el cerebro.
- **Despierto o dormido** se lee del tono de noradrenalina de todo el encéfalo. El locus coeruleus dispara sobre todo despierto, menos en el sueño de ondas lentas y casi nada en el paradójico (Aston-Jones y Bloom, 1981). De esa lectura depende que la presión suba o baje.
- **La homeostasis según el estado.** La corrección hacia arriba solo actúa en la vigilia activa, que se lee del tono de noradrenalina e histamina: en la corteza de la rata se da «durante los periodos de vigilia activa» y no en el sueño (Hengen y otros, 2016), y el tuberomamilar calla ya al adormecerse (Takahashi, Lin y Sakai, 2006). La corrección hacia abajo actúa siempre, también dormido (Torrado Pacheco y otros, 2021).

Con una sola lectura para las dos cosas, la de noradrenalina e histamina, el cerebro se quedaba horas adormilado. El VLPO disparaba y la histamina callaba, pero el locus coeruleus seguía a media marcha y la homeostasis devolvía la corteza a su tasa en minutos. La lectura lo tomaba por sueño y la presión no subía. Mientras tanto, el cuerpo tenía los ojos abiertos y se movía: es lo que se veía en Minecraft.

**Medido** en un día de Minecraft simulado sin el servidor, con la compresión de 18 (80 minutos de red): 13 h de pie y con luz, con una toma cada 3 h; 2,4 h sentado en el banco, con poca luz; y 8,1 h tumbado en la cama, a oscuras. Los cerebros son los que tenían Ana y Beto hasta el 13 de diciembre, adaptados al genoma actual, y cuatro cerebros nuevos del 2 %. Cada celda da el tiempo dormido y, entre paréntesis, el tiempo con los ojos cerrados:

| Cerebro | Día | Tarde | Noche |
|---|---:|---:|---:|
| Ana | 73 % (69 %) | 94 % (97 %) | 95 % (88 %) |
| Beto | 90 % (77 %) | 100 % (99 %) | 99 % (100 %) |
| Nuevo, semilla 1 | 76 % (63 %) | 98 % (99 %) | 87 % (80 %) |
| Nuevo, semilla 2 | 38 % (32 %) | 98 % (91 %) | 37 % (38 %) |
| Nuevo, semilla 4 | 43 % (46 %) | 96 % (92 %) | 67 % (69 %) |
| Nuevo, semilla 6 | 85 % (70 %) | 100 % (97 %) | 91 % (77 %) |

De noche, Ana y Beto se mueven entre dos y tres veces menos que despiertos de día. Como un recién nacido, duermen también buena parte del día, en siestas de unos minutos a casi dos horas; en total, más que un recién nacido, que duerme unos dos tercios del día (Roffwarg, Muzio y Dement, 1966). En el día simulado no pasa nada más que las tomas; en Minecraft hay más que hacer.

Dormido, la presión no baja del todo. La lectura de vigilia no llega a 0, porque el locus coeruleus sigue disparando algo, y la presión se queda cerca del umbral del sueño: así el sueño se sostiene horas. Con una presión que bajara siempre que se duerme, como en el modelo de dos procesos, caía enseguida por debajo del umbral y el sueño se rompía en tramos de minutos: de noche, Ana dormía el 61 % del tiempo y Beto el 75 %, y dormidos se movían más. El interruptor de la red apenas tiene histéresis propia. Dos de los cerebros nuevos (semillas 2 y 4) duermen peor de noche: el VLPO dispara, pero no lo bastante para callar al locus coeruleus, y pasan buena parte de la noche entre el sueño y la vigilia, con los ojos medio abiertos y moviéndose.

**Lo que falta.** El sueño no tiene fases: ni ondas lentas con husos, ni sueño REM con atonía y sacudidas. Tampoco repasa lo vivido (la repetición del hipocampo y su paso a la corteza) ni rebaja las sinapsis que se reforzaron despierto. No hay ritmo circadiano: el supraquiasmático sigue a la luz (de día frena un poco al VLPO), pero no tiene reloj propio. En eso se parece a un recién nacido, cuyo ritmo día-noche del sueño aparece después de los dos meses (Rivkees, 2003).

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
- **Un crecimiento que no depende de los hilos.** Cuando varias neuronas piden a la vez los últimos huecos de otra, antes entraba la del hilo que llegaba primero, y dos cerebros desarrollados con la misma semilla no salían iguales. Ahora se hace en dos pasadas: en la primera cada intento se apunta en su destino; en la segunda, si no caben todos, cada uno entra con la misma probabilidad y según su propio número al azar. La misma semilla da siempre el mismo cerebro, sinapsis a sinapsis (`pruebas/prueba_recarga.py`). Cuesta 24 bytes por neurona: 0,2 GB en la red completa.

El azar es la misma función de (neurona, instante, semilla), pero las sumas se redondean de otra manera, así que la GPU no repite al bit la simulación de la CPU: es otra realización de la misma red. Desde el mismo cerebro adulto coinciden con la CPU dentro de lo que la red varía por sí sola: las tasas de los 27 sistemas en 10 s, el número de sinapsis y el peso medio de cada regla. En la red completa ningún sistema se separa más de un 3,5 % del informe del desarrollo. En las redes del 2 y el 5 %, que varían mucho más por sí solas, las diferencias son del orden de lo que cambia la propia CPU de una ventana de 5 s a la siguiente (hasta un 15 o 20 % en el hipocampo y el tálamo). La prueba rápida y la de la interfaz pasan enteras en la GPU.

| Red | CPU | GPU (RTX 3060, 12 GB) |
|---|---:|---:|
| 2 % (160.970 neuronas) | 1,0 s por s simulado (2 hilos) | 0,13 s |
| 5 % (400.000) | casi tiempo real (12 hilos) | 0,20 s |
| completa (8 millones) | ≈ 14 s (12 hilos) | **1,9 s** (3,6 GB de la tarjeta) |

Varios cerebros pueden compartir la tarjeta, cada uno en su proceso: tres del 5 % a la vez van a 0,52 s cada uno ([MINECRAFT.md](MINECRAFT.md#en-la-gpu)).

| Archivo | Qué es |
|---|---|
| `cerebro/genoma/` | el genoma (sección 2) |
| `cerebro/red.py` | construye los arreglos de la red a partir del genoma, a la escala pedida |
| `cerebro/nucleo.py` | motor numérico |
| `cerebro/gpu.py` | el mismo motor en una tarjeta NVIDIA (opcional) |
| `cerebro/neuroquimica.py` | química por volumen, fármacos y señales de aprendizaje |
| `cerebro/simulador.py` | la clase `Cerebro`: estimular, avanzar, medir, lesionar, fármacos, guardar |
| `cerebro/guardado.py` | escribe un estado de una vez, sin mezclas si el proceso muere a medias |
| `cerebro/documentar.py` | genera la documentación de `docs/` a partir del genoma |
| `experimentos/` | desarrollo, estímulos, fármacos, aprendizaje y equilibrio entre hemisferios |
| `pruebas/prueba_rapida.py` | comprobación de regresión en dos minutos |
| `pruebas/prueba_recarga.py` | guardar, cargar y congelar, en medio minuto |
| `pruebas/prueba_registro.py` | el registro de los pesos (`cerebro/registro.py`) y la escuela por etapas, en menos de un minuto |

## 9. Qué es aproximado

Esto es una prueba, no un modelo validado. Conviene tener presente:

- **Escala.** 8 millones frente a 86.000 millones. Los núcleos pequeños (locus coeruleus, rafe, sustancia negra, hipotálamo, tronco) están **sobrerrepresentados** a propósito: a 1/10.750 tendrían una o dos neuronas. También las células de Purkinje respecto de las granulosas (1 por cada 1.000 en lugar de 1 por cada varios miles) y el número de sinapsis por neurona es mucho menor que el real (22 de media frente a miles).
- **Vías abreviadas.** Varias cadenas se resumen en un solo salto (por ejemplo, gusto dulce → recompensa, o dolor → habénula); están marcadas como «abreviada» en el genoma y en `CONEXIONES.md`.
- **Pesos innatos de los relevos.** Las sinapsis «conductoras» de las vías sensoriales tienen un peso fijo elegido para que la señal no se atenúe al atravesar varias estaciones; ese valor es un ajuste del modelo, no un dato.
- **Escalas globales.** Una escala común de los pesos excitadores (`AJUSTE` en `red.py`) se ajustó a escala reducida para que la red no sea ni silenciosa ni epiléptica.
- **Componente lento del hipocampo.** Las vías de avance del hipocampo (entorrinal → giro dentado, CA3 y CA1; CA3 → CA1; CA1 → subículo) llevan, junto a su sinapsis rápida, una proyección NMDA de peso fijo (`W_LENTA` y sus contactos, en `cerebro/genoma/subcortical.py`). La base de conocimiento sitúa el receptor NMDA en la vía perforante y en las colaterales de Schaffer; extenderlo a la vía temporoamónica y a CA1 → subículo, el número de contactos y el peso son decisiones del modelo. Hace al hipocampo sensible a sus entradas, y también más variable en reposo: de una ventana de medio segundo a la siguiente, la tasa del subículo cambia un 50 % (un 27 % sin él) y la de CA1 un 38 % (un 24 %). Hay poco margen para subirlo: en la prueba que se hizo con un peso un 50 % mayor, el reposo se volvió biestable (ráfagas y silencios de segundos) y la red completa, al congelar la homeostasis, cayó hacia el sueño. En el cerebro adulto anterior pareció además proteger del desequilibrio entre hemisferios que provoca la liberación ipsilateral de los núcleos de la vigilia, pero el primero con los reflejos del tronco y la médula, que también lo llevaba, se desequilibró igual ([NEUROQUIMICA.md](NEUROQUIMICA.md#lateralidad-un-solo-estado-de-vigilia)).
- **Homeostasis congelada.** Los experimentos congelan el cableado, el aprendizaje y la homeostasis para medir efectos agudos, y parten del adulto tal como se guarda al terminar de madurar. Ese adulto está del lado de la vigilia: el VLPO dispara a menos de 1 Hz, y la noradrenalina, la histamina y la serotonina de la corteza quedan entre un 25 y un 40 % por encima de su nivel tónico. Congelado se queda así; con la red viva, en 10 s el VLPO sube a 1,6 Hz y la noradrenalina baja a 1,1 (red completa). En versiones anteriores se describió que era la congelación la que inclinaba el interruptor, en un segundo; en la actual ya parte inclinado. El hipocampo también está por encima de su punto de trabajo: con la homeostasis viva, CA1 baja de unos 4 Hz a 2,2 en medio minuto y el subículo de unos 10 a 4; con solo la homeostasis congelada se quedan arriba. Por eso cada medida se compara con una línea base tomada en ese mismo estado. Congelar conserva además los desequilibrios pasajeros de la red: con la homeostasis congelada, las tasas de reposo del bucle motor de un lado y del otro difieren, y la diferencia cambia de un momento a otro. En el primer cerebro con los reflejos diferían entre un 10 y un 40 %, y con la homeostasis viva quedaban a menos de un 10 % al cabo de 20 s. En el cerebro anterior a la presión de sueño la diferencia era mayor (en la prueba de la orden motora, las motoneuronas izquierdas reposaban a 4,0 Hz y las derechas a 2,0); en el actual va al revés (3,0 y 4,6 Hz).
- **Red reducida.** A escala 0,05 las poblaciones del hipocampo tienen entre 30 y 120 neuronas y la vigilia de toda la red oscila más que en la completa (con microepisodios de sueño de uno o dos segundos). El hipocampo amplifica esos vaivenes: viva, su tasa cambia alrededor de un 50 % entre ventanas de 2 s (un 20 % sin el componente lento), y el adulto que se guarda puede quedar por encima o por debajo de su tasa de reposo. Ese ruido alcanza a lo que cuelga del hipocampo, como la dopamina del accumbens.
- **Sistema de vigilia bilateral.** El locus coeruleus, el tuberomamilar, la orexina y el pedunculopontino liberan por igual en los dos hemisferios. Con liberación solo en su lado, la red caía en una «vigilia de un solo hemisferio» (un lado activo y el otro casi callado); el diagnóstico está en [NEUROQUIMICA.md](NEUROQUIMICA.md#lateralidad-un-solo-estado-de-vigilia).
- **Tasa de los núcleos lentos.** La homeostasis deja a los núcleos de tasa baja (rafe, locus coeruleus) algo por encima de su objetivo; la química se calibra con la tasa de reposo medida.
- **No modelado.** Endocannabinoides, óxido nítrico, glicina, sinapsis eléctricas, cotransmisión, glía, y toda la morfología dendrítica.
- **El recambio del adulto.** La fuerza de la sinapsis hace de tamaño de la espina. La vida de la sinapsis que no se ha reforzado (un día) y la de la reforzada al máximo (un año) son valores elegidos dentro de lo que se mide en espinas de ratón y de mono: en un cerebro humano vivo no se pueden seguir. En el recién nacido el recambio es mayor que en el adulto, y la red no lo distingue.
- **Reflejos.** La base de conocimiento sitúa los centros de los reflejos (formación reticular pontina paramediana para la mirada horizontal, columna lateral de la formación reticular para la deglución, dorsomedial para la termogénesis) pero no detalla sus circuitos; los del genoma siguen la neuroanatomía clásica, abreviada, con pesos elegidos.
- **Cuerpo y tarea.** Los experimentos de este documento estimulan receptores y leen efectores directamente. El cuerpo y el mundo los pone la interfaz ([INTERFAZ.md](INTERFAZ.md)).
- **Tiempo.** El reloj es de 1 ms y la simulación está pensada para minutos de vida, no para horas.
