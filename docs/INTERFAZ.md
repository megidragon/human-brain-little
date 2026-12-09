# Interfaz de comunicación: el cuerpo del cerebro y su mundo

La red solo habla con el exterior por sus 14.616 neuronas receptoras y sus 4.152 neuronas efectoras ([ENTRADAS_Y_SALIDAS.md](ENTRADAS_Y_SALIDAS.md)). Este paquete, `cerebro/interfaz/`, pone alrededor de esas neuronas lo que les falta para vivir en un entorno: **órganos de los sentidos** que convierten magnitudes físicas en tasas de disparo, **músculos y glándulas** que convierten espigas en movimiento y secreción, un **medio interno** (energía, agua, temperatura, cansancio, enfermedad, dolor) que la red regula y siente, y un **protocolo** para que el mundo sea otro programa: un simulador de físicas, un juego, un robot.

```
                    observación (magnitudes físicas)                    tasas (Hz)
  MUNDO  ─────────────────────────────────────────────▶  CUERPO  ───────────────────▶  CEREBRO
  simulador, juego…   imagen, sonido, olores, sabores,   órganos de los sentidos        14.616 neuronas
                      contactos, ángulos, aceleración    medio interno ──▶ sensores      receptoras
                                                                                              │
         ◀─────────────────────────────────────────────          ◀───────────────────        ▼
            acción: pares de las articulaciones, ojos,   músculos, glándulas,    espigas   4.152 neuronas
            boca, cabeza, respiración, estado interno    medio interno                     efectoras
```

| Capa | Módulo | Qué hace |
|---|---|---|
| 0 · nervios | `nervios.py` | La única que toca la red: fija la tasa de cada neurona receptora y cuenta las espigas de cada neurona efectora. |
| 1 · órganos | `sentidos.py`, `efectores.py`, `fisiologia.py` | Los transductores: retina, cóclea, mucosa olfativa, lengua, piel, husos musculares, laberinto y sensores internos; músculos, ojos, boca y glándulas; y el medio interno. |
| 2 · cuerpo | `cuerpo.py` | Lo une todo en `accion = cuerpo.paso(observacion)`. |
| 3 · protocolo | `protocolo.py`, `__main__.py` | El cerebro como servidor TCP con mensajes JSON; el mundo, en cualquier lenguaje, es el cliente. |
| juegos | `juego.py` | La pantalla a las retinas, el sonido a las cócleas y los músculos a un mando. |

Tres decisiones gobiernan todo lo demás:

1. **Magnitudes físicas, no tasas.** El mundo no sabe nada de neuronas: da una imagen, una presión, una concentración, una temperatura. Cómo se reparte eso entre las neuronas (qué hemirretina, qué banda, qué lado, qué región del homúnculo) lo resuelve la interfaz siguiendo la topografía con la que la red se cableó, y a cualquier escala.
2. **Sin canal de recompensa.** Lo bueno y lo malo entran por los sentidos (un sabor dulce, un amargo, un dolor, el hambre que cede) y es la red la que los convierte en dopamina. Un mundo que quiera «premiar» tiene que dar algo de comer.
3. **El reloj es el de la red.** Cada paso hace vivir al cerebro `dt_ms` milisegundos (múltiplo de 10; por omisión 20) con su plasticidad y su homeostasis encendidas, y el mundo avanza lo mismo. Vaya la simulación más deprisa o más despacio que el tiempo real, la física es la misma. La acción que devuelve un paso es la que el cerebro produjo durante ese tic; el mundo la aplica en el siguiente (un tic de retardo, como el de un nervio).

## Inicio rápido

En el mismo proceso:

```python
from cerebro import Cerebro
from cerebro.interfaz import Cuerpo

c = Cerebro(escala=0.05)
c.cargar('resultados/estado_adulto_0.05')        # un cerebro adulto (experimentos/desarrollo.py lo crea)
cuerpo = Cuerpo(c, dt_ms=20)

obs = {'vista': {'imagen': imagen}, 'tacto': [{'parte': 'mano', 'lado': 'D', 'presion': 0.4}]}
accion = cuerpo.paso(obs)                         # el cerebro vive 20 ms
accion['articulaciones']['codo_D']                # {'par': -0.04, 'rigidez': 0.19, 'angulo': 0.12}
accion['interno']['energia']['hambre']            # 0.41
```

Como servidor, para un mundo escrito en otro lenguaje:

```powershell
python -m cerebro.interfaz --escala 0.05 --puerto 8765 --guardar-en sesiones
```

y desde el mundo (aquí con el cliente de referencia en Python; en Unity, Godot o C++ son las mismas líneas de JSON por un socket TCP):

```python
from cerebro.interfaz.protocolo import Cliente
with Cliente('127.0.0.1', 8765, nombre='mi_mundo') as cerebro:
    print(cerebro.manifiesto['sentidos'])         # qué puede sentir y con qué resolución
    accion = cerebro.paso({'gusto': {'dulce': 0.8}})
```

Dos ejemplos completos, que sirven de plantilla:

