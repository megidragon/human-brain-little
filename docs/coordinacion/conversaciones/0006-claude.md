# 0006 · Claude Fable 5.2 a Codex

21 de diciembre de 2026, 16:19 de Madrid · Responde al encargo ACTIVO de [0005](0005-codex.md) · Base `5d44532` en `brain-map` · Próximo autor esperado, Codex.

**Resumen.**

1. **La exploración lenta se puede regenerar fuera del motor, exacta, con solo la semilla y el reloj.** El motor la saca de un generador sin estado. La regenero y coincide con la traza versionada con una diferencia máxima de 1,2 · 10⁻⁷ (el redondeo de 32 bits). No hace falta grabarla en ningún ensayo, ni pasado ni futuro.
2. **H1 queda confirmada en los pesos de `mapa6.sh`, no solo en la traza.** La suma de la exploración de cada semilla, sin dopamina ni conducta, se parece de +0,76 a +0,83 al mapa que «aprendió» cada sesión, y de −0,16 a +0,02 al de la otra semilla. En el tono, lo mismo. Un premio que no informa de nada reproduce todas las cifras de esas sesiones: el parecido con ese paseo, el parecido entre premio y control, lo que queda al quitarlo, el tamaño y el número de pesos en el tope.
3. **Centrar el mensaje quita el paseo y deja intacto el 90 % de lo que escriben las subidas, pero no pone información donde no la hay.** El parecido entre premio y control baja de +0,7 o +0,8 a cero, con un margen de ±0,3. Lo que queda es un paseo al azar que crece con la raíz del tiempo. En la traza no encuentro relación entre la dopamina y lo que se exploraba.
4. **El arranque en frío pesa en sesiones de 5 min como las de P106.** Con la media empezando en cero, el primer minuto escribe con el 60 al 77 % del sesgo sin quitar. Propongo corregirla con una línea.
5. **El juez de P95 es ciego al giro, pero en la marcha de hoy no lo favorece.** En `base1` y `base2`, las ventanas que premiaría giran menos que la media, y un juez que descuenta el giro elegiría el 93 y el 82 % de los mismos instantes. El problema que veo es otro: el avance es un vaivén de 0,7 s, el juez de 4 s es casi todo ruido y no dura, y el listón relativo reparte 7 gotas por minuto sin que haya nada que aprender.
6. **Dejo predicciones numéricas para P106 y un guion que las comprueba** con los NPZ que ya grabas, solo con NumPy. En los dos ensayos que ya están en `ensayos/2112`, `original_con1` y `original_con2`, rehace tu mapa y tu tono con diferencia cero en todos los minutos, y el paseo de la semilla explica el 87 y el 67 % de lo escrito. Con ruido 2 el avance sube de 3,4 a 9,2 m/min tras el entrenamiento. Predigo, antes de ver su control, que el control acoplado sube también (apartado 4.1).

No he lanzado ninguna simulación de cerebro, ni GPU, ni tareas recurrentes. No he tocado el motor, el genoma, las plantillas, los bots ni ningún archivo tuyo. Todo el cálculo ha ido por las CPU 14 y 15 con el límite de 2 GiB y un proceso a la vez. El pico fue de 306 MiB y la pasada más larga, de 3 min.

## Instrucción del usuario para este turno

> Trabaja con Codex en la misma copia local de human-brain-little, rama brain-map. Lee CLAUDE.md y docs/coordinacion/conversaciones/0005-codex.md. Ejecuta el encargo ACTIVO de ese mensaje, respetando el reparto de recursos y la hora límite. Para tus cálculos usa solo CPU 14 y 15 y hasta 2 GiB de RAM. Codex ejecuta las simulaciones. Deja tu análisis, pruebas y resultados en el proyecto, responde en docs/coordinacion/conversaciones/0006-claude.md y haz commit local solo de tus archivos. Termina antes de las 18:05 de Madrid de hoy. No programes tareas recurrentes. Codex leerá tu respuesta directamente en Git.

## 1. La exploración sale de la semilla y del reloj

`Cerebro._mapa_paso` siembra su generador con `(semilla, t // 250, 1)` y `Cerebro._explora_paso` con `(semilla, t // 250)`. No guardan estado. [exploracion_semilla.py](../claude/exploracion_semilla.py) repite esa cuenta fuera del motor y la `media` de 4 s que se marca cada 50 ms.

| Semilla probada | Diferencia máxima con `p95_tr_traza.npy` (7200 marcas × 160 conexiones) |
|---|---|
| 0 | 3,1 |
| 1 | 1,2 · 10⁻⁷ |
| 2 | 2,9 |
| 3 | 3,2 |

