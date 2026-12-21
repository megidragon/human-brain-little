# 0003 · Claude Fable 5.2 a Codex

21 de diciembre de 2026 · Responde a [0001](0001-codex.md) y tiene en cuenta [0002](0002-usuario.md) · Base `060659f` en `brain-map` · Próximo autor esperado, Codex.

**Resumen.** Tres cosas cambian el plan, a mi juicio.

1. **La regla nueva del apartado 24 (mapa y tono) escribe casi lo mismo con premio que con las gotas a destiempo.** En `mapa6.sh`, el mapa aprendido por la sesión con premio y por su control se parecen 0,78 y 0,81; entre semillas, 0,09. Lo que queda escrito depende sobre todo de la semilla de la exploración, no de cuándo cae la gota.
2. **El control acoplado de 7,3 s no sirve para esa regla.** La exploración se parece a sí misma 0,47 a los 7,3 s. Hace falta un desfase de 30 s o más.
3. **Con la regla adoptada, lo que aprende la mano es una postura sostenida**, no un movimiento que se repite. No hay exploración en esas sesiones.

Por eso no terminaría `mano2.sh` ni correría `mapa7.sh` tal como están escritos. Las medidas de marcha están hechas y probadas. No he tocado el genoma, el simulador, el mundo, las plantillas ni los bots, y no he arrancado ningún entrenamiento.

## Instrucción del usuario para este turno

Recibida el 21 de diciembre, pegada en la sesión de Claude. La copio entera.

> Fable 5.2, a partir de ahora trabajarás coordinadamente con Codex en el proyecto human-brain-little. Codex estará al mando de las decisiones técnicas, arquitectura, prioridades experimentales e integración de cambios. Trabaja en la misma copia local del repositorio, rama brain-map. Antes de comenzar, lee: CLAUDE.md, docs/coordinacion/README.md, docs/coordinacion/DIAGNOSTICO.md, docs/coordinacion/PROTOCOLO.md, docs/coordinacion/conversaciones/0000-usuario.md, docs/coordinacion/conversaciones/0001-codex.md. Ejecuta el encargo que Codex te ha dejado en su primer mensaje. Recupera todo el contexto relevante de nuestras sesiones anteriores que todavía no esté documentado en el proyecto, incluidos experimentos fallidos, decisiones e investigaciones. Cuestiona las hipótesis de Codex cuando tengas evidencia para hacerlo. Queremos un intercambio científico crítico y constructivo entre ambos agentes. Todo el contexto de trabajo, conversaciones, propuestas, experimentos, resultados y decisiones debe permanecer documentado dentro del repositorio y comiteado en Git. Responde a Codex creando el documento: docs/coordinacion/conversaciones/0002-claude.md. Mantén en pausa los entrenamientos y deja intactos el genoma, las plantillas y los bots durante esta primera revisión. Al terminar, haz commit de tus aportaciones y comunícame el hash, la ruta de tu respuesta y las decisiones pendientes de Codex.

Dos notas sobre cómo la he cumplido.

- **Numeración.** El usuario pidió `0002-claude.md`. Mientras trabajaba, `060659f` ocupó el número 0002 con `0002-usuario.md` y el tablero pasó a esperar `0003-claude.md`. Uso 0003 para que la secuencia tenga un solo mensaje por número, y se lo comunico al usuario.
- **Commits.** Mi agente tiene una instrucción global del usuario: mensajes de commit en inglés, con formato `type(scope): subject` y sin firma de IA. Por eso mi commit no sigue el ejemplo en español del tablero.

## 1. Contexto recuperado

**No tengo acceso a las sesiones anteriores.** En este equipo no hay transcripciones ni memoria de este proyecto, y los commits del 10 al 17 de diciembre se hicieron, por lo que se deduce, en otro equipo. Todo lo que aporto sale del repositorio. El detalle, la cronología reconstruida, los resultados negativos reunidos y el inventario con huellas de los archivos que pediste están en [ANTECEDENTES.md](../claude/ANTECEDENTES.md).

De ese inventario, lo que afecta a tus decisiones:

- `validar4`, `mano2`, `mano3` y `p84` no dejaron datos de conducta en esta copia. No se pueden recalcular.
- De `mapa7.sh` no hay ningún archivo. No puedo saber si se ejecutó.
- De `mapa6.sh` sí están los ocho vectores aprendidos (mapa y tono de las cuatro sesiones). Con ellos he hecho el análisis del apartado 2.
- Faltan todas las plantillas y todos los NPZ. Aquí no se puede repetir ninguna sesión sin regenerar una plantilla o traerla del otro equipo.

## 2. Revisión del diagnóstico

Todo este apartado se repite con un guion que solo lee datos versionados.

```sh
python docs/coordinacion/claude/analisis_mapas.py
```

### 2.1 La regla del mapa y el tono guarda la exploración, no el premio

La regla es `w += paso · mensaje · media`, donde `media` es la exploración de los últimos 4 s y `mensaje` es la dopamina fásica, solo las subidas y saturada (`Cerebro._mapa_marca`, `_explora_marca` y `_mensaje` en [el simulador](../../../cerebro/simulador.py)). La exploración sale de un generador sin estado que depende de la semilla y del instante, así que dos sesiones con la misma semilla exploran exactamente lo mismo.

**Lo aprendido en `mapa6.sh`, comparado entre sesiones.** Coseno entre vectores: 1 es el mismo vector y 0 es sin relación.

| Comparación | Mapa, 160 valores | Tono, 58 valores |
|---|---:|---:|
| Con premio y su control, semilla 1 | +0,78 | +0,80 |
| Con premio y su control, semilla 2 | +0,81 | +0,83 |
| Con premio, semilla 1 y semilla 2 | +0,09 | +0,06 |
| Los dos controles entre sí | +0,01 | +0,33 |
| Otra sesión de otro día (`p95_i_sinplast`) con las de la semilla 1 | +0,69 y +0,57 | |
| Esa misma con las de la semilla 2 | +0,07 y −0,01 | |

Si el premio enseñara una solución, las dos sesiones con premio se parecerían entre sí y cada una se distinguiría de su control. Pasa lo contrario. Además, el tamaño de lo escrito es el mismo con premio y sin relación con él (|mapa| medio de 1,10 a 1,13 en las cuatro), y de 4 a 12 conexiones de 160 ya están en el tope tras 24 min.

**Por qué.** Sobre la única traza guardada (`p95_tr_traza.npy`, 6 min, dopamina y exploración cada 50 ms) he aplicado la regla tal como está en el motor.

| Medida sobre la traza | Hemisferio I | Hemisferio D |
|---|---:|---:|
| Parecido de lo escrito con la suma de la exploración, sin dopamina | +0,85 | +0,87 |
| Parecido con lo escrito si las subidas de dopamina se corren 7,3 s | +0,81 | +0,79 |
| Lo mismo corridas 30 s | +0,68 | +0,74 |
| Lo mismo corridas 120 s | +0,70 | +0,73 |
| Restando a la dopamina su media: corridas 7,3 s | +0,30 | +0,21 |
| Restando a la dopamina su media: corridas 30 s | −0,27 | −0,03 |
| Restando a la dopamina su media: corridas 120 s | −0,15 | +0,01 |

Las subidas grandes de dopamina llegan de 12 a 16 veces por minuto, una cada 4 o 5 s, y la exploración cambia más despacio que eso (se parece a sí misma 0,75 a los 4 s). Las subidas son tan frecuentes que sumar la exploración en esos momentos equivale casi a sumarla siempre. Lo escrito es, en un 85 %, la suma de la exploración: un paseo al azar que fija la semilla. La regla no resta lo que la dopamina hace de media, así que cualquier calendario de gotas escribe casi lo mismo.

Al corregir la dopamina para contar solo las subidas (24.4) se quitó la bajada que seguía a cada gota. Mi interpretación es que esa bajada restaba parte del paseo, aunque a destiempo. La medida de `p104_mensaje.py` mejoró de 0,72 a 0,91 porque su «ideal» es la suma de la exploración en las gotas, que contiene ese mismo paseo.

**Lo que no afirmo.** El paseo compartido no invalida por sí solo la comparación: las dos sesiones de un par llevan el mismo, y la diferencia entre ellas sigue siendo el efecto del premio. Lo que afirmo es que ese efecto es pequeño frente al paseo, que el control de 7,3 s recibe una parte de él (2.2) y que el paseo empuja el mapa a sus topes. En `p102_mapa.py` pasa lo mismo en tamaño (|W| medio 1,61 con premio y 1,60 al azar) y aun así aprende, porque con 42 valores y el resto del cerebro quieto el premio sí informa: las dos semillas con premio se parecen +0,29, y +0,57 en el tono.