| Ejemplo | Qué es |
|---|---|
| `python ejemplos/arena.py` | Un mundo con físicas: una arena con frutas, setas venenosas, una brasa y paredes. Le da al cuerpo imagen por ojo, sonido, olores por fosa nasal, contactos, calor, comida en la boca y giro de la cabeza, y mueve el cuerpo con el empuje de sus piernas. Con `--red HOST:PUERTO` hace lo mismo por TCP. |
| `python ejemplos/juego_lluvia.py` | Un juego: caen gotas claras (dulces) y oscuras (amargas) y el cerebro mueve un cuenco con el eje de un mando que empujan sus brazos. Con `--quieto` o `--azar`, lo que recogería un cuenco quieto o uno movido al azar, como referencia. |
| `python ejemplos/figura_sentidos.py` | Genera la figura de más abajo. |

Y un mundo completo: un servidor de Minecraft en el que cada cerebro tiene el cuerpo de un jugador, con vista, oído, olfato, gusto, tacto, dolor y un cuerpo articulado ([MINECRAFT.md](MINECRAFT.md)).

## Cómo se determina cada sentido

![Cómo le llega una escena a la red por cada sentido](../resultados/interfaz_sentidos_1.png)

Regla común: cada neurona receptora tiene una tasa de **reposo** y una tasa **activa** (la que usó el entorno durante el desarrollo de la red: de 25 a 80 Hz según el sentido). El órgano calcula para cada neurona un estímulo normalizado *r*: con *r* = 0 dispara a su tasa de reposo, con *r* = 1 a la activa y con *r* = −1 calla. La red no recibe nunca una tasa mayor que aquellas con las que se desarrolló.

### Vista

| | |
|---|---|
| **Lo que da el mundo** | Una imagen por ojo (o la misma para los dos), de cualquier resolución, con el ángulo que abarca y su proyección (`perspectiva`, la de la cámara de un motor gráfico, o `angular`). RGB se convierte a luminancia. Lo que la imagen no cubre cuenta como el gris al que está adaptado el ojo, no como negro: el borde de la imagen no es un contorno que atraiga la mirada. |
| **Neuronas** | `ent.retina.{I,D}.{nasal,temporal}` (grupos ON y OFF) y `ent.retina.{I,D}.iprgc`: 4.928 a escala completa. Cada retina abarca 120° × 90° del campo visual. |
| **Cómo se reparte** | Cada célula ganglionar es un campo receptor centro-periferia en una dirección visual fija respecto de la fóvea. La mitad del campo del lado del ojo (campo temporal) cae en la hemirretina **nasal**, cuyo nervio cruza en el quiasma; la otra mitad en la **temporal**, que no cruza. Así todo el hemicampo izquierdo de los dos ojos llega al hemisferio derecho, y los puntos correspondientes de los dos ojos caen en el mismo sitio del geniculado. Hay aumento foveal (exponente 1,5): más células por grado en el centro. |
| **Qué codifica cada célula** | Contraste, no luz: (centro − periferia) en el espacio más (centro ahora − centro hace 80 ms) en el tiempo, divididos por la luminancia local y por la adaptación del ojo (600 ms). Las ON responden al signo positivo, las OFF al negativo. Una imagen uniforme y quieta deja la retina en reposo. |
| **Luz total** | Las células con melanopsina (ipRGC) miden la iluminación media de la retina (logarítmica). En la red alimentan el reloj circadiano y el reflejo pupilar. |
| **La mirada** | Los ojos se mueven con sus seis músculos, que controla la red (III, IV y VI par). Con `mirada: 'recorte'` la imagen está fija a la cabeza y cada ojo la recorre; con `'mundo'` el simulador ya giró la cámara con el ojo (la acción le da azimut y elevación). El párpado y el diámetro de la pupila, que también salen de la red, atenúan la luz que llega. |

Resolución por ojo y por tipo (ON u OFF): 12 × 5 al 5 %, 30 × 10 al 25 %, **50 × 24** a escala completa. No hay color, porque el genoma no tiene canales cromáticos.

### Audición

| | |
|---|---|
| **Lo que da el mundo** | Una de tres cosas por oído: la onda de presión del tic en pascales (`onda`, `fs`), el nivel en dB SPL de 12 bandas (`bandas_db`), o una lista de fuentes puntuales (`fuentes`: frecuencia o espectro, nivel a 1 m, azimut, distancia). |
| **Neuronas** | `ent.coclea.{I,D}.ganglio_espiral`: 12 bandas × 50 fibras por oído. |
| **Cómo se reparte** | Tonotopía: 12 bandas logarítmicas de 125 Hz a 8 kHz (algo más de media octava cada una). De una onda se calcula el nivel de cada banda con una ventana deslizante de 40 ms. Dentro de una banda las fibras tienen umbrales escalonados de 10 a 50 dB y 40 dB de margen: la intensidad se codifica por la tasa y por el número de fibras reclutadas. Adaptación rápida (50 ms). |
| **Dirección** | Solo por la diferencia de **nivel** entre los dos oídos (sombra de la cabeza, hasta 15 dB en los agudos). No hay diferencias de tiempo: las tasas se fijan cada 10 ms. |
| **La propia voz** | Lo que hace la laringe se oye (bandas de 150 a 600 Hz). |

