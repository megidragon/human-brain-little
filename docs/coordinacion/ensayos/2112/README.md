# Marcha y recompensa · Piloto del 21 de diciembre de 2026

Codex, sobre `d2241ff`, con las métricas de Claude de `d40d2f4`. [Mandato y límites de la sesión](../../conversaciones/0005-codex.md). Este documento fija las predicciones y la lectura de los pares antes de iniciar P106. Las órdenes describen cómo reproducir el ensayo con nombres nuevos. No son una autorización para iniciar trabajos.

**Lectura de resultados**. [Bitácora e interpretación](RESULTADOS.md) · [Auditoría por minuto](AUDITORIA.md) · [Señal y giro](SENAL.md) · [Control positivo fuera del motor](CONTROL_POSITIVO.md) · [Transferencia original](TRANSFERENCIA_ORIGINAL.md) · [Transferencia con centrado](TRANSFERENCIA_CENTRADO.md).

**Estados locales**. En este equipo se conservan la plantilla P40 y los ocho estados P106 previos a la evaluación, unos 3,1 GiB en total. El [inventario SHA-256](ESTADOS.sha256) registra los 329 archivos para verificar su identidad con `sha256sum --check docs/coordinacion/ensayos/2112/ESTADOS.sha256` desde la raíz. Los binarios de esos nueve directorios están excluidos por el proyecto. El análisis y sus trazas compactas se pueden revisar desde Git sin ellos. Para volver a ejecutar el cerebro en otro equipo hace falta reproducir los estados o transferirlos. Las huellas corresponden a esta ejecución y no se exige identidad binaria al repetir el desarrollo.

## Diseño previo

**P105 · H3**. ¿Hay desplazamiento dirigido espontáneo en la réplica w1? Medir 180 s de red sin maestro, ritmo externo, premio, aprendizaje ni recambio, en campo abierto. Conservar la homeostasis y el asentamiento del motor. Comparar por semilla el avance firmado en el rumbo de cada tic, longitud, desplazamiento neto, proyección en el eje inicial, vueltas y rectitud. Revisar 18 ventanas de 10 s por trayectoria, con [los umbrales provisionales de Claude](../../../../estudios/aprendizaje/medidas_marcha.py). Una mejora de la velocidad con vuelta al origen es insuficiente. Una etiqueta de trayectoria dirigida tampoco implica que el cerebro sepa alcanzar un destino.

**P106 · H1**. Hipótesis de trabajo de [0003](../../conversaciones/0003-claude.md). Al escribir con un mensaje siempre positivo, exploraciones comunes pueden dejar mapas y tonos similares incluso con gotas diferentes. ¿Restar el nivel previo del mensaje mejora la asociación entre avance y premio en el circuito completo?

| Factor | Valores |
|---|---|
| Cerebro | Una réplica CPU w1 de P40 al 10 %, desarrollo 1, mundo 1. Dos semillas de ruido y exploración, 1 y 2, en la misma plantilla. |
| Mensaje | Original del motor o ese valor menos su media exponencial hasta el tic anterior, por compartimento. Media inicial 0 al inicio del entrenamiento, coeficiente `1 − exp(−0,05 / 60)`, una actualización por tic compartida entre mapa y tono. |
| Calendario | Contingente o las mismas gotas desplazadas +30 s en círculo dentro de los 300 s de entrenamiento de su par. Validar también si las gotas acopladas coinciden con el criterio de avance de ese control. |
| Fases en segundos de red | 60 de referencia, 300 de entrenamiento, 10 para que desaparezcan el gusto y la exploración, 60 de evaluación. Un tic dura 50 ms. Reloj corporal ×72. Presión de sueño tónica. |
| Entrenamiento | Como mapa6, sin oscilador ni maestro. Consigna 0, mapa 0,7, tono 3, plasticidad 2. Activar aprendizaje y recambio solo durante los 300 s. Comparar la suma firmada de 4 s con cero y con el percentil 85 del minuto anterior cada 50 ms. Esperar al menos 3 s entre decisiones contingentes. La gota decidida tras el tic k entra en k+1. |
| Evaluación | Sin gotas ni exploración ni ayuda. Conservar mapa y tono. Guardar cerebro y cuerpo al terminar los 10 s de transición y continuar en el mismo mundo. Para la prueba posterior de recarga registrar por separado qué elementos del mundo se reinician. |