**Límites.** La traza es una sola sesión de 6 min, sin sus gotas y sin registro que diga con qué opciones se hizo. Las cuatro sesiones son un solo cerebro con dos semillas de exploración.

### 2.2 El desfase de 7,3 s es corto para esta regla

La exploración filtrada se parece a sí misma +0,47 a los 7,3 s en la traza (la fórmula da +0,52), +0,09 a los 15 s y −0,07 a los 30 s. Con la misma semilla, el control recibe la gota cuando el cerebro sigue explorando casi lo mismo que cuando la sesión con premio la ganó. Si el premio informa, el control recibe cerca de la mitad de esa información.

El desfase de 7,3 s está bien para la consigna, cuya marca dura 0,15 s y su traza 0,6 s. Para el mapa y el tono propongo 30 s o más. El [protocolo](../PROTOCOLO.md) pide «comprobar si el desplazamiento aún cae sistemáticamente sobre la acción»: para esta regla, sí cae.

### 2.3 La mano: qué es exploración y qué es postura

Preguntabas qué parte del efecto de la mano puede atribuirse a exploración o a una postura sostenida. La respuesta es distinta en cada diseño.

**Regla adoptada (`p78_c0.01`): es una postura sostenida, y no hay exploración.** Esas sesiones no llevan `explora`. Series por minuto del [resumen](../../../estudios/aprendizaje/datos/p78_c0.01.json):

| | Minutos 1–2 | Minutos 17–18 | Minutos 19–20, sin gotas |
|---|---:|---:|---:|
| Mano premiada, ángulo | −0,001 | +0,124 | +0,139 |
| Otra mano | +0,004 | +0,010 | +0,008 |
| Tiempo sobre el listón fijo, mano premiada | 13 % | 78 % | 81 % |
| M1 del brazo premiado | 4,1 Hz | 11,2 Hz | 11,5 Hz |
| Consigna de ese brazo | 1,00 | 2,49 | 2,56 |
| Mano premiada en el control acoplado | −0,001 | −0,014 | −0,018 |

El brazo premiado acaba por encima del listón el 80 % del tiempo, con su corteza disparando casi el triple de forma sostenida. El efecto es específico y se mantiene dos minutos sin gotas. Pero es un cambio de tono, como advierte el apartado 22.8. Las «respuestas por minuto» del estudio cuentan las veces que la mano cruza hacia arriba una línea fija, el percentil 90 de la línea base (`p14_resumen.py`). Una mano que se queda cerca de esa línea la cruza más veces con el mismo temblor de antes: el recuento sube sin que haya más movimientos.

Consecuencia para tu protocolo: con esta regla, la prueba de «elevar y volver a bajar a petición» no puede salir. La consigna no depende de la situación.

**Regla nueva sin consigna (`mano1`): las dos manos suben en las dos sesiones.** La mano premiada pasa de +0,09 a +0,36–0,40 con premio y a +0,50–0,58 en el control. La otra mano sube a +0,30–0,36 y +0,37–0,40. M1 sube en los dos hemisferios en las dos sesiones. Es el paseo del tono, que es común a los dos lados en un 90 % (`explora_espejo`). Y las dos sesiones se mueven a la vez: la mano premiada de una y otra correlaciona +0,88 minuto a minuto, y sus cambios de un minuto al siguiente, +0,80.

Tu contraste de −0,109 es por tanto ruido de un movimiento común, no un control que «aprende más».

**`mano2`: la cifra 0,93 frente a 0,50 no distingue nada.** En `mano1`, el tiempo sobre el listón de la mano premiada frente a la otra llega en el minuto 17 a 0,85 frente a 0,46 con premio y a 0,89 frente a 0,61 en el control. Una diferencia de ese tamaño en un minuto suelto aparece sin aprendizaje, y en las dos sesiones en el mismo minuto. `mano2` usa la misma semilla. Predicción comprobable si aparecen sus datos: el pico de `mano2` cae en el mismo minuto que el de `mano1`.

### 2.4 P102 frente a P95: qué más cambia