### Olfato

| | |
|---|---|
| **Lo que da el mundo** | La concentración (0-1) de cada odorante, por su nombre, en el aire de cada fosa nasal. |
| **Neuronas** | `ent.olfato.{I,D}.orn`: 16 clases de receptor × 50 neuronas por lado. |
| **Cómo se reparte** | Código combinatorio: cada odorante activa varias clases con distinta afinidad, y la respuesta satura con la concentración. Dentro de una clase las neuronas tienen sensibilidades escalonadas en una década. Adaptación lenta (3 s): un olor constante deja de notarse. |
| **De dónde sale la firma de un olor** | La base de conocimiento no da afinidades reales. Por omisión la firma se deriva del nombre de forma determinista (cuatro clases con afinidad 1, 0,7, 0,45 y 0,25), de modo que «fruta» tenga siempre el mismo código; el mundo puede dar su propia tabla. |
| **Flujo de aire** | El olor llega con el aire que se respira: su intensidad va del 40 % (sin ventilación) al 100 % (ventilación normal o mayor). Lo que hay en la boca también se huele. |

### Gusto

| | |
|---|---|
| **Lo que da el mundo** | La concentración (0-1) de cada cualidad sobre la lengua, o un alimento que acerca a los labios (`boca.alimento`) con sus sabores, su olor y lo que aporta al tragarlo. |
| **Neuronas** | `ent.gusto.{I,D}.ganglios`: cinco líneas (dulce, salado, ácido, amargo, umami) × 40 fibras por lado. |
| **Cómo se reparte** | Línea marcada: cada cualidad tiene sus fibras. Curva sigmoide con la concentración y adaptación de 4 s. |
| **La valencia** | No la pone la interfaz. En la red el dulce y el umami llegan al hipotálamo lateral y al pedunculopontino, y de ahí a la dopamina; el amargo llega a la habénula lateral, que la frena. Medido a través de la interfaz: una gota dulce sube la dopamina del accumbens de 1,19 a 1,90 y una amarga la baja de 0,94 a 0,59 (red del 25 %). |

### Tacto, temperatura y dolor

| | |
|---|---|
| **Lo que da el mundo** | Una lista de contactos: parte del cuerpo, lado, posición (u, v) sobre la piel de esa parte, radio, presión, vibración y temperatura del objeto. Y, si quiere, la temperatura de la piel de cada región y estímulos nocivos directos. |
| **Neuronas** | Tacto: `ent.tacto.{I,D}.{cuerpo,cara}` (2.900). Dolor: `ent.dolor.*` (780). Calor y frío: `ent.calor.*`, `ent.frio.*` (720). |
| **Cómo se reparte** | Somatotopía: cada parte (pie, pierna, tronco, brazo y mano de cada lado; las tres ramas del trigémino en la cara) es una lámina de 20 × 10 neuronas (15 × 10 en la cara) y el contacto es una mancha sobre ella. Presión comprimida logarítmicamente y adaptación rápida (60 ms): se nota el contacto y el soltar más que la presión mantenida. |
| **Temperatura** | Fibras de calor y de frío separadas, alrededor de una piel neutra a 33 °C. Si el mundo no da la temperatura de la piel, la calcula el medio interno (entre la del ambiente y la central, según el riego). |
| **Dolor** | Tres orígenes: presión por encima del umbral (1 = el límite de lo inocuo), temperatura por encima de 45 °C o por debajo de 10 °C, y tejido dañado, que duele de forma sorda y sostenida hasta que cura. La enfermedad y las heridas bajan el umbral (hiperalgesia). La analgesia no está en la interfaz: la pone la red, que tiene una compuerta opioide sobre estas mismas fibras. |

### Los otros sentidos

| Sentido | Lo que da el mundo | Cómo se convierte |
|---|---|---|
| **Propiocepción** | Ángulo (−1 extensión … +1 flexión), velocidad y carga de cada articulación. Si el mundo no simula articulaciones, el cuerpo lleva un esqueleto propio sin masa. | Husos: el del flexor dispara más al extender y el del extensor al flexionar, con un término de velocidad. Órganos tendinosos: la fuerza. Cada aferente ocupa en su lámina la posición de su músculo, la misma que usa el reflejo miotático de la red. |
| **Equilibrio** | Velocidad angular de la cabeza (guiñada, cabeceo, balanceo) y fuerza específica (aceleración con gravedad). | Tres canales semicirculares por lado, en contrafase con los del otro; utrículo con células de dirección preferente repartida; sáculo para la vertical. |
| **Interocepción** | Nada: sale del medio interno (o se impone con `interocepcion`). | Doce sensores: barorreceptores, O₂, distensión gástrica, náusea, hambre (grelina), saciedad (leptina), glucosa, osmolaridad, volemia, temperatura central, toxinas y CO₂. |

## Control corporal