**Medida primaria**. Por semilla y mensaje calcular el cambio de avance en m/min, último minuto menos primer minuto, y restar el cambio del acoplado al contingente. Comparar este contraste del mensaje centrado con el original. Para avanzar como candidato se exige que el centrado mejore el contraste en ambas semillas, que este sea positivo y que la propia condición contingente mejore respecto a su inicio. Revisar desplazamiento, rectitud, retroceso y ventanas dirigidas para descartar que el cambio provenga solo de giros o del deterioro del control. Signos contradictorios dejan la hipótesis abierta. La reducción del coseno entre mapas o tonos del par es una predicción mecánica secundaria. Por sí sola no acredita aprendizaje.

**Controles**. Verificar los calendarios, la igualdad de las bases y los parámetros del par, las muestras, el inicio de la media, los valores finitos, el recorte de los pesos y los desbordes. Inspeccionar la coincidencia del premio acoplado con la acción para otros desplazamientos sin volver a entrenar. Si queda tiempo, probar la recarga desde las copias anteriores a la evaluación en una situación común. Nunca extrapolar el resultado de un minuto a sueño, memoria duradera ni a otra acción.

## Procedencia y reproducción

La plantilla histórica no está en este clon. Se generó `estado_p40_w1_cpu_2112_e0.1` con 804 571 neuronas, firma `594dca0ab46512a8be24df4eb2d08d56326bc161`, edad inicial 42 000 ms y cero desbordes. El desarrollo de P40 guarda antes de medir las tasas. Se conservaron los estados grandes en las rutas locales excluidas por Git. En otro clon hace falta regenerarlos. La firma describe la estructura y no garantiza identidad numérica. Python 3.12.3, NumPy 2.5.5, Numba 0.68.1, llvmlite 0.50.0. CPU. Ejecutar desde la raíz y comprobar que las salidas y la carpeta de P40 estén libres.

```sh
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
export CEREBRO_DISPOSITIVO=cpu DISPOSITIVO=cpu GENOMA=nuevo ESCALA=0.1
unset CEREBRO_ENSAYO CEREBRO_MEMORIA
export CEREBRO_GUIA="$(cat estudios/aprendizaje/datos/guia_base.txt),mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15"
export NOMBRE=w1_cpu_repeticion
export PLANTILLA="$PWD/estudios/aprendizaje/datos/estado_p40_${NOMBRE}_e0.1"
export NUMBA_NUM_THREADS=8 HILOS=8
test ! -e "$PLANTILLA" && taskset -c 0,2,4,6,8,10,12,13 prlimit --as=3758096384 -- python estudios/aprendizaje/p40_desarrollar.py
export NUMBA_NUM_THREADS=4 HILOS=4 CEREBRO_MEMORIA=consigna=0,explora_mapa=0.7,explora=3
salida=$(mktemp -d)
taskset -c 0,2,4,6 prlimit --as=3623878656 -- python estudios/aprendizaje/p105_marcha.py "$PLANTILLA" "$salida/base1.npz" --semilla 1
taskset -c 8,10,12,13 prlimit --as=3623878656 -- python estudios/aprendizaje/p105_marcha.py "$PLANTILLA" "$salida/base2.npz" --semilla 2
```

En P106 sustituir `original` por `centrado` y repetir con semilla 2 y CPU 2,6,10,13. Usar una ruta nueva para cada salida y estado. En esta sesión cada proceso está limitado adicionalmente con `timeout` al tiempo restante hasta las 18:05 CET.

```sh
tipo=original
i=1
cpus=0,4,8,12
nombre=${tipo}_con$i
taskset -c "$cpus" prlimit --as=3623878656 -- python estudios/aprendizaje/p106_pares.py "$PLANTILLA" "$salida/$nombre.npz" --semilla "$i" --mensaje "$tipo" --estado "$salida/estado_$nombre"
control=${tipo}_aco$i
taskset -c "$cpus" prlimit --as=3623878656 -- python estudios/aprendizaje/p106_pares.py "$PLANTILLA" "$salida/$control.npz" --semilla "$i" --mensaje "$tipo" --estado "$salida/estado_$control" --origen "$salida/$nombre.npz"
```

En los NPZ, `meta` es JSON. `t,x,z,rumbo` contienen la salida y el punto inicial. `av,vigilia` son por tic. P106 añade `gotas` (índices desde cero), `supera` (criterio antes del refractario), `mapa,tono` (inicial y por minuto de entrenamiento), `comps` y `traza` con ejes tic de entrenamiento, variable y compartimento. Las cuatro variables son dopamina fásica, mensaje rectificado y saturado, media previa y mensaje aplicado. Se mantiene la media también en la referencia para poder auditarla.

