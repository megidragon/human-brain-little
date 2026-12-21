# Qué sabemos del aprendizaje y qué sigue pendiente

Revisión de Codex del 21 de diciembre de 2026. Código del modelo en `31ebd9d`. Herramientas de comprobación en `c7fe067`. [Registro local](ensayos/0001-cpu.md) · [Decisiones](README.md) · [Próximas pruebas](PROTOCOLO.md).

**Conclusión de trabajo.** Los ensayos anteriores muestran que una recompensa puede sesgar la postura de un brazo durante minutos. Falta demostrar que la versión actual elige la acción adecuada para la situación, la conserva tras recuperar el estado y puede aprender otra. La señal más prometedora en la mano quedó sin su control. En la marcha, una realización ganó y otra empató aproximadamente con su control.

## Del estudio original a la simulación

| Capa | Lectura dentro del proyecto | Implicación para el estudio |
|---|---|---|
| Investigación | [Índice de la investigación](../../brain-map/README.md), [desarrollo y plasticidad](../../brain-map/02-celular/06-desarrollo-y-plasticidad.md), [sistemas sensoriales y motores](../../brain-map/04-funcional/03-sistemas-funcionales.md), [sueño](../../brain-map/04-funcional/06-sueno.md) | Distinguir la descripción anatómica de la hipótesis de circuito. La ficha funcional ya recoge los husos, 3a y el generador de la marcha. No confundir la anotación antigua del apartado 23 con una ausencia actual de bibliografía. |
| Implementación | [Arquitectura](../ARQUITECTURA.md), [neuroquímica](../NEUROQUIMICA.md), [genoma](../../cerebro/genoma/aprendizaje.py), [simulador](../../cerebro/simulador.py) | La red de impulsos se desarrolla y ajusta por reglas locales. Una consigna cambia la tasa objetivo de una neurona de M1. Los pesos lentos, el permiso de consolidación, la homeostasis y el recambio evolucionan a ritmos distintos. |
| Cuerpo | [Interfaz](../INTERFAZ.md), [mundo](../../entrenamiento/mundo.py), [lecciones](../../entrenamiento/lecciones.py) y [sesión](../../entrenamiento/sesion.py) | El mundo devuelve percepción y contacto. Separar lo impuesto por el maestro, la intención estimada y el resultado en el mundo. Un tic del entrenador dura 50 ms de red. |
| Evidencia | [Entrenamiento](../ENTRENAMIENTO.md), [estudio, apartados 1–24](../ESTUDIO_APRENDIZAJE.md), [datos](../../estudios/aprendizaje/datos/), [notas de literatura](../../estudios/aprendizaje/literatura_aprendizajes.md) | Leer en orden temporal y registrar qué variante produjo cada cifra. Las notas bibliográficas incluyen referencias por verificar. Esta revisión contrasta archivos y pruebas del proyecto, sin validar externamente sus afirmaciones biológicas. |

En el genoma predeterminado a escala 1 hay **8.000.000 neuronas, 1.079 poblaciones, 9.565 proyecciones permitidas, 15.656 entradas y 4.152 salidas**. Se cotejaron el genoma y las tablas generadas. Ver [poblaciones](../POBLACIONES.md), [conexiones](../CONEXIONES.md) y [desarrollo a escala 1](../../resultados/desarrollo_1.md). El objetivo de sinapsis del genoma y el número que alcanzó un adulto concreto son cantidades distintas.

## Qué cambió y dónde está el bloqueo