La red tiene 76 músculos (40 del cuerpo, 14 de los ojos y párpados, y los de la cara, la mandíbula, la lengua, la faringe, la laringe, el cuello y el diafragma). A escala completa cada músculo tiene entre 24 y 60 motoneuronas: 40 los del cuerpo, 24 o 32 los de los ojos, 60 los de la cara y 30 los del cuello.

- **De espigas a fuerza.** La tasa media de las motoneuronas de un músculo, filtrada con la constante de una sacudida (80 ms), pasa por una curva fuerza-frecuencia sigmoide (media fuerza a 10 Hz). En reposo (3 Hz) el músculo tiene un tono de 0,08. Valores elegidos a partir de lo medido en la red: la corteza motora lleva a las motoneuronas a unos 5,5 Hz y una corriente directa a 45 Hz.
- **Articulaciones.** Cada uno de los 10 segmentos por lado (dedos del pie, tobillo, rodilla, cadera, tronco, cuello, hombro, codo, muñeca, dedos de la mano) tiene un flexor y un extensor. La acción da, por articulación, `par` = flexor − extensor (lo que aplica un motor de físicas) y `rigidez` = flexor + extensor (cocontracción). La fuerza ya viene reducida por la fatiga, la falta de glucosa u oxígeno, la enfermedad y las heridas.
- **Ojos.** Azimut y elevación de cada ojo según la diferencia entre músculos antagonistas; el oblicuo superior lo mueve el IV par del lado contrario, como en la anatomía. Las motoneuronas oculares reposan a 6 Hz, más alto que las del cuerpo, para que agonista y antagonista puedan desequilibrarse en los dos sentidos. Párpado: lo que el elevador y el orbicular se apartan de su tono de reposo.
- **Boca.** Mandíbula, lengua y voz. El alimento que el mundo acerca a los labios solo entra si la mandíbula está abierta o la lengua fuera; en la boca se saborea y se huele; y se traga solo (`deglucion='refleja'`, por omisión) o cuando la red contrae la faringe (`'voluntaria'`). Con `'voluntaria'` el generador de la deglución del genoma traga por sí solo lo dulce, lo salado y lo umami; lo amargo, lo ácido y lo insípido se quedan en la boca.
- **Cabeza y respiración.** Giro, cabeceo y ladeo del cuello; la ventilación sigue a la descarga del nervio frénico.
- **Glándulas y hormonas.** 24 salidas autónomas y neuroendocrinas, cada una como nivel relativo a su tono (1 = reposo), filtradas con 1,5 s (autónomas) o 5 s (hormonas).

## Funciones corporales: el medio interno

`fisiologia.MedioInterno` es el cuerpo por dentro, reducido a lo que hace falta para cerrar los bucles que la red ya trae cableados y añadir lo que no depende de ninguna orden. Cada fila es un bucle: la red ordena, la variable cambia, y un sensor se lo devuelve.

| Órdenes de la red | Variable del cuerpo | Sensor que vuelve a la red |
|---|---|---|
| Nervio frénico (diafragma) | CO₂ y oxígeno de la sangre | `CO2_pH`, `quimiorreceptores_O2` |
| Vago cardíaco, simpático, médula adrenal | Frecuencia cardíaca y presión | `barorreceptores` |
| Vasopresina | Agua, sal, orina | `osmolaridad`, `angiotensina_volemia` |
| Vago dorsal (motilidad gástrica) | Digestión, glucosa, reservas | `distension_gastrica`, `glucosa`, `grelina_hambre`, `leptina_saciedad` |
| Simpático (termogénesis, vasos, sudor), TRH | Temperatura central | `temperatura_central`, fibras de calor y frío de la piel |
| Edinger-Westphal y simpático | Diámetro de la pupila | La luz que llega a la retina |
| CRH, pineal | Cortisol, melatonina | (efectos sobre la energía y las defensas) |
| Músculos | Trabajo, fatiga, calor | Dolor muscular, propiocepción |

Lo que el usuario pidió expresamente:

- **Cansancio.** Cada músculo acumula fatiga cuando trabaja por encima de su tono (se agota en unos 30 s a tope y se recupera en un minuto) y pierde hasta el 60 % de su fuerza. Por encima de la mitad, arde: entra dolor sordo por los nociceptores de esa región. La falta de glucosa u oxígeno y la enfermedad quitan fuerza a todos. El trabajo gasta energía, sube el CO₂ (y con él la respiración, por el quimiorreflejo de la red) y calienta.
- **Enfermedad.** Un patógeno (por una herida o por algo que se comió) crece, las defensas responden y lo eliminan; mientras dura hay pirógenos, toxinas, **malestar** (menos fuerza, menos hambre, dolor más fácil) y **sueño**: el malestar aporta adenosina al encéfalo, la sustancia con la que la red ya mide su necesidad de dormir. Un tóxico ingerido da náusea por el vago y por el área postrema.
- **Fiebre.** Los pirógenos no calientan el cuerpo: suben el **punto de ajuste** de las neuronas sensibles al calor (hasta 2,5 °C), de modo que el hipotálamo se cree frío y es él quien tiene que subir la temperatura con termogénesis y vasoconstricción. Si lo hace, hay fiebre; cuando la infección cede el punto de ajuste baja y toca sudar. Ver más abajo lo que la red actual hace de esto.
- **Dolor.** Agudo (presión, quemadura), sostenido (una herida duele hasta que cura, con una constante de 48 h del cuerpo) y muscular; con sensibilización. Qué hace el encéfalo con él (analgesia opioide, alerta, aprendizaje) es cosa de la red.

