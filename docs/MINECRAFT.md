# Minecraft: un cuerpo para cada cerebro

`minecraft-server/` es un servidor de Minecraft Java 26.4 con Fabric y un mod propio, `cerebro-minecraft`, que da a cada cerebro de la red un cuerpo dentro del mundo. Cada **bot** es un jugador simulado del servidor:

- **Minecraft** pone la física, la vida, la barra de comida, el inventario y el resto de sus reglas.
- **El mod** traduce el mundo a los sentidos del protocolo de [INTERFAZ.md](INTERFAZ.md): vista, oído, olfato, gusto, tacto, dolor, temperatura, equilibrio y medio interno.
- **Las órdenes de la red** mueven un cuerpo articulado. Con él el bot gira la cabeza y mueve cada brazo por separado, con hombro, codo, muñeca y dedos. También golpea, agarra (a otro bot también, sin levantarlo), suelta, come y vocaliza, y sostiene a otro bot si se lo ponen en brazos. Anda si logra mover las piernas como hace falta.

Cada bot arranca su propio proceso de cerebro (`python -m cerebro.interfaz`) y es un individuo distinto: el mismo genoma cableado con otra semilla. Los jugadores humanos pueden entrar en el mismo mundo, darles de comer, acariciarlos, darles objetos o pegarles.

