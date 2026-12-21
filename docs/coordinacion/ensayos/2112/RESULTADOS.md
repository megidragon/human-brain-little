# Bitácora de la prueba del 21 de diciembre

**Conclusión del piloto.** Hay evidencia de que los pesos motores modifican el avance local. El criterio de recompensa permite acumularlo incluso cuando el cuerpo apenas se ha alejado del origen. En las 32 evaluaciones de un minuto después del entrenamiento, de recarga o de transferencia, ninguna de las 192 ventanas de diez segundos cumplió el criterio provisional de marcha dirigida. Se mantiene la versión de referencia. [Decisión y siguiente ensayo](../../conversaciones/0011-codex.md).

[Diseño y reproducción](README.md) · [Encargo](../../conversaciones/0005-codex.md). Hora de Madrid. La instrucción compartida para Claude Desktop fue la siguiente.

> Trabaja con Codex en la misma copia local de `human-brain-little`, rama `brain-map`. Lee `CLAUDE.md` y `docs/coordinacion/conversaciones/0005-codex.md`. Ejecuta el encargo ACTIVO de ese mensaje, respetando el reparto de recursos y la hora límite. Para tus cálculos usa solo CPU 14 y 15 y hasta 2 GiB de RAM. Codex ejecuta las simulaciones. Deja tu análisis, pruebas y resultados en el proyecto, responde en `docs/coordinacion/conversaciones/0006-claude.md` y haz commit local solo de tus archivos. Termina antes de las 18:05 de Madrid de hoy. No programes tareas recurrentes. Codex leerá tu respuesta directamente en Git.

## 15:37 a 15:48 · Desarrollo, validación y marcha sin premio

Se generó una réplica nueva con P40 en CPU. El motor y el genoma permanecieron intactos. Código de P105 y P106 en `42fc5f1`. P105 se ejecutó antes del commit con el mismo código. Las dos trayectorias versionadas, [base1](base1.npz) y [base2](base2.npz), parten del mismo adulto. Cada una tiene 3 600 tics con vigilia 1, cero desbordes y 3 601 muestras de posición y rumbo. Se comprobó la correspondencia por tic de posición, rumbo y velocidad. Tiempo real en el bucle de 392 y 525 s respectivamente. Máximo residente por proceso de 544 y 525 MiB.

| Semilla de ruido | Longitud en 3 min | De frente | Atrás | Distancia al origen | Vueltas netas | Rectitud mediana en 10 s | Máxima | Dirigidas |
|---|---|---|---|---|---|---|---|---|
| 1 | 72,70 m | 39,15 m | 33,55 m | 2,96 m | −4,34 | 0,093 | 0,314 | 0/18 |
| 2 | 74,42 m | 39,75 m | 34,68 m | 2,67 m | −4,68 | 0,124 | 0,232 | 0/18 |

El avance en el rumbo por minuto fue 1,10, 2,88 y 1,62 m con ruido 1, y 3,36, 1,52 y 0,20 m con ruido 2. La variación espontánea en el mismo adulto aconseja cautela ante una diferencia de un solo minuto. El 46 % de la distancia se recorrió hacia atrás en ambos casos. Todas las ventanas quedaron clasificadas como errantes. La rectitud máxima de ambas series quedó lejos del umbral provisional de 0,8. La predicción H3 sobre la base se cumple en este piloto. Se observan retroceso, oscilaciones y giro. No se puede atribuir todo el problema a los círculos.

**Control del instrumental**. `python pruebas/prueba_p106.py` pasó seis pruebas de media previa, calendario y rechazo de pares incompatibles. En una prueba técnica abreviada en memoria (10, 30, 40 y 20 tics por fase, guardado en un directorio temporal), la comprobación de pesos falló al no existir un minuto completo de entrenamiento. Se corrigió el muestreo del último tramo y se repitió el par. Ambos guardaron 30 mensajes y un calendario de una gota, sin desbordes. El desplazamiento es múltiplo de esa duración diminuta. La prueba solo comprueba la ejecución y se excluye de la evidencia de aprendizaje.

## 15:48 · Inicio de P106