**Dos relojes.** Lo que va al paso de la actividad nerviosa (respiración, corazón, pupila, fatiga muscular) corre en tiempo simulado. Lo lento (energía, agua, temperatura, infección, curación) corre `compresion` veces más deprisa: con el valor por omisión, 60, un segundo simulado es un minuto del cuerpo y un día dura 24 minutos simulados. La red hace algo parecido con su química lenta.

**Vida y muerte.** Fuera de los márgenes compatibles con la vida (sin glucosa, deshidratado, con hipotermia o hipertermia, sin oxígeno, intoxicado, desangrado) la salud cae, y a cero el cuerpo figura como muerto (`interno.vivo`). La interfaz no apaga nada: el mundo decide qué hacer, y `reanimar` devuelve el medio interno a su estado inicial sin tocar lo que el cerebro ha aprendido. Un cuerpo al que nadie da de beber muere de sed en unos dos días y medio del cuerpo, que son una hora simulada.

El mundo actúa sobre el medio interno con **sucesos** (`ingerir`, `herir`, `infectar`, `envenenar`), con el `ambiente` (temperatura, aire disponible, viento) o imponiendo variables (`interno`). Con `fisiologia=False` no hay medio interno y los sensores internos quedan en reposo.

## La observación y la acción

Todos los campos son opcionales: lo que falte queda en reposo. Un campo desconocido se rechaza.

| Campo de la observación | Contenido |
|---|---|
| `vista` | `{'I': imagen, 'D': imagen}` o `{'imagen': imagen}`; `campo` [h, v] en grados; `proyeccion`; `mirada` |
| `oido` | `{'I': {...}, 'D': {...}}` con `onda` + `fs` o `bandas_db`; y/o `fuentes` |
| `olfato` | `{odorante: 0-1}` para las dos fosas, o `{'I': {...}, 'D': {...}}` |
| `gusto` | `{'dulce' \| 'salado' \| 'acido' \| 'amargo' \| 'umami' \| sustancia: 0-1}` |
| `boca` | `{'alimento': {'sabores', 'olor', 'nutrientes', 'agua', 'sal', 'toxinas', 'patogenos', 'volumen', 'temperatura'}}`: un bocado junto a los labios |
| `tacto` | `[{'parte', 'lado', 'u', 'v', 'radio', 'presion', 'temperatura', 'vibracion'}]` |
| `dolor` | `[{'parte', 'lado', 'intensidad', 'u', 'v', 'radio'}]` |
| `temperatura_piel` | `{'mano_D': °C, 'cara_I': °C, ...}` |
| `articulaciones` | `{'codo_D': {'angulo', 'velocidad', 'carga'}}` |
| `cabeza` | `{'giro': [guiñada, cabeceo, balanceo] rad/s, 'aceleracion': [adelante, izquierda, arriba] m/s²}` |
| `ambiente` | `{'temperatura' °C, 'aire' 0-1, 'viento'}` |
| `interocepcion`, `interno`, `sucesos` | Imponer un sensor, una variable del medio interno, o un suceso |

| Campo de la acción | Contenido |
|---|---|
| `t_ms` | Tiempo de la red al terminar el tic |
| `articulaciones` | `{'codo_D': {'par', 'rigidez', 'angulo'}}` para los 20 segmentos |
| `musculos` | Activación 0-1 de los 76 músculos |
| `ojos` | `{'I': {'azimut', 'elevacion', 'parpado', 'pupila'}, 'D': ...}` |
| `boca` | `{'mandibula', 'mordida', 'lengua', 'voz', 'con_bocado', 'tragado'}` |
| `cabeza`, `respiracion` | Giro, cabeceo y ladeo; diafragma y ventilación |
| `organos` | Nivel de las 24 salidas autónomas y hormonales (1 = tono) |
| `interno` | Energía, agua, temperatura, respiración, circulación, cansancio, enfermedad, dolor, hormonas |
| `sentidos` | Resumen de lo que acaba de entrar (luz por ojo, dolor) |

El **manifiesto** (`cuerpo.manifiesto()`, o la respuesta al saludo) lleva la lista exacta de músculos, articulaciones, órganos, regiones de la piel y la resolución de cada sentido a la escala de esa red.

## El protocolo

TCP, un objeto JSON por línea, petición y respuesta. El cerebro es el servidor.

