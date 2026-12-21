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