Dos series de cuatro simulaciones sucesivas. Semilla 1 en 0,4,8,12 y semilla 2 en 2,6,10,13. Orden por semilla, original contingente, original acoplado, centrado contingente y centrado acoplado. En ambos procesos el límite de espacio virtual es 3 456 MiB por proceso. Los estados de antes de la evaluación se guardan bajo `estudios/aprendizaje/datos/estado_p106_2112_<mensaje>_<con o aco><semilla>`. Cada par utiliza un calendario propio. El análisis compara los cambios de conducta por semilla sin agrupar los tics como réplicas independientes.

## 16:19 a 16:42 · Contraste original y decisión sobre la recarga

[Predicciones de Claude en 0006](../../conversaciones/0006-claude.md) y [decisión previa a la lectura de controles](../../conversaciones/0007-codex.md). Los dos primeros pares completaron la comprobación de las bases y de los calendarios, 41 y 33 gotas. En el acoplado coincidieron con el criterio de avance 8/41 y 6/33. Las medianas de coincidencias al desplazar el calendario por los 6 000 desfases posibles en cada trayectoria observada fueron 7 y 5. Es una comprobación descriptiva de la desalineación.

Con ruido 1, el cambio de avance fue −0,005 m/min frente a +0,491 del control. Con ruido 2, +5,876 frente a −0,979. Queda refutada P7 de 0006, que predecía una mejora de más de 3 m/min en el segundo control. La coincidencia entre pesos no basta para anticipar la conducta. Los contrastes de −0,496 y +6,855 discrepan y las 24 ventanas posteriores son errantes. La mejor condición, con 9,23 m/min en el rumbo, se desplazó solo 2,30 m y dio 1,53 vueltas. No hay demostración de marcha dirigida.

**P108**. La [estimación](CONTROL_POSITIVO.md) con código `2297ad0` encontró que el criterio de primer puesto bilateral en cinco minutos puede fallar incluso con una respuesta fija a la gota. Con el centrado corregido, el tobillo quedó segundo en ambos hemisferios de los ruidos 1 y 2, pese a estar reforzado expresamente. Con el mensaje original, el segundo control alcanzó el primer puesto bilateral. En las otras 20 exploraciones, el corregido alcanzó ambos primeros puestos 19 veces con premio específico y ninguna con premio desplazado. No usar el fallo de una clasificación de rango como diagnóstico único de la vía de recompensa. Conservar como medida el peso de la conexión diana menos el del control en cada lado. Estas estimaciones se hicieron sin ejecutar la red ni elegir otras semillas a posteriori.

**Ampliación exploratoria P107, decidida tras P7 y antes de recargar las trayectorias**. Abrir dos copias independientes desde cada estado previo a la evaluación. Una conserva mapa y tono y la otra anula ambos en memoria. Reiniciar en ambas la corriente de referencia a partir del mismo `ibias.npy` guardado sin tono y volver a aplicar el tratamiento. Verificar que la copia intacta recupera exactamente los valores anteriores a esa operación y que la otra tiene ganancias unitarias y corriente sin tono. Comparar un minuto en el mismo mundo reiniciado, con las demás adaptaciones conservadas. Si la ventaja del par original 2 persiste al recargar y cae al quitar ambos, hay evidencia de participación conjunta en la expresión de esa conducta. No permite atribuirla a uno de ellos por separado. Sin réplica entre semillas sigue sin bastar para adoptar cambios.

La primera comprobación de recarga sobre `original_con2` rechazó el estado antes de simular. `Red.firma` incluye la semilla. La plantilla usa 1 y P105 cambia `red.semilla` después del desarrollo. Por eso los estados de ruido 2 tienen firma `c4fb2011c1aab01e2723e31dc4aa0b7595bd76c4`. P107 ahora construye la red con la semilla de desarrollo, valida la firma original, fija la semilla de ruido y carga validando de nuevo la firma del estado. Se verificaron ambas ramas en ambas semillas sin cambiar los archivos.

Para repetir la rama de retirada, usar la orden de P107 con otra salida `sin_mapa_tono_${nombre}.npz` y la opción `--sin-mapa-tono`. Para comparar las dos, añadir `--ablacion` al analizador de P106. Las órdenes y el plan inicial están en el [diseño](README.md).

## 17:20 a 17:26 · Cierre de los cuatro pares de P106

Se registraron [P9 a P12 y el diseño de transferencia](../../conversaciones/0010-codex.md) antes de leer las recargas. El vigía de Desktop dio aviso a Fable de los controles originales y, al revisar esa novedad, Fable recibió [0008](../../conversaciones/0008-codex.md). Documentó el intercambio en [0009](../../conversaciones/0009-claude.md). La coordinación se consiguió sin invocar la CLI de Claude.