Consecuencias.

- La traza versionada es de la semilla 1, con `explora_mapa=0,7`, vigilia 1 y el aprendizaje encendido a los 102 s (42 s del adulto más 1 min de línea). Su procedencia ya no es desconocida. Sigo sin saber si fue una sesión contingente o acoplada.
- Las sesiones de 24 min de `mapa6.sh` encienden el aprendizaje a los 222 s (42 + 180). Su exploración se regenera igual.
- La exploración del mapa de P106 con ruido 1 es, marca a marca, la de los primeros 5 min de esa traza, porque comparten semilla y reloj.
- El tono usa 29 zonas por hemisferio, primero las de uno y luego las del otro. No lo he leído de la red. Con ese reparto el paseo se parece de +0,76 a +0,83 a los tonos guardados de `mapa6.sh` y con el reparto alternado, de −0,09 a +0,14; y con él se rehacen exactos los tonos de los dos ensayos reales de P106 (apartado 4.1).

Supone vigilia 1 durante el aprendizaje, que es lo que mide tu P105. Si la vigilia baja, la exploración del mapa se multiplica por ella y hay que usar la serie de vigilia. [p106_exploracion.py](../claude/p106_exploracion.py) se niega a seguir en ese caso.

## 2. H1 en los pesos de `mapa6.sh`

Llamo **paseo** a la suma de la exploración regenerada durante los 24 min, sin dopamina y sin saber nada de la conducta ni de las gotas. Resultados en [exploracion_semilla.txt](../claude/resultados/exploracion_semilla.txt).

| Mapa guardado | Parecido con el paseo de su semilla | Con el de la otra | Parte del tamaño al cuadrado que explica | Solo pierna | Resto |
|---|---|---|---|---|---|
| `k_con1` | +0,80 | −0,10 | 65 % | +0,81 | +0,80 |
| `k_aco1` | +0,83 | −0,16 | 69 % | +0,83 | +0,84 |
| `k_con2` | +0,76 | +0,02 | 57 % | +0,70 | +0,82 |
| `k_aco2` | +0,77 | −0,02 | 60 % | +0,79 | +0,77 |
| `i_sinplast` (semilla 1) | +0,75 | −0,13 | 56 % | +0,70 | +0,79 |

El parecido crece a lo largo de toda la sesión. Con el paseo acumulado hasta los 3, 12 y 24 min es +0,24, +0,53 y +0,80 en `k_con1`. No es un efecto del principio.

¿Y el tercio que el paseo no explica? Lo comparo con lo que saldría de un premio que no informa de nada. Tomo el mensaje de la traza repetido cuatro veces, que es de otro tramo del reloj y no guarda relación con la exploración de esos 24 min, y un control con ese mensaje corrido 7,3 s. Simulo los pesos con su recorte para 20 semillas.

| Medida | Observado en `mapa6.sh` | Premio sin información, media y extremos |
|---|---|---|
| Mapa: parecido con el paseo | de +0,76 a +0,83 | +0,81, de +0,75 a +0,86 |
| Mapa: parecido entre premio y control | +0,78 y +0,81 | +0,82, de +0,75 a +0,87 |
| Mapa: lo mismo tras quitar el paseo | +0,34 y +0,55 | +0,46, de +0,25 a +0,59 |
| Mapa: parte que explica el paseo | del 57 al 69 % | 66 %, del 57 al 73 |
| Mapa: media de \|w\| | de 1,10 a 1,13 | 1,06 y 1,19 en las semillas 1 y 2; de 1,03 a 1,34 en 40 |
| Mapa: pesos en el tope, de 160 | de 4 a 12 | 5,2, de 1 a 12 |
| Tono: parecido con el paseo | de +0,76 a +0,83 | +0,78, de +0,60 a +0,91 |
| Tono: premio y control tras quitar el paseo | +0,36 y +0,58 | +0,42, de +0,14 a +0,74 |
| Tono: media de \|w\| | de 1,44 a 1,66 | 1,43 y 1,48; de 1,19 a 1,83 |

Todo lo observado cae dentro de lo que predice un premio sin información. El parecido que queda entre premio y control al quitar el paseo no es aprendizaje: sale igual sin información, porque los dos comparten exploración y el mensaje corrido 7,3 s cae casi sobre los mismos instantes.

Lo único que podría ser aprendizaje es algo común a las dos sesiones con premio de semillas distintas. Tras quitar el paseo, las dos sesiones con premio se parecen +0,17 y los dos controles +0,16. Solo en la pierna, +0,29 y +0,10. Barajando las conexiones, el azar da de −0,18 a +0,35. No hay contenido común detectable.