Los bots viven juntos en una casa. Un **cuidador** automático hace lo que haría quien cría a dos bebés: los lleva al patio, les enseña a poner bloques, les da de comer, los consuela, los sienta junto al fuego y los acuesta (ver [La casa y el cuidador](#la-casa-y-el-cuidador)). Con él vive la **Madre**, una persona con cuerpo que los bots ven, oyen y huelen. No tiene cerebro: sigue un guion fijo. Los lleva en brazos, les da el biberón, los mece cuando lloran, les contesta cuando vocalizan, los saca de paseo, juega con ellos y los acuesta con una nana (ver [La Madre](#la-madre)). Lo que dan los dos llega siempre por los sentidos: la caricia por la piel, la leche por el gusto, la voz por el oído, el calor de la casa por la temperatura.

```
 servidor de Minecraft (Java 25, Fabric)                      un proceso por bot (Python)
┌─────────────────────────────────────────────┐            ┌──────────────────────────────────┐
│ mod cerebro-minecraft                       │  TCP JSON  │ python -m cerebro.interfaz       │
│  jugador simulado: física, vida, comida     │ ── paso ─▶ │  cuerpo: órganos de los sentidos,│
│  sentidos: vista, oído, olfato, gusto, tacto│            │  músculos y medio interno        │
│  cuerpo articulado ◀── ángulos, boca, ojos  │ ◀─ acción ─│  red de 160.970 neuronas (2 %)   │
│  marioneta: lo que ven los jugadores        │            │  cerebros/NOMBRE/ultimo          │
└─────────────────────────────────────────────┘            └──────────────────────────────────┘
```

| Lo que ve un bot (la imagen que llega a su retina) | Lo que ven los demás (una foto del mismo bot) |
|---|---|
| ![Ana ve a Beto](../resultados/minecraft_vista_0.02.png) | ![Ana, vista por los demás](../resultados/minecraft_foto_0.02.png) |
| Ana mira a Beto, a unos 2,7 m. Es luminancia, de 70 × 53 píxeles en 210° × 160°. Abajo, a la derecha, se ve su propio antebrazo. | Una foto de Ana tomada con `/cerebro foto`. Las piezas son las de la marioneta, sin texturas. |

## Arrancar

Hace falta Python con `numpy` y `numba`, lo mismo que para la red. Todo lo demás está en `minecraft-server/`:

```powershell
cd minecraft-server
.\start.ps1                      # 3 GB por omisión; -Memoria 4G para más; -Vanilla, sin mods
```

- **Con el panel** se hace todo esto sin la consola: arrancar y parar el servidor, crear bots y elegir su cerebro, levantar a la Madre y ver en vivo cómo va cada cerebro (ver [El panel](#el-panel)).
- **Al arrancar** vuelven solos los bots de `config/cerebro.json`, cada uno con su cerebro guardado.
- **Para crear bots**, se escribe en la consola del servidor, o en el juego con una `/` delante:

  ```
  cerebro nacer Ana                 # escala 0.02 (160.970 neuronas), semilla nueva
  cerebro nacer Beto 0.02 3         # escala y semilla explícitas
  ```
- **Para elegir el cerebro de cada bot**, nuevo o ya desarrollado y guardado en una versión, ver [Elegir y montar un cerebro](#elegir-y-montar-un-cerebro). **Para que la Madre los críe**, ver [Levantar a la Madre](#levantar-a-la-madre).
- **Los cerebros** tardan unos segundos en conectarse. La primera vez tardan más, porque numba compila el código y, si el cerebro adulto de esa escala y semilla no existe, lo desarrolla (unos 40 s al 2 %).
- **Para entrar a jugar:** el servidor escucha solo en `127.0.0.1:25565`, en modo `online-mode` y con lista blanca. Hay que escribir en la consola `whitelist add TU_NOMBRE` y, para usar `/cerebro`, `op TU_NOMBRE` (ver [La consola del servidor](#la-consola-del-servidor)). Después se conecta un cliente de Minecraft Java 26.4 a `localhost`.
- **Sin monstruos.** En este mundo están desactivadas las reglas `spawn_monsters`, `spawn_phantoms`, `spawn_patrols` y `spawn_wardens` (`gamerule NOMBRE false` en la consola), para que no interrumpan el aprendizaje. Los animales siguen apareciendo.

### Montarlo desde cero

Los binarios, el mundo, los cerebros y las versiones guardadas no van a git: solo `start.ps1`, `versiones.py`, `analizar_registros.py`, `seguimiento.py`, el código del mod (`minecraft-server/mod/`) y el del panel (`minecraft-server/panel/`). En otro equipo:

1. Un Java 25 en `minecraft-server/runtime/<carpeta>/`. `start.ps1` busca `runtime\*\bin\java.exe`.
2. En `minecraft-server/` hacen falta dos archivos:
   - el `server.jar` de Minecraft 26.4, que distribuye Mojang;
   - el lanzador de servidor de Fabric para Minecraft 26.4 con el cargador 0.20.1, guardado como `fabric-server-launch.jar` (de fabricmc.net).
3. En `minecraft-server/mods/`, `fabric-api-0.169.3+26.4.jar`.
4. Compilar el mod y copiarlo:

   ```powershell
   cd minecraft-server\mod
   $env:JAVA_HOME = (Resolve-Path ..\runtime\*).Path
   .\gradlew.bat --no-daemon build
   Copy-Item build\libs\cerebro-minecraft-0.1.0.jar ..\mods\
   ```
5. Arrancar una vez. El servidor crea `eula.txt`: la persona que monta el servidor tiene que aceptar la EULA de Minecraft poniendo `eula=true`. En este equipo `server.properties` tiene `server-ip=127.0.0.1`, `online-mode=true` y `white-list=true`.
6. Para el panel, compilarlo (ver [El panel](#el-panel)).

## El panel

`minecraft-server/panel/` es un programa de escritorio escrito en Rust. Hace de consola del servidor y enseña en vivo cómo va cada cerebro. Se compila una vez, con Rust 1.95 o posterior (se instala con [rustup](https://rustup.rs)):

```powershell
cd minecraft-server\panel
cargo build --release            # unos minutos la primera vez
.\target\release\panel.exe
```

Busca solo la carpeta del servidor: la actual o una de las que contienen el ejecutable. `--servidor CARPETA` le da otra. `--arrancar` arranca el servidor nada más abrirse, como «▶ Arrancar»; si ya está en marcha, lo dice y no hace nada.

### Manejar el servidor

- **Arrancar y parar.** «Arrancar» lanza el servidor como `start.ps1`, con la memoria del campo de al lado (3G por omisión). El panel se queda con su consola:
  - abajo se leen sus mensajes, todos o filtrados por «La casa» o por «Avisos y errores»;
  - se escriben órdenes sin la barra (`cerebro lista`, `whitelist add NOMBRE`).

  «Parar» es `stop`: guarda cada cerebro y lo cierra. «Guardar cerebros» es `/cerebro guardar`. Si se cierra la ventana con el servidor en marcha, el panel pregunta y lo para antes. «Forzar el cierre» mata el proceso sin guardar los cerebros, y pide confirmación.
- **Un servidor arrancado de otra manera**, con `start.ps1` por ejemplo, sale como «En marcha fuera del panel». Se leen sus mensajes (de `logs/latest.log`) y las lecturas de sus cerebros. El panel no tiene su consola, pero le manda las órdenes por el buzón del mod (`ordenes.txt`, ver [La consola del servidor](#la-consola-del-servidor)): la consola de abajo, los bots nuevos, «Traer», «Quitar…» y las casillas de la Madre y el cuidador funcionan igual. Los botones «Parar» y «Guardar cerebros» no salen, pero se puede escribir `stop` o `cerebro guardar` en la consola. Con un mod anterior al buzón, lo que necesita mandar órdenes queda apagado.
- **Un bot nuevo.** «+ Bot nuevo…» pide su nombre de jugador y su cerebro:
  - **uno recién desarrollado**, a partir de una plantilla: uno de los cerebros adultos ya desarrollados de `resultados/estado_adulto_*`, o una escala y una semilla nuevas, que se desarrollan la primera vez;
  - **la copia del cerebro guardado de otro bot**: desde ese momento cada uno aprende por su cuenta;
  - **el cerebro de un bot de una versión guardada**, con su nombre o con otro.

  Con el servidor en marcha, el recién desarrollado nace al momento (`/cerebro nacer`). Con el servidor parado, el panel lo apunta en la configuración y el bot aparece al arrancar: `versiones.py nuevo`, `clonar` o `montar --como`. Entonces también se fijan su plasticidad, su deglución, sus hilos y si su cerebro corre en la CPU o en la GPU. Las copias, de un bot o de una versión, solo se hacen con el servidor parado.
- **Cada bot de la lista**, con el botón derecho:
  - «Ajustes…»: plasticidad, deglución, hilos y CPU o GPU, con el servidor parado (un bot sin red no los tiene);
  - «Traer» (`/cerebro traer`);
  - «Guardar lo que ve» (`/cerebro ver`);
  - «Quitar…».

  Un bot quitado conserva su cerebro y pasa a «Cerebros guardados fuera del mundo», con un botón para que vuelva.
- **La Madre y el cuidador** son dos casillas de la barra de arriba. Encender la Madre enciende también el cuidador, porque sin él no aparece. Si no hay casa, el panel lo avisa y ofrece construirla en el punto de aparición del mundo.
- **«Versiones…»** guarda la versión de ahora con una nota. También monta en el servidor los cerebros de una versión, y elige si los cerebros arrancan con el código de una versión o con el del repositorio.
- **«Tareas»** enseña lo que ha escrito cada `versiones.py` que ha lanzado el panel.

### Ver los cerebros

La vista general tiene una tarjeta por bot. Dice si está vivo y a qué velocidad vive (segundos de cerebro por segundo real), y da su edad, su temperatura, su hambre, su cansancio, su salud, su dopamina, su habénula, su compañía, su necesidad social y la línea de su dopamina de los últimos minutos. Debajo va lo último que han hecho la Madre, el cuidador y los juguetes. Un [bot sin red](#un-bot-sin-red-el-maestro), como el Maestro, sale «sin red», con el programa que lo mueve: no tiene lecturas, y su detalle dice dónde está su registro.

Al hacer clic en un bot se abre su detalle, en siete pestañas:

| Pestaña | Qué enseña |
|---|---|
| Resumen | Su cerebro (edad, neuronas, sinapsis, plasticidad y velocidad), su cuerpo, su ánimo, hacia dónde mira y cuánto abre cada ojo, y gráficas en vivo de la velocidad, la dopamina, la temperatura y la compañía. |
| Lo que ve | La imagen que llega a su retina, de 70 × 53 puntos para 210° × 160°, con una cruz donde mira cada ojo. Al pasar el ratón da el ángulo y la luminancia. |
| Red neuronal | Tres vistas:<br>- la tasa de disparo de cada uno de los 27 sistemas y, con un clic, su historia;<br>- un mapa de las regiones agrupadas por división y, con un clic en una, la tasa de cada una de sus poblaciones;<br>- las sinapsis por regla, con su peso medio. |
| Química y ánimo | El nivel de cada sustancia respecto de su tono (1 = tónico), las tasas del ánimo y su historia. |
| Cuerpo | El medio interno entero, por apartados, y la historia de lo principal. |
| Historia | Las columnas del registro del cuidador (`registros/`), de los últimos 10 minutos a todo lo registrado. |
| Sucesos | Lo que ha dicho el servidor de ese bot: lo que come, lo que le duele, lo que hace la Madre con él. |

Las gráficas en vivo guardan la última hora, desde que se abrió el panel; lo anterior está en «Historia», que sale de los registros.

### Sin frenar a los cerebros

Las lecturas no pasan por el mod ni por el servidor:

- **Por UDP.** El panel se las pide a cada cerebro por UDP, en el mismo número de puerto que el protocolo, una vez por segundo.
- **Entre dos tics.** El cerebro las prepara después de mandar la acción al mundo, con lo que ya lleva: las cuentas de espigas, la química, el medio interno y la última imagen de la retina.
- **El detalle, solo del bot que se mira.** La imagen, la tasa de cada población y las sinapsis solo se piden del bot abierto en el panel.
- **Sin el panel**, el cerebro solo mira el buzón cuatro veces por segundo.

Medido al 2 %, el buzón ocupa el 0,09 % del tiempo del cerebro si nadie mira y el 0,6 % con el detalle pedido (ver [Coste](INTERFAZ.md#coste) en INTERFAZ.md). Con `--sin-panel` un cerebro no abre el buzón. Los cerebros que se arrancaron con un código anterior al panel no lo tienen: el panel los ve «sin lecturas» hasta que se vuelve a arrancar el servidor.

## Elegir y montar un cerebro

Cada bot tiene su cerebro en `cerebros/NOMBRE/ultimo/`. Es la red entera, con sus sinapsis, su química y lo aprendido, más el estado de su cuerpo (hambre, temperatura, heridas). Al arrancar el servidor, el mod arranca el proceso del cerebro de cada bot con lo que haya en esa carpeta. Se elige así, desde [el panel](#el-panel) o desde la consola y `versiones.py`:

| Quiero | Con el panel | Sin él |
|---|---|---|
| Seguir con los cerebros de ahora | «Arrancar». | Nada: al arrancar el servidor vuelve cada bot de `config/cerebro.json` con su cerebro. |
| Un cerebro nuevo, recién nacido | «+ Bot nuevo…», «Uno nuevo, recién desarrollado». | Con el servidor en marcha, `/cerebro nacer NOMBRE [ESCALA] [SEMILLA]`. Parado, `python versiones.py nuevo NOMBRE --escala 0.02 --semilla 4`. |
| La copia del cerebro de otro bot | «+ Bot nuevo…», «La copia del cerebro guardado de otro bot», con el servidor parado. | Con el servidor parado, `python versiones.py clonar Ana Carla`. |
| Un cerebro ya desarrollado, guardado en una versión | «Versiones…», «Montar», o «+ Bot nuevo…», «Un cerebro de una versión guardada», con el servidor parado. | Con el servidor parado, `python versiones.py montar VERSION`, y después arrancarlo. |
| Sacar un bot del mundo sin perder su cerebro, y que vuelva | «Quitar…» en su menú; «Volver» en «Cerebros guardados fuera del mundo». | `/cerebro quitar NOMBRE` y `/cerebro nacer NOMBRE`. Con el servidor parado, `python versiones.py quitar NOMBRE` y `volver NOMBRE`. |

### Un cerebro nuevo

`/cerebro nacer NOMBRE [ESCALA] [SEMILLA]` pone un bot nuevo donde está quien lo pide. Su cerebro es el adulto «de fábrica» del genoma: la red se cablea sola durante 30 s simulados, madura y arranca con los reflejos de un recién nacido y sin nada aprendido.

- **La escala** es la fracción de la red de 8 millones de neuronas. Por omisión es 0.02 (160.970 neuronas), la recomendada (ver [Cuántas neuronas por bot](#cuántas-neuronas-por-bot)).
- **La semilla** es el individuo: el mismo genoma cableado con otro azar. Con la misma escala y la misma semilla sale siempre el mismo cerebro. Ana es la semilla 2 y Beto la 3; por omisión se toma 2, 3, 4… según los bots que haya.
- **La primera vez** que se pide una escala y una semilla, el cerebro se desarrolla (unos 40 s al 2 %) y se guarda en `resultados/estado_adulto_<escala>_s<semilla>/` (sin `_s1` para la semilla 1). Las siguientes veces se carga de ahí.
- **Las plantillas** no van en el repositorio (`resultados/estado_adulto_*` está en `.gitignore`): cada equipo las desarrolla la primera vez. En el de este proyecto hay, con la semilla 1, las escalas 0,01, 0,02, 0,03, 0,04, 0,05, 0,1, 0,25, 0,5, 0,75 y 1, y las semillas 2 y 3 del 2 %. Desarrollar una en la CPU con 8 hilos lleva de 22 s (3 %) a 7 min (75 %). Ocupan de 28 MB (1 %) a 2,3 GB (red completa) en disco. Las tasas de sus sistemas coinciden entre escalas dentro de lo que la red varía por sí sola.
- **Un nombre que ya tuvo cerebro no nace de nuevo:** si existe `cerebros/NOMBRE/ultimo/`, el bot vuelve con ese cerebro. Para que nazca de cero hay que apartar antes esa carpeta (renombrarla, por ejemplo) con el servidor parado.

Los demás ajustes de cada bot están en su entrada de `config/cerebro.json`: `plasticidad` (ver [Un aprendizaje más intensivo](#un-aprendizaje-más-intensivo)), `hilos`, `deglucion` (`refleja` o `voluntaria`), `dispositivo` (`cpu` o `gpu`, ver [En la GPU](#en-la-gpu)), `color`, y `programa` y `criar` (ver [Un bot sin red: el maestro](#un-bot-sin-red-el-maestro)). Se cambian con el servidor parado, porque el mod reescribe el archivo cada vez que nace o se quita un bot. En el panel, todos menos el color están en «Ajustes…», en el menú de cada bot.

Con el servidor parado, `versiones.py` también crea, copia, quita y devuelve bots. Solo toca `config/cerebro.json` y `cerebros/`, y nunca borra un cerebro:

```powershell
python versiones.py nuevo Carla --escala 0.02 --semilla 4 [--plasticidad 2] [--deglucion voluntaria] [--hilos 2] [--dispositivo gpu]
python versiones.py clonar Ana Carla   # Carla nace con una copia del último guardado de Ana
python versiones.py quitar Carla       # deja de volver al arrancar; su cerebro sigue en cerebros/Carla/
python versiones.py volver Carla       # vuelve con su cerebro y los ajustes que tenía
```

- **`nuevo`** pone el bot en la configuración. Si el nombre ya tenía un cerebro guardado, lo aparta a `cerebros/NOMBRE/anterior_FECHA/`, y el bot nace con el recién desarrollado de esa escala y semilla.
- **`clonar`** copia el cerebro guardado de un bot, que puede estar en el mundo o fuera de él, con sus ajustes.
- **Un bot que es nuevo en el mundo** aparece al arrancar en el punto de aparición. `/cerebro traer NOMBRE` lo trae, o la Madre va a por él.

### Un bot sin red: el maestro

Un bot no tiene por qué llevar una red. Dos ajustes de su entrada en `config/cerebro.json` lo permiten:

- **`programa`** es el módulo de Python que el mod arranca con `python -m` para hacer de cerebro, con las mismas opciones que `cerebro.interfaz` (por omisión, `cerebro.interfaz`). Tiene que hablar el protocolo de [INTERFAZ.md](INTERFAZ.md).
- **`criar`** en `false` lo hace un bot de visita: ni el cuidador ni la Madre se ocupan de él. No lo llevan, no lo cuentan entre los bebés y no le quitan el sonajero. Si tiene red, lo que hace se apunta igual en `registros/`, con «solo» en la columna del cuidador (ver [El seguimiento](#el-seguimiento)). Por omisión es `true`.

El bot **Maestro** usa los dos. Es el maestro del [entrenamiento por imitación](ENTRENAMIENTO.md#el-maestro-en-minecraft), un piloto automático sin red, moviendo un cuerpo del mod con los patrones de las lecciones. Sirve para ver cómo salen esos patrones en el cuerpo de verdad:

```json
{"nombre": "Maestro", "programa": "entrenamiento.minecraft", "criar": false, "puerto": 8779, "hilos": 1,
 "dispositivo": "cpu", "color": 7, "escala": 0.02, "semilla": 1, "host": "127.0.0.1", "lanzar": true,
 "deglucion": "refleja"}
```

- **Se reconoce** por la camiseta roja (color 7).
- **No aprende ni enseña a nadie aquí.** Su rutina es fija y va a ciegas: se levanta, mira alrededor, se come lo que tenga en la mano, anda unos pasos, da media vuelta, vuelve, da otra media vuelta y se sienta, en bucle. Es la parte de las lecciones que se puede hacer sin saber dónde están las cosas ([El maestro en Minecraft](ENTRENAMIENTO.md#el-maestro-en-minecraft)). El que aprende en el entrenamiento es un cerebro alumno, aparte del servidor.
- **No tiene red:** la escala y la semilla no cuentan, y no guarda nada en `cerebros/Maestro/`. El panel lo marca «sin red», no le pide lecturas y no le ofrece «Ajustes…». Su semilla no ocupa ninguna al proponer un bot nuevo, y `versiones.py guardar` lo deja fuera.
- **Su registro** está en `logs/cerebro-Maestro.log`: cada paso de su rutina, la postura que siente, los bocados, y cuánto avanza y gira según su vestíbulo.
- **Para quitarlo,** con el servidor parado se borra su entrada; en marcha, `/cerebro quitar Maestro`.
- **Para darle de comer:** `/cerebro dar Maestro manzana`. Se lo lleva a la boca en su siguiente vuelta de la rutina.

### Claudio: un alumno que vivió solo un rato

**Claudio** fue un bot con un cerebro de 0,02 que venía del [entrenamiento](ENTRENAMIENTO.md#claudio), no de una plantilla. Era un bot independiente (`"criar": false`): ni la Madre ni el cuidador se ocupaban de él. Llevaba camiseta de color 2, usaba el puerto 8773 y corría en la GPU.

```json
{"nombre": "Claudio", "escala": 0.02, "semilla": 1, "host": "127.0.0.1", "puerto": 8773, "hilos": 2, "lanzar": true,
 "deglucion": "refleja", "color": 2, "plasticidad": 2.0, "dispositivo": "gpu", "criar": false}
```

Su cerebro era el del alumno `Claudio_op`, con 741 minutos de imitación y 280 de condicionamiento operante, sin nada aprendido. El 13 de diciembre de 2026 estuvo en el mundo de las 12:54 a las 13:17:

- Se copió a `cerebros/Claudio/ultimo/` con el servidor parado.
- Con `cerebro traer` se le llevó dentro de la casa, junto al cofre.
- Se quitó con `/cerebro quitar Claudio` al abortarse el entrenamiento. Ese comando también lo borra de `config/cerebro.json`.

Su cerebro sigue guardado en `cerebros/Claudio/ultimo/`, así que el panel lo muestra entre los cerebros guardados fuera del mundo. Para volver a ponerlo, se añade de nuevo esa entrada a `config/cerebro.json` con el servidor parado.

Lo que hizo en esos minutos se puede consultar con el seguimiento (ver [El seguimiento](#el-seguimiento)):

```powershell
cd minecraft-server
python seguimiento.py --bot Claudio --dia 2026-12-13 --cronologia
```

### Un cerebro ya desarrollado: las versiones

Una **versión** guarda juntos el código del cerebro y los cerebros de los bots tal como están, para poder montarlos más tarde aunque el código haya cambiado. Es una carpeta `minecraft-server/versiones/NOMBRE/`:

| Dentro | Qué es |
|---|---|
| `codigo/cerebro/` | El paquete de Python del cerebro tal como estaba, con el genoma. |
| `mod/` | El mod con el que vivieron. |
| `cerebros/BOT/` | El cerebro entero de cada bot y el estado de su cuerpo. |
| `version.json`, `LEEME.md` | La ficha: fecha, commit, firma, edad y ajustes de cada bot. |

Se manejan con `versiones.py`, desde `minecraft-server/`:

```powershell
python versiones.py lista                            # las versiones, y si se pueden montar con el código de ahora
python versiones.py guardar NOMBRE --nota "..."      # guarda el código y los cerebros de todos los bots con red
python versiones.py montar VERSION                   # pone sus cerebros en el servidor, con sus nombres
python versiones.py montar VERSION Ana --como Carla  # una copia del cerebro de Ana, como otro bot
```

**Guardar** vale con el servidor en marcha. Copia el último guardado de cada bot, que se hace solo cada 10 minutos; para guardar lo de ese momento, antes `/cerebro guardar`. Si un cerebro se está guardando mientras lo copia, espera y lo vuelve a copiar. Con `--bots Ana Beto` se eligen los bots.

**Montar** pide el servidor parado, porque al parar cada cerebro se guarda en su carpeta y pisaría lo montado. El script lo comprueba. Con cada bot:

1. comprueba que el código con que arrancan los cerebros puede cargarlo;
2. aparta el cerebro que tuviera ese bot a `cerebros/NOMBRE/anterior_FECHA/`: no se borra nada;
3. copia el de la versión a `cerebros/NOMBRE/ultimo/`;
4. pone en su entrada de `config/cerebro.json` la escala, la semilla, la plasticidad y la deglución que tenía en la versión. Si el bot no estaba, lo añade con el primer puerto libre.

Después se arranca el servidor. Cada bot vuelve donde estaba. Uno que es nuevo en el mundo aparece en el punto de aparición: `/cerebro traer NOMBRE` lo trae, o la Madre va a por él. Dos copias de un mismo cerebro, como Ana y Carla, pueden vivir a la vez; desde ese momento cada una aprende por su cuenta.

**El código.** Un cerebro guardado solo se carga con un código que le dé la misma **firma**, una huella del genoma, la escala y la semilla que va en su `meta.txt`. Si el genoma ha cambiado desde que se guardó la versión, `montar` lo dice y no toca nada. Entonces:

```powershell
python versiones.py codigo VERSION     # los cerebros arrancan con el código de esa versión
python versiones.py codigo             # vuelven a arrancar con el del repositorio
```

`codigo` cambia `raiz` en `config/cerebro.json`, que vale para todos los bots, así que antes comprueba que todos podrán cargar su cerebro con ese código. Puede pasar que la firma sea la misma y el código haya cambiado en otra cosa, como una regla de la plasticidad. Entonces el cerebro se carga, pero vive con las reglas de ahora: `lista` lo avisa, y `codigo VERSION` lo hace vivir como entonces.

**Adaptar un cerebro a un genoma nuevo.** Algunos cambios del genoma cambian la firma sin tocar la estructura de la red: las poblaciones, con sus neuronas, y las proyecciones siguen siendo las mismas, y cambia solo cómo responden algunos núcleos (sus receptores, su tasa objetivo o su homeostasis). Así fue el cambio del sueño de diciembre de 2026. Con esos cambios, el cerebro de cada bot puede seguir con lo que ha aprendido:

```powershell
python versiones.py adaptar            # todos los bots con red
python versiones.py adaptar Ana        # solo Ana
```

Pide el servidor parado. Para cada bot, `cerebro/adaptar.py` carga su cerebro con el genoma del código con que arrancan los cerebros. Después recalibra los núcleos del interruptor sueño-vigilia como al madurar: en reposo, con la química en su nivel tónico y la homeostasis rápida solo en ellos durante 12 s. El resto de la red, el aprendizaje y el cableado se quedan quietos, y las sinapsis no cambian. Si la estructura no es la misma, lo dice y no toca nada: hace falta un cerebro nuevo. El cerebro que tenía queda en `cerebros/NOMBRE/anterior_FECHA/`. Tarda unos 4 minutos por bot del 2 %, en la CPU. Un cerebro que ya tiene la firma del código no se toca.

Las versiones, como los cerebros, no van a git: cada bot del 2 % ocupa unos 48 MB.

| Versión | Qué tiene |
|---|---|
| `2026-12-10` | Ana y Beto a los 20 días del mundo (24.150 s de cerebro), criados por la Madre y con la plasticidad al doble. Desde las 10:52 de ese día viven con el recambio de sinapsis del adulto que conserva las reforzadas. |

**Ejemplos:**

- **Volver a Ana y Beto como estaban el 10 de diciembre**, después de que hayan seguido viviendo: parar el servidor, `python versiones.py montar 2026-12-10` y arrancarlo. Los cerebros que tenían quedan en `cerebros/Ana/anterior_FECHA/` y `cerebros/Beto/anterior_FECHA/`.
- **Guardar a los bebés antes de cambiar el genoma:** con el servidor en marcha, `/cerebro guardar` y después `python versiones.py guardar antes-del-cambio --nota "lo que sea"`.
- **Seguir con los mismos bebés después de un cambio del genoma que no toca la estructura:** guardarlos como en el ejemplo anterior, parar el servidor, `python versiones.py adaptar` y arrancarlo.
- **Un bot nuevo de otra semilla:** `/cerebro nacer Carla 0.02 4`.
- **Un tercer bot con lo que ha aprendido Ana:** con el servidor parado, `python versiones.py clonar Ana Carla`, o «+ Bot nuevo…» en el panel.
- **Quitar un bot sin perder su cerebro:** `/cerebro quitar NOMBRE`. Vuelve con `/cerebro nacer NOMBRE`.

## Levantar a la Madre

La Madre aparece sola cuando se cumplen tres cosas: hay casa, el cuidador está encendido y ella también. Las tres se guardan en `config/cerebro.json`, así que al volver a arrancar el servidor vuelve sola. Los comandos se escriben en el juego con una `/` delante, o en la consola del servidor sin ella.

**Con el panel** basta con «Arrancar» y la casilla «Madre», que enciende también el cuidador. Si no hay casa, el panel ofrece construirla. Lo que hace la Madre sale en la vista general, en «La casa».

1. **Arrancar el servidor** desde `minecraft-server/`, con `.\start.ps1`.
2. **Tener los bebés.** La casa y la Madre están hechas para dos bots: los dos primeros de `config/cerebro.json`, que ahora son Ana y Beto. Un tercero compartiría el sitio del segundo en la mesa, el banco y la cama. Si no hay bots, se crean o se montan como se explica arriba.
3. **Construir la casa**, una sola vez: en el juego, de pie donde se quiera, `/cerebro casa`; desde la consola, con su esquina noroeste, `cerebro casa X Z`. Queda guardada en `casa`.
4. **Encender el cuidador:** `/cerebro cuidar on`.
5. **Encender la Madre:** viene encendida (`madre`). Si se apagó, `/cerebro madre on`.
6. **Llega a la casa** en el tic siguiente, junto a la puerta. En el registro del servidor (`logs/latest.log`) se lee «Madre: llega a casa (x …, z …)», y después cada cosa que hace: «Madre: paseo», «Madre: da el biberón a Ana (…)».
7. **Para ver qué hace:** `/cerebro madre estado` dice qué hace, a quién lleva en brazos y cuántas tomas, consuelos, caricias, paseos, juegos y nanas lleva. `/cerebro cuidar estado` dice la fase del día y lo que lleva hecho el cuidador.

**Para apagarla**, `/cerebro madre off`: se va, suelta a quien lleve en brazos y el cuidador vuelve a llevar los cuerpos de un sitio a otro. `/cerebro cuidar off` apaga a los dos. Con `/cerebro pausa` se queda quieta, como los bebés. Al parar el servidor se va, y al arrancarlo vuelve.

Lo que hace a cada hora está en [La Madre](#la-madre).

## La consola del servidor

Una orden de consola se escribe sin la barra; por ejemplo, `op NOMBRE` da a un jugador el nivel de operador, que piden `/cerebro` y `/gamemode`. Hay tres sitios donde escribirla:

- **El terminal donde corre el servidor**, si se arrancó con `start.ps1`.
- **La consola del panel**, abajo. Con el servidor que arrancó el panel («▶ Arrancar» o `panel.exe --arrancar`) va por su entrada; con uno arrancado de otra manera, por el buzón.
- **El buzón `ordenes.txt`**, en `minecraft-server/`. El mod lo crea vacío al arrancar el servidor, lo mira dos veces por segundo y lo borra al pararlo. Cada línea que se le añade se ejecuta como si se escribiera en la consola. La orden y su respuesta quedan en `logs/latest.log` («Orden del buzón (ordenes.txt): …»). Desde PowerShell:

  ```powershell
  Add-Content minecraft-server\ordenes.txt "cerebro lista"
  ```

  Lo que se escriba con el servidor parado no se ejecuta. Quien pueda escribir en la carpeta del servidor puede mandarle órdenes de consola, como ya podía cambiar `ops.json` o los mods.

## Comandos

Piden nivel de operador.

| Comando | Qué hace |
|---|---|
| `/cerebro nacer NOMBRE [ESCALA] [SEMILLA]` | Un bot nuevo donde está quien lo pide. Escala por omisión 0.02. Semilla por omisión: 2, 3, 4… según el número de bots. Se le da el primer puerto libre desde el 8771. Si ya hubo un bot con ese nombre, vuelve con su cerebro guardado. |
| `/cerebro quitar NOMBRE` | Lo saca del mundo y de la configuración. Su cerebro queda guardado en `cerebros/NOMBRE/`. |
| `/cerebro lista` · `/cerebro estado NOMBRE` | Dónde está, cómo va su cerebro (ms por paso) y cómo está su cuerpo: hambre, cansancio, malestar, temperatura y cierre de las manos. Dice también a quién sostiene. |
| `/cerebro guardar` | Guarda ya lo aprendido por todos. |
| `/cerebro pausa` | Detiene o reanuda los cerebros. El mundo sigue y los cuerpos se quedan en su última postura. |
| `/cerebro traer NOMBRE` | Lo lleva junto a quien lo pide, mirando hacia donde mira. Desde la consola: `execute positioned X Y Z rotated R 0 run cerebro traer NOMBRE`. |
| `/cerebro alimentar NOMBRE COMIDA [N]` | Le acerca la comida a los labios durante 2 s, como un jugador con clic derecho. Entra si abre la boca. |
| `/cerebro sostener NOMBRE OTRO` | Le pone OTRO en la mano derecha, como cuando se pone a un bebé en brazos. Lo sostiene mientras no abra esa mano. |
| `/cerebro ver NOMBRE` | Guarda en `logs/vista-NOMBRE.png` la última imagen de su retina. |
| `/cerebro foto NOMBRE` | Guarda en `logs/foto-NOMBRE.png` una foto suya desde unos 2,5 m: de frente o, si hay una pared, desde el primer lado libre. |
| `/cerebro sentidos NOMBRE` | Guarda en `logs/sentidos-NOMBRE.json` la última observación que se mandó a su cerebro. |
| `/cerebro sentar NOMBRE` | Lo sienta en el asiento más cercano, a menos de 0,9 m (un escalón, una losa o una cama), o en el suelo si no hay ninguno (ver [Sentarse y tumbarse](#sentarse-y-tumbarse)). |
| `/cerebro acostar NOMBRE` | Lo tumba boca arriba en la cama más cercana, a menos de dos bloques. |
| `/cerebro levantar NOMBRE` | Lo pone de pie delante del asiento o junto a la cama, donde quepa. |
| `/cerebro dar NOMBRE OBJETO [N]` | Le pone un objeto en una mano libre, la derecha si se puede. |
| `/cerebro juntar` | Trae a todos los bots junto a quien lo pide, uno al lado del otro. |
| `/cerebro casa [X Z [SUELO]]` | Construye la casa de los bots donde está quien lo pide, o con su esquina noroeste en X Z. Si ya hay una casa, la rehace en su sitio y a su altura. |
| `/cerebro cuidar on \| off \| estado` | Enciende o apaga el cuidador. `estado` dice en qué fase está y cuenta, por bot, las lecciones, los bloques puestos, los premios, los consuelos y las comidas. |
| `/cerebro madre on \| off \| estado` | Enciende o apaga la Madre (necesita la casa y el cuidador encendido). `estado` dice qué hace, a quién lleva en brazos y cuántas tomas, consuelos, respuestas, caricias, paseos, juegos y nanas lleva. |

## El reloj: cámara lenta exacta

Cada tic de Minecraft (50 ms) es un paso del cerebro de 50 ms. El mod lo configura con `dt_ms` = 50 y `detalle: 'minimo'`. Al final de cada tic del servidor, en este orden:

1. **Recibir.** Cada bot recoge la acción que su cerebro calculó durante el tic anterior. Si aún no está, el servidor la espera.
2. **Vivir.** Mantenimiento: reaparecer, cargar el terreno y conectar el cerebro. Después, el cuerpo: postura, marcha y cabeza; las manos (golpear, usar, agarrar, soltar); la boca; la voz.
3. **Sostener.** Los bots sostenidos se colocan en la mano que los sostiene.
4. **Dibujar.** Se actualizan las marionetas.
5. **Enviar.** Cada bot arma lo que siente (la observación) y se la manda a su cerebro, que la calcula mientras el mundo hace el tic siguiente.

**Latencia.** Lo que el bot siente en un tic se convierte en movimiento dos tics después, unos 100 ms.

**El mundo espera al cerebro más lento.** Si un paso tarda 80 ms, el mundo va a 50/80 de su velocidad, pero la física y el reloj del cerebro siguen siendo los mismos. Por eso el servidor avisa a veces con «Can't keep up!»: en este modo es normal.

**Lo lento va comprimido 18 veces:** el hambre, la digestión, la temperatura, la curación y el sueño. Así un día de Minecraft es un día del cuerpo. Para eso el mod pone el reloj del mundo a un cuarto de su velocidad (`compresion` / 72), y el día dura 80 minutos en vez de 20: con el día normal, una noche eran 7 minutos de red, poco tiempo para dormir. La interfaz usa 60 por omisión.

**Dormir.** Cada cerebro se duerme solo, cuando su presión de sueño, que sube mientras está despierto, puede con el interruptor sueño-vigilia del hipotálamo y del tronco. Entonces cierra los ojos y se queda casi quieto (ver [Sueño y vigilia](ARQUITECTURA.md#sueño-y-vigilia)). En un día simulado con esta compresión, los cerebros que tenían Ana y Beto hasta el 13 de diciembre, adaptados al genoma del sueño, durmieron casi toda la noche en la cama (el 95 y el 99 % del tiempo) y buena parte del día, en siestas, como un recién nacido. Ese día los dos estrenaron cerebro: el recién desarrollado de su semilla con el genoma del sueño (el anterior de cada uno queda en `cerebros/NOMBRE/anterior_20261213-033253/`). Tumbados y a oscuras, con mucha presión de sueño, se duermen con los ojos cerrados y casi quietos. Su día entero no está medido, y de los cuatro cerebros nuevos del 2 % que se midieron, dos durmieron mal de noche ([Sueño y vigilia](ARQUITECTURA.md#sueño-y-vigilia)). La Madre no lo nota: los acuesta de noche y, de día, a la siesta cuando el cuerpo está cansado. Si el cerebro tiene sueño antes, se duerme donde esté.

## El cuerpo

El jugador de Minecraft que lleva la física es invisible. El cuerpo con el que se mueve es una cadena cinemática de 1,8 m (`Cinematica.java`) con los 20 segmentos del genoma: 10 por lado, todos de flexión-extensión. Cada articulación toma el ángulo que calcula el esqueleto del cuerpo a partir de sus dos músculos. Ese ángulo va de −1 (extensión) a +1 (flexión), y 0 es la postura neutra de un cuerpo relajado.

| Articulación | −1 | 0 | +1 |
|---|---:|---:|---:|
| Tobillo | −40° | 0° | 25° |
| Rodilla | 0° | 40° | 140° |
| Cadera | −20° | 30° | 120° |
| Tronco (la media de sus dos lados) | −25° | 0° | 80° |
| Hombro | −50° | 20° | 170° |
| Codo | 0° | 60° | 145° |
| Muñeca | −60° | 0° | 70° |
| Dedos de la mano: el cierre, de 0 (abierta) a 1 (puño) | 0° | 45° | 90° |

- **Brazos.** Cada brazo es independiente, con su hombro, su codo y su muñeca. Si la mano fuera a meterse en un bloque sólido, el brazo se queda donde estaba. Esas articulaciones le devuelven a la propiocepción su ángulo y la **carga** del choque: cuánto empuja, 3·(a dónde irían sus músculos si nadie los frenara − donde está), entre −1 y 1.
- **Cabeza.** La gira el cuello hasta ±70°, la inclina ±50° y la ladea ±35°, según la acción `cabeza` de la red. El tronco la lleva consigo cuando se flexiona. El segmento `cuello` del esqueleto y los dedos del pie no mueven nada en Minecraft.
- **La marcha.** No hay una orden de «andar». El pie que apoya (el más bajo) no resbala, así que cuando la pierna lo barre hacia atrás el cuerpo avanza esa distancia. Ese avance se le da al jugador de Minecraft como si se pulsara la tecla de andar: a 4,3 m/s pulsada del todo, y corriendo por encima de 4,6 m/s.
  - **Girar:** si un pie empuja más que el otro, el cuerpo gira, hasta 8° por tic.
  - **Saltar:** las dos piernas se extienden a la vez y deprisa, más de 0,7 m/s.
  - **Agacharse:** la cadera baja de 72 cm.
  - **Nadar:** en el agua, mover brazos y piernas impulsa, y con la cabeza hacia arriba sube.
  - La red no trae generador de la marcha (no está en el genoma), así que andar tendría que aprenderlo.

### Las manos

Las dos funcionan igual y por separado. Lo que hace cada mano depende de dónde están las puntas de los dedos y de cómo se mueve la mano. La velocidad que cuenta es la de la mano respecto del propio cuerpo: caer, girar entero o que te lleven en brazos no es un golpe.

| Gesto | Qué pasa en Minecraft |
|---|---|
| La punta de los dedos toca un bloque o una entidad | Tacto en la mano: más fuerte cuanto más rápido y más duro es. Lleva la temperatura del bloque si quema o hiela. |
| Golpe a más de 2,5 m/s contra un bloque | Lo va rompiendo con la herramienta de esa mano, con las grietas visibles. Cada golpe cuenta como unos cinco tics de picar, más si es más rápido. Si pasan 3 s sin otro golpe, el progreso se pierde. |
| Golpe a más de 2,5 m/s contra una entidad | Un ataque de Minecraft con lo que lleve esa mano, respetando la recarga del ataque. |
| Empujar despacio (< 0,8 m/s) con la mano abierta durante 0,5 s | Usa el bloque (puerta, palanca, botón…) o pone el bloque que lleva en esa mano. |
| Cerrar la mano (los dedos pasan de 0,6) junto a un objeto suelto | Lo coge, si está a menos de 35 cm de la palma. Queda en la mano, no en el inventario. |
| Cerrar la mano con los dedos o la palma dentro de un cofre o un barril | Saca una pieza de la primera comida que haya, con el ruido de abrir un cofre, y la deja en la mano. Es lo que haría una mano metida en un cofre abierto: el mod no abre su ventana, porque un bot no tiene pantalla. Lo que no es comida no sale. El registro del servidor apunta «NOMBRE saca del cofre …». |
| Cerrar la mano sobre otro bot | Lo agarra, pero no lo levanta: un bebé no puede con otro. Los dos lo notan como un tacto (ver [Tocarse](#tocarse)). |
| Abrir la mano (cierre < 0,25) | Suelta lo que lleva, con la velocidad de la mano: puede lanzarlo. |

Minecraft solo ataca y pica con la mano principal. Mientras actúa la izquierda, el mod intercambia las manos para que cuente su herramienta.

### La boca, la comida y la voz

- **Lo que llega a los labios** puede venir de cuatro sitios:
  - comida en una mano, con la palma a menos de 20 cm de la boca;
  - la que ofrece un jugador con clic derecho, durante 2 s y mientras siga a menos de 4 m;
  - la de `/cerebro alimentar`;
  - comida suelta en el suelo, a menos de 25 cm de la boca.
- **Entrar.** El cuerpo decide si entra, como en la interfaz: hace falta abrir la mandíbula o sacar la lengua. Entonces se quita un bocado de donde estaba; si lo ofrece un jugador en modo creativo, su pila no se gasta.
- **En la boca** se saborea y se huele. Suena a comer y el rótulo dice «comiendo …».
- **Tragar es comer en Minecraft.** El bocado da sus puntos de comida, su saturación y sus efectos: la manzana dorada regenera, la carne podrida da hambre, el pez globo envenena. El cuenco o la botella vuelve a una mano libre o al suelo.
  - Por omisión la deglución es refleja: se traga lo que entra.
  - Con `"deglucion": "voluntaria"` en la configuración del bot, traga la red. Su generador de la deglución solo dispara con lo apetecible: dulce, salado y umami.
- **El cuerpo recibe** del bocado los nutrientes (1,2 h de metabolismo basal por punto de comida de Minecraft), el agua, la sal, las toxinas, los gérmenes y su temperatura (tabla de los sentidos, más abajo).
- **Voz.** Cuando la laringe pasa de 0,1, suena en la boca una nota de flauta cada 250 ms; su volumen y su tono siguen a la laringe. La oyen los jugadores y los demás bots. El bot no recibe su propia voz como sonido externo: la oye por la laringe, dentro del cuerpo.
- **Ojos.** Con los dos párpados por debajo de 0,35 la marioneta cierra los ojos. La luz que llega a la retina la atenúan el párpado y la pupila en el cuerpo.

### Sentarse y tumbarse

Un recién nacido no se sienta solo: lo sientan o lo acuestan el cuidador o los comandos `sentar`, `acostar` y `levantar`. Lo que hace cada sitio:

| Sitio | Postura | Respaldo | Presión en las nalgas y los muslos |
|---|---|---|---|
| Un escalón con la parte baja hacia él (una silla, un banco) | Sentado en el peldaño | Sí, la parte alta | 0,72 y 0,45 en madera, 0,8 y 0,5 en piedra |
| Una losa baja (un taburete) | Sentado | No | Igual que el escalón |
| El borde de una cama | Sentado, con las piernas sobre el colchón | No | 0,33 y 0,21 (lana) |
| El suelo, si no hay asiento | Sentado, con las piernas estiradas | No | La del bloque: 0,59 y 0,37 en hierba, 0,8 y 0,5 en piedra |
| Una cama | Tumbado boca arriba, con almohada y manta | — | 0,25 en la espalda, las nalgas y las piernas; 0,21 en la nuca y 0,12 en los brazos |

Las presiones las pone el cuerpo con su peso (`apoyo` en [INTERFAZ.md](INTERFAZ.md)): el mod solo dice qué parte apoya y la blandura del material (lana 0,9, musgo 0,6, hierba 0,4, arena 0,35, tierra 0,3, madera 0,15, piedra 0).

- **El asiento sostiene el cuerpo.** Pone las caderas a 90° (en el suelo, también las rodillas estiradas). Con las piernas relajadas no hay carga; si el cerebro empuja contra el asiento, la nota. Los brazos y la cabeza siguen libres. Para levantarse solo cuenta lo que quieren sus piernas, no el ángulo en el que las tiene el asiento: antes contaba ese, y ningún bot con cerebro podía levantarse por su cuenta. Si el asiento desaparece, se levanta.
- **La postura le llega al medio interno** (`postura` en [INTERFAZ.md](INTERFAZ.md)). De pie se cansan las piernas y la espalda. Sentado se recuperan las piernas, y la espalda solo si hay respaldo; sin respaldo la espalda se sigue cansando un poco. Tumbado se recupera todo, y más deprisa. Por encima de 0,35 (en una escala de 0 a 1), ese cansancio duele de forma sorda en los pies, las piernas o el tronco.
- **El tacto del asiento.** El asiento, el respaldo y los pies, si llegan al suelo. Tumbado: el colchón, la almohada y la manta, que se calientan hacia 33 °C en un minuto. Cada apoyo lleva la temperatura y la efusividad de su material, a un tercio por debajo de la ropa (ver [Tocar el mundo](#tocar-el-mundo)).
- **Un asiento duro acaba molestando.** Una presión sostenida por encima de 0,4 acumula, en unas horas del cuerpo, una molestia que duele de forma sorda. La lana no llega a ese umbral. Tumbado, el mod lleva al cuerpo el material de lo que tiene debajo: hoy los bots solo se tumban en la cama, pero en el suelo cargarían 0,6 en la espalda y las piernas.
- **Quieto si está relajado.** Los músculos solo mueven el cuerpo con la fuerza de las unidades motoras que reclutan, y cada segmento tiene peso: dormido en la cama el cuerpo se queda quieto, y despierto se mueve a ratos ([INTERFAZ.md](INTERFAZ.md), «Reclutamiento» y «Esqueleto con peso»). De pie, con los brazos relajados, cuelgan.

Así, para el cuerpo, tumbarse en la cama descansa más que sentarse; un banco con respaldo, más que un taburete; y cualquier asiento, más que el suelo.

## Los sentidos

Cada tic el mod arma una observación del protocolo de [INTERFAZ.md](INTERFAZ.md). `/cerebro sentidos NOMBRE` la guarda para verla.

| Sentido | De dónde sale en Minecraft |
|---|---|
| **Vista** (cada 2 tics, 10 imágenes por segundo) | Un trazado de rayos desde los ojos: 210° × 160° a 3° por píxel (70 × 53), equiangular y fijo a la cabeza. Los ojos de la red lo recorren: el cuerpo recorta lo que ve cada ojo (`mirada: 'recorte'`).<br>La luminancia sale del color de mapa de cada bloque, de la luz que le llega (cielo según la hora y antorchas) y de la orientación de la cara, con el sombreado de Minecraft. Se ven también la niebla de la distancia, el agua y el cielo con el sol y la luna.<br>Las entidades son cajas. Los bots son las piezas de sus marionetas, incluido el propio cuerpo sin la cabeza, así que el bot se ve las manos y lo que lleva.<br>Alcance de 48 bloques. La ceguera y la oscuridad de Minecraft la apagan. Cuesta de 4 a 8 ms por imagen. |
| **Oído** | Cada sonido que el servidor manda a los clientes se captura donde se emite: pasos, golpes, animales, bloques que se rompen, puertas, explosiones, la voz de los bots. Cada bot a menos de 64 bloques lo recibe como una fuente puntual con su azimut y su distancia.<br>Minecraft no transmite audio, solo el nombre del sonido, su volumen y su tono. El espectro en las 12 bandas de la cóclea se deriva del nombre, según el tipo de sonido (ruido, voz, tono puro, estruendo, agua), de forma que cada sonido suene siempre igual. La lluvia suena sobre la cabeza. La atenuación con la distancia y la sombra de la cabeza las pone el cuerpo. |
| **Olfato** (cada 4 tics) | La nariz está 4 cm por encima de la boca. Huele:<br>- los animales (vaca, cerdo, oveja, gallina…);<br>- las personas: jugadores, aldeanos y los demás bots;<br>- los zombis («podrido») y otras criaturas;<br>- la comida y las flores, sueltas o en las manos;<br>- los bloques a menos de 3 bloques: flores, humo, azufre, hongos, heno, hojas, tierra, madera…;<br>- la lluvia.<br>Concentración de cada fuente: intensidad · e^(−d/3 m), hasta 1. Cada bloque aporta poco (0,03 a su lado), para que un bosque entero huela a hojas sin saturar. Las dos fosas reciben lo mismo. |
| **Gusto** | El alimento que llega a los labios, con su perfil de la tabla `Tablas.java`. Ejemplos en la tabla siguiente. |
| **Tacto** | Los pies en el suelo, con la temperatura del bloque que pisan. Las yemas contra un bloque o una entidad. La palma con lo que lleva o con el bot que sostiene. El tronco, si otro lo sostiene. El asiento, el respaldo o la cama (ver [Sentarse y tumbarse](#sentarse-y-tumbarse)). Lo que toca lleva la temperatura y la efusividad de su material ([Tocar el mundo](#tocar-el-mundo)). El otro bot: sus dedos, su cuerpo y sus caricias ([Tocarse](#tocarse)). Las caricias de un jugador: clic derecho con la mano vacía, que se siente donde hizo clic, según la altura y el lado. En el agua, todo el cuerpo. |
| **Dolor** | El daño de Minecraft, en la parte del cuerpo que corresponde a su causa (tabla siguiente). La intensidad es daño/4, entre 0,3 y 1,5, y se apaga en 300 ms. Además, una herida en el medio interno (`herir`) que duele de forma sorda mientras cura. La curación tiene una constante de 48 h del cuerpo, unos 160 minutos simulados con la compresión de 18. Los golpes sangran. El golpe de un zombi infecta. |
| **Temperatura** | El aire, según el bioma: su temperatura base *t* da 2 + 22,5·*t* °C hasta *t* = 0,8 y 20 + 15·(*t* − 0,8) por encima. Resta 5 °C de noche y 3 °C con lluvia, y es −10 °C helándose en nieve polvo. Encima, el sitio: bajo techo y entre paredes el aire se templa, a cielo abierto el sol calienta y la noche enfría, y el fuego calienta lo que tiene cerca ([El aire: dentro y fuera](#el-aire-dentro-y-fuera)). La piel: 60 °C en lava, 50 °C ardiendo, 0 °C congelándose y la del agua (el aire menos 6, al menos 4 °C) nadando. Al tacto: fuego y lava a 60 °C, magma y hogueras a 50 °C, hielo y nieve a −2 °C; el agua, el aire menos 6 °C (al menos 4 °C). |
| **Equilibrio** | La velocidad angular de la cabeza, del giro de sus ejes de un tic al siguiente, y la fuerza específica, de su aceleración. La gravedad de Minecraft es de 32 m/s²: sus aceleraciones se escalan por 9,81/32 para que una caída libre se sienta como tal. |
| **Propiocepción** | La lleva el esqueleto del cuerpo. El mod solo añade las articulaciones que el mundo frena, con su carga. |
| **Aire** | Falta con los ojos bajo el agua o la lava. Entonces sube el CO₂ y baja el oxígeno, y la red lo siente. El aire que corre a cielo abierto, la lluvia, la ropa mojada y el agua se llevan el calor de la piel; la manta y el contacto con otro cuerpo lo guardan. |
| **Medio interno** | Minecraft manda en la salud (la vida) y en las reservas de energía (la barra de comida, de 0 a 480 h de metabolismo basal). El hambre que siente la red sale de esas reservas, del estómago vacío y de la glucosa, que el cuerpo calcula con lo que se tragó. El efecto de náusea de Minecraft da náusea, y el veneno, un envenenamiento. |

| Comida (ejemplos) | Sabores | Además |
|---|---|---|
| Manzana | dulce 0,6, ácido 0,3 | |
| Miel | dulce 1,0 | |
| Filete | umami 0,95, salado 0,4 | 45 °C |
| Pan | dulce 0,25, salado 0,35, umami 0,15 | |
| Pollo crudo | umami 0,3 | gérmenes 0,25 |
| Carne podrida | amargo 0,7, ácido 0,5 | toxinas 0,25, gérmenes 0,3 |
| Ojo de araña | amargo 0,9, ácido 0,3 | toxinas 0,4 |
| Pez globo | amargo 0,7, umami 0,3 | toxinas 0,6 |
| Patata venenosa | amargo 0,85 | toxinas 0,35 |

Hay 42 comidas en la tabla; las que no están saben un poco dulces, saladas y umami.

| Daño de Minecraft | Dónde duele |
|---|---|
| Caída; suelo que quema o una hoguera | Pies y piernas |
| Lava o explosión | Todo el cuerpo y la cara |
| Arder | Tronco, brazos y cara |
| Congelarse | Manos, pies y cara |
| Cactus o arbusto de bayas | La mano que lo toca o, si no, las piernas |
| Un golpe (mob, jugador, flecha…) | La parte del cuerpo que mira al agresor, por altura y lado |
| Ahogarse o morir de hambre | No duele la piel: lo notan el aire que falta y el hambre |

Un bot no se asfixia dentro de un bloque. Andando no puede meterse en una pared, igual que un jugador: si sus ojos quedan dentro de un bloque, es porque el mod ha movido su cuerpo. Pasaba al llevarlos en brazos a casa o de paseo, al rozar la puerta o una pared, y en cada arranque nocturno del servidor, hasta que el cuidador los acuesta. Les dolía en la cara y les faltaba el aire unos segundos, sin que hubieran hecho nada. Ahora ese daño se anula y no les quita el aire. Por lo mismo, la hoguera no los quema mientras otro los sostiene (en brazos de la Madre, sentados en el banco o tumbados). Al llevarlos al banco, que está al lado de la hoguera, o al recogerlos de él, sus cuerpos entraban en el hueco del bloque, aunque las llamas, mucho más pequeñas que el bloque, les quedaran lejos. Les dolían los pies y las piernas varias veces cada tarde. Si se meten en ella solos, sí se queman.

Con tantas neuronas de dolor, la media de todo el cuerpo que la acción devuelve (`sentidos.dolor`) da solo de 0,02 a 0,05 para un golpe en una sola parte. Por eso el rótulo dice «¡le duele!» desde 0,02.

### Tocar el mundo

Cada bloque que toca la piel es de un material, según su tipo o, si no, según su sonido en Minecraft (`Tablas.java`). El material dice tres cosas:

- **La blandura** (de 0, duro, a 1, mullido): un apoyo blando reparte el peso y carga menos.
- **La efusividad térmica**: cuánto calor saca de la piel al tocarlo. Con ella el cuerpo calcula la temperatura de contacto entre la piel y el objeto ([INTERFAZ.md](INTERFAZ.md)). Por eso, a la misma temperatura, la piedra se nota fría y la lana no.
- **Su temperatura propia**, si la tiene: el fuego, las brasas, la nieve, el hielo. Si no, la del aire.

| Material | Blandura | Efusividad (W·s^½/m²·K) | Temperatura propia |
|---|---:|---:|---|
| Lana (lana, alfombras, camas) | 0,9 | 60 | — |
| Musgo | 0,6 | 200 | — |
| Hierba y hojas | 0,4 | 500 | — |
| Madera | 0,15 | 400 | — |
| Tierra | 0,3 | 800 | — |
| Arena | 0,35 | 600 | — |
| Nieve | 0,5 | 300 | −2 °C |
| Hielo | 0 | 2000 | −2 °C |
| Vidrio | 0 | 1400 | — |
| Piedra | 0 | 2000 | — |
| Metal | 0 | 14000 | — |
| Agua | 1 | 1600 | el aire menos 6 °C |
| Fuego y lava | 0 | 2000 | 60 °C |
| Brasas (magma, hoguera encendida) | 0 | 2000 | 50 °C |
Las efusividades son las de tablas de propiedades térmicas, redondeadas (la piel, unos 1100). Por debajo de la ropa cuenta un tercio de la efusividad. Los pies van calzados: solo notan lo que quema o hiela.

**Piel con piel** (la mano del cuidador o de un jugador, el otro bot) no lleva temperatura propia: la piel bajo el contacto se queda a la suya. Una mano a 32–33 °C sobre una piel más caliente la enfriaría un poco. El genoma no tiene alliestesia (que un poco de fresco agrade cuando el cuerpo está caliente), así que ese fresco le llegaba al parabraquial como frío, y de ahí a la habénula: una caricia lenta subía la habénula en vez de bajarla. El abrigo de otro cuerpo entra por el aire (ver más abajo).

### Tocarse

Para tocarse, el cuerpo de cada bot es un conjunto de 14 cápsulas (`Capsulas.java`): el tronco, la cabeza y, de cada lado, el brazo, el antebrazo, la mano, el muslo, la pierna y el pie. Sus radios van de 15 cm en el tronco a 4 cm en la mano. Cada tic, para cada par de bots a menos de 3 m:

- **Los dedos de uno sobre la piel del otro.** Cuentan cuando la punta de los dedos queda a menos de 2 cm de una cápsula del otro. Los dos lo notan: el que toca, en la yema; el tocado, en la parte y el punto de su piel donde cae, en las coordenadas del mapa de la piel de [INTERFAZ.md](INTERFAZ.md). Es piel con piel, sin temperatura propia. Lleva la velocidad con que los dedos se deslizan sobre la piel (`deslizamiento`, en cm/s). Una caricia lenta, de unos 3 cm/s, es la que más excita las fibras C táctiles del tocado; deprisa o quieto las excita mucho menos (ver [INTERFAZ.md](INTERFAZ.md)).
- **El manotazo.** Si los dedos entran en la piel del otro a más de 2,5 m/s, y es su brazo el que los lleva así de deprisa, es un golpe: un toque fuerte y breve, con la animación de golpear. Cuenta lo que su brazo mueve la mano respecto del hombro en los últimos 200 ms, como en el sonajero, y solo si en ese tiempo el brazo ha sido suyo. Con la velocidad de un tic, el temblor del cuerpo del 2 % daba manotazos de 3,5 a 5 m/s casi cada vez que se acariciaban cara a cara, cuando sus manos medidas en 200 ms iban de media a unos 0,7 m/s. No cuenta lo que se mueve el cuerpo entero: en brazos de la Madre, o cuando lo bota, lo lleva, lo trae o lo gira, su mano puede ir muy deprisa sin que él haya pegado a nadie. Tampoco cuenta lo que hace la mano del cuidador cuando le lleva el brazo a acariciar al otro, ni el tic en que se lo suelta, en el que el brazo vuelve de golpe adonde lo tiene su cerebro. Después de un salto (traerlo, sentarlo o dejarlo en su sitio) el tacto pasa dos tics sin velocidades: si el salto llega a mitad de tic, las cápsulas de ese tic aún llevan la postura de antes en el sitio nuevo. Si las dos velocidades pasan de 4 m/s, además, duele al otro (de 0,05 a 0,5). No quita vida en Minecraft. El registro del servidor apunta cada manotazo con las dos velocidades: la de los dedos contra la piel y la de su brazo.
- **Cuerpo con cuerpo**, sin las manos: hombro con hombro en el banco, acurrucados en la cama. Los dos notan la presión donde se tocan. Cada contacto, hasta seis, abriga (ver más abajo).

Los dedos de un bot tocan al otro por estas cápsulas, no como a una entidad de Minecraft: un golpe de la mano contra otro bot no es un ataque del juego. Las velocidades salen de cuánto se mueve cada cápsula de un tic al siguiente. El tic en que el cuidador lleva al bot a otro sitio no cuenta: ese salto no es una velocidad de la piel. Por la misma razón el cuidador gira al bot despacio cuando lo sujeta.

### El aire: dentro y fuera

Cada segundo el mod mira desde la cabeza del bot si se ve el cielo y busca, a la altura del pecho, una pared en cada una de ocho direcciones, hasta 6 m. De ahí sale el **encierro**: bajo techo, de 0,4 (sin paredes) a 1 (paredes en las ocho direcciones); a cielo abierto, de 0 a 0,15.

- **La temperatura del aire** es la exterior (la del bioma, ver la tabla de los sentidos), más 5 °C × encierro, más el calor de las fuentes cercanas. A cielo abierto, además, +3 °C de día sin lluvia (el sol) y −2 °C de noche (el cielo despejado enfría).
- **Las fuentes de calor** a menos de 6 bloques: fuego 5 °C, lava 8, hoguera encendida 5, horno encendido 3, magma 2, antorchas y faroles 0,8, velas 0,3. Cada una aporta *q*/(1 + (*d*/1,5 m)²), por (0,4 + 0,6 × encierro): el fuego calienta más una habitación cerrada que un campo. En total, como mucho 15 °C.
- **Lo que se lleva el calor de la piel** (`viento`; 1 es aire quieto): 1 + 0,3 × (1 − encierro), +0,4 con lluvia y, todo ello, ×(1 + 0,5 × mojado). En el agua, +2. La manta lo multiplica por 0,85, y otro cuerpo pegado por 1 − 0,1 × contactos (como mucho, por 0,8).
- **Mojarse.** Bajo la lluvia la ropa se moja en unos 30 s; se seca en 2 minutos, o en 1 bajo techo o junto al fuego. En el agua, mojado del todo.
- **La cama** se calienta hacia 33 °C en un minuto con el cuerpo encima.

El balance de calor del cuerpo ya supone ropa ligera (en reposo y con aire quieto, el equilibrio está hacia 22 °C), la que lleva el jugador. Por eso el mod no manda abrigo de más (`ropa`). En la casa del bosque, el aire resulta de unos 21 °C fuera de día y de 10,75 °C fuera de noche. Dentro, de noche, hay 18,3 °C, y en el banco junto a la hoguera, unos 20 °C.

### La vida y la muerte

La vida es la de Minecraft. Cuando llega a cero el bot muere como un jugador: suelta lo que lleva, según las reglas del mundo, y su marioneta desaparece. A los 3 s reaparece en el punto de aparición o en su cama. Su cerebro recibe `reanimar`: el medio interno vuelve al estado inicial y lo aprendido se conserva.

## Lo que ven los jugadores

El jugador de Minecraft del bot lleva un efecto de invisibilidad permanente y sin partículas. Lo que se ve es una **marioneta** de 19 bloques escalados (entidades de visualización), que sigue cada tic a la cinemática:

- **Las piezas:** pelvis, tronco, cabeza con pelo, dos ojos y una boca que se abre, y en cada lado muslo, pierna, pie, brazo, antebrazo y mano.
- **Los colores:** la piel es terracota blanca, la camiseta de hormigón con un color por bot (ocho colores), el pantalón azul, los zapatos marrones y el pelo de lana.
- **Las manos** muestran lo que llevan.
- **El rótulo** sobre la cabeza da:
  - el nombre;
  - la vida, el hambre y el cansancio del cuerpo;
  - «¡le duele!», «comiendo …» o «(vocaliza)»;
  - el estado del cerebro, si no está conectado.

**Seis parches (mixins)** adaptan Minecraft a un jugador que no tiene cliente:

| Parche | Para qué |
|---|---|
| `JugadorMixin` | El servidor calcula el movimiento del bot, como el de una criatura, en vez de esperar posiciones de un cliente. |
| `OyenteJuegoMixin` | Que no lo expulse por «volar» y que no lo devuelva a la última posición de un cliente que no existe. |
| `NivelServidorMixin` | Capturar cada sonido y cada bloque que se rompe, para el oído. |
| `ObjetoSueltoMixin` | Los objetos no saltan a su inventario al rozarlos: tiene que cogerlos con la mano. |
| `EntidadVivaMixin` | Las criaturas lo ven aunque sea invisible. No se manda a los clientes el equipo del jugador invisible, porque ya lo muestra la marioneta. Un bot en brazos ni empuja ni es empujado. |
| `EntidadServidorMixin` | Lo mismo con el equipo cuando un cliente empieza a ver al bot. |

Un jugador interactúa con un bot haciendo clic derecho sobre él:

- con comida, se la acerca a los labios;
- con la mano vacía, lo acaricia;
- con otro objeto, se lo da a una mano libre.

Pegarle le duele en la parte que mira al jugador.

## Sostener a otro bot

Un bot sostiene a otro solo cuando se lo ponen en la mano con `/cerebro sostener`. Por su cuenta no lo levanta: si cierra la mano sobre el otro, lo agarra y los dos lo notan como un tacto. Antes, cerrar la mano cerca del otro lo cogía en brazos. Con los dos bots juntos se cogían a cada momento, y el cuerpo cogido saltaba a la palma del otro: esos saltos llegaban a la piel como golpes. Mientras lo sostiene:

- el pecho del sostenido sigue a esa palma en cada tic, sin gravedad ni daño por caída;
- sus piernas no lo mueven;
- siente presión en el tronco, y el que sostiene, en la palma;
- ninguno de los dos empuja al otro, y la mano que sostiene no golpea al sostenido.

Lo suelta cuando abre esa mano (cierre < 0,3), cuando muere cualquiera de los dos, cuando se separan de golpe más de 3 m o cuando cambian de dimensión. En la mano de un recién nacido el cierre oscila alrededor de 0,5, así que soltarlo es casualidad: se observó a Ana sostener a Beto un minuto y soltarlo al abrir la mano.

## La casa y el cuidador

### La casa

`/cerebro casa` construye una cabaña de madera de 9 × 7 bloques, con la puerta al sur y un patio delante:

```
   x0 ............ x0+8
z0   L P P P P P P P L      L tronco, P tablones, V vidrio, D puerta
     P . c c . . . . P      c dos camas pegadas (la cama doble), cabecero al norte
     P . c c . . . . P
     V . . . A . . . V      A farol colgado del techo
     P . . . . s s F P      s banco (dos escalones de espaldas al norte), F hoguera
     P t . a a a a a P      t antorcha, a alfombra
z0+6 L P V P D P V P L
                            patio: una mesa por bot (tablones de abeto) en z0+9, x0+4 y x0+5;
                            delante de ellas, de pie mirando al sur; más allá, el sitio cara a cara
```

El suelo es de tablones y el techo está a 4 bloques del suelo. El patio queda a cielo abierto: el comando corta las copas de los árboles que lo tapan. No construye si en la parcela hay algo hecho por alguien (tablones, camas, cofres, vidrio, antorchas…) o si el suelo es agua, salvo para rehacer la casa en su sitio. Los muebles y los sitios del cuidador se guardan en `config/cerebro.json` (`casa`).

**El cofre de la comida.** En el rincón noreste, contra la pared norte (x0+6 y x0+7, z0+1), hay un cofre doble con 54 montones de comida: pan, manzanas, patatas asadas, zanahorias, carnes y pescados asados, galletas, tarta de calabaza, sandía, bayas, remolacha, zanahorias doradas y algas secas. No lo construye `/cerebro casa`: se puso el 13 de diciembre de 2026 con órdenes de consola (`setblock` e `item replace`), y rehacer la casa lo borraría. Un bot saca la comida cerrando la mano dentro de él (ver [Las manos](#las-manos)).

La casa está hecha para que el interior sea agradable y el exterior de noche no: dentro el aire está unos 7 °C más templado que fuera de noche, no corre el aire, hay un banco con respaldo junto al fuego y una cama de lana.

### El cuidador

`/cerebro cuidar on` lo enciende y lo deja así en la configuración (`cuidar`), también al volver a arrancar. Sigue el reloj de Minecraft: un día del juego son 80 minutos reales y, con la compresión de 18, un día del cuerpo.

| Fase | Hora de Minecraft | Qué hace |
|---|---|---|
| Mañana | 0–5500 | En el patio, de pie, cada uno delante de su mesa. Una lección de construir cada 10 s. |
| Tarde | 5500–11000 | En el patio, cara a cara. Cada 15 s, la mano de uno acaricia el brazo del otro, por turnos. |
| Atardecer | 11000–13000 | Siguen cara a cara, a su aire. |
| Noche | 13000–14200 | Un minuto a la intemperie: frío y oscuro. |
| Dentro | 14200–15400 | Sentados juntos en el banco, hombro con hombro, junto al fuego. |
| Dormir | 15400–23500 | Tumbados juntos en la cama doble. |
| Amanecer | 23500–24000 | Se levantan y salen al patio. |

Además, a cualquier hora:

- **Si llora** (la voz pasa de 0,3), lo consuela con una caricia lenta en la espalda y en un brazo, de unos 3 s.
- **Si tiene hambre** (más de 0,4) y está despierto, le acerca pan a los labios, como mucho cada 30 s. Come si abre la boca.
- **Si está cansado** (más de 0,5) por la mañana o por la tarde, lo sienta medio minuto donde esté.
- **Si se aleja** más de 1 m de su sitio, o se sienta fuera de hora, lo devuelve. Si de noche se levanta de la cama o del banco, lo vuelve a tumbar o a sentar.

**Las lecciones de construir.** En cada lección le pone tablones en la mano derecha y despeja la mesa. Una de cada dos veces, además, lo pone de cara a la mesa (lo gira despacio, a unos 120° por segundo), lo sujeta quieto y le lleva la mano derecha, abierta y con los dedos hacia abajo, hasta apoyarla sobre la mesa. Le acerca el brazo en 0,75 s y se lo sostiene hasta completar 2 s. Para poner el bloque hace falta lo mismo que siempre: la mano abierta y casi quieta, empujando contra la mesa durante medio segundo. Los ángulos de la mano los busca el mod con la cadena cinemática del cuerpo, y el cerebro nota la carga en esas articulaciones.

**El premio.** Cada vez que un bot pone un bloque, el cuidador le acaricia la espalda y el brazo derecho durante 2 s. Una vez de cada dos, además, le acerca a los labios una tajada de sandía, que sabe dulce si la deja entrar.

**La caricia entre ellos.** Por la tarde, cada 15 s, el cuidador pone a los dos cara a cara, los sujeta y lleva la mano izquierda de uno a acariciar el brazo derecho del otro. La mano va del hombro al codo y vuelve, a unos 5 cm/s, durante 8 s. Los dos lo notan por el tacto entre bots: uno en la yema, el otro en el brazo, con su deslizamiento.

**Lo que no hace.** No da números al cerebro ni toca su red: todo entra por los sentidos. Las horas, los sitios, los umbrales y los tiempos son valores elegidos. Con `/cerebro pausa` el cuidador también se detiene. Cada minuto recoge los bloques sueltos del patio y pone a cero el tiempo sin dormir de Minecraft, para que no aparezcan phantoms.

**Con la Madre** (lo normal, ver más abajo), el cuidador ya no mueve los cuerpos de un sitio a otro: los lleva ella en brazos, y también es ella quien da de comer, consuela y acuesta. El cuidador sigue con las lecciones de construir (si el bot está en su sitio, delante de la mesa, y la Madre no lo tiene en brazos), los premios y la caricia guiada entre los dos (cuando ella no está jugando con ellos). El día cambia un poco:

| Fase | Hora de Minecraft |
|---|---|
| Mañana | 0–4000 |
| Paseo | 4000–6000 |
| Tarde | 6000–11000 |
| Atardecer, noche, dentro, dormir y amanecer | como sin Madre |

### La Madre

Es quien cría a los dos bots como a los bebés que son. No tiene cerebro ni IA: es un guion con reglas fijas, como el cuidador, pero con cuerpo y sin teletransportes.

- **Su cuerpo** es una marioneta articulada como la de los bots, con cara, ojos y boca, en otro color. Los bots la ven en la retina.
- **Anda:** a 1,1 m/s sola y a 0,9 m/s con los bebés en brazos. Abre y cierra la puerta, y rodea las mesas del patio y a los bebés.
- **Los lleva en brazos**, uno en cada brazo. Los lleva mirando afuera o, para darles el biberón o jugar, de frente, pecho con pecho.
- **Su voz:** al hablar, dos «vocales» distintas (los sonidos del allay). Al cantar, la flauta, la misma voz que la de los bots. Tiene tres canciones: una nana, la de los buenos días y la de jugar.
- **Su olor** es propio (`madre`), distinto de cualquier otro. Llega a la nariz del bot más fuerte cuanto más cerca está ella.
- **Su comida no se acaba:** un biberón de leche tibia, dulce y a 36 °C. Cada trago son 2 puntos de comida de Minecraft.

Todo lo que hace llega por los sentidos:

| Lo que hace | Por dónde le llega al bot |
|---|---|
| Acariciarlo | El tacto: un contacto lento que se desliza, el que excita las fibras C táctiles. |
| Llevarlo en brazos | El tacto: piel con piel en el tronco, delante o detrás. |
| Mecerlo, los saltitos, andar con él | El vestíbulo. |
| La leche | El gusto, la temperatura de la boca y el medio interno. |
| La voz y las canciones | El oído. |
| La cara y el pañuelo del cucú-tras | La vista. |
| Su olor | El olfato. |

**A cualquier hora**, por orden de prioridad:

1. **Si uno llora** (la voz pasa de 0,3), le habla con voz suave y, si está a menos de 1,4 m, le acaricia la espalda y la mejilla. Si llora tres veces en medio minuto, lo coge en brazos y lo mece hasta que lleva 3 s callado: el vaivén es de 4,5 cm de lado a lado cada 2 s, con caricias en la espalda y palabras suaves. Lo mece entre 6 y 20 s. Que llevar en brazos calma al bebé está medido en humanos y en ratones (Esposito et al., 2013).
2. **Si uno no está donde le toca a esa hora**, va a por él, lo coge en brazos y lo lleva. Puede llevar a los dos a la vez.
3. **El calor del cuerpo:**
   - **Si llueve en el patio**, deja lo que hace fuera (el paseo, los juegos, las lecciones) y los mete en casa, al banco junto al fuego. Vuelven a salir a los 20 s de parar.
   - **Si uno está mojado** y ya a cubierto, lo seca con una toalla frotando de arriba abajo: de empapado a seco en unos 8 s.
   - **Si uno se ha quedado frío** (temperatura central de menos de 35,8 °C, salvo durmiendo), lo coge en brazos de frente, piel con piel, y lo tiene junto al fuego meciéndolo hasta que pasa de 36,3 °C, como mucho un minuto. Así se recomienda calentar a un recién nacido frío: es el «método canguro» de la OMS.
   - **El jersey de lana:** se lo pone si baja de 36,3 °C y se lo quita si pasa de 37,3 °C. Es abrigo de más (`ropa` 0,5 en el protocolo) y retiene el calor en el tronco y las piernas. Mojado abriga mucho menos. Al dejarlos en la cuna del móvil se lo quita: es un minuto en el que no atiende a otra cosa, y tapado en la cama con el jersey Beto llegó dos veces a 38 °C. A un bebé acostado no se le abriga de más.
4. **Si uno tiene hambre** (más de 0,4 de día, 0,25 junto al fuego y 0,5 en la cama), le da el biberón. Lo coge en brazos de frente, salvo si está en el banco o en la cama. Mama si abre la boca: la succión es suya. Sigue hasta que se sacia (hambre 0,15) o pasa 12 s sin tragar, y después le da unas palmaditas en la espalda.
5. **Si uno tiene sueño de día** (cansancio de más de 0,5), lo acuesta a dormir la siesta con una nana. La siesta acaba cuando ha descansado (0,25), a los 2 minutos o al acabar el día.
6. **Siempre**, cuando uno vocaliza sin llorar, le contesta en 0,4–0,65 s. La mitad de las veces imita su nota; la otra mitad dice dos sílabas que suben, como una pregunta. Es el turno de palabra de la «protoconversación» que describió Trevarthen. De noche no da conversación.
7. **Cada 20–45 s**, salvo de noche, acaricia despacio, de 3 a 5 s, al que lleva en brazos o tiene a menos de 1,3 m: en el brazo, la espalda o la mejilla.

**Según la hora:**

| Fase | Qué hace la Madre |
|---|---|
| Mañana | Deja a cada uno delante de su mesa y se pone al otro lado, de cara a ellos, mientras el cuidador da las lecciones. Cuando uno pone un bloque, lo felicita. |
| Paseo | Los coge en brazos y los saca de paseo por un camino distinto cada día. Hace hasta tres paradas a 6–12 m de la casa, por donde se puede andar: suelo firme, sin agua y escalones de un bloque. En cada parada busca un animal, una flor o agua, se vuelve hacia ello y dice «¡mira!». Si no encuentra camino para al menos dos paradas, da la vuelta al patio. Con lluvia no salen. |
| Tarde | Juega con ellos (ver la tabla siguiente). Empieza por los juguetes: el sonajero, un día a cada uno, y el móvil, a los dos. Después juega a lo demás, a uno cada vez y por turnos. Lo que no cabe en la tarde sigue al día siguiente, y en cada vuelta el reparto se invierte: el juego que en una vuelta es de uno, en la siguiente es del otro. Entre juego y juego descansa 10 s, y entonces el cuidador puede poner la caricia entre ellos. |
| Atardecer | Están en el patio, cara a cara, y ella los mira. |
| Noche | Les dice «ahora vuelvo» y los espera dentro, sentada junto al fuego: el minuto a la intemperie lo pasan solos. Si lloran, les habla desde dentro. |
| Dentro | Los lleva al banco, junto al fuego, les acaricia el brazo y les canta bajito. |
| Dormir | Los acuesta, les canta la nana y les acaricia la mejilla. Después los vela sentada en el suelo junto a la cama. |
| Amanecer | Les canta los buenos días, les acaricia la mejilla y los lleva a sus mesas. |

**Los juegos de la tarde:**

| Juego | Qué pasa |
|---|---|
| Cucú-tras | Lo tiene en brazos, de frente. Se tapa la cara con un pañuelo blanco («¿dónde está mamá?») y al cabo de 1,5 s se destapa: «¡cu-cú!». Lo hace cuatro veces. La última tarda más y acaba en cosquillas en la barriga. |
| Un juguete | Lo tiene en brazos mirando afuera. Le pone un objeto a 30 cm de los ojos (una bola de nieve, una pluma, un girasol o un saco de tinta) y lo lleva despacio de un lado a otro durante 16 s. Al llegar a cada lado suena una campanita. |
| Canción con saltitos | Lo tiene en brazos, de frente. Le canta dos veces la canción de jugar y, a cada nota, le da un saltito: el compás se siente en el cuerpo. |
| Masaje | A su lado, caricias lentas por los brazos, la espalda, las mejillas y las piernas, hablándole bajito, durante 21 s. |
| Sonajero | Le pone el sonajero en la mano y lo mira jugar medio minuto. Cada vez que suena, lo celebra. |
| Móvil de la cuna | Una vez al día. Acuesta a los dos en la cama, les ata la cinta del móvil al tobillo derecho y los mira un minuto, en silencio. |

Si cambia la hora en mitad del sonajero o del móvil, los acaba antes de pasar a lo que toca, como con un biberón empezado. Antes el cambio de hora los cortaba: hubo un sonajero de 1 s y un móvil de 26 s.

Al principio el reparto no cambiaba de un día a otro: con seis juegos y dos bebés, alternar sin más le daba siempre a Ana el cucú-tras, la canción y el sonajero, y a Beto el juguete y el masaje. Así fue nueve días seguidos, y Beto nunca tuvo el sonajero.

Los juguetes van primero porque la tarde no siempre da para los seis juegos. Cuando el sonajero y el móvil iban al final de la vuelta, un día se quedaron sin móvil y al siguiente sin sonajero.

### Los juguetes

Responden a lo que hace el bebé:

- **El sonajero** (un fragmento de amatista que se llama así) suena cuando el bebé agita la mano: más de 0,8 m/s respecto del hombro, medido en 200 ms. Cuanto más deprisa, más fuerte suena.
- **El móvil de la cuna** tiene tres piezas de colores (roja, amarilla y azul) colgadas a 55 cm sobre los ojos del bebé tumbado. Está atado con una cinta a su tobillo derecho: es el experimento de Rovee y Rovee (1969). Cada patada de esa pierna lo hace girar más deprisa. Cuenta como patada que el tobillo vaya a más de 0,4 m/s respecto de la cadera, medido en 200 ms; eso es la holgura de la cinta. Cada octavo de vuelta toca la nota siguiente de su caja de música. Sin la cinta, se para poco a poco.
- **El juguete de la Madre** flota delante de los ojos y lo mueve ella.

Las dos medidas, la de la mano y la del tobillo, toman ventanas de 200 ms. Así dejan fuera el temblor de un tic a otro (el cuerpo del 2 % tiene pocas motoneuronas por músculo y tiembla) y lo que mueve el cuerpo entero, como girarlo o llevarlo en brazos. Con la medida de un tic, el sonajero y el móvil sonaban casi sin parar, y entonces no había nada que aprender: lo que oía no dependía de lo que hacía. Con las ventanas, la primera vez (39 s) el móvil tiraba el 44 % del tiempo y tocaba unas 3 notas por segundo: la pierna de la cinta iba a 0,42 m/s y la otra, a 0,45–0,49. El sonajero seguía sonando casi sin parar (142 veces en 31 s; el máximo son unas 6,7 por segundo), porque la mano se mueve más que el tobillo. Por eso su umbral subió de 0,6 a 0,8 m/s. En una tarde, con los bebés de pie, sus manos pasaban de 0,6 m/s el 58 % (Ana) y el 60 % (Beto) del tiempo, y de 0,8 m/s, el 30 % y el 28 % (medias de 20 tics). Con 0,8, en reposo suena cerca de un tercio del tiempo, y le queda margen para sonar más si aprende a agitar la mano. Cada vez que el bebé suelta el sonajero, el registro del servidor escribe un resumen: cuántas veces sonó y cuánto tiempo pasó la mano de 0,6, 1 y 1,5 m/s.

**Por qué estos juguetes.** Lo primero que aprende un recién nacido es que algo que hace provoca algo que pasa después: la contingencia. Las pruebas son:

- **El móvil.** Con el móvil atado, los bebés de 2 a 3 meses patean más la pierna de la cinta que la otra, y más que sin cinta (Rovee y Rovee, 1969).
- **La contingencia.** Los bebés sonríen y se interesan más por un móvil que gira porque ellos lo mueven que por uno que gira solo (Watson y Ramey, 1972).
- **El mecanismo.** Un suceso inesperado provoca una descarga corta de dopamina por el colículo superior. Según Redgrave y Gurney (2006), esa descarga ayuda a descubrir qué acción lo causó.

El registro guarda lo que se mueve cada pierna y cada mano, si la cinta está atada y en qué mano está el sonajero, para ver si eso aparece aquí (ver [Los registros](#los-registros)).

### Los registros

Con el cuidador encendido, cada segundo (20 tics) se añade una fila por bot criado a `registros/AAAA-MM-DD_NOMBRE.csv`, en `minecraft-server/`. Los bots de visita con red (como lo fue Claudio) se apuntan siempre, con el cuidador encendido o apagado, con «solo» en la columna del cuidador. Las columnas:

- el tic, la hora del día y lo que hace el cuidador con él;
- la postura, si tiene respaldo, si está en la cama y la posición;
- el encierro, el aire, el viento, lo mojado que está, el abrigo que lleva (`ropa`: 0,5 con el jersey), la piel y la temperatura central;
- el hambre, el cansancio, el de las piernas y la espalda, la salud y el dolor;
- la distancia al otro bot, los contactos con él, los cuerpos juntos y la caricia que le llega;
- los bloques puestos desde que arrancó el servidor, los tics desde que el cuidador le soltó la mano y la voz;
- la Madre y los juguetes:
  - la distancia de su cabeza a la de la Madre (−1 sin Madre) y si está en sus brazos;
  - lo que se mueve cada pierna (`patada_I`, `patada_D`) y cada mano (`mano_I`, `mano_D`): la velocidad media del tobillo respecto de la cadera y de la mano respecto del hombro, en m/s y en ventanas de 200 ms;
  - si tiene atada la cinta del móvil;
  - las veces que sonó su sonajero en ese segundo y en qué mano lo tiene (`mano_sonajero`: `I`, `D` o vacío);
- la lectura de ánimo de la acción (`animo` en [INTERFAZ.md](INTERFAZ.md)). Son tasas en Hz de la dopamina del área tegmental ventral, la habénula lateral, la necesidad social, la compañía, las fibras C táctiles, la amígdala central, el parabraquial, las neuronas de CRH y las de oxitocina del paraventricular. Y son niveles (1 = tónico) de dopamina en el accumbens, opioides, oxitocina, CRF, cortisol, noradrenalina y serotonina;
- y el sueño: la vigilia (1 despierto, 0 dormido), la presión de sueño (0-1), la abertura media de los párpados y el movimiento (la velocidad media de las articulaciones del cuerpo, en 1/s): 58 columnas en total.

Con la Madre, la columna de lo que hace el cuidador dice también lo que hace ella con ese bot («Madre: le da el biberón a Ana»).

`analizar_registros.py` los resume:

```powershell
cd minecraft-server
python analizar_registros.py                       # registros/, todos los días
python analizar_registros.py --desde 2026-12-11 --salida informe.md
```

El informe da, por bot:

- cuánto tiempo pasa en cada situación (fuera de día, fuera de noche, en el banco, en la cama…) y cómo está en ella: temperatura, cansancio y ánimo;
- la compañía y la necesidad social según dónde está el otro (lejos, cerca, tocándose, acariciándolo);
- los bloques que pone con la mano guiada por el cuidador y los que pone sin guía;
- la evolución día a día;
- con la Madre:
  - el tiempo en sus brazos, cerca de ella y lejos, y el ánimo en cada caso;
  - lo que hizo con él;
  - las patadas de cada pierna con la cinta del móvil y sin ella;
  - con el sonajero, lo que se agita la mano que lo lleva frente a la otra, y cuántas veces sonó por minuto.

La lectura de ánimo son tasas de unas poblaciones o niveles de neuromoduladores: sirve para analizar, no es una medida de bienestar.

### El seguimiento

Para saber qué hizo un bot sin estar mirándolo. Cada medio segundo el mod apunta en el registro del servidor (`logs/latest.log`) estos sucesos:

| Suceso | Cuándo |
|---|---|
| «sale de casa» y «vuelve a casa: N s fuera; llegó a M m de la casa» | Al cruzar el borde del interior de la cabaña (x0+1 a x0+8, z0+1 a z0+6, del suelo al techo). Para contar como fuera tiene que alejarse más de 1 m: rozar la puerta no cuenta. |
| «se aleja: M m de la casa» | Fuera, cada vez que se aleja 5 m más que antes. |
| «se duerme (dónde)» y «se despierta (dónde; durmió N min)» | Cuando la vigilia que cuenta el cerebro baja de 0,3 y cuando vuelve a pasar de 0,7. |
| «tiene hambre» y «está saciado» | Cuando la comida de Minecraft baja a 14 de 20 y cuando vuelve a 18. |

Con lo que ya se apuntaba basta para el resto: «se sienta», «se tumba en la cama», «se levanta», «saca del cofre», «se mete en la boca», «traga», «recibe daño» y «reaparece».

`seguimiento.py` lo junta con el registro por segundos y lo resume:

```powershell
cd minecraft-server
python seguimiento.py --bot Ana                                  # hoy
python seguimiento.py --bot Claudio --dia 2026-12-13 --desde 12:50 --cronologia
```

Da:

- **pasear y volver:**
  - las salidas y las vueltas, cuánto tiempo estuvo fuera cada vez y hasta dónde llegó;
  - si al final sigue fuera;
  - cuándo no volvió solo: una vuelta en los 3 s siguientes a un `cerebro traer` del bot es que lo llevaron;
- **comer:** lo que saca del cofre, los bocados y lo que traga, y cuánto tarda en comer después de tener hambre;
- **sentarse, acostarse y dormir:**
  - dónde se sienta y las veces que se tumba en la cama;
  - cada sueño, con su comienzo, su final y el sitio. La vigilia puede cruzar los umbrales cada 10 o 20 s: Ana, dormida en la cama, lo hace. Por eso un despertar de menos de 1 minuto no parte el sueño en dos, y estos despertares cortos se cuentan aparte;
- **los tiempos,** del registro por segundos: dentro y fuera de casa, lo más lejos que estuvo, sentado, tumbado, en la cama y dormido (y cuánto de eso en la cama);
- con `--cronologia`, cada suceso con su hora.

No hay cámara: el servidor no dibuja el mundo. Lo que ve el bot está en `/cerebro foto` y en el panel; lo que hace, en estos registros.

### Un aprendizaje más intensivo

`"plasticidad": 2.0` en la entrada de un bot en `config/cerebro.json` arranca su cerebro con `--plasticidad 2`: la plasticidad sináptica al doble de la del adulto. Es un «período crítico» elegido para que aprenda más deprisa; el desarrollo usa 3. El factor se guarda con el estado.

**Lo que conservan de un día para otro.** El recambio de sinapsis del adulto va con el reloj del cuerpo ([ARQUITECTURA.md](ARQUITECTURA.md#4-la-red-se-cablea-sola)). Un día del mundo son 80 minutos de red, y en ese tiempo:

- una sinapsis que no se ha reforzado dura de media un día del mundo;
- una reforzada al máximo, un año.

Hasta el 10 de diciembre el adulto conservaba el recambio del desarrollo, y una sinapsis plástica vivía 8 minutos de red. Tras 18 días de vida, Ana y Beto apenas habían conservado nada de lo aprendido:

- de un día al siguiente seguía el 8 % de las sinapsis de su corteza, su hipocampo y su estriado;
- en su conducta no se veía nada aprendido: ni el móvil, ni el sonajero, ni los bloques;
- solo había acumulado cambios el cerebelo, cuyas sinapsis no se podan. Sus zonas del equilibrio y la postura (lóbulos IX y X y vermis anterior) eran un 19–31 % más fuertes que al nacer.

Con la regla nueva, al cabo del primer día del mundo seguía en los dos el 78–79 % de sus sinapsis hebbianas, el 97 % de las inhibitorias y el 70–83 % de las del estriado. Es lo que se había calculado (79 %, 96 % y 65–78 %). Las que se pierden las reponen otras nuevas, y el número de hebbianas sube un 2 %.

## Lo que se guarda

| Dónde | Qué |
|---|---|
| `config/cerebro.json` | Los parámetros (`dtMs` 50, `compresion` 18, que fija también el ritmo del reloj del mundo, `gradosPorPixel` 3, `ticsPorImagen` 2, `alcanceVista` 48, cada cuánto se guarda), si el cuidador está encendido (`cuidar`), la casa con sus muebles y sus sitios (`casa`) y la lista de bots: nombre, escala, semilla, puerto, hilos, deglución, dispositivo (`cpu` o `gpu`), color, `programa`, `criar` y, si se da, `plasticidad`. |
| `cerebros/NOMBRE/ultimo/` | El cerebro entero, con sus sinapsis, lo aprendido y su química, más el estado del cuerpo. Se guarda en cuatro ocasiones:<br>- cada 12.000 tics (10 minutos);<br>- con `/cerebro guardar`;<br>- al quitar el bot;<br>- al parar el servidor. |
| `cerebros/NOMBRE/anterior_FECHA/` | El cerebro que tenía un bot antes de montarle otro con `versiones.py montar`. |
| `versiones/NOMBRE/` | Una versión guardada con `versiones.py guardar`: el código del cerebro, el mod y los cerebros de los bots (ver [Elegir y montar un cerebro](#elegir-y-montar-un-cerebro)). |
| `world/` | El inventario y la posición del jugador de Minecraft, como los de cualquier jugador. |
| `logs/cerebro-NOMBRE.log` | Lo que escribe el proceso del cerebro. |
| `ordenes.txt` | El buzón de órdenes, solo mientras el servidor está en marcha (ver [La consola del servidor](#la-consola-del-servidor)). |
| `registros/AAAA-MM-DD_NOMBRE.csv` | Lo que siente y hace cada bot, segundo a segundo: los criados con el cuidador encendido y los de visita con red siempre (ver [Los registros](#los-registros)). |

Un bot nuevo arranca del cerebro adulto `resultados/estado_adulto_<escala>_s<semilla>`. Si no existe, se desarrolla y se guarda ahí. Para eso `python -m cerebro.interfaz` acepta `--semilla`.

## Cuántas neuronas por bot

La escala decide a la vez cuánto ve el bot y lo deprisa que vive. Medido en un Ryzen 5 5600G (6 núcleos, 12 hilos):

| Escala | Neuronas | Segundos reales por segundo simulado (2 hilos) | Retina por ojo y tipo | Motoneuronas por músculo |
|---|---:|---:|---|---:|
| 1 % | 81.506 | 0,69 | 6 × 2 | 2 |
| **2 %** | **160.970** | **1,11** (0,74 con 3 hilos) | **8 × 3** | **2** |
| 5 % | 400.176 | 2,39 | 12 × 5 | 2 |

La recomendación es el **2 %**:

- **Es la misma red, más pequeña.** Conserva las 1.065 poblaciones y las 9.055 proyecciones del genoma, las 36 áreas corticales por hemisferio con todas sus capas, la química y los reflejos innatos. A esta escala 287 poblaciones (el 27 %) están en su tamaño mínimo.
- **Vive al ritmo de Minecraft.** Con dos bots, cada paso de 50 ms tardó de 47 a 54 ms con el equipo libre, y hasta 83 ms con el equipo cargado. Como el mundo espera al cerebro más lento, eso es entre el 60 % y el 100 % de la velocidad normal del juego.
  - Con el 5 % el mundo entero iría a menos de la mitad de velocidad.
  - Cuanto más deprisa vive un cerebro, más experiencia acumula por hora real.
- **Caben varios bots.** Cada cerebro usa 2 hilos y unos 175 MB de memoria; el servidor, unos 2,5 GB. En 12 hilos caben, en principio, 4 o 5 bots del 2 %, pero solo se han probado dos. Su cerebro adulto se desarrolla en unos 40 s.
- **Lo que se pierde** frente al 5 % es sobre todo vista: la retina de cada ojo tiene 8 × 3 campos receptores por tipo, de unos 15° × 30° de media. El bot distingue el cielo del suelo, manchas grandes y movimiento; otro bot a 3 m ocupa uno o dos campos.
- **Lo que no se gana subiendo al 5 %:** el cuerpo tiene el mismo número de motoneuronas por músculo, así que tiembla igual.
- **El 1 %** va más deprisa, pero su retina baja a 6 × 2.

### En la GPU

Con una tarjeta NVIDIA, el cerebro de cada bot puede correr en ella. Se elige con «Corre en: GPU» en el panel, con `"dispositivo": "gpu"` en `config/cerebro.json` o con `versiones.py nuevo … --dispositivo gpu`. La química, los sentidos y el cuerpo siguen en la CPU, con sus hilos. Cada cerebro es un proceso que comparte la tarjeta con los demás. Medido en una RTX 3060 (12 GB), con el cerebro solo, sin el mundo, en segundos reales por segundo simulado:

| Escala | 1 cerebro | 2 a la vez | 3 a la vez |
|---|---:|---:|---:|
| 2 % | 0,13 | 0,16 | 0,23 |
| 5 % | 0,20 | 0,34 | 0,52 |

Un cerebro solo en la tarjeta, de las demás plantillas: 0,16 s por segundo simulado al 3 %, 0,19 al 4 %, 0,32 al 10 %, 0,61 al 25 %, 0,99 al 50 %, 1,56 al 75 % y 2,0 con la red completa. Ocupa en la tarjeta de 105 MB (3 %) a 3,4 GB (red completa). El 50 % va justo en tiempo real; el 75 % y la red completa, más despacio.

En la CPU, uno solo va a 1,11 y 2,39 (tabla de arriba). Con su cuerpo y por TCP, un cerebro del 2 % en la GPU atendió pasos de 50 ms a 0,36 s por segundo simulado (medido con una versión anterior del motor, que iba a 0,25 sin el cuerpo). Así, en la GPU tres bots del 5 % irían más deprisa que el juego, con una retina de 12 × 5 campos por ojo y tipo en lugar de 8 × 3. Todavía no se ha probado con el servidor. Cada cerebro del 5 % ocupa unos 200 MB de la tarjeta.

Un bot puede pasar de la CPU a la GPU, o al revés, entre dos arranques: su cerebro guardado vale en los dos. Si la tarjeta no está disponible, el cerebro lo dice en su registro (`logs/cerebro-NOMBRE.log`) y corre en la CPU.

Ninguna escala ha mostrado todavía una conducta aprendida: en «Lluvia», con la red del 5 %, no se aprecia aprendizaje ([INTERFAZ.md](INTERFAZ.md)). El tamaño fija cuánto puede ver y lo deprisa que vive el bot, no que vaya a aprender.

### Ana y Beto al 10 % desde el 17 de diciembre de 2026

Ana (semilla 2) y Beto (semilla 3) se regeneraron con el genoma que aprende, a escala 0,1 y en la GPU, porque es la escala en la que se ha medido el aprendizaje por premio ([ESTUDIO_APRENDIZAJE.md](ESTUDIO_APRENDIZAJE.md)). Nacen de cero: no conservan lo vivido. Cada cerebro tiene 801.409 neuronas, 1.568 receptoras y 557 efectoras.

Los dos a la vez tardan 36 ms de media por paso de 50 ms (p95, 49 ms), con una escena de prueba y sin Minecraft. En el servidor vivieron 5 minutos al ritmo del juego, sin errores. El tic del servidor fue de 3,7 ms, así que el límite de velocidad son los cerebros, no Java.

Los de antes (2 %, genoma anterior) están en la versión `antes-de-aprender-20261217`; para volver a ellos, con el servidor parado, `python versiones.py montar antes-de-aprender-20261217`.

## Qué se ha comprobado

Con dos bots del 2 %, Ana (semilla 2) y Beto (semilla 3), en el servidor:

- **Arranque y reloj.** Fabric carga el mod y los seis parches. Los cerebros se conectan en unos 4 s y el paso sincronizado funciona. El tic medio del servidor es de 5,8 a 6,9 ms.
- **Vista.** Las imágenes de la retina muestran el paisaje, al otro bot y las propias manos. Las fotos muestran las marionetas.
- **El resto de los sentidos.** La observación lleva oído (con azimut y distancia), olfato, tacto, equilibrio, ambiente y medio interno.
- **Comer.** Al acercarle una manzana, el cerebro abrió la boca, la manzana entró y se la tragó, y el hambre bajó de 0,35 a 0,05. Con dos filetes, el registro dice «Beto se mete en la boca: filete» y «Beto traga: filete».
- **Dolor.** `/damage` duele en la parte que corresponde: «dolor 1.00 en tronco». Una caída duele en pies y piernas.
- **Muerte.** `kill` lleva a reaparecer y a `reanimar`, sin perder el cerebro.
- **Guardar y volver.** Al parar el servidor se guardan los cerebros y se cierran sus procesos. Al arrancarlo vuelven los dos bots, cada uno con su cerebro de `cerebros/NOMBRE/ultimo`.
- **Sostener.** Funciona con el comando: lo soltó al abrir la mano, y sosteniéndolo un minuto ninguno golpea al otro. Antes también pasaba por casualidad, al cerrar Ana la mano junto a Beto; ahora eso es un agarre sin levantarlo (ver [Sostener a otro bot](#sostener-a-otro-bot)).

- **La Madre.** Llega andando a la casa al arrancar el servidor y, según la hora, lleva en brazos a uno o a los dos a la mesa, al patio, al banco o a la cama. Al andar rodea al bebé que no lleva: en los registros nunca pasó a menos de 0,49 m de su cabeza (antes del rodeo, a 0,15 m). Los ha sacado de paseo, ha jugado con ellos a los seis juegos, los ha mecido cuando lloraban, les ha dado el biberón hasta que se han saciado (Ana, 7 tragos en 34 s, con el hambre de 0,46 a 0,15), los ha acostado con una nana y les ha dado los buenos días. A Beto, que se enfría más que Ana, le pone el jersey cuando baja de 36,3 °C y se lo quita cuando pasa de 37,3 °C. La primera vez que llovió de día (el 10 de diciembre, durante el paseo), los llevó en brazos al banco junto al fuego, uno tras otro, en 18 y 21 s. Para entonces estaban mojados un 0,34. Dentro se fueron secando, y la toalla les quitó lo que quedaba (0,21) en unos 2 s a cada uno. Después, a Beto, a 36,1 °C, le puso el jersey.
- **Los juguetes.** Las cifras de la primera vez con la medida de 200 ms están en [Los juguetes](#los-juguetes).
- **El buzón de órdenes.** Con el servidor arrancado por el panel (`panel.exe --arrancar`), `list` añadido a `ordenes.txt` se ejecutó en menos de un segundo, y su respuesta quedó en `logs/latest.log`: «There are 3 of a max of 20 players online: Ana, Beto, Maestro».
- **Los patrones del maestro en el cuerpo del mod.** El bot sin red [Maestro](#un-bot-sin-red-el-maestro) mira a los cuatro lados, anda a unos 0,5 m/s (1,89 m en 3,8 s), da medias vueltas en el sitio de 178-179° en 10 s, se sienta en la hierba y se levanta (ver [El maestro en Minecraft](ENTRENAMIENTO.md#el-maestro-en-minecraft)).

Lo que **no** se ha comprobado:

- **Calentarlos en brazos junto al fuego.** Está programado, pero ninguno ha bajado de 35,8 °C fuera de la cama.
- **El sueño en el servidor.** Con el reloj a un cuarto y el genoma actual, el sueño se ha medido en un día simulado sin el servidor (ver [Sueño y vigilia](ARQUITECTURA.md#sueño-y-vigilia)), todavía no en Minecraft.
- **Con un cliente de Minecraft de verdad**, porque aquí no había ninguno:
  - cómo se ve la marioneta;
  - el clic derecho de un jugador;
  - que el jugador invisible no deje ver su equipo.
- **Picar, usar bloques, poner bloques y lanzar objetos.** Los mecanismos están, pero el cerebro recién nacido no ha producido esos movimientos.
- **Que un bot con red ande.** Sin generador de la marcha, los bots con red no andan. El cuerpo sí puede: con los patrones del maestro anda y gira (ver arriba).

## Qué es aproximado, elegido o hipótesis

- **La vista** es un solo punto de vista para los dos ojos, sin disparidad, sin sombras proyectadas, sin texturas ni nubes. Las entidades que no son bots son cajas. La resolución (3° por píxel), el alcance (48 bloques) y las 10 imágenes por segundo son valores elegidos.
- **Los sonidos:** el espectro y la duración de cada uno se derivan de su nombre y su tipo (elegido). El nivel a 1 m sale del volumen de Minecraft.
- **Los olores y los sabores:** las etiquetas de olor, los perfiles de sabor, las toxinas y los gérmenes de cada comida son valores elegidos para que tengan sentido. La fruta y la miel son dulces, la carne asada es umami y salada, y lo podrido es amargo y con gérmenes. No salen de la base de conocimiento.
- **El cuerpo:** las medidas, los rangos articulares y la regla de la marcha (el pie que apoya no resbala) son parámetros elegidos. También lo son los umbrales de las manos (2,5 m/s para golpear, 0,6 de cierre para agarrar, 0,5 s para usar) y el equivalente de un golpe en tics de picar.
- **El dolor** de cada tipo de daño y las temperaturas del aire, de la piel y de los bloques son una correspondencia elegida.
- **Minecraft manda** en la vida y en la barra de comida: es una decisión para que sus reglas sigan valiendo. El medio interno del cuerpo las toma como su salud y sus reservas.
- **La compresión de 18** se eligió para que el día de Minecraft sea un día del cuerpo con el reloj del mundo a un cuarto de su velocidad (antes era 72, con el día normal de 20 minutos). Marca también el reloj del recambio de sinapsis del adulto.
- **La voz** como nota de flauta es un convenio.
- **El aire dentro y fuera:** el encierro, el templado de un sitio cerrado (+5 °C), el sol y la noche a cielo abierto (+3 y −2 °C), el calor de cada fuente, el viento, lo que moja la lluvia, la manta y el abrigo de otro cuerpo son una aproximación con valores elegidos, no datos del juego.
- **Los materiales:** las efusividades salen de tablas de propiedades térmicas, redondeadas. La blandura, la presión de cada asiento y la clasificación de los bloques por su sonido son elegidas.
- **El tacto entre bots:** las cápsulas y sus radios, los 2 cm de alcance de los dedos y los umbrales del manotazo (2,5 m/s para el golpe, 4 m/s para que duela) son valores elegidos.
- **El cuidador** sigue reglas fijas, con horas, sitios, umbrales y tiempos elegidos. Sin la Madre lleva el cuerpo de un sitio a otro; con ella, solo le guía la mano y la pone a acariciar al otro. No tiene cuerpo: la mano guiada y la que acaricia las coloca el mod, y lo que el cerebro recibe es el tacto, la propiocepción y la carga de las articulaciones.
- **La Madre** tiene cuerpo, pero es un guion: no ve, no oye y no aprende, y lee directamente lo que necesita saber de los bots (la voz, el hambre, el cansancio, dónde están). Sus horas, umbrales, distancias, melodías, juegos y tiempos son elegidos. Lo que se apoya en la literatura es el tipo de cosas que hace:
  - llevar en brazos para calmar (Esposito et al., 2013);
  - contestar a las vocalizaciones por turnos (la protoconversación de Trevarthen);
  - los juegos de contingencia (Rovee y Rovee, 1969; Watson y Ramey, 1972).

  Las cantidades no se apoyan en ella. Además:
  - el bebé que lleva en brazos no se apoya en ella con la física de Minecraft: el mod pone su cuerpo en cada tic donde están los brazos de ella, y lo que él siente lo dan el tacto piel con piel y el vestíbulo;
  - el cucú-tras es su cara tapada por un pañuelo y su voz;
  - la leche es un biberón que no se acaba;
  - el jersey (abrigo 0,5), sus umbrales (36,3 y 37,3 °C), el de calentarlo en brazos (35,8 °C) y lo que tarda la toalla en secarlo (unos 8 s) son valores elegidos; de la literatura solo viene que el contacto piel con piel calienta a un recién nacido frío;
  - su voz son sonidos de Minecraft (el allay y la flauta).
- **Los juguetes:** el sonido del sonajero (la campanilla de amatista), la holgura de la cinta del móvil (0,4 m/s), el umbral del sonajero (0,8 m/s, para que en reposo suene cerca de un tercio del tiempo), el empuje y el rozamiento del móvil y su melodía son valores elegidos.

## Archivos del mod

En `minecraft-server/mod/src/main/java/cerebro/minecraft/`:

| Archivo | Qué hace |
|---|---|
| `CerebroMod.java` | Registra los eventos del servidor, el daño, el clic derecho y los comandos. |
| `Bots.java` | Los bots del servidor: nacer, quitar, el tic sincronizado, el tacto entre bots y la configuración. |
| `Bot.java` | Un bot: su cerebro, su cuerpo, sus manos, su boca, sus asientos, el aire que lo rodea y sus sentidos. |
| `Cinematica.java` | El cuerpo articulado y la marcha. |
| `Capsulas.java` | El cuerpo como cápsulas, para tocarse. |
| `Casa.java` | La casa de los bots. |
| `Cuidador.java` | El cuidador y los registros de los bots que cría. |
| `Madre.java` | La Madre: su cuerpo, su voz, lo que atiende, sus planes según la hora, los juegos y cómo anda y lleva en brazos. |
| `Juguetes.java` | El sonajero, el móvil de la cuna y el juguete que flota delante de los ojos. |
| `Datos.java` | Utilidades de cálculo. |
| `Vision.java` | El trazado de rayos de la retina. |
| `Sonidos.java` | Captura de sonidos y su espectro. |
| `Tablas.java` | Sabores, olores y luminancias. |
| `Marioneta.java` | El cuerpo visible. |
| `Comandos.java` | `/cerebro`. |
| `Buzon.java` | El buzón de órdenes, `ordenes.txt`. |
| `Config.java` | `config/cerebro.json`. |
| `ProcesoCerebro.java`, `Conexion.java` | El proceso de Python (`programa`) y el protocolo TCP. |
| `ConexionSimulada.java` | La conexión de red sin cliente. |
| `Ganchos.java`, `mixin/` | Los parches de Minecraft. |

Y en `minecraft-server/`:

| Archivo | Qué hace |
|---|---|
| `start.ps1` | Arranca el servidor. |
| `panel/` | El panel de control, en Rust (ver [El panel](#el-panel)). |
| `versiones.py` | Guarda y monta versiones de los cerebros, y crea, copia, quita y devuelve bots (ver [Elegir y montar un cerebro](#elegir-y-montar-un-cerebro)). |
| `analizar_registros.py` | Resume los registros del cuidador (ver [Los registros](#los-registros)). |
| `seguimiento.py` | Resume lo que hizo un bot: paseos, vueltas a casa, comidas, asientos, la cama y el sueño (ver [El seguimiento](#el-seguimiento)). |