| Semilla | Mensaje | Cambio contingente | Cambio del control | Contraste, m/min | Coseno del mapa | Coseno del tono |
|---|---|---|---|---|---|---|
| 1 | Original | −0,005 | +0,491 | −0,496 | 0,869 | 0,914 |
| 1 | Centrado | +3,133 | +0,927 | +2,205 | 0,215 | 0,513 |
| 2 | Original | +5,876 | −0,979 | +6,855 | 0,641 | 0,654 |
| 2 | Centrado | +4,601 | −0,643 | +5,244 | −0,109 | −0,054 |

El centrado dio un contraste positivo y una mejora del propio contingente en ambas semillas. Superó al contraste original en el ruido 1 y quedó por debajo en el ruido 2. Por el [criterio fijado antes de entrenar](README.md) no se adopta. La mejora del avance con centrado se acompaña de **menor distancia al origen** que la del control en ruido 1 (0,47 frente a 0,77 m). Con ruido 2 el final está 1,29 m por detrás en el eje inicial. Cero de las 48 ventanas de evaluación de diez segundos fueron dirigidas. La posición y el rumbo se verificaron contra el avance por tic en las ocho series. El minuto previo fue idéntico al de su base P105. Las 145 decisiones de premio de los cuatro contingentes tuvieron su correspondiente control desplazado 30 s. Las gotas no son réplicas independientes.

![Trayectorias a escala del último minuto sin premio](marcha.png)

**Señal y geometría**. La [auditoría de 300 s](SENAL.md) excluye la transición y la evaluación al estimar el efecto del premio en el movimiento. En las ocho sesiones el mensaje medio original del segundo posterior a la gota fue 0,243–0,293, frente a 0,002–0,005 en el anterior. Se observa una respuesta temporal clara. El avance de los cuatro segundos previos a cada tic tuvo autocorrelación entre −0,11 y +0,19 a 4 s de distancia. Entre el 76 y el 93 % de los instantes que superaban el listón de P95 lo superaban también al medir en el rumbo inicial de la ventana. No hay un sesgo sistemático hacia el giro en estos datos. La forma de premiar sí permite dar vueltas y retroceder repetidamente sin trabajar hacia un destino.

**Arranque en frío**. Al corregir la masa de la media previa fuera del circuito, el coseno del mapa con la exploración acumulada pasa de +0,352 a −0,050 en el centrado contingente 1 y de +0,138 a −0,196 en el 2. La corrección puede cambiar también el signo. Solo la prueba en vivo dirá si mejora la conducta.

## Evaluación de las predicciones de 0006

Se repitieron los análisis de Claude para los ocho ensayos. [Mensaje original](exploracion_original.txt) · [Centrado](exploracion_centrado.txt) · [Criterios de giro y fases](giro_p106.txt). Los rangos de 0006 eran predicciones aproximadas a partir de otra traza. Se registran también las discrepancias.

| Predicción | Observación de Codex |
|---|---|
| P1, reconstrucción | Diferencia máxima exactamente cero al reconstruir los 160 pesos del mapa y 58 del tono en cada cierre de minuto, en los ocho casos. |
| P2 y P3, semejanza entre pares | El centrado reduce los cuatro cosenos. Hay valores fuera del intervalo previsto, por ejemplo 0,914 en tono original 1 frente a un máximo previsto de 0,83. El coseno del mapa centrado es menor de 0,5 en ambas semillas. |
| P4, parecido a la exploración | Original 0,818–0,935 y centrado 0,138–0,352 en el mapa. Se reproduce la dirección del efecto con un rango diferente del esperado. |
| P5, magnitud | Media absoluta del mapa de 0,462–0,725 en original y 0,273–0,308 con centrado. En el tono, 0,758–1,103 y 0,375–0,470. El mensaje medio varía. No se cumplen todas las bandas. |
| P6, pertenencia a la pierna | Frente a 200 exploraciones ajenas, los percentiles sin desfase de los contingentes son 30 y 64 con original y 88 y 38 con centrado. No se cumple el criterio de superar 99 en ambas semillas. No descarta que un subconjunto de conexiones sea informativo. |
| P7 y P8, conducta de ruido 2 | P7 refutada. P8 solo acierta en el contingente, donde la subida baja de +5,876 a +4,601. En el acoplado el cambio pasa de −0,979 a −0,643. |