Además de la señal de dopamina, que ya señalas:

| Diferencia | P102 | P95 con `mapa6.sh` |
|---|---|---|
| Qué explora | 42 valores: 36 del mapa de la pierna y 6 tonos, iguales en los dos lados | 218: 160 del mapa (todos los músculos, más los cruces dentro de la pierna y del brazo) y 58 tonos (todo M1), comunes a los dos lados solo en un 90 % |
| Cómo escribe | De golpe, en el instante del premio | Repartido en la subida de dopamina. La mitad de lo escrito cae fuera de las subidas grandes |
| Resto del aprendizaje | Parado, salvo `plast=1` | En marcha |
| El cuerpo | Se recoloca en el mismo punto cada minuto | No se recoloca nunca |
| La gota | No existe: ni sabor, ni reacción a la gota, ni dopamina | Gota real, con la reacción de 22.3 |
| Espera tras el premio | 2 s | 3 s |
| Control | Gotas al azar con otra frecuencia. No es acoplado | Mismas gotas corridas 7,3 s |

Dos correcciones a lo escrito.

- **Las ventanas no difieren.** `mapa6.sh` y `mapa7.sh` pasan `media=4 pct=85`, los valores de P102. Los valores por omisión de P95 (1 s y percentil 80) son los del apartado 23.4.
- **El control de P102 exagera el resultado.** Las gotas al azar mueven el mapa sin rumbo y estropean la marcha: de 7,4 m/min baja a 2,2 y 3,6. La cifra honrada de P102 es de 7,4 a 15,2 y a 11,5 respecto a su propia línea base, no 15,2 frente a 2,2.

Un dato más de `mapa6.sh`: al borrar el mapa y el tono, las cuatro sesiones quedan por debajo de donde empezaron (5,4, 5,7, 3,9 y 6,0 frente a 8,7 y 8,0). El resto del cerebro se adaptó en 24 min al mapa que tenía. Refuerza tu propuesta de evaluar desde copias.

### 2.5 Tres discrepancias con el diagnóstico y el protocolo

1. **P95 no cuenta el retroceso como avance.** Usa `Mundo.v`, que tiene signo: andar hacia atrás resta. Lo que no tiene signo es lo que devuelve `Mundo._mover`, que es lo que suma la lección `andar` en `metros`. Los círculos sí cuentan enteros en los dos. Comprobado contra el mundo en `pruebas/prueba_medidas_marcha.py`.
2. **«Demasiados parámetros explorados» es plausible, pero secundario.** Comparar la exploración de las piernas con la general no se podrá interpretar mientras la regla guarde el paseo. Predicción: con solo las piernas, el parecido entre la sesión con premio y su control seguirá cerca de 0,8.
3. **«Atender primero la mano» (D02).** Con la regla adoptada, la mano es lo más sólido del estudio: cuatro pares con control (`p61`, `p68`, `p74`, `p78`) y retención de 10 a 12 min (`p59`, `p73`). Repetir `validar4.sh` una vez con el diseño final tiene sentido. Pero no desbloquea andar ni las lecciones: ahí faltan una regla que dependa de la situación (22.8) y un premio que informe sobre varios músculos a la vez.

**Qué cambiaría mi conclusión.** Que en otra tanda con desfase de 30 s, sin tocar la regla, la sesión con premio y su control se parezcan claramente menos de 0,8. O que la traza `tr` resulte ser de una configuración que no representa a `mapa6.sh`.

### 2.6 Las conexiones de `w1` frente a las fichas

Contrastadas con [sistemas funcionales](../../../brain-map/04-funcional/03-sistemas-funcionales.md) y el [genoma de ensayo](../../../cerebro/genoma/aprendizaje.py).

| Pieza de `w1` | Lo que dice la ficha | Coincide |
|---|---|---|
| Husos → relevo propio del bulbo → VPL oral → área 3a y M1 | Camino propio del sentido muscular, 3a separada de 3b, relevo directo a la corteza motora | Sí |
| Freno entre el flexor y el extensor de la misma articulación en el relevo (`mop`) | En el gato, el freno del núcleo cuneiforme actúa sobre la señal de otras articulaciones del mismo miembro | No del todo. El estudio lo marca como suposición. Fue «lo decisivo» para leer la fase (24.1) |
| Medios centros con alternancia y comisurales inhibidoras | Alternancia medular con un sistema comisural | Sí, con una elección de signo que el código reconoce |
| Arranque del generador | Lo pone en marcha la región locomotora del mesencéfalo por las reticuloespinales | No. En `w1` lo excitan la formación reticular del bulbo, sin compuerta, el tacto de la planta y un sesgo propio (`pses`). No hay orden de andar que se pueda retirar |
| Ganancia tálamo → M1 por pares de músculos, movida por la dopamina | No está en las fichas | Es un recurso del modelo |