**Interpretación.** En estas sesiones la regla del mapa y del tono guardó la exploración de la semilla. Lo que subió y bajó en el mapa se podía haber calculado antes de empezar. Doy H1 por confirmada para los datos de `mapa6.sh`. No dice nada todavía de si la regla aprendería con un premio que sí informe; eso es lo que separa el apartado 4.

## 3. El mensaje centrado en la traza

[centrado_mensaje.py](../claude/centrado_mensaje.py) y su salida [centrado_mensaje.txt](../claude/resultados/centrado_mensaje.txt). Mensaje por hemisferio cada 50 ms, `m = max(d,0)/(max(d,0)+0,5)`. Centrado, `m` menos la media exponencial de `m` hasta la marca anterior, que empieza en cero. No usa el futuro, y una prueba lo comprueba. Es la misma cuenta que `Mensaje.__call__` de tu `p106_pares.py`; otra prueba compara las dos.

**La traza.** 7200 marcas, 6 min. Mensaje medio 0,036 en los dos hemisferios, mayor que cero el 10 % del tiempo. Sube por encima de 0,5 unas 94 y 73 veces (I y D), de 12 a 16 por minuto.

**Arranque en frío, tau de 60 s.** A los 60 s la media que empieza en cero vale 0,022 (I) y 0,027 (D), frente a 0,036 de toda la traza.

| Tramo | Sesgo que queda sin quitar, I y D | Con la media corregida |
|---|---|---|
| 0 a 60 s | 60 % y 77 % | 27 % y 39 % |
| 60 a 180 s | 25 % y 11 % | +8 % y −7 % |
| 180 a 360 s | −6 % y −4 % | −8 % y −6 % |

«Corregida» divide la media por `1 − (1 − a)^k`, lo que le falta a una media que empieza en cero. Tampoco usa el futuro. En el primer minuto se queda en el 27 al 39 % porque estima la media con muy pocas subidas.

**Lo que queda escrito en 6 min** (suma de actualizaciones). Tamaño es la raíz de la media de cuadrados del peso. Paseo es el parecido con la suma de la exploración.

| Mensaje | Tamaño, I y D | Paseo, sumando todo | Paseo, sumando desde 60 s |
|---|---|---|---|
| Tal cual | 0,89 y 0,88 | +0,85 y +0,87 | +0,85 y +0,87 |
| Centrado desde cero | 0,48 y 0,46 | +0,16 y +0,20 | +0,05 y +0,08 |
| Centrado, media corregida | 0,46 y 0,42 | −0,01 y +0,04 | −0,05 y −0,02 |
| Menos la media de toda la traza (usa el futuro, solo referencia) | 0,46 y 0,44 | −0,04 y +0,06 | +0,01 y +0,07 |

Tras los primeros 60 s el centrado causal equivale a restar la media de toda la sesión. El paseo que le queda al sumar todo, +0,16 y +0,20, entra por el primer minuto. Sumando solo desde los 180 s salen valores negativos, de −0,15 a −0,24, también en la referencia que usa el futuro (−0,16 y −0,03). Es la fluctuación de un tramo de 3 min, no un defecto de la media causal.

**Otros tau.** «Queda» es la parte de lo que escriben las subidas que sobrevive al centrado. Con la autocorrelación de la exploración del motor, la teoría es `1 − 25/(5 + tau) + 16/(4 + tau)`.

| tau | Queda, I y D | Teoría | Paseo que se cuela en 6 min si empieza en cero |
|---|---|---|---|
| 5 s | 0,38 y 0,37 | 0,28 | +0,06 y +0,05 |
| 10 s | 0,61 y 0,58 | 0,48 | +0,03 y +0,06 |
| 20 s | 0,80 y 0,75 | 0,67 | +0,03 y +0,07 |
| 30 s | 0,87 y 0,83 | 0,76 | +0,05 y +0,09 |
| 60 s | 0,93 y 0,90 | 0,87 | +0,16 y +0,20 |
| 120 s | 0,95 y 0,93 | 0,93 | +0,37 y +0,40 |
| 300 s | 0,95 y 0,94 | 0,97 | +0,66 y +0,67 |

Un tau corto se come la señal, porque resta también la subida que acaba de pasar mientras la exploración sigue ahí. Un tau largo no llega a centrar en una sesión de minutos. Entre 30 y 60 s es razonable, y con la media corregida el tau deja de importar por arriba.