1. **Genoma anterior, apartados 1–14.** En el diagnóstico inicial al 2 % se perdían cambios sinápticos y la homeostasis compensaba órdenes sostenidas. El recambio, el ruido y la relación débil entre la acción premiada y la actividad de M1 limitaban el aprendizaje. Los primeros experimentos agudos de `resultados/` medían otros fenómenos. La conclusión inicial del documento se refiere a esa versión.
2. **Aprendizaje de la mano, apartados 15–22.** Se introdujeron, entre otras piezas, una vía de recompensa más selectiva, dos tiempos de memoria, premotoras y consigna. En diseños anteriores al 10 % hubo ventaja frente al control y persistencia breve. El estudio registró que la guía directa del cerebelo competía con el mando cortical. La imitación completa no acumuló mejora fiable. La consigna fija por sí sola puede favorecer una postura en toda situación.
3. **Referencia vigente.** `GUIA_ADOPTADA` coincide con [guia_base.txt](../../estudios/aprendizaje/datos/guia_base.txt). Entre sus valores están `sal=0.1`, `cstk=24` y `pmk=20`. `MEMORIA` fija `consigna=0.01` y `sube_da=0.15`. [validar4.log](../../estudios/aprendizaje/datos/reg/validar4.log) registra mando de +0,302 y +0,491 Hz por Hz, con las dos líneas de conducta vacías. No se puede transferir sin más el resultado positivo de [validar3.sh](../../estudios/aprendizaje/datos/reg/validar3.sh) al diseño posterior.
4. **Marcha, apartados 23–24.** La cadena de bajada mueve las piernas al imponer un ritmo. En el ensayo `w1` se añadieron ritmo medular y una vía de propiocepción. La lectura de la fase en M1 pasó de aproximadamente 0 a 0,27–0,28 según el estudio. La oscilación residual en reposo y dormido sigue siendo un riesgo. Poder leer la fase tampoco demuestra que se use para elegir el paso correcto.
5. **Asignación del premio.** [P102](../../estudios/aprendizaje/p102_mapa.py) consiguió avances con una señal ideal externa y ajustes dirigidos a las piernas. [P95](../../estudios/aprendizaje/p95_andar_premio.py) con mapa6 utiliza gotas reales del modelo y una exploración más amplia. Ambos usan 4 s y el percentil 85 de un minuto. Difieren en la frecuencia de decisión (250 frente a 50 ms), el periodo refractario (2 frente a 3 s), qué parámetros exploran y cómo se actualizan. [P104](../../estudios/aprendizaje/p104_mensaje.py) motivó rectificar y saturar la señal en `Cerebro._mensaje`. El resultado posterior de `24.5` sigue siendo mixto.
6. **Manipulación.** Hay ocho lecciones. `comer` empieza con comida entregada en mano y `ir_a_comida` incluye cogerla para ingerirla. `Mundo._manos` permite coger y soltar. Sigue faltando una lección que mida el traslado de un objeto concreto a un destino y la liberación allí.

## Resultados que se pueden volver a calcular

En cada celda de las columnas centrales aparece la media de mano derecha menos izquierda al principio y al final, sin gotas. El contraste descuenta el cambio del control acoplado. Las unidades corresponden a la salida de [medida](../../entrenamiento/operante.py), que promedia hombro y codo. **No son respuestas por minuto.**

| Par P14, escala 0,1 | Gotas por sesión | Contingente | Acoplado | Contraste |
|---|---:|---:|---:|---:|
| `p78_c0.01`, diseño anterior | 326 | −0,00486 → +0,13168 | −0,00486 → −0,02842 | +0,16010 |
| `p78_c0.03`, diseño anterior | 328 | −0,00315 → +0,14432 | −0,00315 → +0,03364 | +0,11068 |
| `mano1`, w1 con mapa y tono, sin consigna | 234 | +0,01485 → +0,04881 | +0,01485 → +0,15780 | −0,10899 |

```sh
python estudios/aprendizaje/comparar_mano.py p78_c0.01 p78_c0.01_aco
python estudios/aprendizaje/comparar_mano.py p78_c0.03 p78_c0.03_aco
python estudios/aprendizaje/comparar_mano.py mano1_con mano1_aco
```

Los resúmenes tienen 2 min iniciales, 16 de entrenamiento y 2 finales. Las condiciones de cada par registran las mismas opciones salvo el origen de las gotas y coinciden sus recuentos. Faltan los NPZ para comprobar el desfase tic a tic. Cada fila es un par histórico. Comparar sus magnitudes entre diseños no aísla el efecto de una sola regla.

## Resultados que dependen del informe anterior