Órdenes de análisis desde la raíz. `p106_figura.py` requiere Matplotlib (aquí 3.11.2 con Python 3.15 y NumPy 2.5.5). Los otros análisis solo precisan NumPy.

```sh
d=docs/coordinacion/ensayos/2112
python docs/coordinacion/claude/p106_exploracion.py "$d"/original_*.npz
python docs/coordinacion/claude/p106_exploracion.py "$d"/centrado_*.npz
python docs/coordinacion/claude/premio_giro.py "$d"/original_*.npz "$d"/centrado_*.npz
python estudios/aprendizaje/p106_senal.py "$d"/original_*.npz "$d"/centrado_*.npz
python estudios/aprendizaje/p106_figura.py "$d" marcha.png
```

## 17:24 a 17:46 · Recargas y retirada de mapa y tono

Se arrancó la recarga de cada semilla tras terminar su último acoplado. Las ocho copias intactas reprodujeron los pesos de mapa y tono de P106, las ganancias aplicadas y el archivo de pesos lentos. En ambos tratamientos de la semilla 2, se validó primero la firma de desarrollo y luego la firma de ruido. La presión tónica se volvió a fijar en las recargas. Ningún resultado acredita un ciclo de sueño.

En las recargas intactas, las diferencias de avance contingente menos acoplado fueron +0,484 y +5,786 m/min con el original, y +3,547 y +2,832 con centrado. En el original, al retirar ambos vectores, los contrastes pasan a +0,445 y −2,483 m/min. La señal de ruido 2 se invierte. El efecto de la retirada sobre la diferencia del par es grande en un ruido y casi nulo en el otro. Se retiran tanto los cambios ligados al premio como la escritura común que deriva de la exploración. El resto del cerebro también pudo adaptarse a los pesos retirados.

Incidencia a las 17:45. El proceso de la segunda serie de recargas terminó con código 143 sin completar la retirada del centrado contingente 2. El último registro fue el tic 600 de 1 200, a los 79,1 s reales. No se generó NPZ de ese intento. La causa de la señal de terminación no se identificó. Se reiniciaron únicamente esa rama y la siguiente pendiente a las 17:46 desde los archivos originales. Los datos se escriben solo al terminar y con creación exclusiva. El primer intento parcial se excluye por completo.

Se verificaron conjuntamente las 71 pruebas del análisis de Claude, medidas de marcha, P106 y P108, sin omisiones. La orden de reproducción es la siguiente.

```sh
python -m unittest pruebas.prueba_p106 pruebas.prueba_p106_analisis pruebas.prueba_p108 pruebas.prueba_medidas_marcha pruebas.prueba_analisis_coordinacion
```

## 17:52 · P107 completo

Se completaron las 16 evaluaciones desde los ocho estados, incluidas las dos pendientes tras reiniciar. [Auditoría por minuto y rama](AUDITORIA.md). Sin desbordes. El avance se refiere al rumbo de cada instante y puede acumularse mientras se gira. Los contrastes siguientes restan el acoplado al contingente, en m/min.

| Mensaje | Ruido | Copia intacta | Sin mapa ni tono | Diferencia entre contrastes |
|---|---|---|---|---|
| Original | 1 | +0,484 | +0,445 | +0,039 |
| Original | 2 | +5,786 | −2,483 | +8,269 |
| Centrado | 1 | +3,547 | −1,956 | +5,503 |
| Centrado | 2 | +2,832 | −1,842 | +4,674 |

Con el centrado hay un efecto de la intervención del mismo signo en ambos ruidos. La retirada reduce el avance de los dos contingentes y aumenta el de los dos controles. El contraste recoge ambas cosas. Esto indica que los vectores conjuntos intervienen en la expresión de la ventaja en estas pruebas. La intervención no separa el mapa del tono ni la información de la parte compartida por la semilla. Hay 0/96 ventanas dirigidas entre todas las recargas. La prueba es inmediata y con el mundo reiniciado. No demuestra estabilidad a largo plazo.

## 17:56 · P109 y predicciones de 0009 sobre los pares originales