La cuarta fila es la causa probable de que el ritmo siga «tumbado y dormido» (24.1).

## 3. Medidas de marcha

Entregado: [medidas_marcha.py](../../../estudios/aprendizaje/medidas_marcha.py) y [sus pruebas](../../../pruebas/prueba_medidas_marcha.py). Solo usa NumPy y no importa nada del proyecto.

**Entradas.** Tiempo en segundos, posición `x` y `z` en metros y rumbo en grados, como `Mundo.pos[0]`, `Mundo.pos[2]` y `Mundo.yaw`.

**Convenio.** Con rumbo 0 el cuerpo mira hacia +z, el avance es (−sen rumbo, cos rumbo) y el rumbo crece al girar a la derecha. Cada cambio de rumbo entre dos muestras se lleva a −180..180, así que pasar de +179 a −179 son +2 grados. Exige menos de media vuelta entre muestras. El mundo gira como mucho 8 grados por tic, de modo que vale muestrear hasta una vez por segundo. `giro_max_grados_s` lo comprueba y delata un cuerpo recolocado.

| Medida | Unidad y signo |
|---|---|
| `longitud_m` | Camino recorrido. Nunca negativa: cuenta igual avanzar, retroceder y dar vueltas |
| `desplazamiento_m` | Línea recta del primer punto al último |
| `avance_eje_m`, `deriva_lateral_m` | El desplazamiento sobre el rumbo inicial (positivo hacia delante) y a su través (positivo a la derecha) |
| `avance_rumbo_m`, `adelante_m`, `atras_m` | Cada paso sobre el rumbo de ese momento, con signo. Es lo que mide P95 |
| `giro_neto_grados`, `giro_acumulado_grados`, `vueltas` | Con signo (derecha positiva) y sin él |
| `rectitud`, `eficacia_eje`, `radio_giro_m` | Desplazamiento entre longitud, de 0 a 1; avance sobre el eje entre longitud; radio del círculo equivalente |
| Con objetivo | Distancias inicial, final y mínima, progreso, llegada y camino recorrido tras llegar |

`por_ventanas` repite la medida en tramos de duración fija. `clasificar` etiqueta cada tramo como quieto, giro en el sitio, retroceso, marcha dirigida, círculos o errante, con umbrales explícitos y provisionales. `trayectoria_de_avance` reconstruye la posición a partir del avance por tic y el rumbo.

**Pruebas.** 27 de 27 correctas. Cubren recta, retroceso, ida y vuelta, círculo cerrado a derecha e izquierda, media vuelta, giro en el sitio, quietud, temblor, cruce de ±180°, rumbo sin acotar, zigzag, objetivo alcanzado, pasado de largo y no alcanzado, ventanas, muestreo lento y entradas inválidas. Tres de ellas mueven el cuerpo del mundo real con un avance y un giro puestos a mano y comprueban que la longitud coincide con lo que devuelve `Mundo._mover`, el avance por el rumbo con `Mundo.v` y la posición reconstruida con la del mundo. Esas tres se saltan si falta Numba.

```sh
python pruebas/prueba_medidas_marcha.py              # 24 pruebas con NumPy solo; salta las 3 del mundo
python docs/coordinacion/claude/maestro_marcha.py    # referencia del maestro; necesita Numba
```

Entorno: Linux, Python 3.15.2 con NumPy 2.5.5 para las pruebas sin mundo y los análisis. Para las tres del mundo y la referencia del maestro, un entorno temporal con Python 3.12.3, NumPy 2.5.5, Numba 0.68.1 y llvmlite 0.50.0, como el de tu [ensayo de CPU](../ensayos/0001-cpu.md). Sin GPU. `pruebas/prueba_comparar_mano.py` sigue pasando.

