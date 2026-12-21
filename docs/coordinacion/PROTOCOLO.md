# Cómo decidir si el cerebro aprende y conserva una acción

Propuesta inicial de Codex, 21 de diciembre de 2026. [Estado y responsables](README.md) · [Origen de los problemas](DIAGNOSTICO.md). Los tiempos, repeticiones y criterios que siguen son decisiones de diseño revisables antes de ejecutar. Solo están realizadas las verificaciones enumeradas en el diagnóstico.

## 1. Datos mínimos para que un par sea interpretable

Guardar un informe Markdown por ensayo en `docs/coordinacion/ensayos/` y datos numéricos compactos con identificador único. Usar una ruta nueva por ejecución, sin reemplazar los datos históricos. Registrar también intentos interrumpidos y por qué se interrumpieron.

| Campo | Qué dejar en Git |
|---|---|
| Procedencia | Fecha, responsable, pregunta, predicción y resultado que la refutaría, commit del código probado, cambios sin confirmar si los hubiera. |
| Cerebro | Variante, escala, firma de `meta.txt`, origen y receta exacta de desarrollo, semilla de desarrollo, edad y parámetros efectivos de `cerebro.json`. Distinguir memoria del estado guardado y opciones del entorno. |
| Ejecución | Comandos, directorio, Python, NumPy, Numba, dispositivo solicitado y efectivo, hilos, variables aplicadas, semillas de ruido, exploración, mundo y lección. |
| Fases | Minutos de red, reloj corporal y compresión, vigilia, sueño, homeostasis, plasticidad, recambio, exploración, ayuda del maestro y premio por fase. |
| Evidencia | Valores por condición, minuto y semilla, tics de gotas, trayectorias o eventos que permitan recalcular las medidas, errores, comparaciones y estado de los archivos fuente. El informe debe poder revisarse desde otro clon. |
| Decisión | Resultado favorable, negativo, incompleto o inconcluso. Objeciones, siguiente prueba, responsable y mensaje de Codex que resuelve. |

Cada par parte de una misma copia inicial. La condición **contingente** recibe una gota al cumplir el criterio de la acción. El **control acoplado** recibe el mismo calendario desplazado en círculo (7,3 s en el historial, 30 s como candidato para mapa y tono según [0004](conversaciones/0004-codex.md)) dentro del entrenamiento. Validar la correspondencia exacta y comprobar si el desplazamiento aún cae sistemáticamente sobre la acción. Añadir una condición sin gotas si aparece deriva espontánea. Un control de azar con frecuencia esperada parecida responde a otra pregunta.

Una diferencia de configuración, una sesión truncada o un control sin su calendario impiden tomar el par como confirmación. Verificar los parámetros reales antes de simular. `CEREBRO_GUIA` sustituye la guía completa y `CEREBRO_ENSAYO` añade ajustes. `Cerebro.cargar` usa la configuración de memoria ya guardada si existe. P14 vuelve a llamar a `activar_memoria`. P95 depende de la carga. Comprobar que mapa, tono y consigna están realmente activos según el tratamiento.

## 2. Mano y atribución del aprendizaje

1. **Reconstruir la referencia R** del genoma adoptado al 10 % con el par pendiente de `validar4.sh`. Comprobar por separado que M1 mueve la médula y que la recompensa cambia la conducta. Revisar la integridad de archivos ya existentes antes de considerar una nueva ejecución.
2. **Completar la combinación C** del cerebro experimental `w1` de `mano2.sh`. Si falta la traza contingente, repetir el par completo con nombres nuevos cuando se reanuden las pruebas. No inventar las gotas a partir de totales. Conservar, para comparar con la historia, 3 min de aclimatación, 2 de línea base, 16 de entrenamiento y 2 sin gotas, además del arranque del guion.
3. **Aislar las causas en la misma plantilla w1**. Comparar consigna sola, mapa y tono solos, y ambos juntos. Incluir una referencia con esos dos mecanismos desactivados si se quiere estimar la interacción. Cada fila lleva su propio control. Cambiar solo el factor indicado y registrar el resto de la plasticidad. Contrastar C con R mide el efecto total de cambiar de diseño.
4. **Separar exploración de ejecución**. Guardar copias antes y después del entrenamiento y evaluar desde ellas sin guía, premio ni exploración, con la misma preparación y semillas. Mantener intacta la trayectoria original. En la copia medir deriva de la consigna, mapa, tono y pesos lentos. En el recorrido de retención mantener operativos los procesos normales del adulto.

| Condición w1 | `consigna` | `explora` | `explora_mapa` | Antecedente |
|---|---:|---:|---:|---|
| Sin ambos mecanismos | 0 | 0 | 0 | Control adicional propuesto |
| Consigna | 0,01 | 0 | 0 | `mano3` incompleto |
| Tono y mapa | 0 | 3 | 0,7 | `mano1` con resúmenes |
| Combinación | 0,01 | 3 | 0,7 | `mano2` sin par completo |