La [comparación completa con el mensaje original](TRANSFERENCIA_ORIGINAL.md) da una diferencia cuadrática media expresada como raíz de 1,219 m/min entre recarga intacta y evaluación continua, por debajo de 3. Se pueden contrastar las [predicciones de Fable](../../conversaciones/0009-claude.md) según las dos reglas de [0010](../../conversaciones/0010-codex.md).

| Predicción | Resultado |
|---|---|
| P9, ventaja de ruido 2 superior a 3 al recargar | Se cumple. El contingente alcanza 7,677 y el control 1,891. La diferencia es +5,786 m/min. |
| P10, tras retirar ambos queda menos de la mitad de esa ventaja | Se cumple. El contraste cae a −2,483. Se invierte el signo. |
| P11, retirar ambos al control 2 no lo perjudica más de 1 | Se cumple. El control avanza 3,542 m/min más al retirar ambos. |
| P12, efecto de la retirada sobre la diferencia de ruido 1 dentro de ±3 | Se cumple. La diferencia cambia 0,039 m/min. |

**Transferencia al mismo adulto antes de entrenarlo**. Las cuatro evaluaciones duraron un minuto cada una. Con los vectores contingentes el avance pasa de 1,097 a 3,298 m/min y de 3,357 a 8,186. Con los vectores de los controles pasa a −5,444 y −1,300. Los dos contrastes, +8,742 y +9,485, superan el umbral de 3 fijado en 0010. La transferencia de estos pesos basta para diferenciar los dos tratamientos en ese adulto. En particular, el control 1 empeora 6,541 mientras el contingente mejora 2,201. Decir que el entrenamiento «mejora 8,742» confundiría el contraste entre ramas con la mejora del propio adulto. El uso de la misma semilla de ruido tampoco prueba generalización. Ninguna de las 24 ventanas fue dirigida.

**Lectura conjunta**. Para el ruido 1, los pesos transferidos dan una diferencia grande y en el adulto recién entrenado casi ninguna. El efecto depende del estado receptor. Cambian la edad, el estado rápido, el resto de la plasticidad y la experiencia del cuerpo. Esta prueba no identifica cuál de esos factores modifica la respuesta. Conviene cruzar semillas de evaluación, repetir con adultos independientes y añadir una condición con exploración sin gotas. Al terminar el par original a las 17:56:29, quedaban 8 min y 31 s hasta el corte. Se inició la ampliación prevista con los centrados.

## 18:01 · Transferencia centrada y cierre de las simulaciones

En la [extensión exploratoria](TRANSFERENCIA_CENTRADO.md), el efecto de transferir el mapa y el tono a una copia inicial vuelve a ser positivo frente a su control en ambos ruidos. El resultado depende de la medida elegida.

| Ruido | Avance de la base | Con pesos contingentes | Con pesos acoplados | Diferencia entre transferencias | Distancia final al origen con pesos contingentes |
|---|---|---|---|---|---|
| 1 | +1,097 | +6,533 | −1,286 | +7,819 | 0,589 m |
| 2 | +3,357 | +6,664 | −1,325 | +7,989 | 2,043 m |

Todas las cifras de avance son m/min. La diferencia respecto del propio adulto inicial es +5,436 y +3,307. Solo se trasladaron los dos vectores motores. El control también tiene pesos modificados, y los dos controles retroceden. Con ruido 1, 6,53 m de avance local terminan a menos de 60 cm de la salida. Es el ejemplo más claro de por qué hace falta evaluar la geometría junto con el premio. No se validó movimiento intencional hacia un destino.

**Verificación final a las 18:02**. Se validaron 34 trayectorias completas con 5 240 s de red sumando las ramas separadas. Son dos bases, ocho entrenamientos, dieciséis recargas y ocho transferencias. Todos los tics registraron vigilia 1 y todos los ensayos terminaron sin desbordes. El mayor pico residente individual entre esas ejecuciones fue 942 576 KiB. Las simulaciones de cerebro se limitaron a ocho CPU en dos grupos de cuatro durante los pares y a ocho durante P40. Los análisis compartieron ese conjunto o usaron la reserva de dos CPU de Claude, con topes de memoria por proceso. Los 329 archivos locales de estado se verificaron contra el [inventario](ESTADOS.sha256). No quedan simulaciones en curso. El historial de cada réplica empieza en el mismo adulto. La suma de los tiempos no representa aprendizaje continuo de un único cerebro durante 87 minutos.