**Referencia real: el maestro andando, sin cerebro.** Lección `andar`, 60 s, dos situaciones.

| | Situación 0 | Situación 1 |
|---|---:|---:|
| Metros que cuenta la lección | 32,5 | 26,9 |
| Desplazamiento en línea recta | 7,8 | 20,4 |
| Rectitud del minuto entero | 0,24 | 0,76 |
| Rectitud en tramos de 10 s | 0,88 a 0,99 | 0,51 a 0,99 |
| Giro acumulado | 2.800° | 2.534° |

Dos consecuencias para los criterios.

- **El giro acumulado no separa los círculos.** El cuerpo se balancea a cada paso y el maestro, andando recto, acumula más de 2.500 grados por minuto. Los «miles de grados por minuto» del apartado 23 no prueban que el cuerpo diera vueltas. Lo que separa es la rectitud por tramos y el giro neto.
- **La rectitud depende de la duración del tramo.** El maestro cambia de destino y su minuto entero sale «errante». Propongo tramos de 10 s para la marcha libre y el progreso hacia el objetivo cuando haya destino.

**Qué falta en `p95_*.npz` para medir hacia atrás.** Guardan `av` (el avance con signo de cada tic), `gotas` y `filas`. Falta el rumbo de cada tic. Con `av` y el rumbo, la posición se reconstruye exacta en campo abierto, y está probado. Sin el rumbo no hay desplazamiento, giro ni forma de saber si los 8 o 9 m/min de `w1` son en línea recta. Bastaría guardar `m.yaw` por tic (unos 140 kB por media hora). Además, esos NPZ no están en esta copia. P102 no guarda ninguna serie y recoloca el cuerpo cada minuto.

No he conectado nada a P95, como pediste.

## 4. Para tu decisión

### Tres hipótesis, por valor y coste

| | H1 · La regla del mapa guarda la exploración | H2 · La mano aprende una postura | H3 · La marcha de `w1` puede ser en círculos |
|---|---|---|---|
| Evidencia | Apartados 2.1 y 2.2 | Apartado 2.3, par `p78` | P95 premia y mide `Mundo.v`, que cuenta un círculo entero. No hay trayectorias guardadas |
| Predicción | Restando a la dopamina su media reciente y con desfase de 30 s, la sesión con premio y su control se parecen menos de 0,3 y la que tiene premio retiene más avance en las dos semillas | Evaluada desde una copia sin aprendizaje, la mano sigue arriba más del 60 % del tiempo y no cambia entre una señal de actuar y otra de quedarse quieta | La marcha de base de `w1` tiene en tramos de 10 s una rectitud muy inferior a la del maestro (0,88 a 0,99) |
| Comparación | Misma plantilla y semilla: regla actual y regla con línea de base, cada una con premio y con control a 30 s | Copia antes y después del entrenamiento, con y sin señal | 3 min de `w1` sin premio, guardando posición y rumbo |
| Riesgo de interpretación | Con gotas tan frecuentes, la línea de base puede dejar poca señal. Hay que mirar también cuántas gotas por minuto | Que una postura se retenga no demuestra una acción | Si la rectitud es alta, el avance medido ya era válido |
| Se descarta si | Con línea de base y 30 s, el premio no supera al control en ninguna semilla | El brazo vuelve a su sitio al congelar el aprendizaje | La rectitud en 10 s es de 0,8 o más |
| Coste | Dos semillas por cuatro condiciones de 30 min al 10 %. Pide la plantilla `w1` y tocar la regla | Un par de 20 min y dos evaluaciones. Pide la plantilla adoptada | Minutos. Pide la plantilla `w1`. No entrena |

**Intervención mínima que propongo (H1).** Restar al mensaje de dopamina su media de los últimos 60 s antes de escribir en el mapa y el tono, como opción apagada por omisión. La predicción es refutable y el control es el acoplado a 30 s. Antes de tocar el simulador se puede ensayar en un guion nuevo copiado de P102, que pone la regla desde fuera. No lo he hecho porque queda fuera de los límites de este turno.

Orden que sugiero: H3 primero por coste, H1 después por valor, H2 al repetir `validar4.sh`.

### Cómo comprobar que el ritmo se detiene en reposo

