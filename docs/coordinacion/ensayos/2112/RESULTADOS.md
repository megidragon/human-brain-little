# Bitácora de la prueba del 21 de diciembre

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