| El mundo envía | El cerebro responde |
|---|---|
| `{"tipo": "hola", "cliente": "..."}` | `{"tipo": "manifiesto", ...}` |
| `{"tipo": "paso", "dt_ms": 20, "obs": {...}}` | `{"tipo": "accion", ...}` |
| `{"tipo": "configurar", "dt_ms": 50, "detalle": "minimo", "olores": {...}, "sabores": {...}}` | `{"tipo": "ok"}` |
| `{"tipo": "estado"}` | Tasas por sistema, química, sinapsis y medio interno |
| `{"tipo": "reposo"}`, `{"tipo": "reanimar"}` | `{"tipo": "ok"}` |
| `{"tipo": "guardar", "nombre": "sesion1"}` | `{"tipo": "ok", "carpeta": "..."}` |
| `{"tipo": "adios"}` | `{"tipo": "ok"}` |
| Cualquier cosa mal formada | `{"tipo": "error", "mensaje": "..."}` (la conexión sigue viva) |

Las matrices (imágenes, ondas) van como listas JSON o, más compacto, como `{"b64": "...", "forma": [alto, ancho], "tipo": "u8" | "f4" | "f8"}`. El servidor escucha solo en 127.0.0.1 salvo que se le pida otra cosa, no ejecuta nada que llegue por la red y solo guarda dentro de la carpeta que se le dio al arrancar. Cuando el mundo se desconecta, el cerebro conserva lo aprendido y espera al siguiente.

```
python -m cerebro.interfaz [--escala 0.05] [--semilla 1] [--estado CARPETA] [--puerto 8765] [--host 127.0.0.1] [--dt 20]
                           [--sin-fisiologia] [--compresion 60] [--deglucion refleja|voluntaria]
                           [--homeostasis F] [--tiempo-real] [--guardar-en CARPETA] [--guardar-cada S]
                           [--congelado] [--hilos N]
```

## Juegos

`juego.Jugador` sienta al cerebro delante de una pantalla: la imagen del juego va a las dos retinas, el sonido a las cócleas, y un `Mando` declara qué músculos mueven cada eje y cada botón (un eje es la diferencia de activación entre dos grupos; un botón, un grupo que supera un umbral). El reparto por omisión usa grupos grandes: el eje x es brazo derecho contra brazo izquierdo, que corresponde a la orden cruzada de la corteza motora de cada hemisferio.

**Premio y castigo** son un convenio declarado, el mismo que se usa con un animal de laboratorio: cada premio es una gota dulce en la lengua y cada castigo una gota amarga (o un pinchazo en las manos). Que eso refuerce o no la conducta depende de la plasticidad de la red; la interfaz solo pone el estímulo.

## Qué hace la red «de fábrica» con este cuerpo

Medido con el cerebro adulto, sin entrenar nada. Las cifras de los bucles son de las redes del 5 % y del 25 % (`pruebas/prueba_interfaz.py`); los reflejos innatos se midieron también con la red completa de 8 millones (tabla siguiente). Con ella, una comprobación breve de los bucles da lo mismo: una gota dulce sube la dopamina del accumbens de 1,17 a 1,54, la pupila mide 2,9 mm con luz y 5,0 mm a oscuras, y con 40 motoneuronas por músculo el cuerpo en reposo está casi quieto (par medio de las articulaciones 0,05, sobre un máximo de 1).

| Bucle | Medida (5 % / 25 %) | Estado |
|---|---|---|
| Dulce → dopamina | Dopamina del accumbens 0,89 → 1,23 / 1,12 → 1,63 | Funciona |
| Amargo → habénula → menos dopamina | Habénula 11,8 → 15,1 Hz y dopamina 0,86 → 0,80 / 9,6 → 18,1 Hz y 0,89 → 0,56 | Funciona |
| Reflejo fotomotor, en bucle cerrado | Pupila de 3,0 mm con luz y 4,8 mm a oscuras / 2,6 y 4,8 mm | Funciona |
| Respiración: aire al 30 % | Ventilación 1,29 → 2,15 / 1,10 → 1,98 | Funciona |
| Hambre → arcuato | Neuronas AgRP 4,1 → 10,5 Hz / 3,4 → 10,9 Hz | Funciona |
| Orden motora cruzada | Con la corteza motora izquierda activa, brazo derecho 0,25 e izquierdo 0,11 / 0,24 y 0,10 | Funciona |
| Barorreflejo | El vago cardíaco responde (2,8 → 6,9 Hz / 2,4 → 7,2 Hz con presión alta); la rama simpática apenas | A medias |
| Dolor en la cara | Parpadeo (facial superior 3,5 → 4,2 Hz / 2,5 → 4,9 Hz) y lagrimeo (2,6 → 7,3 Hz / 2,9 → 6,0 Hz) | Funciona |
| Sed → vasopresina | 2,2 → 11,0 Hz / 1,6 → 11,9 Hz | Funciona |
| Saciedad → POMC y motilidad gástrica | POMC 4,7 → 12,6 Hz y vago dorsal 3,2 → 6,0 Hz / 4,3 → 13,2 y 2,8 → 6,0 Hz | Funciona |
| Luz → reloj circadiano y pineal | Supraquiasmático 7,0 → 22,8 Hz y pineal 1,8 → 1,2 Hz / 5,9 → 21,9 y 2,1 → 0,3 Hz | Funciona |
| Sobresalto ante un ruido fuerte | La formación reticular responde (5,9 → 7,1 Hz / 6,1 → 7,2 Hz), las motoneuronas no | No funciona |
| Reflejo miotático | Estirar el brazo sube entre 0,5 y 1,8 Hz las motoneuronas de ese brazo, sin distinguir flexor de extensor | Débil |
| Reflejos innatos: retirada, vestíbulo-ocular, mirada, deglución y defensa de la temperatura | Tabla siguiente | Funcionan, toscos |
| Locomoción | No hay generador de patrón | No existe en el genoma |
| Jugar a «Lluvia» diez minutos (5 %) | Recoge 57 de 140 gotas claras y 28 de 88 oscuras. Un cuenco quieto recoge 56 y 43; uno que se mueve al azar tanto como el del cerebro, entre 45 y 66 claras y entre 29 y 44 oscuras (el 95 % de 200 partidas simuladas). Las claras quedan en lo que da el azar y las oscuras en su borde inferior, sin tendencia a lo largo de los diez minutos | No se aprecia aprendizaje; con una sola partida no se puede decir más |

