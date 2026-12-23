# Entrenamiento por imitación

> **Seguimiento del estudio.** Los resultados dependen de la versión del genoma. Consultar el [diagnóstico vigente](coordinacion/DIAGNOSTICO.md), el [protocolo de retención](coordinacion/PROTOCOLO.md) y el [registro de decisiones y conversaciones](coordinacion/README.md).

> **Desde el 23 de diciembre de 2026 se entrena en el [simulador de física](ENTRENAMIENTO_FISICO.md).** Este documento describe el entrenamiento anterior, en el mundo de Minecraft, que sigue funcionando y queda en pausa.

> **Es un experimento.** Ningún bebé aprende así. El control compartido con un maestro y un premio que depende del parecido con él son atajos de ingeniería para enseñar más deprisa. Cada pieza tiene un parecido biológico, que se dice en su apartado, pero el conjunto es una aproximación. Lo que no se sabe o no ha salido se dice al final, en [Qué se ha medido](#qué-se-ha-medido) y [Qué es aproximado](#qué-es-aproximado).

## Qué es

Es un proceso aparte para enseñar a un cerebro de la red lo que en Minecraft aprendería despacio, o nunca, por su cuenta:

- mirar la comida;
- llevársela a la boca;
- andar;
- ir a por la comida y buscarla;
- volver a casa;
- descansar y dormir.

No usa el servidor de Minecraft ni toca a los bots que viven en él. Cada alumno es un cerebro propio: empieza como una copia de la plantilla de cerebro nuevo de su escala y su semilla, que no se toca, y se guarda en `entrenamiento/alumnos/NOMBRE/`.

**Quién aprende.** El que aprende es el alumno, un cerebro de la red. El maestro no aprende nada: es un programa fijo, sin red, que ya sabe hacer las once lecciones. Tampoco aprende el bot `Maestro` del servidor de Minecraft: es el mismo maestro moviendo un cuerpo del mod, sin alumno (ver [El maestro en Minecraft](#el-maestro-en-minecraft)).

**Lo conseguido hasta ahora (16 de diciembre de 2026, por la noche).** El alumno todavía no aprende las lecciones. El cerebro aprende del premio y lo conserva (par operante: de 25 a 57–62 respuestas por minuto; con las mismas gotas sin relación con la mano baja a 9), y el premio puesto en una sola parte del cuerpo enseña en una lección tranquila (`descansar`, brazo derecho, 20 min: +0,05 de acierto frente a +0,005 con gotas al azar). Una lección entera con el entrenador «partes» todavía no mejora de forma que se distinga del azar. Las causas encontradas, lo arreglado y los siguientes pasos están en [ESTUDIO_APRENDIZAJE.md](ESTUDIO_APRENDIZAJE.md), apartado 22. El entrenamiento largo de Claudio sigue parado hasta que la prueba corta salga bien.

Tiene tres piezas:

- **Un mundo de entrenamiento ligero.** Reproduce las reglas del mod: el cuerpo, la marcha, los asientos, las manos, la boca y los sentidos. Va más deprisa que el tiempo real.
- **Un maestro.** Es un piloto automático que hace cada lección con ese mismo cuerpo, por los mismos mandos que el cerebro: el ángulo de las articulaciones, la postura de la cabeza y la apertura de la boca.
- **Un premio.** Es una gota dulce en la lengua cuando lo que manda el cerebro se acerca a lo que hace el maestro. No hay ningún canal directo a la dopamina: el premio llega por el gusto, como cualquier otro estímulo.

Los archivos están en `entrenamiento/`:

| Archivo | Qué hace |
|---|---|
| `__main__.py` | órdenes `entrenar`, `evaluar` y `lecciones` |
| `mundo.py` | el mundo: prado, árboles, casa con cama, banco y hoguera, mesas y comida; reloj, asientos, manos, boca y sentidos |
| `cinematica.py` | el cuerpo articulado del mod (`Cinematica.java`), traducido a Python |
| `vision.py` | la imagen de luminancia del mod (`Vision.java`), con numba |
| `maestro.py` | el piloto automático: mirar, girar, andar por un camino, alcanzar, llevar a la boca, sentarse, tumbarse |
| `lecciones.py` | las once lecciones |
| `premio.py` | el premio y sus controles |
| `alumno.py`, `ayuda.py` | la carpeta de un alumno, y cuándo le ayuda el maestro: los comparte con el simulador de física |
| `fisica/` | el entrenamiento en el simulador de física ([ENTRENAMIENTO_FISICO.md](ENTRENAMIENTO_FISICO.md)) |
| `sesion.py` | un episodio: el control compartido, la intención del cerebro y lo que se mide |
| `escuela.py`, `figura_escuela.py` | lecciones por etapas, con examen de todas después de cada una y registro de los pesos (ver [La escuela](#la-escuela-lecciones-por-etapas-y-registro-del-aprendizaje)) |
| `minecraft.py` | el maestro, sin red, moviendo un bot del servidor de Minecraft (ver [El maestro en Minecraft](#el-maestro-en-minecraft)) |
| `operante.py` | condicionamiento operante: una gota dulce cuando el cerebro hace por sí solo un movimiento (ver [Condicionamiento operante](#condicionamiento-operante)) |

## Cómo se usa

```
python -m entrenamiento lecciones
python -m entrenamiento entrenar --alumno NOMBRE --lecciones mirar,comer --minutos 10 --dispositivo gpu
python -m entrenamiento evaluar --plantilla --lecciones mirar,comer
python -m entrenamiento evaluar --alumno NOMBRE --lecciones mirar,comer
```

**`entrenar`** crea el alumno la primera vez y lo reanuda las siguientes. Para cada lección hace esto:

1. Evalúa al alumno.
2. Lo entrena los minutos simulados que se pidan, evaluándolo cada pocos episodios.
3. Lo vuelve a evaluar.

Lo guarda al acabar cada lección y si se interrumpe con Ctrl+C. Sus opciones son estas:

| Opción | Qué es | Por omisión |
|---|---|---|
| `--alumno NOMBRE` | el alumno | obligatorio |
| `--escala E`, `--semilla S` | la plantilla de la que parte un alumno nuevo | 0,02 y 1 |
| `--lecciones L` | lecciones por orden, separadas por comas | `mirar,comer` |
| `--minutos M` | minutos simulados de entrenamiento por lección | 10 |
| `--premio P` | `dulce`, `caricia`, `azar` o `ninguno` | `dulce` |
| `--metodo M` | `partes`: el premio mira una parte del cuerpo en cada episodio. `guia`: el maestro lleva el cuerpo y el premio mira todo | `partes` |
| `--bloque K` | con `partes`, episodios seguidos con la misma parte del cuerpo antes de pasar a la siguiente | 1 |
| `--alfa-partes A` | con `partes`, cuánto lleva el maestro el cuerpo al entrenar (0: suelto; 1: lo lleva él) | 0 |
| `--demostracion N` | con `partes`, uno de cada N episodios lo hace el maestro con el cuerpo del alumno, sin premio | 0 (ninguno) |
| `--alfa-evaluacion A` | 0: se evalúa con el cuerpo suelto. 1: el maestro lleva el cuerpo y se mide lo que manda el cerebro; la lección es siempre la misma y la nota se puede comparar | 0 |
| `--evaluar-cada N` | episodios de entrenamiento entre dos evaluaciones | 5 |
| `--episodios-evaluacion N` | episodios de la evaluación de antes y de después | 2 |
| `--dispositivo D`, `--hilos N` | dónde corre la red | |
| `--plasticidad F` | factor de la plasticidad sináptica | 2, como los bots de Minecraft |
| `--mundo S`, `--azar S` | semillas del mundo y de las situaciones | 1 y 0 |

**`evaluar`** pasa las lecciones con α = 0, sin premio y con la plasticidad sináptica y el crecimiento parados. El cuerpo lo mueve solo el cerebro, y las situaciones son siempre las mismas. Con `--plantilla` evalúa la plantilla sin entrenar, que es la referencia.

Cada alumno tiene:

- `cerebro/`: el cerebro y el cuerpo;
- `progreso.json`: α y la parte aprendida de cada lección, y los episodios y minutos hechos;
- `episodios.csv`: una fila por episodio.

La carpeta `entrenamiento/alumnos/` no se versiona.

**Prueba.** `python pruebas/prueba_entrenamiento.py` comprueba en alrededor de un minuto, sin cerebro, que el maestro sigue sabiendo hacer las doce lecciones. También prueba su rutina de Minecraft, con el mundo de entrenamiento haciendo de mod. Con `--cerebro` vive además 20 s de `comer` con la plantilla de 0,02, para comprobar la sesión entera.

**Velocidad.** A escala 0,02 en la GPU (RTX 3060), un episodio de 60 s simulados tarda unos 15 s, cuatro veces más deprisa que el tiempo real. Con tres alumnos a la vez tarda unos 22-24 s cada uno. El mundo cuesta en la CPU alrededor de 1,5 ms por tic; casi todo el tiempo es del cerebro.

## La escuela: lecciones por etapas y registro del aprendizaje

```
python -m entrenamiento.escuela entrenar NOMBRE --plan pasos:2,comer:4,vivir:3,recoger:6 --eta 0.05 --dispositivo gpu
python -m entrenamiento.escuela evaluar NOMBRE
python -m entrenamiento.escuela informe NOMBRE
```

Sirve para contestar tres preguntas que un entrenamiento lección a lección no contesta: si lo nuevo borra lo de antes, si lo aprendido sigue ahí después de un rato de vida libre, y qué ha cambiado por dentro.

- **Las etapas.** El plan es una lista de `LECCIÓN:MINUTOS`. El maestro lleva el cuerpo y el cerebelo corrige lo que el cerebro quería hacer; en las lecciones de brazo, la segunda mitad la hacen a medias (α = 0,5). Entre medias se repasan las lecciones ya dadas (`--repaso 0.25`: un minuto de repaso por cada cuatro de lección nueva). `vivir:MINUTOS` es tiempo sin maestro, con el cuerpo suelto y el aprendizaje en marcha.
- **El examen.** Antes de empezar y después de cada etapa se hacen todas las lecciones del plan con el cuerpo suelto (α = 0), sin premio y con el aprendizaje parado, siempre en las mismas situaciones. Se juzga por lo que hace el cuerpo (metros hacia delante, bocados, cosas movidas), y al lado va lo que consigue el maestro con ese mismo cuerpo.
- **El control.** Con `--control` las fibras paralelas de las microzonas no aprenden. Lo que mejore así no es aprendizaje de la lección. La escuela comprueba que esos pesos no se hayan movido, y si se mueven se para.
- **Los pesos.** `cerebro/registro.py` sigue la misma muestra de sinapsis de cada vía plástica desde el principio, y no solo su media, que puede no moverse mientras la mitad sube y la otra mitad baja. De cada vía dice cuánto se ha apartado de su peso de partida, cuánto desde la mirada anterior, si el cambio es el mismo de antes y cuántas sinapsis se han renovado. De las microzonas, lo mismo por músculo y lado.

En la carpeta del alumno quedan `escuela.json` (las etapas y los exámenes), `pesos.npz` y `pesos.jsonl` (unos 13 MB de muestra y 0,2 MB por mirada), `episodios.csv`, y el informe, `informe.md` e `informe.png`, que se rehace después de cada etapa. `python -m cerebro.registro entrenamiento/alumnos/NOMBRE/pesos` resume los pesos en texto.

El alumno recuerda el genoma con el que se crió (`CEREBRO_GUIA`) y se reanuda con él. `python pruebas/prueba_registro.py` prueba el registro y la escuela en menos de un minuto.

## Un tic

Cada tic dura 50 ms, como en Minecraft:

1. **El maestro dice qué quiere.** En cada articulación que guía da un ángulo; también da la postura de la cabeza (giro, cabeceo y ladeo) y la apertura de la boca. Lo que no guía queda libre. Sus objetivos se suavizan con 100 ms.
2. **Control compartido.** Cada canal guiado se impone al cuerpo en

   α · maestro + (1 − α) · cerebro,

   como cuando la Madre lleva el brazo de un bot. Lo que el maestro no guía lo mueve el cerebro solo. Los ojos y los párpados nunca se guían.
3. **El cerebro siente el movimiento guiado.** Le llegan el ángulo impuesto, su velocidad y la carga, por la propiocepción (ver [El error del cerebelo](#el-error-del-cerebelo)). Siente también todo lo demás que da el mundo: la imagen, los olores, el tacto de los pies, del asiento y de lo que tiene en la mano, el vestíbulo, la temperatura y la comida en la boca. Todo llega en el mismo formato que el mod de Minecraft, así que un alumno puede vivir después en cualquiera de los dos mundos.
4. **La intención del cerebro.** Es lo que haría su cuerpo si nadie lo guiara: el esqueleto con peso de la interfaz sigue a la fuerza que reclutan sus músculos, y lleva la cuenta de a dónde iría si nunca se le impusiera nada (`intencion`). Lo mismo vale para la mandíbula.
5. **Se compara esa intención con el maestro** en los canales que cuentan en la lección. Salen tres cifras:
   - **acierto** = 1 − el error medio (de 0 a 1): cuánto se parece al maestro;
   - **ganancia** = cuánto se acerca al maestro más que su postura de costumbre, que es la media de su propia intención en los últimos 10 s. Es positiva si se mueve hacia donde va el maestro, 0 si no hace nada y negativa si va al revés. La ganancia decide el premio;
   - **parte** = la ganancia sumada en todo el episodio, dividida entre lo que el maestro se aparta de la costumbre del cerebro: la parte del movimiento que el cerebro ya hace solo (1 todo, 0 nada).

**α empieza en 1:** al principio el maestro lleva el cuerpo. Después de cada episodio, α = 1 − parte, con una media móvil y entre 0,2 y 1. El maestro pone lo que el cerebro aún no hace y lo va soltando a medida que el cerebro lo hace solo, como en DAgger, donde el que aprende ve las situaciones a las que le llevan sus propios actos. En la evaluación, α = 0.

## El mundo de entrenamiento

Es un prado de hierba de 40 × 40 m, de día o de noche según la lección, con el reloj de Minecraft: un día dura 20 minutos. Tiene:

- nueve árboles;
- un patio de tierra con un camino hasta la puerta de la casa;
- tres mesas fuera, una de ellas bajo un árbol. Las cosas se dejan desde la altura de una mano: hasta el 23 de diciembre de 2026 caían desde lo alto del mundo, y las de esa mesa acababan en la copa del árbol, a 5 m. Ni el maestro las alcanzaba, y una de cada tres lecciones ante una mesa enseñaba una postura absurda;
- una casa de tablas de 7 × 6 m con puerta, ventanas, cama, un banco (una losa), una hoguera y una mesa.

Reproduce lo que el mod da a un bot, con sus cifras (`Bot.java`, `Vision.java`, `Tablas.java`):

- **El cuerpo.** Es el cuerpo articulado de `Cinematica.java` con la misma regla de la marcha: un pie apoyado que se desplaza empuja el cuerpo.
- **Los asientos y las posturas.** Se sienta, se tumba en la cama y se levanta según los ángulos de las piernas y el tronco.
- **Las manos y la boca.** Los dedos cogen y sueltan, y la comida pasa de la mano a los labios.
- **La vista.** Una imagen de luminancia de 70 × 53 puntos (210 × 160° a 3° por punto) cada 2 tics. Tiene la luz del cielo y de la hoguera, el sombreado de cada cara, la niebla, el sol y la luna, los objetos y el propio cuerpo.
- **El olfato** cada 4 tics: la comida, la tierra, la hierba, las hojas, la madera y el humo.
- **El tacto** de los pies, del asiento o la cama y de lo que tiene en la mano, con la blandura y la temperatura de cada material.
- **El vestíbulo, la temperatura del aire** (más templada dentro de casa), **el calor de la cama y el viento.**

No es Minecraft:

- el suelo es llano, el cuerpo no se sube a los bloques y no hay caídas;
- no hay sonido, ni dolor, ni otros cuerpos (ni la Madre ni otros bots);
- la comida no se pudre y cada pieza es un bocado.

El hambre, la saciedad y la digestión son las del medio interno de la interfaz: lo que se traga, alimenta.

## El maestro

Actúa solo como lo haría el propio cerebro, a través del mismo cuerpo, y no tiene otros mandos: no teletransporta el cuerpo ni la comida. Cada lección es un guion de pasos:

- **mirar:** la cabeza hacia un punto;
- **girar en el sitio:** unos 32°/s, con un pie que barre hacia atrás y el otro hacia delante;
- **andar por un camino libre:** pasos de 0,8 s, hasta 0,74 m/s, más cortos al llegar;
- **alcanzar y coger;**
- **llevarse la mano a la boca y abrirla;**
- **sentarse, tumbarse y levantarse.**

Sabe dónde está todo sin tener que percibirlo, pero lo que busca está al alcance de los sentidos del cuerpo: la comida se ve y se huele, y la casa y la cama se ven. En `buscar`, la comida está a la espalda, y el maestro gira hacia un lado al azar hasta tenerla delante.

Los patrones de movimiento son de diseño: no salen de la base de conocimiento, sino que se eligieron para que funcionen con la regla de la marcha del mod.

- La marcha y el giro se definen por la posición de los tobillos bajo la cadera, con una cinemática inversa de la pierna.
- Los flexores doblan cada articulación hacia el lado que supone el genoma. El del tobillo sube la punta del pie, hasta 40°; el extensor la baja, hasta 25°. Hasta el 23 de diciembre de 2026 estaban cambiados: la retirada y el generador de pasos, que contraen a la vez los flexores de cadera, rodilla y tobillo para levantar el pie, bajaban la punta. Las posturas que pide el maestro son las mismas, con el signo del tobillo contrario.
- Para pasar de un patrón a otro, los pies se recolocan por el aire, uno cada vez. Si no, el mod contaría como empuje cualquier desplazamiento de un pie apoyado.
- El brazo se coloca con una búsqueda inversa de ángulos.

## El premio

Cuándo hay premio:

1. La ganancia de cada tic se suaviza con 300 ms.
2. Hay premio cuando supera el percentil 70 de los últimos 20 s y es mayor que 0: tiene que acercarse al maestro, no basta con no alejarse.
3. Después hay un periodo refractario de 1,5 s.

Así se premia hacerlo mejor que de costumbre, y el listón sube a medida que el cerebro mejora.

El premio puede ser de cuatro maneras (`--premio`):

| Premio | Qué es | Para qué |
|---|---|---|
| `dulce` | una gota dulce en la lengua (0,8, que se desvanece con 400 ms) | el premio normal |
| `caricia` | una caricia lenta en la espalda (3 cm/s, presión 0,2, 1 s) | comparar; a escala 0,02 no sube la dopamina |
| `azar` | la misma gota, el mismo número de veces, pero en momentos al azar | control: si se aprende igual, no es por el parecido |
| `ninguno` | sin premio, solo la guía del maestro | control: lo que da la guía sola |

**La gota dulce llega al sistema de recompensa.** Se midió a escala 0,02 en la lección `comer` con α = 1, alrededor de cada premio:

| Episodio | Premios | Dopamina del accumbens antes | Pico | Cuándo |
|---|---:|---:|---:|---|
| primero | 27 | 0,93 | 1,23 | a los 400 ms |
| segundo | 27 | 0,94 | 1,08 | a los 400 ms |

Las neuronas de dopamina pasan de unos 4,0 a 4,6 Hz (con una media de 1 s). La respuesta del segundo episodio es menor: el premio se habitúa.

En el genoma, la vía del dulce a la recompensa es abreviada (del núcleo del tracto solitario al hipotálamo lateral y al pedunculopontino; ver [CONEXIONES.md](CONEXIONES.md)). La caricia tiene su propia vía abreviada a la dopamina, pero a escala 0,02 no la subió en la prueba.

## El error del cerebelo

Cuando el maestro lleva una articulación a un ángulo que el cerebro no manda, el cerebro nota la carga:

carga = 3 · (intención del cerebro − ángulo impuesto), entre −1 y 1.

La carga se suma a la fuerza que sienten los flexores o los extensores: una carga que extiende la soportan los flexores. En el genoma, la propiocepción del cuerpo llega a la oliva inferior contralateral por la vía espino-olivar (`cerebelo.py`). De ahí sale la fibra trepadora de cada célula de Purkinje, la señal de error del aprendizaje del cerebelo. Así, cuanto más se separa lo que el cerebro manda de lo que hace el cuerpo, más señal de error recibe el cerebelo.

En Minecraft es lo mismo: la acción del cerebro da el `angulo` de cada articulación y también su `intencion`, y el mod calcula la carga con esta. Antes la calculaba con el último ángulo, que en una articulación impuesta era el que le habían puesto: mientras el cuidador llevaba un brazo, la carga solo reflejaba lo deprisa que lo movía, y el cerebelo no recibía señal de error.

## Las lecciones

Van de la más fácil a la más difícil. «Cuenta» es lo que decide el premio; el maestro guía además lo que haga falta, por ejemplo las piernas de pie mientras come.

| Lección | Duración | Hora (Minecraft) | Qué hace el maestro | Cuenta | Qué se mide |
|---|---:|---|---|---|---|
| `mirar` | 60 s | de día | en el patio aparece comida en el suelo, a 1,5-3 m y hasta 80° a un lado, durante 3-5 s; gira la cabeza hacia ella | giro y cabeceo de la cabeza | ángulo medio entre la cabeza y la comida; tiempo a menos de 20° |
| `comer` | 60 s | de día | le aparece comida en la mano derecha; cierra los dedos, lleva la mano a la boca, gira un poco la cabeza y abre la boca cuando la palma está a menos de 25 cm; baja el brazo y mastica 1 s | hombro, codo, muñeca y dedos derechos; cabeza; boca | bocados por minuto; tiempo con la mano a menos de 25 cm de la boca |
| `pasos` | 60 s | de día | anda hacia delante sin pararse, con curvas suaves hacia donde hay sitio; solo da media vuelta si llega a un rincón. Es el andar sin lo demás: en `andar`, dos tercios del tiempo se le van en girar en el sitio y pararse | caderas, rodillas y tobillos | como en `andar` |
| `andar` | 60 s | de día | anda hasta sitios al azar a 5-11 m por el prado, y gira en el sitio si el siguiente punto queda a más de 50° | caderas, rodillas y tobillos | metros por minuto: en total (cuenta también mecerse adelante y atrás), hacia delante y hacia donde iba |
| `ir_a_comida` | 45 s | de día | hay comida en una mesa a 3-7 m, a menos de 60° del frente: se gira hacia ella, anda hasta tenerla al alcance, se orienta, la coge y se la come | piernas, tronco, brazo derecho, cabeza y boca | bocados; segundos hasta el primero |
| `buscar` | 55 s | de día | como la anterior, pero con la comida a la espalda: primero gira en el sitio hacia un lado al azar hasta tenerla delante | lo mismo | lo mismo |
| `volver_a_casa` | 70 s | de 15 a 18 h | desde un sitio del prado a 2-12 m del patio, anda hasta la puerta mirándola, entra, va junto a la cama mirándola y se sienta en ella | piernas, tronco y cabeza | segundos hasta entrar en casa y hasta sentarse en la cama |
| `descansar` | 40 s | de día | de pie 2 s, se sienta en el suelo, descansa 10-18 s y se levanta, una y otra vez | piernas y tronco | segundos sentado; veces que se sienta y se levanta |
| `dormir` | 90 s | de 19 a 20 h | desde la puerta, por dentro, va a la cama, se sienta, se tumba y se queda quieto | todas las articulaciones (quedarse quieto) | segundos tumbado; segundos con los ojos cerrados; cuándo se tumbó |
| `pasar` | 60 s | de día | el primer escalón de `recoger`, también sujeto ante la mesa: lo que hay que coger sale siempre en el mismo sitio de la mesa y se deja siempre en otro, sin volver a la postura de descanso entre medias. Va deprisa a cada postura (0,4 s) y se queda en ella medio segundo; si la mano se cierra sin nada, la abre y vuelve a probar | brazo derecho, tronco y cabeza | como en `recoger` |
| `recoger` | 60 s | de día | de pie ante una mesa del prado, con alguien que lo sujeta en el sitio (como el cuidador de Minecraft; suelto, las piernas lo apartaban de la mesa de uno a tres metros en medio minuto) y un objeto a 0,55 o 0,85 m: alarga el brazo, cierra la mano, lo levanta, lo deja en el otro sitio abriendo la mano, y vuelta a empezar | brazo derecho, tronco y cabeza | veces que lo coge; veces que lo deja a 15 cm o más de donde estaba; metros que lo mueve; segundos que lo sostiene |
| `llevar` | 60 s | de día | lo coge de la mesa, lo lleva andando en la mano 2,5-4,5 m y lo deja en el suelo; después, otra cosa de otra mesa | piernas, tronco, brazo derecho y cabeza | lo mismo, pero solo cuenta si queda a 1,5 m o más de la mesa |

**El sueño no se enseña.** El maestro lleva el cuerpo a la cama, lo tumba y lo deja quieto, y eso es lo único que se imita. Cerrar los ojos y dormirse lo decide el interruptor de sueño y vigilia del propio cerebro, que el genoma ya trae. Por eso `dormir` mide también el tiempo con los párpados cerrados (los dos por debajo de 0,35, como los pinta el mod), que el maestro no guía nunca.

**La presión de sueño es la de la hora de la lección.** El entrenamiento no tiene días ni noches. Si la presión de sueño subiera mientras el alumno está despierto, como en Minecraft (`cerebro/sueno.py`), a los pocos minutos se dormiría en mitad de las lecciones. Por eso cada lección la deja fija: la de un cerebro descansado en las de día, y la de una noche tras un día despierto (0,9 de 1) en `dormir`, para que el cuerpo tumbado a oscuras se pueda dormir.

## Qué se ha medido

### El maestro solo

Se probó con un alumno perfecto: el cuerpo hace exactamente lo que pide el maestro, sin cerebro. Son 3 o 4 situaciones por lección, con el mundo de la semilla 1:

| Lección | Resultado |
|---|---|
| `mirar` | la cabeza apunta a la comida con un error medio de 0,02 a 1,6°; a menos de 20° el 100 % del tiempo |
| `comer` | 15 bocados por minuto |
| `pasos` | de 38 a 41 m por minuto hacia delante |
| `andar` | de 26 a 33 m por minuto |
| `ir_a_comida` | come en todas, a los 14-22 s |
| `buscar` | come en todas, a los 19-28 s |
| `volver_a_casa` | entra en casa a los 16-28 s y se sienta en la cama a los 30-39 s en todas |
| `descansar` | sentado 28-33 de los 40 s; se sienta 2 o 3 veces |
| `dormir` | tumbado desde los 9-12 s, 78-81 de los 90 s |
| `pasar` | mueve 31 cosas por minuto |
| `recoger` | mueve 12 o 13 cosas por minuto |
| `llevar` | mueve 3 cosas por minuto, de 9 a 12 m entre todas |

### Un primer entrenamiento: no aprende en 10 minutos

Se entrenaron tres alumnos a escala 0,02, iguales al empezar, en las mismas situaciones y con el mismo maestro: 10 minutos simulados de `mirar` y luego 10 de `comer`. Solo cambiaba el premio: `dulce`, `azar` y `ninguno`. Cada uno se evaluó antes y después de cada lección, con dos episodios.

| Lección | Medida (evaluación, α = 0) | Antes | Después, dulce | Después, azar | Después, ninguno |
|---|---|---:|---:|---:|---:|
| `mirar` | error de la cabeza respecto a la comida | 61,2° | 59,9° | 58,7° | 57,0° |
| `mirar` | parte del movimiento que hace solo | −0,011 | −0,004 | −0,016 | +0,003 |
| `comer` | bocados | 0 | 0 | 0 | 0 |
| `comer` | parte del movimiento que hace solo | de −0,031 a −0,040 | −0,015 | −0,028 | −0,022 |

(En `comer`, la evaluación de antes varía un poco de un alumno a otro porque cada uno ya había pasado por `mirar`).

**No aprendió nada que se pueda medir, con ningún premio.** Las diferencias entre antes y después, y entre los tres alumnos, son del tamaño del ruido de dos episodios. Con la cabeza recta y la comida a 1,5-3 m en el suelo, el error ya es de unos 60°: la cabeza no se orienta hacia la comida ni antes ni después.

Lo que sí se vio:

- **El premio llegaba.** Fueron de 15 a 26 gotas por minuto, cada una con su pico de dopamina (ver [El premio](#el-premio)).
- **α se quedó en 1 todo el rato.** El maestro no soltó el cuerpo, porque el cerebro no hacía por sí solo ninguna parte del movimiento.
- **En `comer`, el cerebro se resistía al brazo guiado.** Mientras el maestro lo llevaba, la intención del cerebro iba un 6-9 % hacia el lado contrario, y algo más en la segunda mitad del entrenamiento, con los tres premios. Es lo que haría un reflejo de estiramiento, que se opone al movimiento impuesto, y no depende del premio.

Por qué no basta, en lo que se sabe del modelo:

- **El premio queda lejos de los músculos.** La dopamina solo modula la plasticidad en las sinapsis que llegan al estriado ([NEUROQUIMICA.md](NEUROQUIMICA.md#dopamina-el-tercer-factor)). Lo que cambie allí tiene que llegar a los músculos a través de los ganglios basales, el tálamo motor, la corteza y las motoneuronas.
- **El error del cerebelo actúa en otro sitio.** Corrige en los núcleos del cerebelo, que tampoco mandan directamente sobre los músculos.
- **El tiempo es muy corto.** 10 minutos son entre 150 y 220 premios; un bebé tarda meses.

Para saber si el método sirve hace falta entrenar mucho más (horas simuladas), probar a escalas mayores, y quizá subir la plasticidad. Los tres alumnos están en `entrenamiento/alumnos/exp2_*`.

### Un entrenamiento largo: 12 horas simuladas, tampoco

El 13 de diciembre de 2026 se entrenaron dos alumnos desde la plantilla de 0,02 (semilla 1), en la GPU y a la vez, durante 5 horas y media de reloj: `Claudio`, con la plasticidad de los bots (×2), y `Claudio_p6`, con ×6. Hicieron 15 rondas de las ocho lecciones, 6 minutos simulados de cada una por ronda: 741 minutos simulados (12,4 horas) y 780 episodios cada uno. Ya con el cuerpo nuevo (el reclutamiento de los músculos y el esqueleto con peso de [INTERFAZ.md](INTERFAZ.md#control-corporal)).

| Lección | Medida (evaluación, α = 0) | Primera ronda | Última, ×2 | Última, ×6 |
|---|---|---:|---:|---:|
| `mirar` | error de la cabeza respecto a la comida | 61,6° | 60,5° | 60,9° |
| `comer` | bocados | 0 | 0 | 0 |
| `andar` | metros en 60 s | 1,3-1,4 | 1,6 | 1,5 |
| `ir_a_comida`, `buscar` | bocados | 0 | 0 | 0 |
| `volver_a_casa` | entra en casa | no | no | no |
| `descansar` | segundos sentado | 0 | 0 | 0 |
| `dormir` | segundos tumbado | 0 | 0 | 0 |

**No aprendieron nada.** La parte del movimiento que el cerebro hace solo se quedó en torno a 0 (entre −0,02 y +0,001) en todas las lecciones, y α en 1 en todas menos `dormir` (0,86): ahí basta con quedarse quieto, y el cuerpo nuevo ya se queda quieto solo. El premio llegó, unas 22 gotas por minuto (12 en `descansar` y `dormir`), pero la dopamina media del accumbens se quedó en 1,0. Con el umbral de reclutamiento, el brazo o la cabeza del alumno apenas se mueven por sí solos, así que la ganancia sobre su costumbre son variaciones mínimas: el premio iba con el ruido, no con un movimiento suyo. Copiar trayectorias enteras de un maestro le pide a un cerebro de 160.000 neuronas, cuyo único aprendizaje por premio está en el estriado, demasiado a la vez.

**Un error de diseño encontrado por el camino.** Al principio el premio seguía al acierto, que es el parecido bruto. Pero el acierto es alto cuando el maestro apenas pide movimiento (la comida justo delante), haga lo que haga el cerebro, así que el premio casi no dependía de él. Además, α bajaba por puro ruido. Por eso ahora el premio sigue a la ganancia sobre la postura de costumbre, y α a la parte que el cerebro hace solo. Con el criterio antiguo tampoco hubo cambios en 5 episodios de `mirar`.

## Condicionamiento operante

Si copiar al maestro le pide demasiado, se puede premiar algo que el cerebro ya hace por sí solo. Es como aprenden los recién nacidos en sus primeros días: a girar la cabeza hacia el lado que les trae algo dulce (Siqueland y Lipsitt 1966; Papoušek 1961) y, a los pocos meses, a patalear más si el pataleo mueve un móvil (Rovee-Collier 1969). No hay maestro ni control compartido: el cuerpo es solo suyo, y el premio llega en el acto, por el gusto, como en [El premio](#el-premio).

```
python -m entrenamiento.operante --alumno NOMBRE --modo contingente|azar|nada --minutos M
    [--objetivo mano|cabeza] [--ritmo GOTAS_POR_MINUTO] [--plasticidad F] [--dispositivo gpu] [--hasta HH:MM]
```

- **La situación.** El alumno está sentado en un banco con respaldo, descansado (sin presión de sueño) y mirando una pared gris con una mancha de luz que va y viene. Con la presión de sueño tónica y una pared uniforme se dormía en 5 minutos (vigilia de 0,9 a 0,01). Antes de empezar se le despierta, hasta 2 minutos: un alumno guardado dormido no se despierta solo, porque el interruptor del sueño tiene histéresis.
- **El objetivo, `mano`.** Subir la mano derecha: la media de los ángulos del hombro y el codo derechos, el gesto de llevársela a la boca. La mano izquierda es el control dentro del mismo cerebro: si el premio enseña, sube la derecha y no la izquierda. También se puede premiar girar la cabeza (`cabeza`), pero en la red del 2 % el cuello casi no se mueve: cada músculo tiene una sola motoneurona.
- **`contingente`.** Cae una gota dulce (0,8, que se desvanece con 400 ms) cuando el objetivo cruza hacia arriba un listón: el percentil 90 de sus valores del último minuto, con un mínimo de 0,005. El periodo refractario es de 1,5 s. Si el cerebro sube más la mano, el listón sube con ella: se premia hacerlo más de lo que suele (moldeado).
- **`azar`.** El control entre cerebros: gotas al azar al mismo ritmo que tuvo el contingente, sin relación con lo que hace el cuerpo.
- **`nada`.** Sin gotas: la línea de base, o la extinción.
- **Lo que se mide,** por bloques de 5 minutos simulados y en `operante.csv`: la media del objetivo y del control, la fracción del tiempo con cada mano subida (más de 0,05), las gotas por minuto, la dopamina del accumbens y la vigilia.

### Lo medido: 5 horas simuladas sin aprendizaje

El 13 de diciembre de 2026 se probaron tres alumnos a la vez en la GPU, unas 3 veces más rápido que el tiempo real. Los tres son copias de `Claudio`, el alumno de las 12 horas de imitación. Cada uno empezó con 10 minutos sin gotas, la línea de base, y luego siguió así:

- `Claudio_op`: contingente, con la plasticidad de los bots (×2).
- `Claudio_op6`: contingente, con ×6.
- `Claudio_ctl`: gotas al azar, ×2, al mismo ritmo efectivo que los contingentes (13-14 por minuto).

Los alumnos contingentes llegaron a 315 minutos simulados y el de control a 250.

La tabla da la diferencia entre la mano derecha (la premiada) y la izquierda, por hora simulada. Si el premio enseñara, en los contingentes subiría y en el de azar no.

| Alumno | Base | Hora 1 | Hora 2 | Hora 3 | Hora 4 | Hora 5 |
|---|---:|---:|---:|---:|---:|---:|
| `Claudio_op` (contingente, ×2) | −0,004 | −0,006 | −0,014 | −0,016 | −0,015 | −0,010 |
| `Claudio_op6` (contingente, ×6) | +0,021 | +0,006 | −0,002 | +0,005 | +0,002 | +0,000 |
| `Claudio_ctl` (azar, ×2) | +0,004 | −0,008 | −0,007 | −0,004 | −0,008 | — |

La desviación típica de cada media horaria es de unas 0,002 a 0,003.

**No aprendió ninguno.** La mano derecha no subió más que la izquierda, ni con el premio contingente ni con más plasticidad. Lo que sí pasó en los tres, con premio contingente o al azar, es que el movimiento espontáneo bajó: la mano derecha pasó de 0,036-0,058 a 0,024-0,034. Es habituación a una situación sin novedad, no aprendizaje. El alumno siguió despierto todo el tiempo (vigilia 1,00).

**La gota sí llega a la dopamina.** En una prueba aparte, con una gota cada 5 s, la dopamina del accumbens sube de 0,89 a 1,5 durante un segundo, y la frecuencia del área tegmental ventral de 3,6 a 5,0 Hz. Sale igual en la CPU que en la GPU. Pero la media por bloque se queda en 0,98-0,99 con premio contingente, con premio al azar y casi igual sin gotas. Una ráfaga breve de dopamina después de un movimiento no basta para que el estriado de la red del 2 %, con su regla de tres factores, refuerce ese movimiento. Las causas posibles no se han investigado:

- la traza de elegibilidad dura poco;
- hay muy pocas motoneuronas por músculo;
- el premio se habitúa.

Los tres alumnos están en `entrenamiento/alumnos/Claudio_op`, `Claudio_op6` y `Claudio_ctl`.

**El porqué está medido aparte.** El 14 de diciembre de 2026 se estudió por qué el cerebro no aprende, eslabón a eslabón: las reglas de plasticidad no guardan lo que escriben, la homeostasis deshace en un minuto cualquier cambio sostenido, el movimiento premiado nace del azar de las motoneuronas y el estriado no llega a mover el cuerpo. Está en [ESTUDIO_APRENDIZAJE.md](ESTUDIO_APRENDIZAJE.md), con las propuestas.

## Qué es aproximado

- **El método.** El control compartido y un premio que depende del parecido con un maestro no son como aprende un bebé. Se parecen a ciertas cosas reales, pero solo de lejos: un adulto que lleva la mano del niño, el premio de un caramelo, el error que corrige el cerebelo.
- **El premio pasa por una vía abreviada.** La gota dulce llega a la dopamina por la vía abreviada del dulce a la recompensa, y el premio se habitúa.
- **El maestro.** Sus patrones de movimiento son de diseño, no medidos, y sabe dónde está todo sin percibirlo.
- **El mundo.** Copia las reglas del mod, pero no es Minecraft: el suelo es llano, no hay caídas, ni sonido, ni otros cuerpos.
- **El tiempo.** Las sesiones duran minutos u horas simuladas. Un bebé tarda meses.
- **El error del cerebelo.** En el genoma llega a la oliva toda la propiocepción, no solo la discrepancia, y la carga como medida del esfuerzo contra la guía es una decisión del modelo.
- **La evaluación.** Son siempre las mismas situaciones, y con dos episodios por medida las diferencias pequeñas son ruido.

## El maestro en Minecraft

`entrenamiento/minecraft.py` pone al maestro a mover un bot del servidor de Minecraft, sin red y sin alumno, para ver cómo salen sus patrones en el cuerpo del mod. Es el bot **Maestro** de `config/cerebro.json`, con camiseta roja. El mod lo arranca con `python -m entrenamiento.minecraft` en vez de `cerebro.interfaz`. Es un bot de visita (`"criar": false`): ni el cuidador ni la Madre se ocupan de él, y no toca a Ana ni a Beto. Cómo se pone y se quita está en [Un bot sin red: el maestro](MINECRAFT.md#un-bot-sin-red-el-maestro).

En Minecraft el maestro no sabe dónde está nada. Solo sabe lo que siente el bot:

- **la postura**, por el sentido de la postura;
- **si lleva algo en una mano**, por el tacto de la mano;
- **si se ha sentado en una cama**, por el tacto del asiento: la lana roba poco calor (su efusividad térmica es baja);
- **lo que le llega a los labios;**
- **cuánto ha girado**, por el vestíbulo: con la cabeza quieta, la velocidad angular de la cabeza es la del cuerpo.

Así que su rutina va a ciegas, en bucle:

1. Si está sentado o tumbado, se levanta.
2. Mira a la izquierda, a la derecha, arriba y al suelo de delante.
3. Si lleva algo en una mano, se lo lleva a la boca. Si es comida, entra y se traga sola a los 0,6 s, como con la deglución refleja de la interfaz.
4. Anda de 3 a 5 s, da media vuelta, vuelve y da otra media vuelta. Así no se aleja.
5. Se sienta a descansar. Si es en una cama, antes se tumba un rato. Luego se levanta.

Esa rutina es la parte de las lecciones que se puede hacer sin saber dónde están las cosas: mirar alrededor sin una comida a la que mirar (`mirar`), comer lo que tenga en la mano (`comer`), andar sin destino (`andar`), y sentarse, descansar y tumbarse si está en una cama (`descansar` y `dormir`). Ir a por comida, buscarla y volver a casa necesitan saber dónde están la comida, la puerta y la cama, y en Minecraft el maestro no lo sabe. Nadie aprende de esta rutina: el bot `Maestro` no tiene alumno.

Los movimientos son los de `maestro.py`, con los objetivos suavizados como en el entrenamiento (100 ms). El mod pone los ángulos tal cual y aplica sus reglas de la marcha y de la postura. Lo que el maestro no guía vuelve poco a poco a su punto neutro, y los ojos van abiertos.

**Su registro** está en `minecraft-server/logs/cerebro-Maestro.log`. Apunta cada paso con la postura que siente, los bocados, los grados de cada media vuelta y lo que avanza en cada tramo. Lo que avanza sale del vestíbulo del mod, que calcula la aceleración por doble diferencia de la posición de la cabeza: sumándola dos veces vuelve el desplazamiento. Es una medida para comprobar el cuerpo, no algo que haga un oído interno. En el mundo de entrenamiento coincide con el desplazamiento de verdad: 1,86 m medidos por 1,80 m andados, y 175° medidos por 175-177° girados.

**Medido en el servidor** el 10 de diciembre de 2026, en la hierba junto al punto de aparición, durante dos vueltas de la rutina:

| Qué | En el servidor | En el mundo de entrenamiento |
|---|---|---|
| Un tramo andado | 1,89 m en 3,8 s y 2,26 m en 4,8 s: unos 0,5 m/s | 1,80 m y 2,10 m |
| Una media vuelta | 178-179° en 10,2 s | 175-177° en 10,2 s |
| Sentarse y levantarse | «Maestro se sienta (hierba)» y, 10 s después, «Maestro se levanta» | igual |

Comer y tumbarse en la cama no se han probado todavía en el servidor: hace falta darle comida (`/cerebro dar Maestro manzana`) o llevarlo junto a una cama. En el mundo de entrenamiento, la prueba (`pruebas/prueba_entrenamiento.py`) lo comprueba: come y, sentado en la cama, se tumba unos 19 s y se levanta.

## Los alumnos fuera del entrenamiento

Un alumno es un cerebro guardado como cualquier otro. Se puede conectar a la interfaz:

```
python -m cerebro.interfaz --estado entrenamiento/alumnos/NOMBRE/cerebro
```

No hay un paso automático para llevarlo a Minecraft como un bot más, para que el entrenamiento no toque a los bots del servidor. Se hace a mano, con el servidor parado:

1. Copiar la carpeta `cerebro` del alumno a `minecraft-server/cerebros/NOMBRE/ultimo`. Lleva su `meta.txt`, con la escala y la semilla.
2. Añadir el bot a `minecraft-server/config/cerebro.json` con esa escala y esa semilla.

Así se hizo con Claudio.

### Claudio

**Claudio** fue el bot del servidor con el cerebro del alumno `Claudio_op`. Estuvo en el mundo el 13 de diciembre de 2026 de las 12:54 a las 13:17. Se quitó con `/cerebro quitar Claudio` cuando se abortó el entrenamiento, porque ni la imitación ni el operante daban señal de aprendizaje. Lo que sigue describe cómo se preparó. Desde la plantilla de 0,02 con la semilla 1, ese cerebro pasó por dos entrenamientos:

- 741 minutos simulados de imitación, en [Un entrenamiento largo](#un-entrenamiento-largo-12-horas-simuladas-tampoco);
- 280 minutos de condicionamiento operante (premio por subir la mano derecha), en [Lo medido](#lo-medido-5-horas-simuladas-sin-aprendizaje).

Se guardó con la plasticidad ×2 de los bots, despierto y descansado, porque el operante lo mantiene sin presión de sueño. En el servidor la presión volvía a acumularse con normalidad.

**Ninguno de los dos entrenamientos le enseñó nada medible.** Todo lo que hiciera en el servidor salía de lo innato:

- ir a por comida;
- comer cuando tiene hambre;
- tumbarse en la cama;
- sentarse;
- salir y volver.

Era un bot de visita (`"criar": false`): ni el cuidador ni la Madre se ocupaban de él. Su cerebro sigue guardado en `minecraft-server/cerebros/Claudio/ultimo/`, y lo que hizo esos minutos sale en el seguimiento del mod; ver [El seguimiento](MINECRAFT.md#el-seguimiento).