- **Mano con las dos reglas**. [mano2.sh](../../estudios/aprendizaje/datos/reg/mano2.sh) activa `consigna=0.01 explora=3 explora_mapa=0.7` pese al comentario de cabecera. [mano3.sh](../../estudios/aprendizaje/datos/reg/mano3.sh) activa solo la consigna de esas opciones. La cifra 0,93 frente a 0,50 de `24.6` compara manos dentro de la sesión en el minuto 18. El control de otra sesión no se completó. Los dos `.res` están vacíos en esta copia.
- **Marcha con mapa y tono, sin consigna**. En [mapa6.sh](../../estudios/aprendizaje/datos/reg/mapa6.sh), según `24.5`, las diferencias finales sin gotas fueron **−0,2 m/min** (9,2 frente a 9,4) y **+7,1 m/min** (11,7 frente a 4,6). Las dos condiciones compartieron la línea base dentro de cada par. `semilla=1,2` cambia el ruido y la exploración después de cargar la misma plantilla. Se conservan vectores de mapa y tono, faltan las series de avance y los calendarios de gotas. [mapa7.sh](../../estudios/aprendizaje/datos/reg/mapa7.sh) propone repetir con consigna.
- **Evidencia local ausente**. No están `resultados/estado_adulto_0.1`, `estudios/aprendizaje/datos/estado_p40_w1_e0.1`, los pares P84 y mano2 ni los estados entrenados de P95. El [ignore del estudio](../../estudios/aprendizaje/.gitignore) excluye estados, NPZ y ciertos registros. Pueden existir en la máquina anterior. La ausencia en este clon no demuestra que nunca se generaran.

## Riesgos detectados al leer el código

| Hallazgo comprobable | Riesgo para la conclusión | Prueba discriminante |
|---|---|---|
| [P14](../../estudios/aprendizaje/p14_operante.py) limita las gotas al tramo central, mantiene el aprendizaje activo y escribe series y resúmenes. | Con exploración activa, el cambio de postura al final puede ser transitorio. Los JSON no permiten restaurar un cerebro. | Evaluar copias antes y después, con exploración desactivada. Comparar con el tramo final original. |
| P95 usa `m.v × 0,05`. `Mundo._mover` actualiza el rumbo y devuelve longitud recorrida. | Se puede avanzar localmente girando, y la longitud cuenta también el retroceso. | Registrar posición y orientación por tic, contrastar círculos, giros sobre el sitio y marcha dirigida. |
| En P95 la fase de borrado sigue a la prueba y pone a cero solo mapa y tono. | La consigna sigue presente en mapa7. El paso del tiempo y la adaptación confunden la comparación. | Partir de la misma instantánea en ramas intacta, simulación de borrado sin efecto y ablaciones individuales. |
| En [el simulador](../../cerebro/simulador.py) detener `aprendizaje` y `estructural` deja llamadas a `_asentar`, homeostasis y reparto de consigna. | Una evaluación larga puede modificar el estado aun sin recompensa. | Medir cambios antes y después y descartar la copia de evaluación. Verificar por separado la retención con la red viva. |
| [P38](../../estudios/aprendizaje/p38_imitacion.py) llama a [cerebro_adulto](../../cerebro/interfaz/__main__.py). Si falta la carpeta, esa función puede crear un adulto y toma 0,05 al no recibir escala ni metadatos. | Ejecutar mapa7 sin plantilla puede producir otra escala o varias escrituras simultáneas. Los guiones reutilizan nombres de salida. | Comprobar carpeta, firma, variante, escala, semilla, guía y reglas efectivas antes de ejecutar. Crear la plantilla de ensayo una sola vez, por separado, con [P40](../../estudios/aprendizaje/p40_desarrollar.py), si hace falta al reanudar. |

**Hipótesis para discutir.** La especificidad del movimiento puede perderse al asignar la misma recompensa a demasiados parámetros explorados. Otra posibilidad es que se esté midiendo un efecto pasajero de la exploración. Primero separar ejecución y exploración en la mano. Si existe ventaja retenida, comparar exploración de piernas y exploración general en marcha bajo el mismo calendario experimental y con controles propios.