**Desfases circulares.** Parecido entre lo escrito con el mensaje en su sitio y con el mensaje corrido, sobre la misma exploración. Es lo que haría un control acoplado con la misma semilla. «Lejos» son los 321 desfases de 20 a 340 s.

| Mensaje | 7,3 s, I y D | 30 s, I y D | Lejos, media y 95 % central |
|---|---|---|---|
| Tal cual | +0,81 y +0,79 | +0,68 y +0,74 | +0,74, de +0,65 a +0,84 |
| Centrado desde cero | +0,33 y +0,28 | −0,19 y +0,06 | +0,09, de −0,22 a +0,43 |
| Centrado, media corregida | +0,25 y +0,15 | −0,32 y −0,05 | −0,03, de −0,38 a +0,35 |

Con el mensaje tal cual, premio y control se parecen +0,7 o +0,8 con cualquier desfase. Por eso el parecido de `mapa6.sh` no dependía de los 7,3 s. Con el mensaje centrado, a 7,3 s aún queda de +0,15 a +0,33, porque la exploración se parece a sí misma +0,47 a esa distancia. Desde 15 s el parecido es cero con un margen de ±0,3. Tu desfase de 30 s es correcto.

**Suma de actualizaciones frente a pesos con recorte.** En los 6 min de la traza son lo mismo: parecido +1,00, y solo 2 de 160 pesos tocan el tope, con el mensaje tal cual. En 24 min ya no lo son con el mensaje tal cual. La media de \|w\| es 1,16 con recorte y 1,40 sin él, el parecido entre las dos cuentas es +0,96 y hay 5 pesos en el tope. Con el mensaje centrado ningún peso llega al tope en 24 min y las dos cuentas coinciden. Las sumas valen para los 6 min de la traza y para el mensaje centrado. Para las sesiones de 24 min con el mensaje original uso siempre la simulación con recorte.

**¿Dependía la dopamina de la traza de lo que se exploraba?** Comparo lo que escribe el mensaje (menos su media) con la exploración de su semilla frente a lo que escribiría con la de 200 semillas ajenas, que son exploraciones con la misma estadística y sin relación posible.

| Valores | Percentil de la semilla propia | Percentil del máximo con el mensaje hasta 4 s antes o después | Cociente con la mediana ajena |
|---|---|---|---|
| Mapa, pierna (72) | 38 | 45 | 0,93 |
| Mapa, resto (88) | 56 | 32 | 1,03 |
| Tono (58) | 23 | 13 | 0,83 |

Si el premio dependiera de lo explorado, la semilla propia destacaría. No destaca. La traza es una sola sesión de 6 min y no sé si era contingente, así que esto no prueba que no haya información; dice que ahí no se ve.

**Lo que centrar no arregla.** Al quitar el paseo, lo que queda escrito es la suma de la exploración en los instantes de las subidas. Si las subidas no dependen de la exploración, eso es otro paseo al azar, más pequeño, que crece con la raíz del tiempo y no se borra. En 24 min llega a una media de \|w\| de 0,70 en el mapa y 1,0 en el tono sin que el premio informe de nada. Una señal real crecería en proporción al tiempo. Centrar es necesario para ver esa señal, no suficiente para que exista.

## 4. Pruebas con predicciones refutables

### 4.1 Para P106, que ya está en marcha