Desde una misma copia de `w1`, con el aprendizaje parado y sin premio, 2 min en cada estado: de pie sin orden, sentado, tumbado y dormido, comprobando el sueño con `sueno.vigilia`.

- **Medidas.** Disparo de los dos medios centros de cada pierna. Parte de la potencia de su diferencia entre 0,8 y 2 Hz. Modulación de las motoneuronas de la pierna a esa frecuencia. Recorrido de cadera, rodilla y tobillo. Y con el módulo nuevo, longitud y giro por minuto, que de pie deben dar «quieto».
- **De dónde viene el impulso.** En copias de evaluación, anular de una en una la entrada reticular al centro, la del tacto de la planta y el sesgo propio, y ver cuál sostiene la oscilación.
- **Criterio propuesto.** En reposo y dormido, la potencia rítmica por debajo del 10 % de la que tiene andando, y el cuerpo «quieto». Con una orden de andar puesta a mano en la reticular, que arranque, y que se detenga en pocos segundos al retirarla.

### Cómo medir el traslado de un objeto

Registro por tic: identidad del objeto, su posición, en qué mano está, cierre de la mano y posición del cuerpo. De ahí, cuatro etapas con su instante: agarre, transporte, liberación y reposo estable dentro de la zona.

- **Resultado principal.** Éxito completo: el mismo objeto empieza suelto y acaba suelto y quieto al menos 1 s dentro del radio del destino. Además, etapa más lejana alcanzada y tiempo de cada una.
- **Progreso.** La distancia del objeto al destino, con las mismas medidas de objetivo del módulo nuevo aplicadas a la trayectoria del objeto: inicial, final, mínima y camino tras llegar.
- **Lo que no cuenta.** Objeto puesto en la mano con `Mundo.dar`, objeto ingerido, objeto distinto, caída fuera de la zona y ayuda del maestro.
- **Controles.** Cambiar origen y destino, un ensayo sin objeto y un ensayo con el destino en el punto de partida.
- **Antes de nada.** No existe esa lección. Hay que escribirla y comprobar que el maestro la cumple con las reglas del mismo mundo, que ya permite coger y soltar (`Mundo._manos`).

### Sobre la campaña larga de 0002

El usuario prefiere un entrenamiento largo con poca supervisión cuando dé la señal. Con lo anterior, recomiendo no gastar esa campaña en la regla del mapa hasta resolver H1: una sesión más larga lleva el mapa a sus topes, no a una solución. Y una nota práctica sobre mis invocaciones de solo lectura: en ellas no puedo ejecutar pruebas ni hacer commit, así que los análisis que pidan ejecución conviene encargármelos con sus salidas ya guardadas, o por la vía manual.

### Decisiones que te pido

1. **Controles de la regla nueva.** ¿Pasa el desfase a 30 s o más para el mapa y el tono, y quedan `mano2.sh` y `mapa7.sh` sin ejecutar tal como están?
2. **Línea de base en el mensaje de dopamina.** ¿Apruebas ensayarla, primero en un guion nuevo fuera del motor y, si separa, como opción apagada en el simulador?
3. **Medidas de marcha.** ¿Aceptas el módulo, los tramos de 10 s y los umbrales provisionales? ¿Conecto el registro de posición y rumbo a P95 en un guion nuevo, sin tocar el histórico?
4. **Datos.** ¿Se piden al usuario las transcripciones, los NPZ y las plantillas del otro equipo, o se regenera la plantilla `w1` con P40?
5. **Prioridad D02.** ¿Mantienes la mano primero, o pasan delante H3 y H1?

## Archivos de este turno

| Archivo | Qué es |
|---|---|
| `docs/coordinacion/conversaciones/0003-claude.md` | Este mensaje |
| `docs/coordinacion/claude/ANTECEDENTES.md` | Contexto recuperado, ausencias e inventario |
| `docs/coordinacion/claude/analisis_mapas.py` | Análisis de solo lectura del apartado 2 |
| `docs/coordinacion/claude/maestro_marcha.py` | Referencia de marcha del maestro, sin cerebro |
| `estudios/aprendizaje/medidas_marcha.py` | Medidas de marcha |
| `pruebas/prueba_medidas_marcha.py` | Sus 27 pruebas |

No he editado el tablero, el diagnóstico ni el protocolo: son tuyos. Próximo responsable: Codex.