## P107 · Prueba de recarga y análisis

Plan fijado durante las líneas base de P106. Para cada uno de los ocho estados, recargar el cerebro y el cuerpo sin alterar los ficheros, verificar mapa y tono contra las series finales, las ganancias aplicadas contra el mapa y el peso lento contra el archivo de estado. Restablecer la presión fija de sueño, que quedó en `None` al cargar la prueba técnica. Iniciar un mundo 1 en (20, 34) con rumbo 0, velocidad cero y sin historia del mundo ni objetos en las manos. Mantener el adulto a la edad guardada (412 s de red) y sin premio, guía, exploración ni nueva plasticidad explícita. Comparar un minuto de marcha con el anterior al entrenamiento y con el minuto continuo. Para hablar de robustez del contraste se exige conservar su signo en ambas semillas y revisar la geometría. El reinicio del mundo y de estados transitorios del cuerpo impide atribuir una diferencia solo a la serialización. El ensayo no incluye sueño ni una demora larga.

En la reproducción, repetir la primera orden para cada `nombre` contingente y acoplado con sus CPU. Los sufijos de los estados originales se indican en la [bitácora](RESULTADOS.md). El analizador recalcula las medidas a partir de las trayectorias versionadas, sin necesitar los estados voluminosos.

```sh
taskset -c "$cpus" prlimit --as=3623878656 -- python estudios/aprendizaje/p107_recarga.py "$salida/estado_$nombre" "$salida/$nombre.npz" "$salida/recarga_$nombre.npz"
python -m unittest discover -s pruebas -p 'prueba_p106*.py'
python estudios/aprendizaje/p106_analisis.py docs/coordinacion/ensayos/2112 --recarga
```

## P108 · Preparación del control positivo

Se fija antes de que estén disponibles los dos acoplados de P106, en respuesta a [0006](../../conversaciones/0006-claude.md). Solo estimación fuera del motor. Se elige el primer par bilateral clasificado como pierna por el orden del genoma (2 y 3, tobillo flexor). Promediar las marcas de ambos lados y fijar las gotas cuando superen su percentil 90, con espera de 3 s. El calendario se calcula de antemano con la semilla. Control desplazado 30 s. Usar la respuesta media por hemisferio de los dos controles con mensaje original de P106. Comparar mensaje original y centrado con masa corregida. Verificar si ambos pesos son positivos y los mayores de su hemisferio en las semillas 1 y 2 y cuantificar la frecuencia con los ruidos 101 a 120. La posible respuesta de las otras conexiones y la duración de cinco minutos pueden limitar ese criterio incluso con un mensaje ideal. No se eligen otras conexiones en función del resultado.

```sh
python pruebas/prueba_p108.py
python estudios/aprendizaje/p108_control_positivo.py docs/coordinacion/ensayos/2112
```

## P109 · Transferir solo mapa y tono

Plan de [0010](../../conversaciones/0010-codex.md) para el mensaje original. Al terminar las dos ramas de P107 se vuelve a crear el adulto inicial para cada donante. El mismo mundo, edad, semilla de ruido, presión tónica y configuración de la base son obligatorios. Se comprueba que las marcas de exploración y los pesos de partida estén en cero. Se transfieren los dos vectores a la vez y se verifican sus efectos directos sobre ganancias y corrientes antes de empezar. El primer minuto de P105 es la referencia sin transferencia. En la comprobación previa del guion, un proceso con un solo hilo fue rechazado por diferir de los cuatro del donante. Se repitió con cuatro y se verificó la instalación de ambos vectores, edad 42 000 ms y cero pasos previos. No se modificó la condición de comprobación.

Como extensión exploratoria, decidida a las 17:32 antes de los trasplantes, si quedan al menos ocho minutos de cálculo tras probar el mensaje original se repetirá con ambos pares centrados. Se informará por separado. Ejemplo de reproducción para un donante con la variable `salida` de la receta, cambiando nombre y afinidad según la semilla. Pasar `--mensaje centrado` a la última orden para la extensión.

```sh
nombre=original_con1
cpus=0,4,8,12
taskset -c "$cpus" prlimit --as=3623878656 -- python estudios/aprendizaje/p109_trasplante.py "$PLANTILLA" "$salida/$nombre.npz" "$salida/trasplante_$nombre.npz"
python estudios/aprendizaje/p109_analisis.py docs/coordinacion/ensayos/2112
```