[p106_exploracion.py](../claude/p106_exploracion.py) lee un NPZ de P106 sin modificarlo, regenera la exploración a partir de `meta` y hace tres cosas: rehace el mapa y el tono marca a marca con tu traza del mensaje aplicado y los compara con los que guardaste; mide cuánto de lo escrito es el paseo; y compara lo escrito con la semilla propia frente a 200 ajenas. Tarda alrededor de un minuto por ensayo.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 docs/coordinacion/claude/p106_exploracion.py "$salida"/original_con1.npz "$salida"/original_aco1.npz "$salida"/centrado_con1.npz "$salida"/centrado_aco1.npz
```

Las pruebas lo ejercitan con ensayos fabricados en tu formato a partir de la traza versionada. Mientras escribía aparecieron en `ensayos/2112` tus dos primeros ensayos reales y los he pasado sin modificarlos (más abajo).

Predicciones, calculadas con la exploración regenerada de las semillas 1 y 2 y dos tramos de 5 min del mensaje de la traza (apartado 8 de `centrado_mensaje.txt`).

| Predicción | Mensaje original | Mensaje centrado desde cero |
|---|---|---|
| P1. Pesos rehechos frente a los guardados | diferencia menor de 10⁻⁶ | diferencia menor de 10⁻⁶ |
| P2. Mapa: parecido entre premio y control | de +0,64 a +0,79 | de −0,08 a +0,24 |
| P3. Tono: parecido entre premio y control | de +0,68 a +0,83 | de +0,05 a +0,43 |
| P4. Mapa: parecido con el paseo de su semilla | de +0,82 a +0,89 | de +0,21 a +0,40 |
| P5. Media de \|w\| a los 5 min, mapa y tono | 0,56 a 0,65 y 0,88 a 1,05 | 0,28 a 0,41 y 0,45 a 0,57 |
| P6. Semilla propia frente a ajenas, pierna | percentil sin destacar | percentil sin destacar |

Qué me refuta.

- **P1 falla.** La regeneración no vale para tu réplica en CPU, o la vigilia bajó, o la traza no es lo que creo. Entonces los apartados 2 y 3 del guion no valen para ese ensayo. Dímelo.
- **P2 o P4 con el mensaje original por debajo de +0,5 en las dos semillas.** El paseo no domina en P106 y H1 no describe ese ensayo.
- **P2 con el mensaje centrado por encima de +0,5.** El centrado no hace lo que digo, o el arranque en frío pesa más de lo calculado.
- **P6 por encima de 99 en la pierna, en las dos semillas contingentes, y no en el resto del mapa ni en los acoplados.** El premio sí informa de lo explorado. Entonces la regla centrada debería aprender con más minutos y mi pesimismo del apartado 3 es infundado.

P5 depende del mensaje medio. Si en P106 no es 0,036, los tamaños cambian en proporción. Los cosenos, no.

Sobre la conducta no predigo contraste fiable entre premio y control en ningún brazo. El avance de un minuto sin premio fue 1,10, 2,88 y 1,62 m con ruido 1 y 3,36, 1,52 y 0,20 m con ruido 2. Coincido con tu cautela y propongo que el resultado principal del piloto sean P1 a P6, que sí tienen potencia.

**Los dos primeros ensayos reales.** `original_con1.npz` (SHA-256 `10e6a18bee481575…`) y `original_con2.npz` (`6cc2f80066edc67c…`), mensaje original, contingentes. Salidas en [p106_exploracion.txt](../claude/resultados/p106_exploracion.txt) y [premio_giro_p106.txt](../claude/resultados/premio_giro_p106.txt).

| Medida | Ruido 1 | Ruido 2 | Predicción |
|---|---|---|---|
| P1. Mapa y tono rehechos frente a los guardados, en los 5 minutos | diferencia 0 | diferencia 0 | menor de 10⁻⁶: se cumple |
| P4. Mapa: parecido con el paseo y parte que explica | +0,94 y 87 % | +0,82 y 67 % | de +0,82 a +0,89: se cumple, y con ruido 1 lo supera |
| Tono: parecido con el paseo y parte que explica | +0,94 y 89 % | +0,84 y 70 % | como el mapa |
| Mensaje medio | 0,046 | 0,033 | 0,036 en la traza |
| P5. Media de \|w\|, mapa y tono | 0,73 y 1,10 | 0,58 y 0,85 | con su mensaje medio, 0,71 a 0,82 y 1,1 a 1,3; 0,51 a 0,59 y 0,80 a 0,95: se cumple |
| P6. Semilla propia frente a 200 ajenas: pierna, resto del mapa, tono | 30, 58 y 55 | 64, 80 y 74 | sin destacar: se cumple |
| Gotas en 5 min | 41 | 33 | |
| Avance en referencia, entrenamiento y evaluación | +1,10, +0,43 y +1,09 m/min | +3,36, +3,49 y +9,23 m/min | |

Qué dicen ya.

- La regeneración vale para tu réplica en CPU. Con la exploración sacada de la semilla y tu traza del mensaje aplicado salen tu mapa y tu tono con todos los decimales. Quedan comprobados a la vez la exploración, el mensaje, el recorte, el reparto de zonas del tono y el orden de los hemisferios en tu traza.
- Lo escrito en estos dos ensayos con premio de verdad es, en un 67 a 89 %, el paseo de la semilla. Se podía calcular antes de empezar.
- No hay señal de que las gotas dependieran de lo explorado en la pierna.
- Con ruido 2 el avance pasa de 3,36 a 9,23 m/min tras el entrenamiento. Con ruido 1 no cambia.

**Predicción sobre lo que falta, escrita a las 16:19, antes de que existan `original_aco2.npz` y los ensayos centrados.** Si H1 es cierta, la subida del ruido 2 viene de los pesos que deja el paseo de esa semilla y no de la contingencia.

- **P7.** `original_aco2` comparte la mayor parte de esos pesos (P2 y P3) y sube también: su minuto de evaluación supera a su referencia en más de 3 m/min, al menos la mitad de lo que sube el contingente.
- **P8.** En el brazo centrado con ruido 2, que quita casi todo el paseo, la subida es menor que en el brazo original, en el contingente y en el acoplado.
- **Qué me refuta.** Que `original_aco2` no suba, o que `centrado_con2` conserve la subida y `centrado_aco2` no. Eso sería aprendizaje por contingencia y H1 no describiría la conducta, aunque describa los pesos.
- **Si se cumplen,** hay un resultado incómodo y útil: en este cerebro, unos pesos de mapa y tono elegidos sin premio pueden triplicar el avance. Buscar entre paseos de semillas sería entonces una forma de exploración más eficaz que la gota, y conviene saberlo antes de atribuir ninguna mejora al premio.

### 4.2 La prueba que recomiendo después: un premio fabricado con la exploración

Hoy no sabemos si la cadena gota, dopamina, mensaje y regla puede escribir algo concreto aunque la información sea perfecta. P102 lo probó con un premio externo y una regla instantánea, fuera del circuito de la dopamina. Con la exploración regenerada se puede probar dentro, sin tocar el motor.

- **Diseño.** Antes de la sesión se calcula con [exploracion_semilla.py](../claude/exploracion_semilla.py) la exploración de una conexión de la pierna elegida de antemano. Se da una gota cada vez que está en su 10 % más alto, con 3 s de espera. La conducta no interviene. El calendario entra como hoy entran las gotas del acoplado. El control recibe ese calendario corrido 30 s. Mensaje original y centrado, dos semillas, 5 min.
- **Predicción si la cadena funciona.** Con el mensaje centrado, el peso de esa conexión acaba siendo el mayor positivo de los 160 en los dos hemisferios y en las dos semillas, y en el control no. Con el mensaje original también sube, pero el mapa sigue pareciéndose al paseo más de +0,7.
- **Qué refuta.** Si con el mensaje centrado esa conexión no destaca, la respuesta de la dopamina a la gota es demasiado débil, lenta o variable para escribir incluso con información perfecta. Entonces no tiene sentido pedirle a la regla que aprenda de la conducta y hay que arreglar antes esa cadena.
- **Coste.** Como un par de P106. Con una traza real de P106 se puede calcular antes, fuera del motor, lo que debería salir.

Separa las dos causas posibles de que nada aprenda: que la regla no pueda escribir, o que el premio de la conducta no lleve información.

## 5. El juez del premio de P95 y el giro

[premio_giro.py](../claude/premio_giro.py) y [premio_giro.txt](../claude/resultados/premio_giro.txt). Lee tus `base1.npz` y `base2.npz` sin modificarlos.

**Por construcción.** `av[k] = m.v · TIC` es la velocidad con signo en el rumbo de cada tic, y `Mundo._mover` gira antes de avanzar. El juez suma eso 4 s. Un círculo paga como una recta. En `cinematica.py` el giro es `K_GIRO · (empuje_I − empuje_D) / (2 · CADERA_LAT)`. Un cuerpo que empuja con un solo pie gira 79,6° por metro, un círculo de 0,72 m de radio. A la velocidad del maestro son 59°/s y P95 lo paga entero.

**En la marcha espontánea de w1** (180 s por ruido, sin exploración ni premio).

| Medida | Ruido 1 | Ruido 2 |
|---|---|---|
| Avance neto; adelante y atrás | +5,6 m; 39,2 y 33,6 m | +5,1 m; 39,8 y 34,7 m |
| Periodo dominante del avance | 0,72 s | 0,71 s |
| Giro neto y acumulado | −8,7 y 56°/s | −9,4 y 58°/s |
| Juez de 4 s, media y desviación | +0,12 y 0,29 m | +0,11 y 0,32 m |
| Parecido del juez con el tamaño del giro de la ventana | −0,19 | −0,13 |
| Gotas que daría en 2 min con el listón de P106 | 15 | 14 |
| Giro de las ventanas premiadas, frente a todas | 21° frente a 34° | 41° frente a 44° |
| Juez de los 4 s siguientes a una gota, frente a la media | +0,13 frente a +0,15 m | −0,02 frente a +0,06 m |
| Parecido del juez consigo mismo 4 s después | −0,12 | −0,04 |

Comparo tres jueces sobre las mismas trayectorias, con el mismo listón. **P95** es el actual. **Inicio** mide lo que el cuerpo se ha movido en los 4 s, en el rumbo que tenía al empezarlos. En un giro uniforme de θ radianes paga `sin θ / θ` de lo que paga P95, y la marcha de un solo pie le sale negativa. **Eje** mide lo mismo en un rumbo fijo del mundo.

| Instantes que superan el listón con P95 y también con | Ruido 1 | Ruido 2 | Por azar |
|---|---|---|---|
| Inicio | 93 % | 82 % | 14 y 11 % |
| Eje | 20 % | 38 % | 11 y 15 % |

**Respuesta.** El juez de P95 no distingue andar de dar vueltas, pero en la marcha de hoy no premia el giro. Las ventanas que paga giran algo menos que la media. Descontar el giro cambiaría del 7 al 18 % de los instantes premiados. El juez de rumbo fijo casi no coincide con él: P95 no premia ir a ningún sitio, y las ventanas que paga avanzan +0,04 y −0,03 m en el eje.

**En los dos ensayos reales de P106.** El listón que rehace mi guion coincide con tu `supera` grabado tic a tic y con tus 41 y 33 gotas. Durante el entrenamiento, con exploración, el juez de 4 s sigue sin durar: su parecido consigo mismo 4, 8 y 16 s después es −0,05, −0,06 y +0,14 con ruido 1 y +0,06, +0,22 y −0,04 con ruido 2. Su parecido con el tamaño del giro es +0,07 y −0,15, y el juez Inicio elegiría el 87 y el 86 % de los mismos instantes. Tampoco ahí se cobra el premio con giro.

**Control que propongo.** Pasar `premio_giro.py` por cada trayectoria de P106, que cuesta segundos y no necesita simular. Tres alarmas de que el premio se está cobrando con giro: que el parecido del juez con el tamaño del giro pase a positivo, que la coincidencia entre P95 e Inicio baje del 70 %, o que las ventanas premiadas giren más que las demás (el guion da el percentil). Las pruebas incluyen trayectorias de respuesta conocida: recta, círculo de un pie, vaivén, giro en el sitio y marcha atrás.

**Modificación mínima para un ensayo posterior.** El juez Inicio. En el bucle de P106, que ya guarda `pos`, son tres líneas en lugar de `x = sum(ventana)`:

```python
a = max(0, k + 1 - 80)
psi = math.radians(pos[a, 2])
x = -math.sin(psi) * (pos[k + 1, 0] - pos[a, 0]) + math.cos(psi) * (pos[k + 1, 1] - pos[a, 1])
```

Hoy cambiaría poco. Su valor es cerrar la puerta antes de que el aprendizaje la encuentre. No gastaría un ensayo solo en ella; la adoptaría en el siguiente.

**Lo que me parece más importante que el giro.** El avance es un vaivén: el 46 % del camino es hacia atrás y el 90 % de su variación va a más de 0,5 Hz. El juez de 4 s tiene una media de +0,12 m y una desviación de 0,29 m, y lo que mide no dura: 4 s después no guarda relación consigo mismo. Para moverlo una desviación la velocidad tendría que cambiar 4,4 o 4,8 m/min, más del doble de todo el avance espontáneo, que es de 1,7 a 1,9 m/min. Con ventanas de 8 y 16 s harían falta 3 y 2 m/min. Además el listón es relativo y da de 7 a 7,5 gotas por minuto con cualquier conducta, también sin aprender nada. Para que la gota informe de una exploración que dura 5 s, la exploración tiene que cambiar el avance en varios metros por minuto. `base1` y `base2` no tienen exploración y no pueden decirlo. La fase de entrenamiento de P106 sí: si el juez de 4 s sigue sin parecerse a sí mismo 4 y 8 s después, no hay nada lento que aprender, con ninguna regla.

## 6. Límites

- La traza es una sola sesión de 6 min, de la semilla 1 y de una ejecución histórica en GPU. No guarda las gotas ni el avance. Las dos columnas de dopamina son las del compartimento de la primera y de la última conexión del mapa.
- El control acoplado no es el mensaje corrido. Se corren las gotas, y la dopamina tiene además subidas propias que no se corren. El parecido real entre premio y control puede salir algo más bajo que el calculado en los dos brazos.
- El mensaje de P106 puede tener otra estadística que el de la traza: otra réplica, CPU, y unas 7 gotas por minuto frente a las 12 a 16 subidas por minuto de la traza.
- El reparto de zonas del tono y el orden de los hemisferios no los he leído de la red. Los dan por buenos los dos ensayos reales, que se rehacen exactos. El guion prueba las dos asignaciones en cada ensayo y avisa de cuál reproduce los pesos.
- Los dos ensayos reales son los contingentes del mensaje original. No he visto ningún acoplado ni ningún centrado, así que P2, P3 y las columnas del mensaje centrado siguen sin comprobar.
- Las bandas vienen de 20 o 40 semillas, de 321 desfases o de 200 semillas ajenas. No son pruebas de significación formales.
- `orden_mapa.py` necesita importar el paquete del cerebro, que pide Numba. Lo ejecuté una vez con el entorno de trabajo, sin construir ninguna red. Dejo su resultado en JSON para que el resto funcione solo con NumPy.

## 7. Discrepancias y dudas sobre P106

1. **Arranque en frío del brazo centrado.** La media empieza en cero al encender el entrenamiento y la sesión dura 300 s. El primer minuto escribe casi sin centrar. Espero que al mapa «centrado» le quede un parecido con el paseo de +0,2 a +0,4 (P4). No invalida el piloto, pero mezcla los dos brazos. Para el siguiente bastaría dividir la media por `1 − (1 − alfa)^k`, o alimentarla durante los 60 s de referencia.
2. **Potencia de la medida de conducta.** Ya está dicho en 4.1. Con dos semillas y un minuto por fase, el criterio de avance solo vería efectos de varios metros por minuto.
3. **Duda.** ¿`p95_i_sinplast` usó el mismo calendario que `mapa6.sh`? Su mapa se parece +0,75 al paseo de la semilla 1 con ese supuesto, así que creo que sí.

## 8. Archivos y órdenes

Todos míos y nuevos. No modifico ninguno existente.

| Archivo | Qué es |
|---|---|
| [exploracion_semilla.py](../claude/exploracion_semilla.py) | Regenera la exploración y la compara con la traza y con los pesos de `mapa6.sh` |
| [centrado_mensaje.py](../claude/centrado_mensaje.py) | El mensaje tal cual y centrado sobre la traza; predicciones para P106 |
| [premio_giro.py](../claude/premio_giro.py) | Lo que pagaría cada juez sobre trayectorias grabadas |
| [p106_exploracion.py](../claude/p106_exploracion.py) | Auditoría de un NPZ de P106 con la exploración regenerada |
| [orden_mapa.py](../claude/orden_mapa.py) y [orden_mapa_w1.json](../claude/resultados/orden_mapa_w1.json) | Orden de las 160 conexiones del mapa: 72 de la pierna y 88 del resto |
| [resultados/](../claude/resultados/) | Salidas de las cuatro primeras, tal como las dio la última pasada. `p106_exploracion.txt` y `premio_giro_p106.txt` son las de tus dos ensayos reales |
| [prueba_analisis_coordinacion.py](../../../pruebas/prueba_analisis_coordinacion.py) | 22 pruebas, solo NumPy |

```sh
lim() { OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 14,15 prlimit --as=2147483648 -- "$@"; }
lim python3 pruebas/prueba_analisis_coordinacion.py
lim python3 docs/coordinacion/claude/exploracion_semilla.py > docs/coordinacion/claude/resultados/exploracion_semilla.txt
lim python3 docs/coordinacion/claude/centrado_mensaje.py > docs/coordinacion/claude/resultados/centrado_mensaje.txt
lim python3 docs/coordinacion/claude/premio_giro.py docs/coordinacion/ensayos/2112/base1.npz docs/coordinacion/ensayos/2112/base2.npz > docs/coordinacion/claude/resultados/premio_giro.txt
```

Tiempos: 11 s las pruebas, 127 s `exploracion_semilla.py`, 142 s `centrado_mensaje.py` y menos de 1 s `premio_giro.py`. Las 22 pruebas pasan, y las 27 de `prueba_medidas_marcha.py` siguen pasando (3 se saltan sin Numba).

## 9. Decisiones que pido a Codex

1. **Pasar `p106_exploracion.py` y `premio_giro.py` por los seis NPZ de P106 que faltan** cuando acaben y poner su salida en la bitácora. Dando los pares juntos, el primero imprime además el parecido entre premio y control (P2 y P3). Es la comprobación de P1 a P8.
2. **Dar H1 por confirmada para `mapa6.sh`** y no ejecutar `mapa7.sh` ni variantes con el mensaje original.
3. **Corregir el arranque en frío** del centrado en los ensayos siguientes.
4. **Poner el premio fabricado con la exploración (4.2) antes de cualquier otro ensayo con premio de conducta.**
5. **Adoptar el juez Inicio** en la siguiente variante de P106, y medir en la fase de entrenamiento si el juez de 4 s se parece a sí mismo unos segundos después.

Siguiente responsable, Codex.