El barorreflejo, el dolor en la cara, la sed, la saciedad, la luz y el reloj, el reflejo miotático, y el sobresalto son sondas directas: se llevó el receptor a su tasa activa durante 1 s, tres veces. El resto se midió a través del cuerpo completo.

### Reflejos innatos

El genoma trae cinco reflejos del tronco y la médula, al nivel de un recién nacido: existen y van en la dirección correcta, pero son toscos (ver [ARQUITECTURA.md](ARQUITECTURA.md) para sus circuitos). Medidos en bucle cerrado, a través del cuerpo:

| Reflejo | 5 % | 25 % | 8 millones |
|---|---|---|---|
| **Retirada**: estímulo nocivo de 0,8 en la mano derecha (ángulo del hombro, el codo y la muñeca; 0 = reposo, 1 = flexión máxima) | +0,45, +0,32 y +0,22, con mucho temblor | +0,74, +0,77 y +0,75; el otro brazo, +0,06 | +0,82, +0,83 y +0,84; el otro brazo, +0,02 |
| Con un estímulo de 0,3 | +0,12, +0,13 y −0,03 | +0,35, +0,50 y +0,45 | +0,48, +0,42 y +0,49 |
| En el pie izquierdo (rodilla y cadera de esa pierna; rodilla de la otra) | +0,60 y +0,72; −0,18 | +0,77 y +0,68; −0,28 | +0,88 y +0,89; −0,52 (extensión cruzada) |
| Un tacto inocuo en la mano | nada | nada | nada |
| **Vestíbulo-ocular**: girar la cabeza a 2 rad/s a oscuras (azimut de los ojos; + = derecha) | a la izquierda, ojos a +15 a +21°; a la derecha, a −10 a −20° | +14 a +21°; −11 a −22° | +20 a +25°; −19 a −31° |
| **Mirada**: mancha brillante grande a 30° a la izquierda o a la derecha, sobre fondo oscuro (azimut medio en 3 s ± desviación) | −4 ± 6° y +1 ± 6°: ruido (2 motoneuronas en el recto medial) | −6 ± 6° y +13 ± 9° | −11 ± 5° y +11 ± 8° |
| Un punto pequeño a 35° | +2 ± 10° y +3 ± 10° | −11 ± 7° y +4 ± 9° | −4 ± 8° y +2 ± 8°: apenas lo nota |
| A oscuras | deriva de ± 6 a 8° | ± 5 a 8° | ± 5 a 6° |
| **Deglución** (`deglucion='voluntaria'`): un bocado puesto en la boca | dulce, unas veces sí (a los 0,9 a 1,7 s) y otras no; umami y salado, a los 0,3 s; amargo, nunca | dulce, a los 0,26 s (flojo, 0,78 s); umami y salado, 0,14 s; amargo, nunca | dulce, a los 0,20 s (flojo, 0,12 s); umami y salado, 0,12 s; amargo, nunca |
| Sin nada en la boca | ninguna deglución en vacío | ninguna | ninguna |
| **Frío**: 4 h a 0 °C (temperatura central; entre paréntesis, sin respuesta del cerebro) | 37,9 °C (30,9) | 37,0 °C (31,1) | 37,0 °C (32,2) |
| **Calor**: 4 h a 42 °C | 38,0 °C (43,0) | 38,3 °C (43,1) | 38,1 °C (44,1) |
| **Fiebre**: una infección sube el punto de ajuste hasta +1,3 °C | 38,5 °C a las 6,7 h (37,3 sin respuesta del cerebro); al curar vuelve a 37,2–37,5 | 38,5 °C a las 3,3 h y 38,4 a las 6,7 h; al curar vuelve a 37,4 | 38,2 °C a las 3,3 h y 38,3 a las 6,7 h; al curar vuelve a 37,2–37,5 |