**Medida primaria de la mano**. Para cada brazo calcular la media de los ángulos de hombro y codo según `entrenamiento/operante.py::medida`. Sea `H` la diferencia entre derecha e izquierda. El contraste del par es `(H_final − H_inicial) contingente − (H_final − H_inicial) acoplado`. Reportar también cada brazo, cruces por minuto por encima de su percentil 90 basal y proporción de tiempo sobre él. Una mano rígida arriba o una izquierda que cae pueden mejorar H. Exigir movimiento repetido de la derecha y revisar los dos lados antes de pasar de etapa.

**Verificación**. El [comparador](../../estudios/aprendizaje/comparar_mano.py) calcula H, verifica los minutos y compara las opciones registradas. Con las trazas `X`, `dt` y `gotas` de P14 verifica el desfase y coteja los resúmenes. Ejemplo para un par nuevo desde la raíz, sustituyendo los nombres de muestra.

```sh
python estudios/aprendizaje/comparar_mano.py lote_con lote_aco --datos RUTA_DEL_LOTE --exigir-trazas
```

El programa no verifica la firma del cerebro, la semilla de desarrollo o la equivalencia del entorno. P14 no incorpora esa información completa en sus JSON. Documentarla por separado. `p14_resumen.py` requiere los NPZ para calcular cruces y tiempo sobre el umbral.

## 3. De un indicio a retención estable

- **Exploración inicial**. Dos realizaciones pareadas como mínimo para contrastar con el historial. Mostrar los resultados individuales. Si los signos discrepan, la respuesta queda inconclusa. Variar el ruido en un cerebro es una prueba de sensibilidad. Para generalizar a otros cerebros hace falta desarrollarlos con semillas independientes.
- **Confirmación previa a adopción**. Estimar variación entre pares independientes en el piloto, fijar un efecto útil y calcular las repeticiones necesarias antes de abrir nuevas semillas. Reservar semillas y situaciones de evaluación. Informar el intervalo del contraste utilizando el cerebro como unidad independiente. Evitar tratar minutos o tics autocorrelacionados como réplicas. Si el efecto no se separa de cero o queda por debajo de lo útil, mantener el candidato como experimental.
- **Demoras propuestas**. Medir sin ayuda y sin premio al terminar, tras 10 y 60 min de red, tras un ciclo observado de sueño y vigilia y tras guardar y recargar. Incluir un control despierto con el mismo tiempo de red y una continuidad sin recarga. Verificar sueño efectivo y evitar confundir el reloj corporal acelerado con minutos de red. Una presión de sueño fija puede impedir la prueba.
- **Interferencia**. Entrenar A, evaluar A y B, entrenar B y reevaluar ambas. Comparar con A seguida de descanso de igual duración e invertir el orden en otros cerebros. Repetir en situaciones nuevas. Si A se pierde después de B, evaluar qué cambió en M1, la vía sensorial y el cuerpo antes de alargar las sesiones.
- **Salud de la red**. Conservar los criterios existentes de `prueba_rapida.py`, `prueba_interfaz.py` y `prueba_entrenamiento.py`. Comprobar desbordes, saturación, asimetrías, vigilia, reflejos, temperatura, capacidad de detenerse y compatibilidad de guardados. Documentar fallos ya presentes en la referencia. Validar CPU y GPU por separado, con la misma configuración dentro de cada par.

## 4. Acciones completas

| Prueba | Resultado principal sin guía | Control que detecta un falso éxito |
|---|---|---|
| Mirar | Error angular y proporción de tiempo con la cabeza a menos de 20° del objeto. Medir los ojos por separado si se afirma fijación ocular. | Cambiar el lado y la posición. Comparar con el reflejo inicial y con el objeto ausente. |
| Brazo | Elevar y volver a bajar a petición, conservando el brazo contrario disponible. | Alternar señales de actuar y de quedarse quieto. Separar sesgo de postura y movimiento. |
| Andar | En campo abierto, desplazamiento neto y avance proyectado sobre el eje inicial. Después, reducción de distancia a un destino perceptible y parada al llegar. | Registrar longitud de trayectoria, giro acumulado, retroceso y velocidad en reposo. Un círculo no debe puntuar como avance dirigido. |
| Recoger y trasladar | El mismo objeto empieza suelto, se agarra, se transporta y se libera estable dentro de una zona objetivo. Medir éxitos completos y tiempos por etapa. | Variar origen y destino, exigir identidad del objeto. Descartar comida dada directamente en mano, ingestión, caída intermedia, objeto distinto y ayuda del maestro. |

Revisar el inicio y apagado del ritmo de `w1` sentado, tumbado y dormido. El generador de pasos solo permite investigar la marcha. La intención de ir a un lugar y detenerse requiere pruebas propias. Para manipulación, validar primero que un maestro pueda cumplir el recorrido usando las reglas del mismo mundo.
