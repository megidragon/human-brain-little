# Minecraft: un cuerpo para cada cerebro

`minecraft-server/` es un servidor de Minecraft Java 26.4 con Fabric y un mod propio, `cerebro-minecraft`, que da a cada cerebro de la red un cuerpo dentro del mundo. Cada **bot** es un jugador simulado del servidor:

- **Minecraft** pone la física, la vida, la barra de comida, el inventario y el resto de sus reglas.
- **El mod** traduce el mundo a los sentidos del protocolo de [INTERFAZ.md](INTERFAZ.md): vista, oído, olfato, gusto, tacto, dolor, temperatura, equilibrio y medio interno.
- **Las órdenes de la red** mueven un cuerpo articulado. Con él el bot gira la cabeza y mueve cada brazo por separado, con hombro, codo, muñeca y dedos. También golpea, agarra, suelta, come, vocaliza y puede sostener a otro bot. Anda si logra mover las piernas como hace falta.

Cada bot arranca su propio proceso de cerebro (`python -m cerebro.interfaz`) y es un individuo distinto: el mismo genoma cableado con otra semilla. Los jugadores humanos pueden entrar en el mismo mundo, darles de comer, acariciarlos, darles objetos o pegarles.

```
 servidor de Minecraft (Java 25, Fabric)                      un proceso por bot (Python)
┌─────────────────────────────────────────────┐            ┌──────────────────────────────────┐
│ mod cerebro-minecraft                       │  TCP JSON  │ python -m cerebro.interfaz       │
│  jugador simulado: física, vida, comida     │ ── paso ─▶ │  cuerpo: órganos de los sentidos,│
│  sentidos: vista, oído, olfato, gusto, tacto│            │  músculos y medio interno        │
│  cuerpo articulado ◀── ángulos, boca, ojos  │ ◀─ acción ─│  red de 160.930 neuronas (2 %)   │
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

- **Al arrancar** vuelven solos los bots de `config/cerebro.json`, cada uno con su cerebro guardado.
- **Para crear bots**, se escribe en la consola del servidor, o en el juego con una `/` delante:

  ```
  cerebro nacer Ana                 # escala 0.02 (160.930 neuronas), semilla nueva
  cerebro nacer Beto 0.02 3         # escala y semilla explícitas
  ```
- **Los cerebros** tardan unos segundos en conectarse. La primera vez tardan más, porque numba compila el código y, si el cerebro adulto de esa escala y semilla no existe, lo desarrolla (unos 40 s al 2 %).
- **Para entrar a jugar:** el servidor escucha solo en `127.0.0.1:25565`, en modo `online-mode` y con lista blanca. Hay que escribir en la consola `whitelist add TU_NOMBRE` y, para usar `/cerebro`, `op TU_NOMBRE`. Después se conecta un cliente de Minecraft Java 26.4 a `localhost`.

### Montarlo desde cero

Los binarios, el mundo y los cerebros no se versionan: solo `start.ps1` y el código del mod (`minecraft-server/mod/`). En otro equipo:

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

## El reloj: cámara lenta exacta

Cada tic de Minecraft (50 ms) es un paso del cerebro de 50 ms. El mod lo configura con `dt_ms` = 50 y `detalle: 'minimo'`. Al final de cada tic del servidor, en este orden:

1. **Recibir.** Cada bot recoge la acción que su cerebro calculó durante el tic anterior. Si aún no está, el servidor la espera.
2. **Vivir.** Mantenimiento: reaparecer, cargar el terreno y conectar el cerebro. Después, el cuerpo: postura, marcha y cabeza; las manos (golpear, usar, agarrar, soltar); la boca; la voz.
3. **Sostener.** Los bots sostenidos se colocan en la mano que los sostiene.
4. **Dibujar.** Se actualizan las marionetas.
5. **Enviar.** Cada bot arma lo que siente (la observación) y se la manda a su cerebro, que la calcula mientras el mundo hace el tic siguiente.

**Latencia.** Lo que el bot siente en un tic se convierte en movimiento dos tics después, unos 100 ms.

**El mundo espera al cerebro más lento.** Si un paso tarda 80 ms, el mundo va a 50/80 de su velocidad, pero la física y el reloj del cerebro siguen siendo los mismos. Por eso el servidor avisa a veces con «Can't keep up!»: en este modo es normal.

**Lo lento va comprimido 72 veces:** el hambre, la digestión, la temperatura, la curación y el sueño. Así un día de Minecraft (20 minutos) es un día del cuerpo. La interfaz usa 60 por omisión.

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

- **Brazos.** Cada brazo es independiente, con su hombro, su codo y su muñeca. Si la mano fuera a meterse en un bloque sólido, el brazo se queda donde estaba. Esas articulaciones le devuelven a la propiocepción su ángulo y la **carga** del choque.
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
| Cerrar la mano junto a otro bot | Lo sostiene (ver más abajo). |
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

## Los sentidos

Cada tic el mod arma una observación del protocolo de [INTERFAZ.md](INTERFAZ.md). `/cerebro sentidos NOMBRE` la guarda para verla.

| Sentido | De dónde sale en Minecraft |
|---|---|
| **Vista** (cada 2 tics, 10 imágenes por segundo) | Un trazado de rayos desde los ojos: 210° × 160° a 3° por píxel (70 × 53), equiangular y fijo a la cabeza. Los ojos de la red lo recorren: el cuerpo recorta lo que ve cada ojo (`mirada: 'recorte'`).<br>La luminancia sale del color de mapa de cada bloque, de la luz que le llega (cielo según la hora y antorchas) y de la orientación de la cara, con el sombreado de Minecraft. Se ven también la niebla de la distancia, el agua y el cielo con el sol y la luna.<br>Las entidades son cajas. Los bots son las piezas de sus marionetas, incluido el propio cuerpo sin la cabeza, así que el bot se ve las manos y lo que lleva.<br>Alcance de 48 bloques. La ceguera y la oscuridad de Minecraft la apagan. Cuesta de 4 a 8 ms por imagen. |
| **Oído** | Cada sonido que el servidor manda a los clientes se captura donde se emite: pasos, golpes, animales, bloques que se rompen, puertas, explosiones, la voz de los bots. Cada bot a menos de 64 bloques lo recibe como una fuente puntual con su azimut y su distancia.<br>Minecraft no transmite audio, solo el nombre del sonido, su volumen y su tono. El espectro en las 12 bandas de la cóclea se deriva del nombre, según el tipo de sonido (ruido, voz, tono puro, estruendo, agua), de forma que cada sonido suene siempre igual. La lluvia suena sobre la cabeza. La atenuación con la distancia y la sombra de la cabeza las pone el cuerpo. |
| **Olfato** (cada 4 tics) | La nariz está 4 cm por encima de la boca. Huele:<br>- los animales (vaca, cerdo, oveja, gallina…);<br>- las personas: jugadores, aldeanos y los demás bots;<br>- los zombis («podrido») y otras criaturas;<br>- la comida y las flores, sueltas o en las manos;<br>- los bloques a menos de 3 bloques: flores, humo, azufre, hongos, heno, hojas, tierra, madera…;<br>- la lluvia.<br>Concentración de cada fuente: intensidad · e^(−d/3 m), hasta 1. Cada bloque aporta poco (0,03 a su lado), para que un bosque entero huela a hojas sin saturar. Las dos fosas reciben lo mismo. |
| **Gusto** | El alimento que llega a los labios, con su perfil de la tabla `Tablas.java`. Ejemplos en la tabla siguiente. |
| **Tacto** | Los pies en el suelo, con la temperatura del bloque que pisan. Las yemas contra un bloque o una entidad. La palma con lo que lleva o con el bot que sostiene. El tronco, si otro lo sostiene. Las caricias: un jugador hace clic derecho con la mano vacía y se siente donde hizo clic, según la altura y el lado. En el agua, todo el cuerpo. |
| **Dolor** | El daño de Minecraft, en la parte del cuerpo que corresponde a su causa (tabla siguiente). La intensidad es daño/4, entre 0,3 y 1,5, y se apaga en 300 ms. Además, una herida en el medio interno (`herir`) que duele de forma sorda mientras cura. La curación tiene una constante de 48 h del cuerpo, unos 40 minutos simulados con 72× de compresión. Los golpes sangran. El golpe de un zombi infecta. |
| **Temperatura** | El aire, según el bioma: su temperatura base *t* da 2 + 22,5·*t* °C hasta *t* = 0,8 y 20 + 15·(*t* − 0,8) por encima. Resta 5 °C de noche y 3 °C con lluvia, y es −10 °C helándose en nieve polvo. La piel: 60 °C en lava, 50 °C ardiendo, 0 °C congelándose y la del agua (el aire menos 6, al menos 4 °C) nadando. Al tacto: fuego y lava a 60 °C, magma y hogueras a 50 °C, hielo y nieve a 1 °C, agua a 14 °C. |
| **Equilibrio** | La velocidad angular de la cabeza, del giro de sus ejes de un tic al siguiente, y la fuerza específica, de su aceleración. La gravedad de Minecraft es de 32 m/s²: sus aceleraciones se escalan por 9,81/32 para que una caída libre se sienta como tal. |
| **Propiocepción** | La lleva el esqueleto del cuerpo. El mod solo añade las articulaciones que el mundo frena, con su carga. |
| **Aire** | Falta con los ojos bajo el agua o la lava, o con la cabeza dentro de un bloque. Entonces sube el CO₂ y baja el oxígeno, y la red lo siente. El viento (más con lluvia y en el agua) enfría. |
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
| Asfixia dentro de un bloque | Frente y tronco |
| Un golpe (mob, jugador, flecha…) | La parte del cuerpo que mira al agresor, por altura y lado |
| Ahogarse o morir de hambre | No duele la piel: lo notan el aire que falta y el hambre |

Con tantas neuronas de dolor, la media de todo el cuerpo que la acción devuelve (`sentidos.dolor`) da solo de 0,02 a 0,05 para un golpe en una sola parte. Por eso el rótulo dice «¡le duele!» desde 0,02.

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

Un bot sostiene a otro cuando cierra una mano (los dedos pasan de 0,6) con la palma a menos de unos 55 cm del eje del tronco del otro, o cuando se lo pone en la mano `/cerebro sostener`. Mientras lo sostiene:

- el pecho del sostenido sigue a esa palma en cada tic, sin gravedad ni daño por caída;
- sus piernas no lo mueven;
- siente presión en el tronco, y el que sostiene, en la palma;
- ninguno de los dos empuja al otro, y la mano que sostiene no golpea al sostenido.

Lo suelta cuando abre esa mano (cierre < 0,3), cuando muere cualquiera de los dos, cuando se separan de golpe más de 3 m o cuando cambian de dimensión. En la mano de un recién nacido el cierre oscila alrededor de 0,5, así que, de momento, coger a otro es casualidad. Soltarlo también: se observó a Ana sostener a Beto un minuto y soltarlo al abrir la mano.

## Lo que se guarda

| Dónde | Qué |
|---|---|
| `config/cerebro.json` | Los parámetros (`dtMs` 50, `compresion` 72, `gradosPorPixel` 3, `ticsPorImagen` 2, `alcanceVista` 48, cada cuánto se guarda) y la lista de bots: nombre, escala, semilla, puerto, hilos, deglución y color. |
| `cerebros/NOMBRE/ultimo/` | El cerebro entero, con sus sinapsis, lo aprendido y su química, más el estado del cuerpo. Se guarda en cuatro ocasiones:<br>- cada 12.000 tics (10 minutos);<br>- con `/cerebro guardar`;<br>- al quitar el bot;<br>- al parar el servidor. |
| `world/` | El inventario y la posición del jugador de Minecraft, como los de cualquier jugador. |
| `logs/cerebro-NOMBRE.log` | Lo que escribe el proceso del cerebro. |

Un bot nuevo arranca del cerebro adulto `resultados/estado_adulto_<escala>_s<semilla>`. Si no existe, se desarrolla y se guarda ahí. Para eso `python -m cerebro.interfaz` acepta `--semilla`.

## Cuántas neuronas por bot

La escala decide a la vez cuánto ve el bot y lo deprisa que vive. Medido en un Ryzen 5 5600G (6 núcleos, 12 hilos):

| Escala | Neuronas | Segundos reales por segundo simulado (2 hilos) | Retina por ojo y tipo | Motoneuronas por músculo |
|---|---:|---:|---|---:|
| 1 % | 81.466 | 0,69 | 6 × 2 | 2 |
| **2 %** | **160.930** | **1,11** (0,74 con 3 hilos) | **8 × 3** | **2** |
| 5 % | 400.148 | 2,39 | 12 × 5 | 2 |

La recomendación es el **2 %**:

- **Es la misma red, más pequeña.** Conserva las 1.059 poblaciones y las 9.033 proyecciones del genoma, las 36 áreas corticales por hemisferio con todas sus capas, la química y los reflejos innatos. A esta escala 281 poblaciones (el 27 %) están en su tamaño mínimo.
- **Vive al ritmo de Minecraft.** Con dos bots, cada paso de 50 ms tardó de 47 a 54 ms con el equipo libre, y hasta 83 ms con el equipo cargado. Como el mundo espera al cerebro más lento, eso es entre el 60 % y el 100 % de la velocidad normal del juego.
  - Con el 5 % el mundo entero iría a menos de la mitad de velocidad.
  - Cuanto más deprisa vive un cerebro, más experiencia acumula por hora real.
- **Caben varios bots.** Cada cerebro usa 2 hilos y unos 175 MB de memoria; el servidor, unos 2,5 GB. En 12 hilos caben, en principio, 4 o 5 bots del 2 %, pero solo se han probado dos. Su cerebro adulto se desarrolla en unos 40 s.
- **Lo que se pierde** frente al 5 % es sobre todo vista: la retina de cada ojo tiene 8 × 3 campos receptores por tipo, de unos 15° × 30° de media. El bot distingue el cielo del suelo, manchas grandes y movimiento; otro bot a 3 m ocupa uno o dos campos.
- **Lo que no se gana subiendo al 5 %:** el cuerpo tiene el mismo número de motoneuronas por músculo, así que tiembla igual.
- **El 1 %** va más deprisa, pero su retina baja a 6 × 2.

Ninguna escala ha mostrado todavía una conducta aprendida: en «Lluvia», con la red del 5 %, no se aprecia aprendizaje ([INTERFAZ.md](INTERFAZ.md)). El tamaño fija cuánto puede ver y lo deprisa que vive el bot, no que vaya a aprender.

## Qué se ha comprobado

Con dos bots del 2 %, Ana (semilla 2) y Beto (semilla 3), en el servidor:

- **Arranque y reloj.** Fabric carga el mod y los seis parches. Los cerebros se conectan en unos 4 s y el paso sincronizado funciona. El tic medio del servidor es de 5,8 a 6,9 ms.
- **Vista.** Las imágenes de la retina muestran el paisaje, al otro bot y las propias manos. Las fotos muestran las marionetas.
- **El resto de los sentidos.** La observación lleva oído (con azimut y distancia), olfato, tacto, equilibrio, ambiente y medio interno.
- **Comer.** Al acercarle una manzana, el cerebro abrió la boca, la manzana entró y se la tragó, y el hambre bajó de 0,35 a 0,05. Con dos filetes, el registro dice «Beto se mete en la boca: filete» y «Beto traga: filete».
- **Dolor.** `/damage` duele en la parte que corresponde: «dolor 1.00 en tronco». Una caída duele en pies y piernas.
- **Muerte.** `kill` lleva a reaparecer y a `reanimar`, sin perder el cerebro.
- **Guardar y volver.** Al parar el servidor se guardan los cerebros y se cierran sus procesos. Al arrancarlo vuelven los dos bots, cada uno con su cerebro de `cerebros/NOMBRE/ultimo`.
- **Sostener.** Funciona con el comando y por casualidad, cuando Ana cerró la mano junto a Beto. Lo soltó al abrir la mano. Sosteniéndolo un minuto, ninguno golpea al otro.

Lo que **no** se ha comprobado:

- **Con un cliente de Minecraft de verdad**, porque aquí no había ninguno:
  - cómo se ve la marioneta;
  - el clic derecho de un jugador;
  - que el jugador invisible no deje ver su equipo.
- **Picar, usar bloques, poner bloques y lanzar objetos.** Los mecanismos están, pero el cerebro recién nacido no ha producido esos movimientos.
- **Andar.** Sin generador de la marcha, los bots no andan.

## Qué es aproximado, elegido o hipótesis

- **La vista** es un solo punto de vista para los dos ojos, sin disparidad, sin sombras proyectadas, sin texturas ni nubes. Las entidades que no son bots son cajas. La resolución (3° por píxel), el alcance (48 bloques) y las 10 imágenes por segundo son valores elegidos.
- **Los sonidos:** el espectro y la duración de cada uno se derivan de su nombre y su tipo (elegido). El nivel a 1 m sale del volumen de Minecraft.
- **Los olores y los sabores:** las etiquetas de olor, los perfiles de sabor, las toxinas y los gérmenes de cada comida son valores elegidos para que tengan sentido. La fruta y la miel son dulces, la carne asada es umami y salada, y lo podrido es amargo y con gérmenes. No salen de la base de conocimiento.
- **El cuerpo:** las medidas, los rangos articulares y la regla de la marcha (el pie que apoya no resbala) son parámetros elegidos. También lo son los umbrales de las manos (2,5 m/s para golpear, 0,6 de cierre para agarrar, 0,5 s para usar) y el equivalente de un golpe en tics de picar.
- **El dolor** de cada tipo de daño y las temperaturas del aire, de la piel y de los bloques son una correspondencia elegida.
- **Minecraft manda** en la vida y en la barra de comida: es una decisión para que sus reglas sigan valiendo. El medio interno del cuerpo las toma como su salud y sus reservas.
- **La compresión de 72** se eligió para que el día de Minecraft sea un día del cuerpo.
- **La voz** como nota de flauta es un convenio.

## Archivos del mod

En `minecraft-server/mod/src/main/java/cerebro/minecraft/`:

| Archivo | Qué hace |
|---|---|
| `CerebroMod.java` | Registra los eventos del servidor, el daño, el clic derecho y los comandos. |
| `Bots.java` | Los bots del servidor: nacer, quitar, el tic sincronizado y la configuración. |
| `Bot.java` | Un bot: su cerebro, su cuerpo, sus manos, su boca y sus sentidos. |
| `Cinematica.java` | El cuerpo articulado y la marcha. |
| `Vision.java` | El trazado de rayos de la retina. |
| `Sonidos.java` | Captura de sonidos y su espectro. |
| `Tablas.java` | Sabores, olores y luminancias. |
| `Marioneta.java` | El cuerpo visible. |
| `Comandos.java` | `/cerebro`. |
| `Config.java` | `config/cerebro.json`. |
| `ProcesoCerebro.java`, `Conexion.java` | El proceso de Python y el protocolo TCP. |
| `ConexionSimulada.java` | La conexión de red sin cliente. |
| `Ganchos.java`, `mixin/` | Los parches de Minecraft. |