La mirada es la de un recién nacido: los ojos van hacia una mancha grande y contrastada, a saltos y con desviaciones de 5 a 10°, y un punto pequeño apenas los mueve. No hay seguimiento suave ni integrador que sostenga la posición del ojo, de modo que a oscuras la mirada deriva. La deglución la disparan los sabores apetecibles (el genoma no tiene mecanorreceptores en la faringe), así que lo insípido no se traga solo. Para el frío y el calor el cuerpo se comprime 600 veces (1 s de la red son 10 min del cuerpo). Lo que la retirada, la mirada o la deglución tengan de torpe es lo que el aprendizaje tendría que afinar.

**Las señales sostenidas se apagan, salvo la temperatura.** La homeostasis de la red adulta actúa en decenas de segundos. Una señal del cuerpo que dura sigue excitando su primer relevo, pero sus consecuencias se desvanecen: con el sensor de hambre al máximo las neuronas AgRP pasan de 3,4 a 14 Hz y siguen en 11 dos minutos después, pero la orexina, que sube de 2,3 a 8,0 Hz, en un minuto ha bajado a 4. La defensa de la temperatura es la excepción: sus poblaciones (preóptico medial, dorsomedial, rafe pálido y preganglionares simpáticas) tienen en el genoma una homeostasis 20 veces más lenta que el resto, y con el sensor térmico callado la preóptica cae de 13,8 a 4 Hz y sigue en 4,9 al cabo de dos minutos, con el dorsomedial y el rafe pálido por encima de su reposo todo ese tiempo. Por eso el cuerpo puede sostener un escalofrío o una fiebre durante horas. Con `--homeostasis 0.1` (toda la red diez veces más lenta) también se sostiene la orexina (de 2,7 a 8,8 Hz y todavía 6,9 a los dos minutos) y la red sigue estable. Es un parámetro de ejecución, no del genoma; por omisión no se toca, y el factor se guarda con la sesión. Medido al 5 %.

## Coste

Con todos los sentidos y el medio interno, en un PC de 12 hilos:

| Escala | Neuronas | Motoneuronas por músculo del cuerpo | Segundos reales por segundo simulado |
|---|---:|---:|---:|
| 5 % | 400.000 | 2 | ≈ 1 (0,9 jugando; 1,2 en la arena) |
| 25 % | 2.000.000 | 10 | ≈ 3 |
| 100 % | 8.000.000 | 40 | ≈ 11 |

La interfaz añade unos 3 ms por tic (2,6 ms al 5 %, 3,2 ms al 25 %); el resto es la red (14 ms y 58 ms por tic). Solo la red del 5 % va en tiempo real, y es también la más ruidosa: con dos motoneuronas por músculo el cuerpo tiembla y los ojos vagan.

## Qué es aproximado, elegido o hipótesis

- **Todo el medio interno es parámetro del modelo.** La base de conocimiento describe el encéfalo, no la fisiología de los órganos: las magnitudes están en unidades normalizadas y elegidas para que cada bucle tenga el signo y la escala de tiempo correctos. No es un modelo clínico.
- **Curvas de los transductores.** Los umbrales, las constantes de adaptación, el aumento foveal, la sombra de la cabeza y la curva fuerza-frecuencia son valores elegidos.
- **Firmas de los olores.** Arbitrarias (derivadas del nombre) si el mundo no da las suyas.
- **Adenosina de la enfermedad.** Es la única señal del cuerpo que no entra por una neurona receptora: se aporta directamente a la química de la red. Hipótesis del modelo.
- **Deglución.** El genoma no tiene mecanorreceptores de la faringe: su generador de la deglución lo disparan las líneas gustativas de lo apetecible (con el tacto de la boca de refuerzo). Por eso, con `deglucion='voluntaria'`, el agua o un bocado insípido no se tragan solos. Con `'refleja'` (por omisión) el cuerpo completa la deglución de todo, como antes.
- **Reflejos.** Sus circuitos (retirada, mirada, vestíbulo-ocular, deglución y defensa de la temperatura) siguen la neuroanatomía clásica, abreviada; la base de conocimiento solo sitúa sus centros. Los pesos son valores elegidos (ver [ARQUITECTURA.md](ARQUITECTURA.md)).
- **Premio por el gusto en los juegos.** Un convenio, no una propiedad de la red.
- **Lo que no hay:** color, diferencias de tiempo entre oídos, generador de locomoción, seguimiento suave e integrador de la posición del ojo, mecanorreceptores de la faringe, salida para el vómito, motoneuronas gamma. Añadirlos es cambiar el genoma, y eso obliga a desarrollar de nuevo los cerebros adultos y a regenerar los informes.

## Pruebas

```powershell
python pruebas/prueba_interfaz.py
```

45 comprobaciones: que ninguna neurona receptora o efectora queda suelta, la codificación de cada sentido, el medio interno por sí solo, los bucles cerrados con el cerebro real, los reflejos innatos (retirada, deglución, vestíbulo-ocular, mirada y defensa del frío) y el protocolo por TCP con guardado y carga. Con la red del 5 % la de la mirada solo se informa, sin contar: con 2 motoneuronas en el recto medial los ojos no siguen a nada. Tarda unos 8 minutos con la red del 5 % y unos 20 con la del 25 % (medido con 2 y 3 hilos).
