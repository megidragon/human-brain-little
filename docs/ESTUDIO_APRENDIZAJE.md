# Estudio: por qué el cerebro no aprendía, y qué lo arregló

> **Seguimiento del estudio.** Los resultados dependen de la versión del genoma. Consultar el [diagnóstico vigente](coordinacion/DIAGNOSTICO.md), el [protocolo de retención](coordinacion/PROTOCOLO.md) y el [registro de decisiones y conversaciones](coordinacion/README.md).

*14 de diciembre de 2026. Medido en el cerebro adulto del 2 % (`resultados/estado_adulto_0.02`: 160.970 neuronas, 3,52 millones de sinapsis), en la CPU. Los guiones y los datos están en `estudios/aprendizaje/`. El estudio mide y propone, y no cambia el genoma. Después se ensayaron las propuestas P1 y P2 detrás de un interruptor del núcleo que está apagado, y la parte de P6 que toca a la dopamina con genomas de prueba que no están en el proyecto (apartado 12). Por último se ensayó, igual, un cambio de la vía del premio que sí separa el premio del ruido (apartado 12). Apagado, el núcleo hace exactamente lo mismo que antes.*

*15 de diciembre de 2026: el cerebro ya aprende un movimiento por el premio. Los cambios que lo consiguen están adoptados en el genoma como variante nueva; lo que sigue describe el cerebro anterior, que se conserva, y el final del apartado 12 cuenta el arreglo y sus comprobaciones.*

*El mismo día se entrenó a Claudio por imitación con ese cerebro: seis rondas de las ocho lecciones, 296 minutos simulados, sin ningún cambio en lo que hace solo. El entrenamiento se paró y se midió por qué: está en el apartado 15.*

*23 de diciembre de 2026: con el maestro llevándole el cuerpo ya aprende a andar y a llevarse la comida a la boca, en minutos, y lo conserva un rato. Coger cosas y dejarlas en otro sitio, todavía no. Está en el apartado 25. El entrenamiento está parado a petición del usuario.*

*El mismo día, en el simulador de física: aprender a sostener la cabeza apenas funciona, y ya se sabe por qué. Está en el apartado 26, con el arreglo que falta probar.*

*24 de diciembre de 2026: con un reflejo de estiramiento y una regla que deja tensar los dos lados, un recién nacido aprende en minutos a sostener la cabeza y a sentarse erguido. Está en el apartado 27.*

## Conclusión

El cerebro adulto no aprende por diseño. No es un fallo del entrenamiento de Claudio ni un parámetro mal ajustado: son siete causas, medidas una por una, y varias bastan por sí solas.

Tres afectan a cualquier aprendizaje:

1. **Ninguna regla guarda lo que escribe.** Un cambio puesto a mano en los pesos se pierde en un 79 % a los 30 segundos en las sinapsis hebbianas, y en un 84 % a los 2 minutos en las de premio. A los 20 minutos queda el 6 %. Las reglas llevan cada peso a un punto de equilibrio y lo reescriben sin parar, haya o no algo que aprender.
2. **La homeostasis deshace en un minuto cualquier cambio sostenido.** De una orden constante al brazo queda el 8 % al segundo minuto.
3. **Las sinapsis sin reforzar se renuevan con el reloj acelerado del cuerpo.** Viven 20 minutos de red en el entrenamiento y 80 en el servidor. Tras 5 horas, el 74 % de las sinapsis de premio son otras.

Cuatro afectan al aprendizaje por premio:

4. **Lo que se premia no lo causa la parte que aprende.** El movimiento espontáneo nace del azar del disparo de las 2 motoneuronas de cada músculo. Ni la corteza motora ni el estriado lo preceden, así que no hay nada que reforzar.
5. **La señal de premio no destaca de su ruido.** Una gota sube la señal de dopamina entre 0,18 y 0,33; sin gotas, esa señal ya varía 0,30. Las neuronas de dopamina de cada lado disparan en bloque, arrastradas por los núcleos que las excitan, y poner más no lo arregla (apartado 12).
6. **El estriado no manda sobre el cuerpo.** Con sus sinapsis puestas en el máximo que la regla podría escribir, la mano no se mueve, ni siquiera sin homeostasis.
7. **Nada aprende a predecir el premio.** Lo que llega a las neuronas de dopamina llega por sinapsis fijas.

La primera es la principal: mientras las reglas no guarden, arreglar las demás no deja nada aprendido. Parte de la 6 es propia de la red del 2 %; la 5 lo es solo a medias (apartado 12); las demás no dependen del tamaño de la red, salvo la 4, que no se sabe (apartado 10).

Las piezas existen y tienen el signo correcto (apartado 8). Las propuestas están en el apartado 11. Las dos primeras se han ensayado (apartado 12): arreglan la retención, pero con los umbrales que lo consiguen el premio escribe tres veces menos, así que no están adoptadas. También se ha ensayado dar más neuronas a la dopamina (P6): no separa el premio del ruido. Lo que sí lo separa es cambiar la vía del premio: con las fibras del gusto calladas en reposo, el dulce más fuerte y la cadena del premio a su tamaño real, la gota da una señal de 3,4 a 4 veces el ruido, y con P1 y P2 el estriado retiene el 90 % a los 20 minutos y el premio deja un cambio que sigue ahí a los 10 minutos. Y con un permiso de consolidación único para todo el cerebro, dado solo por la dopamina, en reposo no se guarda nada y con premio sí. Todo junto se probó en el operante de la mano con un cerebro del 10 % en la GPU: el premio escribe y lo escrito se queda, pero la mano no aprende, porque escribe igual con premio merecido que al azar (causas 4, 6 y 7). Después se consiguió que el movimiento naciera en la corteza (callando en reposo el reflejo de retirada, que ocupaba los flexores); el operante sigue sin aprender, y lo que queda son las causas 6 y 7. Son ensayos con genomas de prueba; nada está adoptado.

## Cómo se ha medido

Para que algo quede aprendido tienen que cumplirse cinco cosas a la vez. El estudio mide cada una por separado, en vez de entrenar otra vez y mirar si la conducta cambia:

| Eslabón | Pregunta |
|---|---|
| Señal | ¿La señal que enseña se distingue de su propio ruido? |
| Traza | ¿Quedan marcadas las sinapsis que causaron lo que se premia? |
| Cambio | ¿El cambio de peso es específico, o cambia todo a la vez? |
| Retención | ¿El cambio sobrevive a la plasticidad de fondo, a la homeostasis y al recambio de sinapsis? |
| Expresión | ¿La vía que aprende manda sobre la conducta? |

Todas las simulaciones parten del mismo adulto y usan la situación del condicionamiento operante de `entrenamiento/operante.py`: el alumno sentado, despierto, con el reloj del cuerpo a ×72 y la plasticidad a ×2, como en el entrenamiento de Claudio. Lo que se premia es subir la mano derecha (el ángulo medio del hombro y del codo), con una gota dulce.

| Medida | Qué hace | Guion |
|---|---|---|
| M0 | Compara, sinapsis a sinapsis, los cerebros guardados de Claudio (sin simular) | `m0_pesos_guardados.py` |
| S1 | Censo de la vía motora: neuronas, sinapsis y reglas | `s1_censo.py` |
| S2 | Escalas de tiempo que salen de las fórmulas del código | `s2_tiempos.py` |
| S3 | De dónde sale la excitación de cada estación: ruido propio o sinapsis | `s3_presupuesto.py` |
| M1 | 25 minutos de operante con premio y 25 sin él, grabando cada 50 ms la dopamina, la traza, los pesos y todas las estaciones | `m1_cadena_operante.py`, `m1_analizar.py`, `m1_extra.py` |
| M2 | Respuesta a un escalón: una orden sostenida a las motoneuronas, con y sin homeostasis; el máximo que la regla de premio podría dejar, puesto a mano; y una corriente al estriado y a la corteza motora | `grabar.py`, `m2_analizar.py` |
| M4 | Una «memoria» puesta a mano en los pesos, y fotos de todos los pesos durante 20 minutos | `grabar.py`, `m4_analizar.py` |

## 1. Ninguna regla guarda lo que escribe

Las tres reglas de plasticidad (hebbiana, de premio y cerebelosa) tienen la misma forma: cada vez que actúan, acercan el peso a un punto de equilibrio que depende de la actividad del momento. Y actúan sin parar, haya o no algo que aprender. La hebbiana escribe con cada coincidencia casual entre dos neuronas que disparan a 3 Hz; la de premio, con cada fluctuación de la dopamina. El peso no acumula historia: refleja la actividad del último minuto.

**La prueba (M4).** Al minuto de empezar se impone una «memoria» a mano: al 5 % de las sinapsis plásticas se les sube el peso a 0,9 de su máximo y a otro 5 % se les baja a 0,15 (240.000 sinapsis en total). Después el cerebro sigue despierto y tranquilo, sin premio y sin estímulos nuevos. La tabla dice qué fracción del cambio impuesto queda:

| Sinapsis | 30 s | 1 min | 2 min | 5 min | 10 min | 20 min |
|---|---:|---:|---:|---:|---:|---:|
| Hebbianas de la corteza | 21 % | 10 % | 6 % | 6 % | 6 % | 6 % |
| Hebbianas, corteza → motoneuronas | 27 % | 9 % | 2 % | 3 % | 0 % | 0 % |
| Hebbianas del hipocampo | 22 % | 19 % | 15 % | 11 % | 15 % | 13 % |
| Inhibitorias | 37 % | 25 % | 16 % | 10 % | 10 % | 11 % |
| De premio, vía directa | 58 % | 35 % | 16 % | 6 % | 6 % | 6 % |
| De premio, vía indirecta | 60 % | 37 % | 17 % | 5 % | 4 % | 5 % |
| Cerebelo | 78 % | 67 % | 54 % | 35 % | 22 % | 17 % |

En las sinapsis hebbianas de la corteza, el 79 % de lo impuesto se ha perdido a los 30 segundos. En las de premio, el 84 % a los 2 minutos. El cerebelo es la que más aguanta, y pierde la mitad en dos minutos.

La tabla se mide en los pares de neuronas unidos por una sola sinapsis. Una primera versión del análisis incluía los pares con varias, que la clave no distingue, y daba cifras algo más bajas en los primeros minutos (16 % en vez de 21 % a los 30 segundos en la corteza). A partir de los 2 minutos coinciden.

Nada más tocó esas sinapsis: no hubo premio, ni estímulo, ni sueño. Y no es el recambio: con el cableado congelado sale lo mismo (a los 20 minutos queda el 6 %, 0 %, 12 %, 10 %, 3 %, 5 % y 17 %, en el orden de la tabla). Son las propias reglas las que borran.

**Por qué.** Sale de las fórmulas del núcleo (S2):

- *Hebbiana.* En cada espiga presináptica, `w += eta·(lp·(wmax − w) − ld·w)`. Con dos neuronas que disparan sin relación entre sí, `lp` y `ld` no valen cero: valen la tasa de la otra neurona por el ancho de cada ventana (12,2 ms la de potenciación y 13,3 ms la de depresión). El peso tiende a 0,48 de su máximo con una constante de tiempo cuya mediana es de 53 s en la corteza, 26 s con la plasticidad ×2 de los bots, y de 15 s en el hipocampo.
- *De premio.* Cada 50 ms, `cambio = dopamina × traza`. La dopamina fluctúa ±0,30 sin premio (apartado 5) y todas las sinapsis están siempre algo marcadas (apartado 4), así que la regla mueve cada peso 1,1 veces su recorrido por minuto, sumando sin signo los cambios que aplica. Eso da una constante de alrededor de un minuto, que es la medida.
- *Cerebelosa.* En cada espiga de la fibra paralela, `w += eta·(alfa·(wmax − w) − traza·w)`: otra vez un punto de equilibrio.

**Lo mismo se ve en las sinapsis que nadie tocó.** Una sinapsis hebbiana de la corteza cambia de media 0,10 de su recorrido cada 30 segundos. Aun así, a los 10 minutos su peso se sigue pareciendo al que tenía (correlación de 0,71 a 0,77). No es memoria: cada sinapsis oscila alrededor de un punto de equilibrio propio, que depende de las tasas de sus dos neuronas y de con quién están conectadas. Por eso los cerebros guardados de Claudio conservan una correlación de 0,55–0,70 al cabo de horas (apartado 3) sin haber guardado nada. Las sinapsis de premio no tienen ni ese punto propio: la correlación de cada peso consigo mismo cae a 0,3 en minuto y medio y a 0,1 en 10 minutos.

**Con qué se compara.** Es un resultado conocido de los modelos: la regla hebbiana de límites blandos, que es la de este cerebro, retiene mucho menos que la de límites duros (Billings y van Rossum, 2009). En el cerebro real, lo que una sinapsis gana en una primera fase se pierde en horas si no se consolida, y consolidarlo requiere una segunda señal (Frey y Morris, 1997). Aquí no hay segunda fase: solo existe la primera, y dura segundos.

## 2. La homeostasis deshace en un minuto cualquier cambio sostenido

Cada neurona regula su tasa de disparo hacia un objetivo fijo. En el adulto lo corrige cada 250 ms y tarda alrededor de un minuto. `docs/ARQUITECTURA.md` ya lo dice: «borra cualquier respuesta sostenida». Por eso se quitó de los núcleos de la temperatura y del interruptor del sueño. En la vía motora sigue actuando con el factor completo en todas las estaciones: corteza motora, estriado, pálido, tálamo, neuronas de dopamina y motoneuronas (S1).

Aprender una conducta es conseguir que algo se haga más, o menos, de forma sostenida. Eso es justo lo que la homeostasis anula.

**La prueba (M2).** A los 60 s se da una orden constante a las motoneuronas de los flexores del hombro y del codo derechos (una corriente de 3 unidades) y se mantiene 3 minutos. No hay aprendizaje de por medio: es lo máximo que cualquier aprendizaje podría conseguir, puesto a mano.

| | Con homeostasis | Sin homeostasis |
|---|---:|---:|
| Subida de la mano, primeros 10 s | 0,275 | 0,346 |
| A los 30–40 s | 0,069 | 0,352 |
| Último minuto de la orden | 0,021 | 0,357 |
| Motoneuronas del hombro (reposo: 3,0 Hz), primeros 10 s → último minuto | 7,8 → 4,2 Hz | 8,9 → 8,6 Hz |
| Escala sináptica de esas motoneuronas | 0,19 → 0,04 | 0,19 |
| Al retirar la orden | callan del todo 40 s y tardan 2 minutos en volver | vuelven a 3 Hz en el acto |

Con homeostasis, a partir del segundo minuto queda el 8 % del efecto. Al retirar la orden, el brazo se queda sin fuerza durante dos minutos, porque la homeostasis había bajado la sensibilidad de esas motoneuronas a la quinta parte.

**Qué respeta y qué anula.** La homeostasis conserva las diferencias relativas: que una neurona responda más a una entrada que a otra. Anula cualquier cambio del nivel medio que dure más de un minuto. El entrenamiento operante medía justo eso, la media de la subida de la mano por bloques de 5 minutos, así que aunque todo lo demás funcionara, esa medida no podía moverse.

Lo mismo le pasa a la dopamina. Con 14 gotas por minuto, las neuronas de dopamina disparan de media 4,01 Hz, igual que sin ninguna gota (4,01 Hz), y la dopamina media del putamen es idéntica (1,092 en los dos casos). Cada ráfaga de premio se paga con un nivel más bajo entre premios.

**No basta con quitarla.** Sin homeostasis, y con la plasticidad en marcha, las tasas se quedan entre un 30 y un 50 % por encima de su objetivo: la salida de M1 en 5,3 Hz en vez de 4,0, y la vía directa del putamen en 1,5 Hz en vez de 1,0. En 6 minutos no se disparan, pero la red necesita algo que la sujete. Lo que sobra es la velocidad.

**Con qué se compara.** En la corteza real el escalado sináptico tarda de horas a días (Turrigiano y otros, 1998, lo midieron tras 48 horas de silencio). Un minuto de red son 18 minutos del reloj del cuerpo en el servidor y 72 en el entrenamiento: aun contado así, es decenas de veces más rápido que el real.

## 3. Las sinapsis sin reforzar se renuevan con el reloj acelerado

En el adulto, una sinapsis plástica que no se ha reforzado vive de media un día, y reforzarla le alarga la vida (`VIDA_DEBIL_S` y `K_ESTABLE` en `cerebro/simulador.py`). Ese día es del reloj del cuerpo. El aprendizaje, en cambio, ocurre en tiempo de red, que no se acelera. La vida media, en tiempo de red (S2):

| Peso ganado (0 = el de nacimiento, 1 = el máximo) | Entrenamiento (reloj ×72) | Servidor (reloj ×18) |
|---|---:|---:|
| 0 | 20 min | 80 min |
| 0,1 | 36 min | 2,4 h |
| 0,2 | 65 min | 4,3 h |
| 0,5 | 6,4 h | 25 h |
| 1 | 5 días | 20 días |

Para que una sinapsis dure una sesión de entrenamiento tiene que haber ganado ya la mitad de su recorrido, y lo tiene que haber hecho en menos de 20 minutos. Como las reglas no acumulan peso (apartado 1), casi ninguna lo consigue. Se ve en la prueba de la memoria impuesta: a los 20 minutos seguía el 76 % de las sinapsis hebbianas a las que se había subido el peso a 0,9 y el 81 % de las que se había bajado a 0,15. La protección por peso no protege cuando el peso vuelve a su sitio en un minuto.

**Lo medido (M0).** Comparación, sinapsis a sinapsis, de los cerebros guardados de Claudio:

| De → a (tiempo de red) | Sinapsis | Siguen existiendo | Correlación del peso de las que siguen |
|---|---|---:|---:|
| Plantilla → Claudio tras la imitación (16 h) | corteza → estriado, vía directa | 25 % | 0,05 |
| | corteza → estriado, vía indirecta | 26 % | 0,14 |
| | hebbianas de la corteza | 32 % | 0,55 |
| | hebbianas del hipocampo | 34 % | 0,23 |
| | inhibitorias | 61 % | 0,18 |
| | cerebelo (sin recambio) | 100 % | 0,13 |
| Claudio → tras el operante con premio (4,7 h) | corteza → estriado, vía directa | 26 % | 0,04 |
| | hebbianas de la corteza | 47 % | 0,68 |
| Operante con premio frente a su hermano con gotas al azar | corteza → estriado, vía directa | 28 % en común | 0,05 |
| | hebbianas de la corteza | 48 % en común | 0,70 |

Tres cuartas partes de las sinapsis que aprenden por premio se sustituyen en menos de 5 horas, y las que quedan tienen un peso sin relación con el que tenían. El cerebro premiado y su hermano con gotas al azar se parecen entre sí lo mismo que cada uno se parece a su punto de partida.

El entrenamiento va además cuatro veces más deprisa que la vida en el servidor (×72 frente a ×18), así que olvida cuatro veces antes de lo que olvidarán los bots.

## 4. En el aprendizaje por premio, lo que se premia no lo causa la parte que aprende

La regla de tres factores refuerza las sinapsis corteza → estriado que estaban activas justo antes del premio. Solo sirve si esa actividad causó el movimiento premiado. En este cerebro no lo causa.

**Qué precede al movimiento (M1).** Actividad de cada estación alrededor de los 360 momentos en que la mano derecha superó el listón, en desviaciones típicas respecto de su media (por encima de 3 es señal clara):

| Estación | De 0,5 a 0,2 s antes | Últimos 0,2 s | 0,3 s después |
|---|---:|---:|---:|
| Motoneuronas del flexor del hombro derecho | +5,5 | +19,2 | +1,3 |
| Motoneuronas del flexor del codo derecho | +5,7 | +21,7 | +2,6 |
| M1 izquierda, las neuronas que proyectan a esos músculos | −0,8 | −0,2 | +2,3 |
| M1 izquierda, toda la salida | −1,1 | −2,2 | +4,4 |
| Tálamo motor izquierdo (VL) | −0,3 | −0,9 | +5,3 |
| Pálido interno izquierdo | −0,1 | +1,0 | −0,2 |
| Putamen izquierdo, vía directa | −1,6 | −3,0 | +7,6 |
| Putamen izquierdo, vía indirecta | +3,0 | +0,4 | +1,6 |

Antes del movimiento solo suben las propias motoneuronas. El estriado se aparta apenas, y en sentido contrario al que haría falta: algo menos de vía directa. La corteza motora, el tálamo y el estriado responden después, por la propiocepción y por el sabor. La correlación de la subida de la mano con la tasa de sus motoneuronas es de +0,32 y +0,38; con cualquier otra estación queda por debajo de 0,05.

**De dónde sale entonces el movimiento.** Cada músculo tiene 2 motoneuronas en la red del 2 %. Su tasa conjunta, en ventanas de 250 ms, varía 2,1–2,4 Hz, lo mismo que dos neuronas que dispararan al azar (2,45 Hz). El umbral de reclutamiento del músculo está puesto a media desviación típica de ese ruido (`K_RUIDO` en `cerebro/interfaz/efectores.py`), precisamente para que el cuerpo se mueva. El movimiento espontáneo es, por tanto, el azar del disparo de las motoneuronas cruzando ese umbral.

No es que la corteza no llegue: M1 aporta el 34 % de la excitación de las motoneuronas del hombro (S3). Pero llega por 3 neuronas por motoneurona, que disparan sin orden entre ellas. Además, cada neurona recibe una parte de su excitación de un ruido propio, independiente del resto: entre el 29 y el 47 % en todas las estaciones de la vía motora menos el tálamo (15 %).

**La traza no señala nada.** La traza de elegibilidad media de las sinapsis corteza → putamen es la misma en el momento de la gota (+0,040) que un segundo antes (+0,042) y que en la simulación sin gotas (+0,043). Todas las sinapsis están siempre un poco marcadas, y ninguna más cuando llega el premio.

**El premio apenas pesa en lo que la regla escribe.** La regla aplica `cambio = dopamina × traza` cada 50 ms, con premio o sin él. Sumando esos cambios sin signo, la regla mueve cada peso alrededor de 1,1 veces su recorrido por minuto. Los premios añaden entre 0,004 y 0,027 por minuto: del 0,3 al 2,6 % de lo que la regla mueve sola.

| Corteza → putamen | Movimiento de fondo, sin premio (por minuto) | Lo que añaden 14 premios por minuto | Peso medio de los minutos 5 a 25, con premio | Sin premio |
|---|---:|---:|---:|---:|
| Izquierdo, vía directa | 1,13 | +0,007 | 0,476 | 0,474 |
| Derecho, vía directa | 1,05 | +0,027 | 0,482 | 0,470 |
| Izquierdo, vía indirecta | 1,22 | −0,004 | 0,535 | 0,537 |
| Derecho, vía indirecta | 1,21 | −0,012 | 0,534 | 0,543 |

El signo es el correcto: el premio sube la vía directa y baja la indirecta. Pero el desplazamiento es del 1 % del recorrido del peso, se alcanza en los primeros 5 minutos y ya no crece. Además es mayor en el putamen derecho, y la mano derecha la mueve el hemisferio izquierdo: el premio no distingue qué hemisferio hizo el movimiento.

**La conducta no cambia.** Subida media de la mano derecha por bloques de 5 minutos, con premio: 0,0059, 0,0061, 0,0055, 0,0051 y 0,0057. Sin premio: 0,0065, 0,0066, 0,0053, 0,0058 y 0,0057.

## 5. La señal de premio no destaca de su ruido

El premio sí llega a las neuronas de dopamina: pasan de 3,9 a 6,6 Hz a los 50 ms de la gota. Pero la señal que usa la regla (la desviación de la dopamina respecto de lo esperado) varía sola tanto como la mueve el premio:

| En el putamen | Valor |
|---|---:|
| Subida máxima tras una gota (a los 0,5 s) | +0,18 (izquierdo), +0,33 (derecho) |
| Desviación típica sin ninguna gota | 0,30 |
| Fracción del tiempo, sin gotas, con la señal más allá de ±0,2 | 53 % |
| Señal acumulada en los 2 s tras una gota | +0,04 ± 0,26 |
| Señal acumulada en 2 s cualesquiera | −0,07 ± 0,25 |

En la red del 2 % hay 6 neuronas de dopamina por núcleo y hemisferio. Su tasa conjunta, en ventanas de medio segundo, varía 1,2–1,4 Hz sobre una media de 4, casi lo mismo que 6 neuronas al azar (1,16 Hz). Como la regla cambia los pesos con cualquier desviación, ese ruido es el que escribe.

**Corrección tras el ensayo de P6 (apartado 12).** La primera versión de este apartado decía que el ruido salía del número de neuronas y que en la red completa bajaría a 0,05. No es así. Que 6 neuronas varíen como 6 neuronas al azar era una coincidencia: con 60 neuronas de dopamina por núcleo el ruido es el mismo, porque todas las de un lado disparan a la vez, arrastradas por los núcleos que las excitan. Con toda la cadena del premio en su tamaño real el ruido baja a la mitad, pero la respuesta a la gota también.

## 6. El estriado no manda sobre el cuerpo

El único paso que aprende por premio es corteza → estriado. De ahí en adelante todo es fijo: estriado → pálido → tálamo. Para que lo aprendido cambie la conducta, un cambio en el estriado tiene que llegar a los músculos.

**La prueba (M2, «techo»).** A los 60 s se ponen a mano todas las sinapsis corteza → putamen izquierdo en lo máximo que la regla de premio podría escribir: las de la vía directa en su peso máximo y las de la indirecta en el 10 %. Ningún entrenamiento llegaría tan lejos.

| Estación | Con homeostasis: antes → primeros 30 s → resto | Sin homeostasis: antes → después |
|---|---:|---:|
| Putamen izquierdo, vía directa | 1,0 → 2,4 → 1,0 Hz | 1,3 → 6,5 Hz |
| Putamen izquierdo, vía indirecta | 1,0 → 0,35 → 1,0 Hz | 1,7 → 0,4 Hz |
| Pálido interno izquierdo | 60,2 → 57,9 → 60,2 Hz | 61,0 → 52,0 Hz |
| Tálamo motor izquierdo (VL) | sin cambio | 10,4 → 14,5 Hz |
| Salida de M1 izquierda | sin cambio | 5,2 → 5,3 Hz |
| Motoneuronas del flexor del hombro derecho | sin cambio | 3,2 → 3,3 Hz |
| Subida de la mano derecha | 0,005 → 0,006 → 0,007 | 0,003 → −0,001 |

Hay dos cortes, uno detrás de otro:

- **Con homeostasis**, el cambio no sale del estriado. La neurona espinosa baja su propia escala de 0,92 a 0,58 y en menos de un minuto dispara otra vez a 1 Hz.
- **Sin homeostasis**, el cambio se sostiene en el estriado (5 veces su tasa), llega al pálido (−15 %) y al tálamo (+40 %), y muere entre el tálamo y la corteza motora: la salida de M1 sube un 2 % y ni las motoneuronas ni la mano se enteran.

Una corriente directa a la vía directa del putamen, sin homeostasis, da lo mismo: putamen 7,8 Hz, pálido −19 %, tálamo +42 %, salida de M1 +2 %, mano sin cambio.

El segundo corte tiene explicación en el reparto de la excitación (S3): el tálamo motor aporta el 8 % de la excitación de la capa de salida de M1, así que un 40 % más de tálamo es un 3 % más para M1.

**La corteza motora sí llega a las motoneuronas, pero con poca ganancia y sin elegir músculo.** Una corriente a toda la capa de salida de M1 izquierda, sin homeostasis, durante 2 minutos:

| Salida de M1 izquierda | Motoneuronas del brazo derecho (media de 4 músculos) | Subida de la mano derecha |
|---:|---:|---:|
| 5,2 Hz (reposo) | 3,4 Hz | +0,001 |
| 9 Hz | 4,0 Hz | −0,020 |
| 20 Hz | 5,1 Hz | −0,086 |

Multiplicar por 4 la salida de M1 sube las motoneuronas un 50 %. Y el brazo se estira en vez de subir: el que más recibe es el extensor del codo (de 3,8 a 7,1 Hz) y el flexor del codo no cambia. Con homeostasis, además, la corteza vuelve a su tasa en menos de un minuto (su escala baja de 1,1 a 0,65).

Juntando los dos tramos: el estriado, puesto al máximo, sube la salida de M1 0,1 Hz. Con la ganancia medida, entre 0,12 y 0,16 Hz de motoneurona por cada Hz de M1, eso son 0,015 Hz en las motoneuronas. No se puede notar.

**El sustrato es mínimo en la red del 2 %** (S1), por hemisferio:

| Estación | Neuronas |
|---|---:|
| M1, capa de salida | 36 |
| Putamen, vía directa | 37 |
| Putamen, vía indirecta | 37 |
| Pálido interno | 6 |
| Tálamo motor (VL) | 20 |
| Neuronas de dopamina, por núcleo | 6 |
| Motoneuronas por músculo | 2 |

Las sinapsis que aprenden por premio son 17.680, el 0,5 % del total. Con 6 neuronas en el pálido no hay canales: cada una recibe de 13 de las 37 neuronas de la vía directa, así que el estriado solo puede subir o bajar la ganancia de medio cuerpo a la vez, no elegir un movimiento.

## 7. Nada aprende a predecir el premio

Las neuronas de dopamina reciben el 48–59 % de su excitación por sinapsis fijas y el 41–47 % de su ruido propio. Por sinapsis plásticas les llega el 4 % en el área tegmental ventral y nada en la sustancia negra, y esas son hebbianas, sin premio. «Lo esperado», contra lo que se compara la dopamina, es su media de los últimos 8 segundos (`TAU_REF`), no una predicción. Así un estímulo no puede llegar a valer por el premio que anuncia, y un premio ya previsto no deja de contar.

## 8. Lo que sí funciona

Las piezas existen y tienen el signo correcto. Lo que falta es que lo escrito se quede y que el lazo se cierre.

- **El premio llega.** Una gota dulce sube las neuronas de dopamina de 3,9 a 6,6 Hz en 50 ms.
- **El signo de la regla de premio es el correcto.** El premio sube la vía directa y baja la indirecta.
- **Una orden a las motoneuronas mueve el brazo**, y sin homeostasis lo sostiene.
- **La corteza motora mueve las motoneuronas del lado contrario**, aunque con poca ganancia.
- **La cadena estriado → pálido → tálamo transmite con su signo**: más vía directa, menos pálido, más tálamo.
- **El cerebelo no pierde sinapsis** y es la regla que más retiene.

## 9. Por qué los ensayos de `resultados/aprendizaje_*.md` salían bien

Esos ensayos comprueban el signo de cada regla en condiciones ideales, no que el cerebro aprenda mientras vive:

1. **Congelan el cableado y la homeostasis**, para que solo cambien los pesos. Así quedan fuera dos de las cosas que borran.
2. **Provocan la actividad**: una corriente fuerte en toda la corteza motora durante 300 ms. En vida, la corteza dispara a 3–4 Hz sin orden y el movimiento premiado no sale de ella.
3. **Miden el peso al acabar** los 6 ensayos (11 segundos), no cuánto dura.

Además, su propia tabla ya enseñaba el problema (`resultados/aprendizaje_0.05.md`). En la vía retrasada, el peso de la vía directa sube un 12,4 % con recompensa, un 7,3 % sin consecuencia y un 8,4 % con castigo: la mayor parte del cambio no depende de la consecuencia. Una vía lejana que nadie estimula cambia entre un 2,4 y un 3,7 % en esos 11 segundos. Y la lectura funcional era mixta: tras la recompensa, la respuesta de la vía directa del putamen derecho bajaba de +0,75 a +0,28 Hz.

## 10. Qué es de la escala del 2 % y qué no

| Causa | ¿Se arregla con una red más grande? |
|---|---|
| Las reglas no guardan | No. La relajación hebbiana depende de las tasas de disparo, que son las mismas. La de premio mejoraría con menos ruido de dopamina, pero no desaparece |
| Homeostasis de un minuto | No |
| Recambio con el reloj acelerado | No |
| El movimiento nace del azar de las motoneuronas | No se sabe. Con más motoneuronas por músculo el azar mueve menos el cuerpo, pero no se ha visto que la corteza genere movimiento por sí sola |
| La señal de premio no destaca | Solo a medias. Con la cadena del premio en su tamaño real el ruido baja a la mitad, y la respuesta a la gota también (apartado 12) |
| El estriado no manda sobre el cuerpo | En parte. Las 6 neuronas del pálido y las 2 motoneuronas por músculo son del 2 %; el 8 % que el tálamo aporta a la salida de M1 es del genoma |
| Nada aprende a predecir el premio | No: es del genoma |

Solo se ha medido la red del 2 %, que es la de los bots. La columna de la derecha es un razonamiento, no una medida.

## 11. Propuestas

Cada una dice qué medida de este estudio tendría que mover; el orden recomendado va al final. P1 y P2 están ensayadas detrás de un interruptor (apartado 12); las demás no están hechas.

**Antes de nada: usar estas medidas como pruebas.** Mientras no cambien, volver a entrenar no sirve.

| Prueba | Hoy | Hay que conseguir |
|---|---:|---|
| Memoria impuesta: cuánto queda de un cambio de peso a los 20 minutos (M4) | 6 % | que quede la mayor parte |
| Orden sostenida: cuánto queda del efecto al segundo minuto (M2) | 8 % | que se sostenga |
| Techo del estriado: cuánto sube la mano (M2) | nada | que la mueva |
| Premio frente a ruido de la dopamina (M1) | menos de 1 | varias veces el ruido |
| Qué precede al movimiento premiado (M1) | solo las motoneuronas | la corteza motora o el estriado |

**P1. Que las reglas callen cuando no hay nada que aprender.** Hoy cualquier coincidencia casual entre dos neuronas que disparan a 3 Hz escribe, y cualquier fluctuación de la dopamina también.

- *Hebbiana.* Que la potenciación exija una activación fuerte de la neurona de destino (una ráfaga o una tasa alta). En la corteza real, emparejar espigas a baja frecuencia apenas potencia (Sjöström, Turrigiano y Nelson, 2001).
- *De premio.* Que solo cambie pesos la dopamina fásica, la que se sale de su banda de reposo, y bajar el ruido en origen (P6).
- Mueve la prueba de la memoria impuesta. Toca el núcleo (`cerebro/nucleo.py` y el motor de la GPU).

**P2. Un peso lento que consolide.** Dar a cada sinapsis plástica dos valores: el rápido, que es el de hoy, y uno lento hacia el que el rápido vuelve. El lento solo sigue al rápido cuando algo lo autoriza: la dopamina o la novedad en las horas siguientes (marcado y captura sináptica: Frey y Morris, 1997), o el sueño, que el modelo ya tiene. La protección frente al recambio leería el valor lento. Es la idea de los modelos de cascada (Fusi, Drew y Abbott, 2005; Benna y Fusi, 2016). Cuesta un número más por sinapsis plástica y tocar el núcleo. Mueve la memoria impuesta y la supervivencia de M0.

**P3. Homeostasis en el tiempo del cuerpo.** Hacer la del adulto decenas de veces más lenta y dejar la estabilidad rápida a la plasticidad inhibitoria, que ya existe. Y quitarla del todo en las motoneuronas, como ya se hizo en los núcleos de la temperatura: su tasa es la orden, no algo que regular. Riesgo: sin ella las tasas quedan un 30–50 % altas (apartado 2), así que hay que comprobar la estabilidad al 25 % y en la red completa. Mueve la orden sostenida.

**P4. Un solo reloj para aprender y para olvidar.** Lo mínimo es entrenar con el reloj del servidor (×18) y no con ×72. Lo completo, que el recambio cuente en tiempo de red o que lo aprendido en un día del cuerpo baste para proteger una sinapsis, cosa que depende de P1 y P2.

**P5. Que el movimiento espontáneo nazca arriba.** Subir el umbral de reclutamiento para que el azar de las motoneuronas no mueva el cuerpo, y generar la variación en la corteza motora o en los ganglios basales (ráfagas espontáneas). Así la traza marca las sinapsis que precedieron al movimiento. En el pájaro cantor, la variación del canto que permite aprenderlo la inyecta un circuito de los ganglios basales, y sin él se reduce (Kao, Doupe y Brainard, 2005; Ölveczky, Andalman y Fee, 2005). Mueve la prueba de qué precede al movimiento.

**P6. Dar autoridad al lazo y un mínimo de neuronas a los cuellos de botella.** Más peso del tálamo motor sobre la capa de salida de M1 y una proyección corticoespinal que mande. Y un tamaño mínimo, a escalas pequeñas, para el pálido, las neuronas de dopamina y las motoneuronas: son unos cientos de neuronas en una red de 160.000. Mueve el techo del estriado. La parte de la dopamina está ensayada y no mueve la señal de premio (apartado 12).

**P7. Un crítico que aprenda.** Aferencias plásticas, con la misma regla de premio, sobre lo que excita o frena a las neuronas de dopamina (estriado ventral y amígdala sobre el área tegmental ventral y sus neuronas GABA). Es lo que hace falta para que la dopamina responda a lo que anuncia el premio y deje de responder al premio previsto (Schultz, Dayan y Montague, 1997). Sin esto no hay refuerzo secundario: un bot no puede aprender que ver comida es bueno.

**Orden recomendado.** Primero P1 y P2, que atacan la causa principal: sin ellas nada de lo demás se conserva. Se pueden ensayar detrás de un interruptor en la red del 2 % y medir con M4 antes de regenerar nada. P3 en las motoneuronas y P4 son cambios pequeños y pueden ir a la vez; se comprueban con M2 y M0. Después P5 y P6, y al final P7. Cualquier cambio del genoma o del núcleo que se adopte obliga a regenerar `resultados/` y las plantillas, y a validarlo al 25 % y en la red completa.

## 12. Ensayos de P1, P2, P5, P6, la vía del premio, el permiso y el operante

*Hecho el 14 de diciembre de 2026, después del estudio. Red del 2 %, CPU, una semilla.*

**Qué se ha añadido.** Un interruptor, `Cerebro.activar_memoria()`, que por omisión está apagado. Apagado, 40 segundos de red con cuerpo, crecimiento, poda y plasticidad dan un estado idéntico bit a bit al del núcleo sin tocar (`p12_identico.py`). Solo está en el motor de la CPU. Encendido hace tres cosas:

- *P1, regla hebbiana.* Solo escribe si la neurona de destino ha disparado al menos 3 espigas en su ventana de 64 ms (`n_rafaga`).
- *P1, regla de premio.* Solo escribe la parte de la señal de dopamina que se sale de una banda de ±0,5 alrededor de lo esperado (`banda_da`).
- *P2, peso lento.* Cada sinapsis hebbiana, de premio o del cerebelo guarda un segundo valor. El peso de siempre, que es el que transmite, vuelve hacia él en 10 minutos de red. Él solo sigue al de siempre, en 1 minuto, mientras lo autoriza la dopamina fuera de banda, la noradrenalina por encima de 1,5 veces su tono, o el sueño. La protección frente al recambio lee el peso lento.

La plasticidad inhibitoria no se toca: es un regulador, no una memoria. El cerebelo tiene peso lento, pero su regla sigue escribiendo como antes.

### La memoria impuesta se conserva

La prueba M4 del apartado 1, repetida con el interruptor. La «memoria» se impone a la vez en el peso de siempre y en el lento, como si ya estuviera consolidada. Fracción del cambio que queda a los 20 minutos:

| Sinapsis | Hoy | Solo P1 | Solo P2 | P1 y P2 | P1 y P2, umbrales medios |
|---|---:|---:|---:|---:|---:|
| Hebbianas de la corteza | 6 % | 86 % | 7 % | **88 %** | 77 % |
| Hebbianas, corteza → motoneuronas | 0 % | 55 % | 7 % | **78 %** | 66 % |
| Hebbianas del hipocampo | 13 % | 79 % | 11 % | **81 %** | 56 % |
| De premio, vía directa | 6 % | 47 % | 6 % | **64 %** | 22 % |
| De premio, vía indirecta | 5 % | 44 % | 3 % | **59 %** | 23 % |
| Cerebelo | 17 % | 16 % | 27 % | 26 % | 27 % |
| Inhibitorias (sin tocar) | 11 % | 7 % | 10 % | 8 % | 8 % |

«Umbrales medios» son 2 espigas y una banda de ±0,3. Con P1 y P2, el curso en la corteza es 99, 99, 97, 94, 92 y 88 % (a los 30 s, 1, 2, 5, 10 y 20 minutos), y en la vía directa 98, 95, 91, 83, 74 y 64 %.

- **Lo que arregla la retención es P1.** Sola deja el 86 % en la corteza.
- **P2 sola no sirve.** Las reglas siguen arrastrando el peso de siempre, y el ruido de los neuromoduladores autoriza a consolidar ese arrastre: el peso lento pierde el 77 % de la memoria en 20 minutos.
- **P2 encima de P1 ayuda donde P1 no basta:** en las sinapsis de premio (del 47 al 64 %) y en las de las motoneuronas (del 55 al 78 %).
- **Las sinapsis que nadie tocó dejan de moverse.** En la corteza, el peso de cada una se parece al que tenía 20 minutos antes con una correlación de 0,97 (antes, 0,68). En las de premio, 0,83 (antes, 0,11).
- **La actividad no cambia.** Las tasas de M1, el putamen, el pálido, el tálamo, las neuronas de dopamina y las motoneuronas son las mismas con y sin interruptor (diferencias de 0,02 Hz).

Lo que queda por perder tiene dos orígenes. Uno es el recambio (causa 3): las sinapsis a las que se bajó el peso no están protegidas, y a los 20 minutos queda el 59 % de ellas, frente al 99 % de las que se subieron. El otro es el ruido de la dopamina que aún pasa la banda.

### Una memoria reciente se consolida solo a medias, y sin motivo

Si el cambio se impone solo en el peso de siempre (una memoria que aún no se ha consolidado) y no pasa nada más, a los 20 minutos queda el 38 % en la corteza y el 27 % en la vía directa, y el peso lento ha capturado ese mismo tanto. Nadie lo autorizó: no hubo premio ni novedad. El permiso para consolidar está abierto de media un 6 % del tiempo por el ruido de la dopamina y de la noradrenalina. En esta red la consolidación no distingue lo que importa de lo que no. Es la causa 5 otra vez.

### El coste: también se aprende menos

*Premio* (`p12_aprende.py`). El emparejamiento de `experimentos/aprendizaje.py`, sin congelar nada: 30 ensayos de corriente a M1 seguida de sabor dulce. Cambio del peso medio, en fracción de su máximo:

| | Vía premiada, directa | Vía premiada, indirecta | Vía lejana sin estimular, directa |
|---|---:|---:|---:|
| Hoy, al acabar | +0,081 | −0,046 | +0,037 |
| Hoy, 10 minutos después | +0,143 | −0,039 | +0,087 |
| P1 y P2, al acabar | +0,029 | −0,032 | +0,005 |
| P1 y P2, 10 minutos después | +0,039 | −0,037 | +0,016 |
| P1 y P2, 10 minutos después, en el peso lento | +0,005 | −0,010 | 0,000 |
| Umbrales medios, al acabar | +0,052 | −0,045 | +0,018 |
| Umbrales medios, 10 minutos después | +0,106 | −0,044 | +0,056 |

- Hoy, la vía que nadie estimuló sube casi la mitad que la premiada, y todas siguen subiendo durante el reposo. Lo que parecía aprendizaje es, en buena parte, deriva.
- Con P1 y P2 el cambio tiene el signo correcto en las dos vías y es más específico: la vía premiada cambia 5,5 veces más que la lejana (hoy, 2,2 veces). Pero la vía directa sube casi tres veces menos, y al peso lento llega muy poco.
- La razón es que la dopamina del premio alcanza de máximo 0,46 de media en estos ensayos, por debajo de la banda de 0,5. La banda que deja fuera el ruido deja fuera casi todo el premio.
- Con los umbrales medios el premio escribe más, pero vuelve la deriva: la vía lejana, que subió +0,018 con los ensayos, llega a +0,056 tras 10 minutos de reposo, y la memoria impuesta se conserva mucho peor (22 % en la vía directa).

*Regla hebbiana* (`p12_hebb.py`). 40 tonos de 300 ms, y el peso de las sinapsis hebbianas que llegan a la corteza auditiva desde las neuronas que responden al tono, comparado con el de las que no responden.

| | Desde las que responden al tono | Desde las que no |
|---|---:|---:|
| Hoy, al acabar | +0,011 | +0,013 |
| Hoy, 5 minutos después | −0,007 | −0,009 |
| Filtro de 3 espigas, al acabar | −0,002 | −0,001 |
| Filtro de 2 espigas, al acabar | −0,002 | −0,001 |

- Hoy la regla hebbiana no aprende nada específico del tono: las dos familias de sinapsis se mueven igual, y a los 5 minutos han vuelto.
- Con el filtro de ráfaga tampoco: no escribe. La corteza auditiva dispara a 3,5 Hz de media durante el tono, y a esa tasa casi ninguna neurona junta 2 o 3 espigas en 64 ms.
- En la red del 2 % solo responden al tono 2 neuronas del tálamo auditivo por lado. La prueba es débil, y no dice si el filtro dejaría aprender con un estímulo que sí moviera la corteza.

### Ensayo de P6: más neuronas de dopamina no separan el premio del ruido

*Hecho después del de P1 y P2.* Se desarrollaron tres cerebros del 2 % con genomas de prueba (`p6_desarrollar.py`; el genoma del proyecto no se toca) y se grabaron 10 minutos con gotas y 10 sin ellas en cada uno. Los tres nacen sanos: sus tasas de reposo son las de la plantilla.

| Cerebro del 2 % | Neuronas de dopamina por núcleo | Ruido de la señal en reposo | Subida máxima tras una gota | Subida / ruido |
|---|---:|---:|---:|---:|
| El de siempre | 6 | 0,27–0,36 | 0,19–0,49 | 0,6–1,4 |
| Mínimo de 60 en la dopamina | 60 | 0,26–0,31 | 0,17–0,22 | 0,7–0,8 |
| Mínimo de 60 también en los núcleos que la excitan o la frenan | 60 | 0,24–0,31 | 0,15–0,20 | 0,6–0,7 |
| Toda la cadena del premio en su tamaño real, del ganglio del gusto a la dopamina | 250 y 200 | 0,16–0,18 | 0,09–0,17 | 0,5–1,0 |

Los intervalos son el putamen y el accumbens de los dos lados. La gota no se distingue mejor en ninguno.

**Por qué no sirve poner más.** Las neuronas de dopamina de un lado disparan en bloque (`p6_sincronia.py`):

- Con 60 neuronas en el área tegmental ventral, el número de espigas por tramo de 10 ms tiene una varianza de 59, cuando neuronas independientes darían 2,4. En el 5 % de los tramos disparan más de 15 de las 60 a la vez.
- La sustancia negra y el área tegmental del mismo lado van juntas (correlación de 0,73 a 0,87 en medio segundo). Los dos lados no (0,0).
- Lo que las arrastra es su excitación. Su tasa sigue a la del núcleo pedunculopontino 10 ms antes (correlación de 0,77) y a la del hipotálamo lateral (0,54). Pasa igual cuando esos núcleos tienen sus 6 neuronas de la red del 2 %, cada una de las cuales llega a todas las de dopamina, que cuando tienen 60.
- Detrás está la propia vía del gusto en reposo: el núcleo del tracto solitario 20 ms antes (0,32) y el ganglio gustativo 30 ms antes (0,29). El ganglio tiene 10 neuronas por lado, 2 por sabor, que disparan a 3 Hz sin que haya nada en la boca. Cada espiga espontánea de una fibra del dulce es, para la dopamina, un premio pequeño.
- Al dar su tamaño real a toda esa cadena, la sincronía sigue (varianza de 223 frente a 7,7) y aparecen otros núcleos de 6 a 10 neuronas arrastrando al pedunculopontino: la formación reticular y los cuerpos mamilares.

Quitando entradas en el cerebro de siempre (`p6_ablacion.py`), el ruido en el putamen pasa de 0,30 a 0,24 con el ganglio del gusto callado en reposo, y a 0,15 sin las sinapsis del pedunculopontino y del hipotálamo lateral. Ninguna entrada sola lo explica todo, y sin esa excitación las neuronas de dopamina bajan de 3,9 a 2,2 Hz.

**Lo que no se ha hecho.** No se ha repetido la prueba de retención ni la de aprendizaje con P1 y P2 sobre estos cerebros: como la gota y el ruido siguen teniendo el mismo tamaño relativo, la banda tendría el mismo problema. Tampoco se ha averiguado por qué la respuesta a la gota baja a la mitad con la cadena en su tamaño real.

### Ensayo de la vía del premio: callada en reposo, el premio destaca

*Hecho después del de P6.* Genomas de prueba elegidos con la variable `P7` de `comun.py`; el genoma del proyecto no se toca. Cada cerebro se desarrolla de cero al 2 % y se mide con `p7_via.py`: 2 minutos de reposo y 40 gotas, una cada 4 segundos, con el mismo cuerpo y la misma gota que el operante.

Se probaron dos cambios, solos y juntos con los tamaños del ensayo de P6:

- **Fibras del gusto calladas en reposo:** su descarga espontánea pasa de 3 a 0,3 Hz (`base=0.3`).
- **Dulce más fuerte:** el peso del dulce y el umami sobre el hipotálamo lateral y el pedunculopontino, por 3 (`wd=3`).

| Cerebro | Ruido de reposo | Subida con la gota | Subida / ruido | Gotas por encima del 95 % del reposo |
|---|---|---|---|---|
| El de siempre | 0,27–0,36 | 0,21–0,55 | 0,7–1,5 | 10–55 % |
| Fibras calladas | 0,23–0,26 | 0,49–0,70 | 2,0–3,1 | 75–98 % |
| Fibras calladas y dulce por 3 | 0,21–0,24 | 0,47–0,67 | 1,9–2,9 | 68–98 % |
| Fibras calladas y 60 neuronas de dopamina | 0,24–0,27 | 0,48–0,63 | 2,0–2,5 | 70–90 % |
| Fibras calladas y la cadena a tamaño real | 0,16–0,19 | 0,31–0,54 | 1,8–2,9 | 60–98 % |
| **Fibras calladas, dulce por 3 y la cadena a tamaño real** | **0,14–0,18** | **0,47–0,70** | **3,4–4,0** | **98–100 %** |

Los intervalos son los cuatro sitios medidos (putamen y accumbens, de cada lado). La última columna dice en cuántas gotas el máximo de la señal en el segundo siguiente supera al de 95 de cada 100 segundos de reposo.

**Callar las fibras es lo que más hace.** Solo con eso la señal pasa de no distinguirse a distinguirse en tres de cada cuatro gotas o más. El ruido baja poco (de 0,30 a 0,25), porque las neuronas de dopamina siguen disparando en bloque; lo que cambia es la respuesta. Antes, el tracto solitario se adaptaba a la descarga de reposo y la gota se le sumaba a medias; ahora la gota lo lleva de 5 a 35 Hz, y a las neuronas de dopamina de 4 a 12–15 Hz (antes, de 4 a 7).

**El peso del dulce solo sirve con la cadena a su tamaño.** Con 6 neuronas por relevo no cambia nada. Con la cadena a tamaño real, las neuronas de dopamina pasan de 4 a 21 Hz con la gota, y el ruido es la mitad que en el cerebro de siempre. Las dos cosas juntas dan una señal de 3,4 a 4 veces el ruido, que se distingue en casi todas las gotas. Bajar además la tasa de reposo del pedunculopontino y del hipotálamo lateral de 5 a 2 Hz no mejoró (1,6–1,8 en el lado izquierdo) y se descartó.

Los cerebros de prueba se desarrollan sanos: tasas como las de la plantilla, salvo la dopamina del mejor, algo baja (3,7–3,8 Hz frente a 4,4–4,7), y el tálamo algo alto (7,2 frente a 6,2).

**Retención con P1 y P2 en el mejor cerebro** (banda de la dopamina 0,35, unas dos veces su ruido; cuánto queda a los 20 minutos de un cambio impuesto):

| Sinapsis | Cerebro de siempre, banda 0,5 | Vía nueva, banda 0,35 |
|---|---|---|
| Corteza | 88 % | 88 % |
| Corteza a motoneuronas | 78 % | 67 % |
| Hipocampo | 81 % | 79 % |
| Estriado, vía directa | 64 % | 93 % |
| Estriado, vía indirecta | 59 % | 90 % |
| Cerebelo | 26 % | 30 % |

El estriado retiene mucho más, porque el ruido de la dopamina ya casi no pasa de la banda. La memoria reciente sin premio sigue igual que antes: a los 20 minutos queda el 31 % en el peso rápido y el lento ha captado el 26 %. El permiso de consolidación en reposo es del 4 %.

**Aprendizaje por premio en el mejor cerebro** (`p12_aprende.py`, 30 emparejamientos de la corteza motora con una gota; cambio del peso medio en la vía premiada directa / la premiada indirecta / una directa lejana):

| | Al acabar | A los 10 minutos | Peso lento a los 10 minutos |
|---|---|---|---|
| Reglas de hoy | +0,117 / −0,105 / +0,053 | +0,046 / +0,032 / +0,060 | no hay |
| P1 y P2, banda 0,35 | +0,048 / −0,064 / +0,020 | +0,019 / −0,030 / +0,009 | +0,001 / −0,007 / 0,000 |
| P1 y P2, consolidación en 10 s | +0,054 / −0,073 / +0,021 | +0,029 / −0,042 / +0,012 | +0,016 / −0,026 / +0,005 |
| P1 y P2, banda 0,5 y ventana de 30 s | +0,031 / −0,046 / +0,011 | +0,017 / −0,030 / +0,006 | +0,010 / −0,020 / +0,003 |

- **Con las reglas de hoy se escribe mucho y no se guarda.** A los 10 minutos la vía indirecta ha cambiado de signo y la lejana ha subido más que la premiada.
- **Con el interruptor, el premio escribe casi el doble que en el cerebro de siempre** (+0,048 frente a +0,029), con el signo correcto en las dos vías y unas dos veces y media más en la vía premiada que en la lejana.
- **Lo que se consolida depende de la velocidad de consolidación.** Con 60 s casi nada llega al peso lento, porque 30 gotas abren el permiso muy poco tiempo. Con 10 s, a los 10 minutos queda en el peso lento +0,016 en la vía directa y −0,026 en la indirecta, tres veces lo de la vía lejana. Es la primera vez en este estudio que un cambio hecho por el premio sigue ahí a los 10 minutos, con su signo y más en su sitio que fuera.
- **La ventana de consolidación** (opción nueva del interruptor, `tau_permiso_s`: cada señal abre el permiso y este se cierra en 30 s) consolida parecido, pero en la corteza queda abierta el 86 % del tiempo, así que no elige.

Lo que no se ha medido de esta parte: la retención y la memoria reciente con la consolidación en 10 s (con el permiso de reposo en el 4 %, es de esperar que capte más sin motivo), una tarea con cuerpo, y otra semilla. Que las fibras del gusto tengan una descarga espontánea de 0,3 Hz hay que contrastarlo con la base de conocimiento antes de adoptarlo.

### Ensayo del permiso de consolidación: uno para todo el cerebro, dado por la dopamina

*Hecho después del de la vía, sobre su mejor cerebro.* Se grabaron la señal de dopamina y la noradrenalina de todos los sitios, 8 minutos en reposo y 8 con 48 gotas sueltas (`p13_grabar.py`), y sobre esa grabación se compararon señales candidatas (`p13_detectores.py`). «Equivale a» es cuántos segundos de reposo juntan el permiso de una sola gota: cuanto más, mejor elige.

| Señal que da el permiso | Abierto en reposo | Permiso por gota | Equivale a |
|---|---|---|---|
| La de antes: dopamina y noradrenalina de cada sitio | 4,2 % | 0,50 s | 12 s de reposo |
| Solo la noradrenalina | 4,0 % | 0,04 s | 1 s |
| Solo la dopamina de cada sitio, banda 0,35 | 0,26 % | 0,47 s | 3 minutos |
| Solo la dopamina de cada sitio, banda 0,5 | 0,02 % | 0,30 s | 29 minutos |
| **La dopamina de los dos lados a la vez, suavizada 300 ms, banda 0,28** | **0 en 8 minutos** | **0,40 s** | **más de 6 días** |

**El ruido del permiso era la noradrenalina.** En reposo pasa de su banda la cuarta parte del tiempo y no responde a la gota. Quitarla ya multiplica por 15 lo que elige el permiso.

**El ruido de la dopamina de un lado no tiene que ver con el del otro** (correlación 0,08), y el premio llega a los dos. La media de todos los sitios tiene un ruido de 0,12 y sube 1,1 con la gota; en 8 minutos de reposo no pasó ni una vez de 0,28.

Eso es lo que se puso en el interruptor (`banda_global`): un permiso único para todo el cerebro, que da solo la dopamina. Se midió con `banda_global=0.28`, ventana de 10 s y consolidación en 40 s; la regla de premio sigue escribiendo con la dopamina de cada sitio (banda 0,35).

**Memoria reciente** (un cambio puesto solo en el peso rápido; cuánto ha captado el peso lento a los 20 minutos):

| Sinapsis | En reposo | Con gotas al azar (6 por minuto) |
|---|---|---|
| Corteza | 0 % | 73 % |
| Corteza a motoneuronas | 0 % | 48 % |
| Hipocampo | 0 % | 68 % |
| Estriado, vía directa | 0 % | 35 % |
| Estriado, vía indirecta | 0 % | 21 % |
| Cerebelo | 1 % | 18 % |

Antes, en reposo, se captaba el 26 % sin motivo. Ahora, sin premio, lo reciente se olvida (queda el 12 % en el peso rápido) y no se guarda nada; con premio, se guarda. En 21 minutos de reposo el permiso no se abrió nunca.

**Retención de lo consolidado** a los 20 minutos, en reposo: corteza 89 %, hipocampo 81 %, vía directa 94 %, vía indirecta 92 %, cerebelo 37 %. Corteza a motoneuronas baja al 48 % (67 % con el permiso de antes); su peso lento también baja al 50 % con el permiso cerrado, así que lo que se pierde ahí es el recambio de sinapsis (causa 3), no la regla.

**Aprendizaje por premio** (el mismo ensayo de 30 emparejamientos; vía premiada directa / premiada indirecta / directa lejana):

| | Al acabar | Peso lento al minuto | Peso lento a los 10 minutos |
|---|---|---|---|
| Permiso de antes, consolidación en 10 s | +0,054 / −0,073 / +0,021 | +0,010 / −0,016 / +0,003 | +0,016 / −0,026 / +0,005 |
| Permiso global | +0,053 / −0,070 / +0,021 | +0,021 / −0,031 / +0,007 | +0,021 / −0,032 / +0,007 |

Con el permiso global lo consolidado es mayor y queda fijo: entre el minuto 1 y el 10 no se mueve. Con el de antes seguía cambiando en reposo.

Tres límites:

- **Con premio continuo el permiso está casi siempre abierto.** Con 6 gotas por minuto lo estuvo el 95 % del tiempo, y entonces el peso lento sigue al rápido en todo: en el estriado lo captado baja del 57 % a los 5 minutos al 35 % a los 20, porque las gotas siguen reescribiendo. Hace falta que el premio esperado deje de mover la dopamina (causa 7), o una ventana más corta.
- **Sin noradrenalina, solo el premio consolida.** La novedad, el sobresalto y el dolor no guardan nada. Habría que devolverla cuando su señal de reposo no sea ruido.
- **Depende de que el ruido de los dos lados sea independiente.** Aquí lo es porque nada une las neuronas de dopamina de un lado con las del otro. No se ha comprobado en otras escalas ni con el cuerpo en movimiento.

### Todo junto en el operante de la mano, al 10 % y en la GPU

*Hecho el 15 de diciembre.* El interruptor se llevó al motor de la GPU (filtro de ráfaga, peso lento y recambio que lee el peso lento). Apagado, la GPU pasa la prueba rápida; encendido, da lo mismo que la CPU en el ensayo de 30 emparejamientos al 2 % (peso lento a los 10 minutos: +0,027 / −0,039 / +0,009 en la GPU, +0,021 / −0,032 / +0,007 en la CPU; son realizaciones distintas del ruido).

Se desarrolló en la GPU un cerebro del 10 % (800.000 neuronas, 17,4 millones de sinapsis) con las fibras del gusto calladas y el dulce por 3, **sin agrandar la cadena del premio**. Sus tasas son como las de la plantilla del 10 %.

**A esta escala la vía nueva basta.** La gota da una señal de 3,6 a 4,3 veces el ruido y se distingue del reposo en 98–100 de cada 100. Las neuronas de dopamina pasan de 4 a 15–20 Hz. El ruido de cada sitio es mayor que al 2 % con la cadena agrandada (0,25–0,30 frente a 0,15–0,18), y la subida también (1,0 frente a 0,5–0,7). Los dos lados siguen sin relación (correlación −0,01), y la media de todos los sitios no pasó de 0,46 en 5 minutos de reposo. Bandas usadas: 0,5 para escribir y 0,46 para el permiso global.

**El operante** (`p14_operante.py`): 3 minutos sin gotas, 30 con gotas y 3 sin gotas, con el cuerpo, la gota y el criterio de `entrenamiento/operante.py` (gota cuando la mano derecha sube por encima de su percentil 90). Tres sesiones desde el mismo cerebro:

| Sesión | Gotas | Mano derecha menos izquierda: antes / minutos 4–13 / 14–23 / 24–33 / después | M1 sobre el putamen, vía directa / indirecta: al empezar → al acabar |
|---|---|---|---|
| Premio por subir la mano, con el interruptor | 450 | −0,002 / −0,002 / −0,003 / −0,003 / −0,001 | 0,41 → 0,74 / 0,65 → 0,36 |
| Las mismas gotas sin relación con la mano, con el interruptor | 450 | −0,004 / −0,003 / −0,002 / −0,002 / −0,002 | 0,41 → 0,73 / 0,65 → 0,38 |
| Premio por subir la mano, reglas de hoy | 453 | −0,002 / −0,003 / −0,003 / −0,003 / −0,002 | 0,41 → 0,45 / 0,65 → 0,58 |

Los pesos son los del lado izquierdo, relativos a su máximo; con el interruptor, el peso lento 3 minutos después de la última gota. El lado derecho hace lo mismo (0,49 → 0,71 y 0,52 → 0,38). La mano varía ±0,0015 de un minuto a otro.

- **La mano no aprende en ninguna sesión.** La diferencia entre la mano premiada y la otra no se mueve.
- **Con el interruptor el premio escribe y lo escrito se queda.** La vía directa sube 0,3 y la indirecta baja 0,3, y siguen así 3 minutos después. Con las reglas de hoy los pesos oscilan y no queda nada. La memoria y la señal ya no son el obstáculo.
- **Pero escribe lo mismo con premio merecido que con premio al azar, y en los dos lados.** Lo que se guarda es «ha habido gotas», no «subir la mano da gotas». Es la causa 4: el movimiento premiado nace del azar de las motoneuronas, no de la corteza ni del estriado, así que no hay actividad previa a la gota que distinga los ensayos buenos. Y aunque la hubiera, el estriado no mueve la mano (causa 6).
- **Con 15 gotas por minuto el permiso estuvo abierto el 76 % del tiempo**, y el premio empujó siempre en el mismo sentido porque nada lo predice (causa 7). Los pesos van a un equilibrio que depende de cuántas gotas hay, no de qué se hizo.

El 10 % en la GPU va a 2,6 veces el tiempo real (23 s por minuto simulado), y el desarrollo tarda unos minutos.

### Ensayo de la causa 4: que el movimiento nazca en la corteza

*Hecho después del operante, al 10 % y en la GPU, sobre el cerebro de la vía nueva.* Variantes del genoma y del cuerpo elegidas con la variable `P15` de `comun.py`; el proyecto no se toca.

**Al 10 % el movimiento sigue naciendo en las motoneuronas** (`p15_precede.py`, 6 minutos sin premio, 127 movimientos). En los últimos 0,2 s antes de cada movimiento solo suben las motoneuronas de los flexores (+7,7 y +10,6 desviaciones); M1, el tálamo motor y el putamen no se apartan de su media (entre −1,9 y 0).

**Cuánto manda cada eslabón** (`p15_ganancia.py`: se empuja 10 s un eslabón del lado izquierdo):

| Se empuja | Efecto aguas abajo | Mano derecha |
|---|---|---|
| Motoneuronas de los flexores, de 3 a 6,4 Hz | | +0,16 |
| Las 30 neuronas de M1 que dan a esos flexores, de 4,4 a 11,7 Hz | Flexores +0,1 y +0,4 Hz; extensores +0,6 y +0,8 Hz | −0,003 |
| Tálamo motor, de 8 a 25 Hz | Salida de M1 de 3,6 a 4,4 Hz | sin cambio |
| Vía directa del putamen, de 1 a 9 Hz | Pálido de 60 a 43 Hz, tálamo de 7 a 12, salida de M1 de 3,9 a 4,2 | sin cambio |

**Por qué M1 no sube el brazo: el reflejo de retirada ocupa los flexores.** Las interneuronas del reflejo flexor (`med.asta.*.flexora`) tienen una tasa de reposo de 2 Hz y 10 sinapsis fuertes sobre cada motoneurona flexora del brazo y de la pierna. Disparan sin dolor, y con eso llevan ellas solas a los flexores. En el cerebro desarrollado así, las 4 motoneuronas del flexor del hombro reciben 40 sinapsis del reflejo y 16 de M1; las del extensor, 97 de M1. La corteza ha quedado conectada a los extensores.

**Con el reflejo callado en reposo** (0,2 Hz) M1 se reparte por igual: 48 sinapsis sobre el flexor del hombro y 54 sobre el extensor. Pero sigue mandando poco, porque la homeostasis de las motoneuronas reescala sus entradas para volver a 3 Hz: triplicar el peso de M1 no cambia la respuesta.

**La variante en la que el movimiento nace arriba:** reflejo callado en reposo, motoneuronas sin homeostasis en el adulto, peso de M1 sobre ellas por 3 y umbral de reclutamiento del músculo a una desviación del ruido en vez de media (`P15="kruido=1,asta=0.2,motoh=0,cst=3"`). Se desarrolla sana.

- Empujar las neuronas de M1 del brazo sube los flexores de 3,5 a 6 Hz y la mano +0,029.
- Antes de cada movimiento espontáneo (130 en 6 minutos) suben, en los últimos 0,2 s: M1 izquierda del brazo +8,0 desviaciones, toda la salida de M1 izquierda +5,2, el tálamo motor +6,4 y las dos vías del putamen +5,2 y +5,3. La M1 derecha, que no mueve esa mano, −1,0.

No se ha separado cuál de los cuatro cambios hace falta: sin callar el reflejo no basta el peso, y con solo callarlo tampoco.

**El operante en esa variante** (24 minutos con gotas, con el interruptor y el permiso global; el control recibe las mismas 330 gotas sin relación con la mano):

| Sesión | Mano derecha menos izquierda: antes → últimos 8 minutos | M1 sobre el putamen izquierdo, directa / indirecta | Putamen derecho |
|---|---|---|---|
| Premio por subir la mano | +0,0008 → +0,0003 | 0,40 → 0,76 / 0,60 → 0,37 | 0,41 → 0,70 / 0,59 → 0,39 |
| Las mismas gotas, sin relación | +0,0015 → +0,0008 | 0,40 → 0,75 / 0,60 → 0,37 | 0,41 → 0,69 / 0,59 → 0,41 |

**Sigue sin aprender, y las dos sesiones son iguales.** Que el movimiento nazca en la corteza era necesario, pero no basta. Quedan dos cosas, ya medidas:

- **El premio escribe en todas las sinapsis a la vez.** En 10 minutos los pesos llegan a un equilibrio (0,75 y 0,37) que depende de cuántas gotas hay. Como nada predice el premio, cada gota es una sorpresa entera y empuja siempre en el mismo sentido (causa 7), y la traza está un poco puesta en todas las sinapsis (apartado 4). Lo que distingue a las sinapsis que precedieron al movimiento queda enterrado.
- **El estriado sigue sin mandar** (causa 6): con la vía directa a 9 veces su tasa, la salida de M1 sube de 3,8 a 4,4 Hz y la mano +0,001.

### El operante aprende: la consigna de cada neurona, escrita por la dopamina

*15 de diciembre de 2026. Cerebro del 10 % en la GPU, sesiones de 2 minutos sin premio, 16 con premio y 2 sin premio. La gota cae cuando la mano derecha sube por encima de su percentil 90. El control acoplado recibe las mismas gotas desplazadas 7,3 s, sin relación con lo que hace la mano.*

Con la vía del premio, el permiso y la memoria del apartado anterior, el operante seguía sin aprender. Se fueron quitando causas, una por ensayo:

| Ensayo | Qué se cambió | Resultado |
|---|---|---|
| p16 | restar a la dopamina su media del último minuto (el premio esperado no enseña) | contingente y acoplado idénticos |
| p17, p19, p20 | regla de premio en las sinapsis sobre la capa de salida de M1; esa capa en ráfagas; motoneuronas con menos ruido | M1 se adelanta al movimiento (+8,9 Hz), pero los pesos del brazo y del resto cambian igual |
| ganancia | empujar la capa de salida de M1 del brazo de 4,3 a 14,3 Hz | flexores 3,6 → 7,4 Hz **y extensores 3,6 → 7,6 Hz**: la corteza contrae los dos músculos y la mano sube 0,012 |
| p21 | capa premotora en la médula con dos mapas de M1 (flexores y extensores) | empujar el mapa flexor sube la mano 0,085 y el extensor la baja 0,078: la corteza ya manda |
| p22 | grabar M1 y la dopamina alrededor de cada gota | antes de la gota el mapa flexor del brazo dispara un 44 % más; la dopamina llega 0,2-1,0 s después, cuando toda M1 responde al sabor |
| p23-p28 | traza de premio en dos etapas con compuerta, coincidencia sin signo con umbral, tasas de aprendizaje de 0,3 a 20 | ningún cambio distinto en las sinapsis del brazo: cada sinapsis recibe una señal 30 veces menor que su ruido |
| p29 | la dopamina escribe la excitabilidad propia de cada neurona de salida de M1 | el crédito llega al brazo (+1,6 frente a +0,4 de los extensores) y M1 del brazo sube de 4,0 a 5,4 Hz, pero la mano no cambia |
| p30 | lo mismo, sin homeostasis en la capa premotora | **la mano premiada pasa de 23 a 52 respuestas por minuto** (acoplado: de 22 a 27) |

De ahí salen tres causas más, que se suman a las siete del estudio:

- **La corteza motora no tenía mando con dirección.** Su proyección caía con la misma fuerza en un músculo y en su antagonista. Ahora llega a una capa de interneuronas premotoras con dos mapas del cuerpo, y un medio centro de interneuronas Ia frena al antagonista.
- **La homeostasis de la cadena medular borraba la orden.** Una subida sostenida de M1 la anulaban las premotoras y las motoneuronas en un minuto. La cadena medular queda sin homeostasis en el adulto.
- **El crédito no cabe en una sinapsis.** Lo que distingue a las neuronas que causaron el movimiento es un 44 % más de disparo durante 0,2 s, repartido entre cientos de sinapsis ruidosas. A la escala de la neurona la señal sí destaca: 0,35 espigas de más frente a una desviación de unas 2.

**La consigna aprendida** es la regla que lo resuelve (`nucleo.consigna`, en la CPU y en la GPU). Cada neurona de salida de M1 tiene una consigna: la tasa a la que su homeostasis la lleva, en proporción a la de su población. Cada 50 ms, lo que la neurona ha disparado de más o de menos deja una marca que dura 0,15 s y pasa a una traza de 0,6 s mientras la dopamina de su sitio no está en fase. La dopamina multiplica la consigna según esa traza. Así sube la consigna de las que dispararon de más antes del premio, y no cuenta lo que la corteza hace al notar el sabor. La consigna media de la población se mantiene en 1: el premio cambia el reparto de la actividad, no su cantidad. Como lo aprendido es la consigna, la homeostasis lo conserva en vez de borrarlo. Es aprendizaje operante por excitabilidad propia, como el de la neurona B51 de *Aplysia* (Brembs y otros 2002; Mozzachiodi y otros 2008).

Con la regla en el núcleo y el genoma de prueba (p32 sin reparto, p33 con él), por tercios de la sesión y en los 2 minutos finales sin premio:

| | línea de base | tercio 1 | tercio 2 | tercio 3 | sin premio |
|---|---|---|---|---|---|
| p33 contingente, mano premiada (respuestas por minuto) | 28,5 | 32,8 | 45,0 | 57,7 | 56,5 |
| p33 contingente, mano de control | 20,5 | 19,9 | 22,5 | 24,0 | 18,0 |
| p33 acoplado, mano premiada | 25,0 | 27,8 | 26,2 | 34,1 | 26,0 |
| p33 acoplado, mano de control | 24,5 | 29,1 | 27,2 | 24,6 | 28,5 |
| p32 contingente, mano premiada | 29,5 | 36,4 | 52,5 | 61,3 | 61,5 |
| p32 acoplado, mano premiada | 22,5 | 27,2 | 22,9 | 35,8 | 37,0 |

En p33 la consigna media del mapa flexor del brazo premiado acaba en 1,20 y la de sus extensores en 0,91; en el acoplado, 0,94 y 0,97. M1 del brazo sube de 4,0 a 5,0 Hz y el resto de M1 se queda en 4,0. El cerebro aprende a subir la mano por el premio, lo conserva al retirarlo y no lo aprende si el premio no depende de la mano. Son dos pares de sesiones, con un solo cerebro y una sola semilla.

**Adoptado.** Estos cambios están en el genoma como variante nueva (`cerebro/genoma/aprendizaje.py`, que los explica uno por uno) y en `Cerebro.activar_memoria`, que un cerebro de esa variante enciende solo al cargarse. El genoma anterior se conserva (`construir_genoma(aprende=False)`): los cerebros guardados con él se cargan con el suyo y su huella en la CPU no cambia (`253bc72f…`). La regla de premio en las sinapsis de M1, la traza en dos etapas y la coincidencia sin signo quedan en el núcleo, apagadas: no dieron resultado.

### Comprobación del genoma adoptado

Al pasar los cambios al genoma se rompieron dos reflejos innatos, y se arreglaron en la misma variante:

- **La retirada.** Con las interneuronas del asta a 0,2 Hz en reposo, el dolor ya no contraía los flexores (0,11 → 0,13). Ahora esas interneuronas tienen ruido propio, reciben el dolor con más convergencia (σ 0,08) y pesan 1,5 veces más sobre las motoneuronas: 0,10 → 0,31 en el brazo del dolor y nada en el otro.
- **La deglución.** Con las fibras del gusto calladas, el generador de la deglución solo alcanzaba su tasa de reposo (1 Hz) con ráfagas espontáneas, y cada ráfaga es una deglución: tragaba bocados amargos. Su tasa de reposo baja a 0,06 Hz. Traga lo dulce a los 300-400 ms y no traga lo amargo.

Con eso, `pruebas/prueba_interfaz.py 0.1` pasa entera en la GPU, y `pruebas/prueba_rapida.py` en la CPU y en la GPU. El desarrollo llega a sus tasas al 25 % y en la red completa (8 millones de neuronas, 174 millones de sinapsis). La huella del genoma anterior en la CPU no cambia.

El operante, repetido con el cerebro del genoma adoptado al 10 % (p34 antes del arreglo de los reflejos; p37 con el genoma final), en respuestas por minuto:

| | línea de base | tercio 1 | tercio 2 | tercio 3 | sin premio |
|---|---|---|---|---|---|
| p34 contingente, mano premiada | 22,5 | 26,4 | 32,8 | 41,2 | 45,5 |
| p34 contingente, mano de control | 22,0 | 28,7 | 27,9 | 30,0 | 30,0 |
| p34 acoplado, mano premiada | 22,0 | 27,6 | 25,9 | 26,2 | 23,0 |
| p34 acoplado, mano de control | 23,5 | 23,1 | 25,7 | 31,3 | 35,0 |
| p37 contingente, mano premiada | 26,0 | 28,9 | 34,1 | 36,7 | 41,5 |
| p37 contingente, mano de control | 21,5 | 24,8 | 32,6 | 27,4 | 34,5 |
| p37 acoplado, mano premiada | 26,0 | 26,4 | 27,4 | 26,1 | 28,5 |
| p37 acoplado, mano de control | 21,5 | 26,2 | 34,7 | 33,6 | 31,0 |

La mano premiada sube de 22-26 a 41-45 respuestas por minuto cuando el premio depende de ella, y lo conserva sin premio; con las mismas gotas sin depender de ella se queda en 23-28. La consigna del mapa flexor del brazo premiado acaba en 1,16 (p34) y 1,05 (p37), y en el acoplado en 0,91 y 0,96. El efecto es menor que con el genoma de prueba (p33: 28 → 56). La mano de control sube algo en las cuatro sesiones, con o sin contingencia (de 22 a 30-35): es una deriva común, no aprendizaje. Sigue siendo un solo cerebro y una sola semilla.

**Lo que este arreglo no da.** Es aprendizaje operante de un movimiento sencillo: hacer más a menudo lo que trae el premio. La corteza motora mueve poco el cuerpo (M1 al triple de su tasa sube la mano un 8 % de su recorrido), así que lo aprendido es la frecuencia de un movimiento pequeño, no una postura ni una secuencia. El estriado sigue sin mandar sobre el cuerpo (causa 6) y no hay vía por la que un estímulo llegue a predecir el premio (causa 7): el aprendizaje no depende todavía de lo que el cerebro ve u oye.

### Qué se concluye

1. **P1 y P2 pasan la prueba de la memoria impuesta.** Del 6 % al 88 % en la corteza a los 20 minutos, sin alterar la actividad.
2. **No se pueden adoptar tal cual.** En la red del 2 % ningún umbral separa la señal del ruido: el premio y el ruido de la dopamina tienen el mismo tamaño, y un tono no hace disparar a la corteza en ráfagas. Con el umbral alto se guarda pero apenas se escribe; con el medio se escribe pero no se guarda.
3. **La señal se arregla en la vía, no con el umbral ni con el número de neuronas.** El premio no destacaba porque la vía que lo lleva transmitía igual de bien su descarga de reposo. Con las fibras del gusto calladas en reposo, el dulce por 3 y la cadena del premio a su tamaño real, la gota da una señal de 3,4 a 4 veces el ruido, el estriado retiene el 90 % a los 20 minutos y el premio deja un cambio consolidado con su signo. Callar las fibras, sin más, ya da de 2 a 3 veces.
4. **El permiso de consolidación tiene que ser global y de la dopamina.** Así, en reposo no se guarda nada (antes el 26 % de cualquier cambio reciente) y con premio se guarda el 73 % en la corteza; lo que el premio escribe queda fijo en el peso lento. Queda que el premio continuo no lo tenga siempre abierto.
5. **Con todo eso junto, el cerebro guarda lo que el premio escribe, y aun así no aprende el operante.** Al 10 % la señal y la memoria funcionan, pero el premio escribe igual venga o no de la mano. Lo que falta ahora son las causas 4 y 6 (que el movimiento nazca de la corteza y el estriado, y que estos manden sobre el cuerpo) y la 7 (que el premio esperado deje de mover la dopamina).
6. **El movimiento se puede hacer nacer en la corteza.** Hace falta callar en reposo el reflejo de retirada, que ocupa los flexores, y que las motoneuronas no compensen la orden. Con eso M1 precede al movimiento. Aun así el operante no aprende: el premio escribe en todo a la vez porque nada lo predice (causa 7), y el estriado no manda (causa 6). Esas dos son lo siguiente.
7. **El filtro hebbiano por ráfaga puede no ser el criterio adecuado.** Es el más simple, y no se ha visto que deje aprender. Una alternativa es comparar la actividad de cada neurona con la suya propia de reposo, o dejar que la acetilcolina y la noradrenalina abran la regla, que hoy solo la modulan entre 0,25 y 3 veces.
8. **El operante se aprende escribiendo en la neurona, no en la sinapsis.** Con la regla de premio en las sinapsis de M1, la señal de cada sinapsis es unas 30 veces menor que su ruido, y cinco variantes de la regla no dejaron cambio. La dopamina escribiendo la tasa objetivo de cada neurona de salida de M1 (la consigna) sí: la mano premiada dobla su frecuencia y la de control no. Está adoptado en el genoma.

Con la adopción se han regenerado las plantillas del cerebro adulto de todas las escalas (`resultados/estado_adulto_*`) y sus informes de desarrollo; las del genoma anterior están en `resultados/genoma_anterior/`. Los demás informes de `resultados/` (estímulos, fármacos, hemisferios, aprendizaje) son todavía del genoma anterior. Todo está en la CPU y en la GPU. El aprendizaje se ha probado al 10 %; no durmiendo ni en la red completa, donde solo se ha comprobado el desarrollo.

## 13. Lo que no se ha medido

- **Otras escalas.** Las causas se midieron en la red del 2 % en la CPU. Del 10 % (en la GPU) solo hay la señal del premio y el operante del apartado 12; la retención y la memoria reciente no se han repetido ahí, ni nada en la red completa.
- **El sueño.** Todas las simulaciones son en vigilia. En el código, el sueño solo cambia la homeostasis (`cerebro/sueno.py`); no hay ningún paso de consolidación. Aun así, no se ha medido si dormir cambia la retención.
- **El cerebelo y el hipocampo en una tarea.** Solo se ha medido cuánto retienen sus pesos.
- **El condicionamiento clásico.** No se ha simulado: el genoma no tiene ninguna vía plástica por la que un estímulo pueda llegar a mover la dopamina (apartado 7).
- **El entrenamiento por imitación.** Se repite con el genoma adoptado (Claudio, al 10 %); sus resultados están en [ENTRENAMIENTO.md](ENTRENAMIENTO.md).
- **Una sola semilla.** Cada simulación se ha hecho una vez. Las conclusiones se apoyan en diferencias grandes (5 veces, 8 % frente a 100 %); la única pequeña, el 1 % de desplazamiento de los pesos con premio, está señalada como tal.
- **Las referencias.** Las citas de las propuestas son las habituales de cada tema y hay que revisarlas contra la base de conocimiento antes de llevarlas a los documentos del proyecto.

## 14. Cómo repetirlo

Desde `estudios/aprendizaje/`, con `PYTHONIOENCODING=utf-8`. Cada simulación usa 3 hilos y va a tiempo real (un minuto simulado por minuto). `cola.sh` las lanza de dos en dos.

```
python m0_pesos_guardados.py
python s1_censo.py
python s2_tiempos.py
python s3_presupuesto.py
python m1_cadena_operante.py m1_contingente contingente 25
python m1_cadena_operante.py m1_nada nada 25
python m1_analizar.py
python m1_extra.py
python grabar.py m2_sesgo nada 6 manip=sesgo_flexores t_manip=60 dur_manip=180 I=3 estructural=0
python grabar.py m2_sesgo_sinhomeo nada 6 manip=sesgo_flexores t_manip=60 dur_manip=180 I=3 estructural=0 homeo=0
python grabar.py m2_techo nada 7 manip=techo t_manip=60 estructural=0
python grabar.py m2_techo_sinhomeo nada 7 manip=techo t_manip=60 estructural=0 homeo=0
python grabar.py m2_d1 nada 6 manip=corriente_d1 t_manip=60 dur_manip=180 I=3 estructural=0 homeo=0
python grabar.py m2_m1 nada 6 manip=corriente_m1 t_manip=60 dur_manip=180 I=2 estructural=0
python grabar.py m2_m1_sinhomeo nada 4 manip=corriente_m1 t_manip=60 dur_manip=120 I=2 estructural=0 homeo=0
python grabar.py m2_m1_fuerte nada 4 manip=corriente_m1 t_manip=60 dur_manip=120 I=6 estructural=0 homeo=0
python m2_analizar.py m2_sesgo m2_sesgo_sinhomeo
python grabar.py m4_perturbar nada 21 manip=perturbar t_manip=60 fotos=1.5,2,3,6,11,21
python grabar.py m4_perturbar_fijo nada 21 manip=perturbar t_manip=60 estructural=0 fotos=1.5,2,3,6,11,21
python m4_analizar.py m4_perturbar 1
```

El ensayo de P1 y P2 (apartado 12):

```
python p12_identico.py
python grabar.py p12_consolidada nada 21 manip=perturbar t_manip=60 memoria=1 lento=1 fotos=1.5,2,3,6,11,21
python grabar.py p12_solo_p1 nada 21 manip=perturbar t_manip=60 memoria=1 lento=1 tau_vuelta=1e12 fotos=1.5,2,3,6,11,21
python grabar.py p12_solo_p2 nada 21 manip=perturbar t_manip=60 memoria=1 lento=1 n_rafaga=1 banda_da=0 fotos=1.5,2,3,6,11,21
python grabar.py p12_reciente nada 21 manip=perturbar t_manip=60 memoria=1 lento=0 fotos=1.5,2,3,6,11,21
python grabar.py p12_medio nada 21 manip=perturbar t_manip=60 memoria=1 lento=1 n_rafaga=2 banda_da=0.3 fotos=1.5,2,3,6,11,21
python m4_analizar.py p12_consolidada 1
python p12_aprende.py p12_aprende_sin 0
python p12_aprende.py p12_aprende_con 1
python p12_aprende.py p12_aprende_medio 1 n_rafaga=2 banda_da=0.3
python p12_hebb.py p12_hebb_sin 0
python p12_hebb.py p12_hebb_con3 1
python p12_hebb.py p12_hebb_con2 1 n_rafaga=2
```

El ensayo de P6. Las variables de entorno eligen el genoma de prueba: `P6_N_DA=60`, `P6_N_DA=60 P6_AFER=1` o `P6_CADENA=1`. Con cada una:

```
python p6_desarrollar.py
python grabar.py p6_60_contingente contingente 10
python grabar.py p6_60_nada nada 10
python p6_senal.py p6_60_contingente p6_60_nada
python p6_origen.py
python p6_sincronia.py
```

Y sin ninguna, sobre el cerebro de siempre: `python p6_senal.py m1_contingente m1_nada` y `python p6_ablacion.py`.

El ensayo de la vía del premio. `P7` elige los cambios (`base`, `wd`, `tasa`, `kda`; están descritos en `comun.py`) y se puede juntar con las variables de P6. El mejor cerebro:

```
export P6_CADENA=1 P7="base=0.3,wd=3"
python p6_desarrollar.py
python p7_via.py 40 120
python grabar.py p7g_consolidada nada 21 manip=perturbar t_manip=60 memoria=1 lento=1 banda_da=0.35 fotos=1.5,2,3,6,11,21
python m4_analizar.py p7g_consolidada 1
python p12_aprende.py p7g_aprende_con 1 banda_da=0.35
python p12_aprende.py p7g_aprende_cons10 1 banda_da=0.35 tau_cons=10
```

Sin ninguna variable, `python p7_via.py 40 120` mide el cerebro de siempre.

El ensayo del permiso, con las mismas variables del mejor cerebro:

```
python p13_grabar.py p13_senal 8 8
python p13_detectores.py p13_senal
M="memoria=1 banda_da=0.35 banda_global=0.28 tau_permiso=10 tau_cons=40"
python p12_aprende.py p13_aprende 1 banda_da=0.35 banda_global=0.28 tau_permiso=10 tau_cons=40
python grabar.py p13_reciente nada 21 manip=perturbar t_manip=60 lento=0 $M fotos=1.5,2,3,6,11,21
python grabar.py p13_reciente_gotas azar 21 ritmo=6 manip=perturbar t_manip=60 lento=0 $M fotos=1.5,2,3,6,11,21
python grabar.py p13_consolidada nada 21 manip=perturbar t_manip=60 lento=1 $M fotos=1.5,2,3,6,11,21
python m4_analizar.py p13_reciente 1
```

El operante al 10 % en la GPU:

```
export ESCALA=0.1 DISPOSITIVO=gpu P7="base=0.3,wd=3"
python p6_desarrollar.py
python p7_via.py 40 120
python p13_grabar.py p14_senal_e0.1 5 5
python p13_detectores.py p14_senal_e0.1
python p14_operante.py p14_contingente contingente 30 banda_da=0.5 banda_global=0.46
python p14_operante.py p14_acoplado azar 30 gotas=p14_contingente banda_da=0.5 banda_global=0.46
python p14_operante.py p14_contingente_hoy contingente 30 memoria=0
```

El ensayo de la causa 4, con esas mismas variables. Sin `P15` mide el cerebro de la vía nueva:

```
python p15_precede.py p15_base_e0.1 6
python p15_ganancia.py p15_ganancia_base_e0.1
export P15="kruido=1,asta=0.2,motoh=0,cst=3"
python p6_desarrollar.py
python p15_entradas.py
python p15_ganancia.py p15_ganancia_c
python p15_precede.py p15_precede_c 6
python p14_operante.py p15_contingente contingente 24 banda_da=0.5 banda_global=0.46
python p14_operante.py p15_acoplado azar 24 gotas=p15_contingente banda_da=0.5 banda_global=0.46
```

Los datos quedan en `estudios/aprendizaje/datos/`. Las grabaciones y las fotos de los pesos (`.npz`, unos 150 MB) no se versionan; los resúmenes (`.json` y `.txt`) sí.

La consigna aprendida, con el genoma de prueba (p33) y con el adoptado (p37). Con `GENOMA=nuevo` los guiones usan el genoma del proyecto y su plantilla; sin él, el anterior:

```
export ESCALA=0.1 DISPOSITIVO=gpu
B="banda_da=0.5 banda_global=0.46 linea=2 media_da=60 aclimatar=3 consigna=0.003"
GENOMA=nuevo python p14_operante.py p37_contingente contingente 16 $B
GENOMA=nuevo python p14_operante.py p37_acoplado azar 16 gotas=p37_contingente $B
python p14_resumen.py p37_contingente
python p35_reflejos.py ../../resultados/estado_adulto_0.1 gpu
python p35c.py ../../resultados/estado_adulto_0.1
```

## 15. Por qué la imitación no enseña las lecciones

*15 de diciembre de 2026. Cerebro del genoma adoptado al 10 % (800.000 neuronas), en la GPU, con el mundo, el maestro y la sesión de `entrenamiento/` sin tocar. Guiones `p38_imitacion.py` y `p38_analizar.py`.*

El cerebro aprende el operante de la mano (apartado 12), pero Claudio no aprendió nada de las ocho lecciones en 296 minutos. Se grabó tic a tic una sesión de imitación: lo que pide el maestro, lo que intenta el cerebro, la salida de la corteza motora por mapa y segmento, las premotoras, las motoneuronas, la vía del cerebelo y los premios. Son cinco causas.

**Cómo está hoy.** En cada canal que cuenta en una lección, el maestro pide apartarse de la postura del cerebro entre 0,2 y 0,5 del recorrido (codo 0,46; cabeceo 0,33; tobillo 0,31). La intención del cerebro se mueve por su cuenta entre 0,003 y 0,015: de un 2 % a un 4 % de lo pedido. Y no lo sigue nada: la pendiente de lo que hace sobre lo que se le pide es 0,00 en las ocho lecciones (−0,01 en el codo). Tras las seis rondas, Claudio se mueve algo más (codo 0,022) y sigue igual de poco (−0,02).

### Causa 1: el premio no sigue a la corteza motora

Lo único que aprende en este cerebro es la consigna de las 360 neuronas de salida de M1, y solo sirve si el premio llega después de que disparen las que movieron el cuerpo hacia el maestro. En las lecciones no ocurre:

| Eslabón (flexor menos extensor de cada articulación, ventanas de 200 ms) | r | Varianza explicada |
|---|---:|---:|
| salida de M1 → premotoras de la médula | 0,38 | 14 % |
| premotoras → motoneuronas | 0,81 | 65 % |
| motoneuronas → movimiento de la intención | 0,41 | 17 % |
| salida de M1 → movimiento de la intención | 0,16 | 2,6 % |

La corteza explica el 2,6 % de lo que se mueve cada articulación; el resto es ruido de la médula y reflejos ante el movimiento que impone el maestro. Además el premio se decide con la media de entre 2 y 20 canales. De los 40 grupos de salida de M1 (2 mapas, 10 segmentos, 2 lados), los que preceden al premio más que el azar son 0 en `mirar`, `comer` e `ir_a_comida`, y entre 1 y 3 en las demás.

La consecuencia se ve en Claudio. Su consigna se abrió mucho (63 neuronas por encima del doble, 45 por debajo de la mitad), pero sin orden: la desviación dentro de un mismo grupo de neuronas es 0,80 (en log₂) y entre las medias de los 40 grupos 0,42, cuando el puro azar daría 0,32. Es deriva.

**Comprobación.** Se repitió `comer` premiando solo los cuatro canales del brazo derecho, 20 minutos, frente a un control con los premios al azar. Con el premio concentrado, la corteza sí lo precede: el mapa flexor del brazo pasa de 4,0 a 4,4 Hz en el cuarto de segundo anterior, y las motoneuronas flexoras de 3,5 a 4,0 Hz. La consigna se mueve en el sentido correcto, pero poco:

| Consigna media al acabar (flexor / extensor) | hombro | codo | muñeca | dedos |
|---|---|---|---|---|
| premio por el brazo | 0,89 / 1,04 | 1,06 / 0,95 | 0,98 / 0,86 | 0,95 / 0,92 |
| premio al azar | 0,84 / 1,17 | 1,00 / 0,98 | 0,91 / 0,95 | 0,97 / 1,04 |

La ventaja de los flexores sobre los extensores es un 14 % mayor con el premio por el brazo que con el azar. El parecido con el maestro, evaluado con el cuerpo suelto, no cambia (0,6885 → 0,6905; con el azar, 0,6874). Concentrar el premio devuelve la contingencia, pero lo que se aprende es un sesgo de postura pequeño y lento.

### Causa 2: se premia y se mide moverse, no estar

La ganancia compara la intención con la costumbre del cerebro, que es su propia intención de los últimos 10 s. Una postura aprendida deja de contar a los 10 s, y la «parte», que decide cuándo el maestro suelta el cuerpo (α = 1 − parte), no la ve.

Se puso a mano la consigna en su tope justo donde toca, con el aprendizaje parado y el cuerpo suelto: 4 en el mapa flexor del brazo derecho y 0,25 en el extensor. La salida de M1 de esas neuronas pasa de 4,2 a 35 Hz y las motoneuronas flexoras de 3,5 a 17,5 Hz. El brazo se acerca al del maestro y el parecido de `comer` sube de 0,731 a 0,774 (con el patrón contrario baja a 0,670). La «parte» no se entera: −0,033 → −0,027. No hay bocados. Ni una regla que acertara del todo movería la medida con la que avanza el entrenamiento.

Y sin embargo una buena parte de lo que pide el maestro es una postura fija, la misma todo el rato:

| Lección | Parte fija | Parte que cambia con el momento |
|---|---:|---:|
| `andar` | 77 % | 23 % |
| `ir_a_comida` | 76 % | 24 % |
| `buscar` | 72 % | 28 % |
| `comer` | 71 % | 29 % |
| `mirar` | 56 % | 44 % |
| `volver_a_casa` | 49 % | 51 % |
| `descansar` | 37 % | 63 % |
| `dormir` | 37 % | 63 % |

Es, sobre todo, que la postura de reposo del cerebro no es la del maestro: el tobillo está a −0,31 de la suya en todas las lecciones de andar y la cabeza a −0,33 de cabeceo.

### Causa 3: la regla que aprende no distingue el momento

La consigna sube o baja la excitabilidad de una neurona para siempre, se vea lo que se vea. Lo que hace que una lección salga es la otra parte de la tabla: subir y bajar la mano (el codo cambia ±0,26 dentro de `comer`), dar el paso, sentarse y levantarse, o girar la cabeza hacia la comida (±0,30 de giro, y distinto en cada episodio). Eso pide que la orden dependa de lo que se ve y se siente en cada momento. En este cerebro, eso sería que el premio escribiera en las sinapsis que llegan a M1 o al estriado, y es justo lo que el apartado 12 midió que no funciona: la señal de cada sinapsis es unas 30 veces menor que su ruido.

### Causa 4: la corteza no manda sobre todo el cuerpo

Con la consigna en el tope, lo que se desplaza cada canal, sobre lo que pide el maestro:

| Canal | Desplazamiento | De lo que pide el maestro |
|---|---:|---:|
| giro y cabeceo de la cabeza | 0,0001 | 0 % |
| tobillo | 0,05 | 13-17 % |
| codo | 0,09-0,13 | 14-20 % |
| mandíbula | 0,008 | 16 % |
| hombro | 0,09-0,12 | 30-38 % |
| dedos de la mano | 0,09-0,10 | 40-47 % |
| cadera y rodilla | 0,05-0,08 | 43-82 % |
| muñeca | 0,08-0,12 | 73-114 % |

La cabeza no la mueve la corteza: las neuronas de M1 del cuello, a 30 Hz, no la giran. `mirar` es inalcanzable por esta vía, y con ella la cabeza de `comer`, `ir_a_comida`, `buscar` y `volver_a_casa`.

### Causa 5: la vía del error del cerebelo no llega a los músculos

La imitación cuenta con ella: la carga (lo que impone el maestro menos lo que manda el cerebro) entra por la propiocepción y debería llegar al cerebelo por la oliva inferior. La propiocepción sí la nota (r = 0,56 a 0,93 con la carga, en ventanas de 1 s). La oliva, a medias (r = 0,3 a 0,5), y su tasa no se mueve de 1,0 Hz. De ahí en adelante no pasa nada: los núcleos interpuesto y dentado (25 Hz), el núcleo rojo (6 Hz) y el tálamo motor (8 Hz) no cambian con la carga ni con el movimiento (r entre −0,2 y 0,2). Además la oliva es una sola población por lado: no distingue qué músculo lleva el error.

### Qué se concluye

1. **El entrenamiento por imitación, tal como está, no puede enseñar estas lecciones a este cerebro.** No es cuestión de horas: la única regla que aprende recibe ruido (causa 1), lo que podría aprender no se premia ni se mide (causa 2), y lo que hace falta para que una lección salga no lo puede aprender esa regla (causa 3).
2. **Lo que falta es aprender una orden que dependa del momento.** Es la pieza grande. Hay dos caminos en la literatura: que el error llegue al cerebelo separado por músculo y este corrija la orden (microzonas de la oliva, aprendizaje por error de retroalimentación), o que el premio escriba en sinapsis con una señal mucho más limpia.
3. **Lo demás es más pequeño y está acotado:** premiar por grupos de canales y medir el parecido contra una postura fija (entrenamiento), y dar a la corteza mando sobre la cabeza (genoma).

Son un solo cerebro y una sola semilla, con 3 episodios por lección; el ensayo del brazo es un par de sesiones de 20 minutos.

### Cómo repetirlo

```
export ESCALA=0.1 DISPOSITIVO=gpu
python p38_imitacion.py grabar p38_entrena episodios=3
python p38_analizar.py seguir p38_entrena
python p38_analizar.py premio p38_entrena
python p38_imitacion.py autoridad p38_autoridad
python p38_analizar.py autoridad p38_autoridad
python p38_imitacion.py grabar p38_error lecciones=comer,descansar,andar episodios=2
python p38_analizar.py error p38_error
python p38_imitacion.py grabar p38_claudio alumno=Claudio lecciones=comer,descansar,mirar episodios=3
python p38_imitacion.py ensayo p38_brazo_dulce premio=dulce minutos=20
python p38_imitacion.py ensayo p38_brazo_azar premio=azar minutos=20
```

## 16. Aprender de la guía: el reflejo tendinoso y las microzonas del cerebelo

La imitación no enseñaba (apartado 15) porque el cerebro no tenía por dónde enterarse de que lo llevaban ni dónde guardarlo. Se han añadido dos piezas al genoma que aprende (`cerebro/genoma/aprendizaje.py`, valores en `GUIA_ADOPTADA`), las dos tomadas de la literatura:

1. **Órganos tendinosos de Golgi** (`ent.tendon.{h}.cuerpo`, fibras Ib), un grupo por músculo, con su reflejo: el músculo que se opone a la guía queda cargado, cede y excita a su antagonista. Mientras el maestro lleva una articulación, la intención del cerebro lo sigue.
2. **Microzonas del cerebelo**, una por músculo (`bul.oliva.{h}.zonas` → `cbl.zonas.{h}.purkinje` → `cbl.zonas.{h}.nucleo` → `mes.rojo.{c}.zonas` → premotoras e interneuronas Ia). La oliva de cada microzona recibe la carga del antagonista (el error que esa microzona corrige); su fibra trepadora deprime las fibras paralelas activas en ese momento, y el núcleo, desinhibido, empuja al músculo. Es el aprendizaje por error de retroalimentación (Kawato, Furukawa y Suzuki 1987): el reflejo corrige y el cerebelo aprende a adelantarse. La homeostasis adulta de la microzona está apagada, porque borraba lo aprendido en segundos.

Medido al 10 % en la GPU (`p41_guia.py`), acierto sin maestro antes y después de entrenar con él, frente al mismo cerebro con la plasticidad de las microzonas apagada (control):

| Ensayo | Con aprendizaje | Control |
|---|---:|---:|
| descansar, 10 min, primera versión (z1) | +0,0006 | +0,0005 |
| descansar, 10 min, valores adoptados (z10) | **+0,0144** | +0,0031 |
| ocho lecciones, 4 min cada una (z10): suma | **+0,0109** | −0,0017 |

Por lección, en el ensayo de las ocho: andar +0,0098 (control +0,0045), ir a la comida +0,0100 (−0,0034), descansar +0,0027 (−0,0004), buscar +0,0018 (−0,0010), dormir +0,0017 (+0,0005), comer −0,0006 (+0,0013), volver a casa −0,0002 (+0,0005), mirar −0,0143 (−0,0037). Mejora en cinco de ocho y empeora en «mirar».

Es un aprendizaje real y pequeño. Límites conocidos: la depresión de las fibras paralelas se satura (no es proporcional al error, así que agonista y antagonista aprenden a la vez); lo aprendido se va en minutos o decenas de minutos si las mismas fibras siguen activas sin error; no se ha medido si es específico del contexto.

## 17. Batería de aprendizaje general: qué partes del cerebro aprenden

`estudios/aprendizaje/p42_general.py` da al cuerpo quince bloques de dos minutos, cada uno pensado para un tipo de aprendizaje (la tabla de la literatura está en `estudios/aprendizaje/literatura_aprendizajes.md`): reposo (dos veces, como control), melodía con compás, tono que anuncia dulce, tono que anuncia dolor, tono y soplo en la cara, rejillas con una premiada, tacto (vibración, presión y caricia), movimiento guiado por el maestro, episodios de varios sentidos, giros con flujo óptico, emparejamiento diferido, olores y sabores con malestar, cara-voz-caricia y sueño. Un monitor fotografía todas las sinapsis plásticas y la actividad de todas las neuronas antes y después de cada bloque y da, por región: cuánto cambia el reparto de su actividad respecto del reposo, cuánto cambian sus sinapsis (el peso rápido y el consolidado) y si las neuronas que se activan son las que cambian. `p43_vias.py` mide aparte, estímulo a estímulo, hasta dónde llega cada sentido.

**Aprenden ligado al estímulo** (10 %, GPU): el estriado (caudado, putamen y accumbens, en 7-9 bloques; las neuronas que cambian son las que se activan, r hasta +0,64), las microzonas del cerebelo con el movimiento guiado (r +0,78), la amígdala (intercaladas y central en 10-11 bloques, basolateral en 6), el área tegmental ventral, el subtalámico, la corteza motora primaria (5 bloques), los núcleos talámicos de asociación, el septum y el subículo.

**Se activan y no aprenden**: A1, S1, V1, el área motora suplementaria, la ínsula posterior, el giro dentado y CA3. Son justo los sitios clásicos del aprendizaje perceptivo y de la memoria episódica.

**Hasta dónde llega cada sentido** (respuesta de la población, × su reposo, con el cerebro despierto):

| Estímulo | Receptores | Primer relevo | Tálamo | Corteza (capa 4) | Más allá |
|---|---:|---:|---:|---:|---|
| sabor dulce | ×14,8 | NTS ×3,0 | VPMpc ×1,57 | ínsula ×1,41 | dopamina del ATV ×4,9, accumbens ×2,6 |
| olor | ×1,76 | bulbo ×1,25 | — | piriforme ×1,13 | entorrinal ×1,06, CA3 ×1,19, CA1 ×1,14 |
| rejilla | ×1,41 | — | LGN ×1,23 | V1 ×1,17 | V2 ×1,10, V4 ×1,08 |
| tacto en la mano | ×1,35 | cuneiforme ×1,18 | VPL ×1,04 | S1 ×1,03 | — |
| tono de 440 Hz | ×1,11 | coclear ×1,04 | MGN ×1,00 | A1 ×1,00 | amígdala ×1,00 |

**Errores de estructura encontrados**

1. *Faltaba la vía trigémino-olivar.* La oliva inferior no recibía nada de la cara, así que el soplo en la córnea no producía señal de error y el condicionamiento del parpadeo era imposible. **Corregido**: `bul.trigemino.espinal` y `pon.trigemino.principal` → oliva del otro lado (con peso 0,08 la oliva sigue en 1 Hz de reposo y responde ×1,16 al soplo; con 0,15 subía a 1,5 Hz y deprimía fibras paralelas sin error).
2. *El sonido se pierde antes de llegar a la corteza.* Un tono mueve las fibras de su banda (×1,7) y casi nada el núcleo coclear (×1,1 en sus neuronas más sensibles); en el geniculado medial y en A1 no queda rastro. Triplicar los pesos de los relevos o afinar su tonotopía no lo cambia: la homeostasis de cada relevo reescala sus entradas. Sin sonido en la corteza ni en la amígdala no hay música ni condicionamiento a un tono. **Sin corregir.**
3. *El tacto se diluye en el tálamo despierto.* El cuneiforme responde bien (14 % de sus neuronas), el VPL poco (2 %) y S1 casi nada; con el cerebro adormilado llegaba mejor (S1 ×1,15). **Sin corregir.**
4. *El permiso para consolidar es uno solo para todo el cerebro y lo da la dopamina.* Los bloques sin premio ni dolor (música, giros, episodios) no consolidan nada en ningún sitio; y las cortezas sensoriales y el hipocampo no tienen señal propia (la acetilcolina del núcleo basal y del septum no cuenta como permiso, aunque en la literatura es la que abre su plasticidad: Kilgard y Merzenich 1998; Hasselmo 2006). **Sin corregir; es la propuesta siguiente.**
5. *Regiones sin ninguna sinapsis plástica de entrada* (43): relevos del tronco, núcleos de salida de los ganglios basales, hipotálamo, médula y los núcleos profundos del cerebelo. En casi todas es lo esperable; en los núcleos del cerebelo no (las fibras musgosas sobre el interpuesto son un segundo sitio de memoria del parpadeo: Freeman y Steinmetz 2011). **Anotado.**
6. *El tálamo de asociación deriva a lo largo de la sesión* (el reparto de su actividad cambia decenas de veces más que el del resto) y `tal.lp` cambia sus pocas sinapsis en casi todos los bloques. **Anotado.**

## 18. Validación del genoma adoptado (15 de diciembre de 2026)

- Genoma que aprende: 1 079 poblaciones y 9 525 proyecciones. Genoma anterior (Ana y Beto): intacto, misma huella (`253bc72f…`).
- `pruebas/prueba_rapida.py`: todo correcto en CPU y en GPU.
- `pruebas/prueba_interfaz.py 0.1`: fallan dos comprobaciones por poco. Con poco aire la ventilación sube ×1,24 (se pide ×1,25). Dormido se mueve al 54 % de despierto (se pide menos del 50 %): el núcleo de las microzonas y su relevo siguen dando tono a las motoneuronas, que bajan al 55 % en vez de al 23 %. Queda por hacer que ese tono dependa de la vigilia.
- Plantillas (`resultados/estado_adulto_*`) y documentación (`python -m cerebro.documentar`) regeneradas.

Para repetirlo:

```
cd estudios/aprendizaje
python p41_guia.py SALIDA leccion=descansar minutos=10 evaluaciones=2 [control=1]
python p42_general.py SALIDA segundos=120          # informe en datos/SALIDA.md
python p43_vias.py ciclos=10
```

## 19. Causa 7: la dopamina no aprende a esperar el premio

Sigue abierta. Queda medida y con dos intentos descartados.

**La prueba** (`p47_prediccion.py`, cerebro al 10 % en GPU). Sesenta ensayos de diez segundos: un olor de 2,5 s y, en su último medio segundo, una gota dulce. Cada quinto ensayo la gota llega sola (inesperada); en el último tercio, cada quinto ensayo el olor llega solo (omisión). El control da el olor y la gota desparejados. Si el premio se aprendiera a esperar, la gota anunciada movería cada vez menos la dopamina, el olor empezaría a moverla y la omisión la hundiría (Schultz, Dayan y Montague 1997).

| Dopamina del ATV (Hz), por tercios | Gota anunciada | Gota inesperada | Olor | Omisión |
|---|---|---|---|---|
| Genoma adoptado (reposo 3,8) | 8,70 · 8,62 · 8,66 | 8,80 · 8,58 · 8,88 | 3,65 · 3,64 · 3,56 | 4,34 |
| Freno del accumbens sobre la dopamina ×3 | 8,51 · 8,55 · 8,68 | 8,47 · 8,54 · 8,70 | 3,72 · 3,64 · 3,51 | 4,42 |
| Lo anterior y el bulbo cinco veces más denso sobre el accumbens | 8,62 · 8,46 · 8,56 | 8,61 · 8,59 · 8,88 | 3,89 · 3,61 · 3,38 | 4,31 |
| Lo anterior y esas sinapsis aprendiendo diez veces más deprisa | 8,49 · 8,45 · 8,49 | 8,86 · 8,46 · 8,72 | 3,65 · 3,65 · 3,47 | 4,53 |
| El mismo, olor y gota desparejados (control) | 8,66 · 8,43 · 8,84 | 8,53 · 8,41 · 9,28 | 3,68 · 3,41 · 3,36 | 4,29 |

Nada cambia: la gota anunciada mueve la dopamina igual que la inesperada, el olor no la mueve y la omisión no la hunde. Las neuronas del accumbens que deberían aprender el valor del olor (dMSN) tampoco llegan a responderle (1,0 Hz con olor y sin él, en todas las variantes).

**Dónde se corta** (`p48_pesos_valor.py`, 20 ensayos). La regla sí escribe donde debe: las sinapsis del bulbo sobre las dMSN de los cuatro glomérulos que responden al olor suben +0,038 (del peso máximo) con olor y gota emparejados y +0,018 desparejados; las de los otros doce, +0,021 y +0,028. Pero es poco, y lo que el olor mueve aguas arriba también: el bulbo sube ×1,25 y solo responde una de cada cuatro células mitrales. Es el mismo problema de alcance sensorial del apartado 17.

**Qué falta.** Dos cosas, no una. Primero, que la señal que anuncia el premio llegue con fuerza al estriado ventral; sin eso no hay nada que restar, por mucho que se refuerce el freno. Segundo, algo que lleve a las neuronas de dopamina el momento en que se espera el premio: hoy sus entradas inhibidoras son fijas y no saben de tiempos. Las opciones de ensayo quedan en el genoma, apagadas (`CEREBRO_ENSAYO="pdir=…,pdis=…,tub=…,teta=…"`).

## 20. La guía adoptada rompe el aprendizaje por premio (15 de diciembre de 2026)

El entrenamiento de Claudio se paró tras su primera ronda (plana: ninguna lección mejora entre antes y después). Al repetir el operante de p37 con sus opciones exactas sobre el genoma con la guía, la mano premiada ya no sube. No se lanza ningún entrenamiento largo hasta que el cerebro pase pruebas cortas de aprender y de retener.

| Cerebro (10 %, GPU, 16 min de operante) | Mano premiada (respuestas/min) | Consigna de su corteza |
|---|---|---|
| Sin la guía (p37 y `op_sin`) | 26 → 41,5 y 23 → 39,5 | 1,05 y 1,10 |
| Guía adoptada | 26 → 24,5 | 0,97 |
| Solo el reflejo del tendón | 25 → 27,5 | 0,98 |
| Solo las microzonas | 21,5 → 15 | 0,94 |
| Guía con el filtro de la fuerza propia | 22,5 → 19,5 | 1,02 |
| Lo mismo, microzonas sin aprender | 23,5 → 20 | 1,01 |
| Lo mismo, sin gotas | el brazo deriva igual (−0,047 → −0,063) | 1,00 |
| Solo el reflejo, con filtro y tendones callados en reposo | 24,5 → 37 | 1,10 |
| Guía con filtro, tendones callados y salida de las microzonas a la mitad | 19,5 → 21,5 | 1,02 |
| Guía con filtro, tendones callados y la salida de las microzonas llegando también a M1 (`vlm=0.1`) | 22,5 → 19 | **1,20** |
| Lo mismo, con la salida de las microzonas a la mitad | 22,5 → 14 | **1,28** |
| **Las microzonas solo actúan a través de M1** (`sal=0, vlm=0.2`, variante `u1`) | **26,5 → 61,5** (control 23,5 → 28) | **1,74** |
| Lo mismo con `vlm=0.5` (`u2`) | 21 → 48 (control 25,5 → 21) | 1,55 |

Tres errores de estructura, medidos:

1. **Los órganos tendinosos no distinguían la fuerza propia de la carga ajena** (`p50_propia.py`). La oliva de un músculo subía +9,6 Hz por unidad de fuerza propia y +6,8 por unidad de carga del maestro: cada movimiento enérgico del propio cerebro se trataba como un error. Arreglo ensayado (`pre=1`): la descarga Ib que provoca la contracción del propio músculo se filtra antes de llegar a sus dianas (inhibición presináptica: Zytnicki y cols. 1990; Lafleur y cols. 1992; la oliva no responde al movimiento propio: Gellman, Gibson y Houk 1985). Con él: +0,1 Hz por unidad de fuerza propia y +7,4 por unidad de carga ajena; la guía sigue enseñando (andar +0,025; descansar +0,015).
2. **Los tendones disparaban a 2 Hz en reposo** y metían ese ruido en la capa premotora con un peso tres veces el de la corteza. Arreglo ensayado (`ib_base=0.2`). Con 1 y 2, el reflejo del tendón deja de estorbar al operante.
3. **Las microzonas mueven el brazo por su cuenta** (`p53_mando.py`). Sin la guía, la corteza motora se adelanta a cada respuesta del brazo (+8,4 %, z 2,9). Con las microzonas no se adelanta la corteza (+0,8 %) sino el núcleo del cerebelo (+32 %, z 5,0), su relevo en el núcleo rojo (+54 %) y la capa premotora (+59 %). El premio cae sobre movimientos que la corteza no ha mandado y no tiene a quién reforzar: es la causa 1 otra vez. No lo arreglan una salida más débil (`sal`), un relevo más callado (`rojo`), menos colaterales de la oliva (`col`) ni microzonas de 30 neuronas en vez de 3 o 4 (`zmin`): la fluctuación es de toda la microzona a la vez. **Resuelto a medias**, con la pieza anatómica que faltaba: la salida de cada microzona llega también a la corteza que manda ese músculo (interpósito → tálamo ventrolateral → M1; ensayo `vlm=0.1`). Con ella M1 vuelve a adelantarse al brazo (+24 %, z 4,2) y el premio escribe en la corteza más que sin guía: consigna 1,20–1,28 y la corteza del brazo premiado a 5,1–5,3 Hz frente a 4,1 del resto. El brazo premiado sube respecto al de control (+0,007 de ángulo, como sin guía), pero el recuento de respuestas no sube: el brazo sigue siendo más ruidoso y la corteza manda poco sobre él frente al cerebelo.

**Retención: lo que enseña la guía se olvida en minutos** (`p41_guia.py … pausa=mirar:5,dormir:5`). Se vuelve a medir tras unos minutos de otra actividad sin maestro ni premio, y tras dormir:

| Variante | Lección | Ganado en 8 min | Queda tras 4–5 min de otra cosa | Queda tras dormir otros 4–5 min |
|---|---|---|---|---|
| Salida a la mitad (`rc`) | andar | +0,012 | 100 % | 73 % |
| | descansar | +0,011 | 73 % | 61 % |
| Con la vía a M1 (`ri`) | andar | +0,015 | 25 % | 9 % |
| | descansar | +0,006 | 52 % | 40 % |

La regla de las fibras paralelas deshace sola lo que escribe (deprime con la fibra trepadora, potencia sin ella), y los núcleos del cerebelo, donde la memoria motora se asienta en el animal (Kassardjian y cols. 2005; Shutoh y cols. 2006), no tienen plasticidad: es el error 5 del apartado 17. **Sin resolver.**

4. **La vía directa del cerebelo a la médula le quita el mando a la corteza** (`p56_autoridad.py`: se estimula la salida de M1 izquierda y se mide cuánto suben las capas de la médula del lado derecho).

| Cerebro | Capa premotora (Hz por Hz de M1) | Motoneuronas (Hz por Hz de M1) |
|---|---|---|
| Sin la guía | +0,35 | +0,45 |
| Guía con la vía directa (`ri`, `rj`) | +0,04 y +0,03 | +0,07 y +0,13 |
| Vía directa con muchas sinapsis pequeñas, o sin su rama a las Ia (`s1`–`s3`) | +0,04 a +0,06 | +0,07 a +0,15 |
| Capa premotora con homeostasis intrínseca (`t1`, `t2`) | +0,65 y +0,70 | +0,04 y +0,14 |
| **Microzonas solo a través de M1** (`u1`, `u2`) | **+0,30 y +0,29** | **+0,41 y +0,41** |

   Las sinapsis de M1 sobre la capa premotora son las mismas en todos (10,6 por neurona, mismo peso). Lo que cambia es la homeostasis del desarrollo: la capa premotora y las motoneuronas ajustan su tasa escalando todas sus sinapsis excitadoras, así que cada entrada nueva de la médula le resta a la corteza su parte. La corteza aprendía del premio (consigna 1,2–1,3) y el brazo no lo mostraba.

   **Arreglo.** En el humano la vía rubroespinal es casi vestigial: el cerebelo actúa sobre los miembros a través del tálamo y la corteza motora. Con las microzonas llegando solo a M1 (`sal=0`), la corteza recupera el mando, se adelanta a cada respuesta del brazo (+46 %, z 6,4) y el operante aprende más que nunca: la mano premiada pasa de 26,5 a 61,5 respuestas por minuto y está por encima del umbral el 57 % del tiempo (10 % al empezar), mientras la de control apenas cambia. En los dos minutos finales sin gotas se mantiene.

   **Lo que se pierde.** Con ese diseño la guía ya no enseña en seis minutos (acierto sin maestro +0,000 a +0,002). Lo que la guía «aprendía» antes era la corrección directa del cerebelo sobre la médula: la misma que le quitaba el mando a la corteza y que se borraba en diez minutos.

**Estado al acabar el día 15.** El aprendizaje por premio funciona y es fuerte con el diseño `u1`; el aprendizaje por imitación duradero sigue sin resolver. Lo que se adoptó al final, y por qué, está en el apartado 21.

Para repetirlo:

```
cd estudios/aprendizaje
PLANTILLA=carpeta CEREBRO_GUIA="…" python p50_propia.py               # fuerza propia frente a carga ajena
GENOMA=nuevo PLANTILLA=carpeta CEREBRO_GUIA="…" python p53_mando.py segundos=240   # quién se adelanta al brazo
GENOMA=nuevo PLANTILLA=carpeta CEREBRO_GUIA="…" python p56_autoridad.py           # mando de la corteza sobre la médula
bash datos/reg/ronda_rc.sh ; bash datos/reg/ronda_vlm.sh ; bash datos/reg/ronda_u.sh   # operante y guía con retención
```

## 21. El premio enseña y se retiene; la imitación todavía no (15–16 de diciembre de 2026)

**Lo que funciona con la vía directa pequeña.** Con el cerebelo actuando sobre los miembros sobre todo a través de la corteza motora (`sal=0.1, vlm=0.2`; no es el diseño adoptado al final, ver más abajo), el filtro de la fuerza propia (`pre=1`) y los órganos tendinosos callados en reposo (`ib_base=0.2`), el cerebro del 10 % aprende del premio y lo conserva:

| Prueba (plantilla oficial del 10 %, opciones de p37) | Mano premiada (respuestas/min, primer → último tramo) | Mano de control | Consigna de M1 del brazo premiado |
|---|---|---|---|
| Contingente (`p61_contingente`) | **26 → 55** (tiempo sobre el umbral 10 % → 35 %) | 22,5 → 21,5 | **1,54** |
| Acoplado: las mismas gotas, sin relación con la mano (`p61_acoplado`) | 21 → 25 | 25 → 20 | 0,98 |
| Retención (`p59_u1_ret`): 12 min con premio y 12 min sin ninguno | sobre el umbral 18–30 % al acabar el premio y **20–28 % doce minutos después** (control 3–6 %) | — | 1,58 → 1,55 |

El mando de la corteza sobre la médula queda como en el cerebro sin guía (+0,30 Hz de premotoras y +0,46 Hz de motoneuronas por Hz de M1). `prueba_rapida` pasa entera en CPU y en GPU, y la huella del genoma anterior (Ana y Beto) no cambia.

**Lo que no funciona: aprender de la guía del maestro.** Con el mismo cerebro, 8 minutos de lección guiada no dejan nada medible (acierto sin maestro: `andar` +0,002; `descansar` +0,002; `mirar` +0,002; el ruido entre evaluaciones es ±0,002).

| Variante | Mando de la corteza (premotoras / motoneuronas, Hz por Hz de M1) | Guía: `andar`, 8 min | Operante |
|---|---|---|---|
| Sin guía | 0,35 / 0,45 | — | 23 → 39,5 |
| Vía directa fuerte (`sal=0.6`, la adoptada el día 15) | 0,03–0,04 / 0,07–0,13 | +0,020 (se borra en minutos) | no aprende |
| Vía directa media (`sal=0.3`), microzonas de 3 neuronas | 0,03 / 0,13 | +0,014 | no aprende |
| Solo a través de M1 (`sal=0`, `u1`) | 0,30 / 0,41 | +0,000 | 26,5 → 61,5 |
| Vía directa pequeña más M1 (`sal=0.1`) | 0,29–0,30 / 0,45–0,46 | +0,002 | 26 → 55 |
| **Vía directa media con microzonas de 12 neuronas (`sal=0.3, zmin=12`, variante `y4`)** | 0,14 / 0,26 | **+0,022** (queda el 44 % a los 5 min y el 29 % a los 10) | **20,5 → 41** (control 25 → 18; consigna 1,62) |

Lo que la vía directa «enseñaba» y lo que le quita el mando a la corteza son la misma cosa: su peso sobre las premotoras. La homeostasis del desarrollo reparte un presupuesto fijo de excitación en cada premotora, y lo que se lleva el cerebelo lo pierde la corteza.

**Lo encontrado por el camino.**

1. **Una pista falsa, descartada.** Pareció que el entrenamiento no activaba el aprendizaje por premio (memoria de dos velocidades, permiso y consigna), porque en el código de `entrenamiento/` no se llama a `activar_memoria`. Sí lo activa: el genoma que aprende lo enciende al cargar el cerebro (`MEMORIA` en `genoma/aprendizaje.py`). Dos lecciones, una con `memoria=1` en `p41_guia.py` y otra sin él, salen idénticas hasta el cuarto decimal. Todas las pruebas de guía de este estudio se hicieron, por tanto, con el aprendizaje por premio en marcha.
2. **`zmin` no hacía nada.** Las poblaciones con grupos ignoran `n_min`: al 10 % cada microzona tenía 2 neuronas de oliva, 10 de Purkinje, 4 de núcleo y 3 de relevo, y cada órgano simpático 2 preganglionares. Ahora existe un mínimo por grupo de verdad (`m_min`, que usan `zmin` y `nsim`). Con microzonas de 12 neuronas la vía directa media (`sal=0.3`) ya no hunde el mando: quedan 0,14 / 0,26 (`y4`), frente a 0,03 / 0,13.
3. **La respuesta al frío es marginal al 10 %.** A 0 °C la termogénesis sube a 1,1–1,3 veces el reposo y el cuerpo la cuenta a partir de 1,25: unos cerebros aguantan (37 °C) y otros no (34,6 °C), según salga el desarrollo. No depende de la guía (cerebro sin guía: 1,47; con guía: 0,94 a 1,44) y a escala 0,25 el mismo genoma aguanta (37,2 °C). La causa es la del punto anterior en pequeño —la homeostasis deja las sinapsis del rafe pálido sobre la termogénesis en la octava parte— y sigue abierta: ni un rafe pálido de 24 a 40 neuronas (1,18 a 1,44) ni 12 preganglionares por órgano (`nsim`: 1,18 y 1,34) la arreglan.

**Diseño adoptado (16 de diciembre).** `GUIA_ADOPTADA` pasa a la variante `y4`: vía directa a media fuerza (`sal=0.3`), salida de las microzonas también a M1 (`vlm=0.2, vlk=8`), filtro de la fuerza propia (`pre=1`), tendones callados en reposo (`ib_base=0.2`) y microzonas y órganos simpáticos de 12 neuronas (`zmin=12, nsim=12`). Es el único diseño de los ensayados que aprende de las dos formas, y lo hace a medias de cada una. Sobre la plantilla oficial del 10 % regenerada:

| Comprobación | Resultado |
|---|---|
| Par operante (`p68_contingente` / `p68_acoplado`) | mano premiada **22 → 30** respuestas/min, control 23 → 16,5, consigna **1,43**; acoplado 20 → 25, consigna 0,97. Aprende, con la mitad de fuerza que con `sal=0.1` (26 → 55) |
| Mando de la corteza (`p68_autoridad`) | +0,11 / +0,18 Hz por Hz de M1 (sin guía: 0,35 / 0,45) |
| Guía, `andar` 8 min (`p66_y4_base`, plantilla de ensayo) | +0,022; queda +0,010 a los 5 min, +0,003 a los 10 y +0,006 a los 25 |
| `prueba_rapida` | GPU: todo correcto. CPU: falla por poco una comprobación (noradrenalina 0,56 frente al mínimo 0,60 en el cerebro diminuto de la prueba; con cuerpo, el locus coeruleus dispara 2,3–2,7 Hz en todas las plantillas del 10 %) |
| Huella del genoma anterior (`p12_identico.py`) | sin cambios |

**Las dos velocidades propias del cerebelo no mejoran la retención.** Se añadió a la memoria la opción de que las sinapsis de la regla del cerebelo lleven su peso lento sin esperar al permiso (`tau_cons_cb_s`, `tau_vuelta_cb_s`; Smith y cols. 2006). Con 600 s / 60 s la lección deja menos al acabar (+0,013 frente a +0,022) y lo mismo a los 25 minutos (+0,005 frente a +0,006). Queda en el código, apagada.

**Tres rondas con el entrenador real** (`python -m entrenamiento entrenar`, alumno de prueba, `andar` y `descansar`, 6 min cada una; `datos/reg/acumula.sh`):

| Ronda | `andar`, acierto sin maestro antes → después | `descansar` antes → después |
|---|---|---|
| 1 | 0,850 → **0,880** | 0,870 → 0,865 |
| 2 | 0,880 → 0,877 | 0,865 → 0,866 |
| 3 | 0,881 → 0,876 | 0,868 → 0,867 |

Lo ganado en la primera sesión se conserva entre rondas (con la lección de `descansar` por medio y el alumno guardado y vuelto a cargar), y ahí se queda: no se acumula. La parte del movimiento que el alumno hace solo sigue negativa en todas (−0,03 a −0,08): lo que aprende es un ajuste de postura, no la lección. Como nunca hace nada del movimiento, el maestro nunca suelta el cuerpo (α ≈ 1). 
**Con el cuerpo suelto, el premio de la lección no enseña** (`p41_guia.py … alfa=0`, 10 min; `datos/reg/ronda_libre.sh`, `ronda_control.sh`, `ronda_foco.sh`):

| Lección, cuerpo suelto | Acierto sin maestro, antes → después | Parte que hace solo |
|---|---|---|
| `descansar`, premio de la lección | 0,843 → 0,853 (+0,010) | −0,034 → −0,014 |
| `descansar`, las gotas al azar | 0,843 → 0,852 (+0,009) | −0,034 → −0,015 |
| `descansar`, sin gotas | 0,843 → 0,851 (+0,008) | −0,034 → −0,016 |
| `andar`, premio de la lección | 0,850 → 0,859 (+0,009) | −0,037 → −0,011 |
| `andar`, las gotas al azar | 0,850 → 0,858 (+0,009) | −0,037 → −0,011 |
| `descansar`, premio solo por el hombro y el codo derechos (12 min) | 0,770 → 0,777 (+0,007) | −0,066 → −0,006 |
| `comer`, premio solo por el hombro y el codo derechos (12 min) | 0,533 → 0,531 | −0,020 → +0,001 |

La subida es la misma con el premio, con las gotas al azar y sin gotas: es deriva del cerebro despierto, no aprendizaje. Hay que descontarla también de lo que «enseña» la guía (+0,022 en 8 min incluye parte de esa deriva; con las microzonas sin plasticidad, el control del apartado 16, quedaban +0,003 a +0,004).

Por qué el premio enseña en el banco operante y no en la lección: el cambio que deja el operante es real pero pequeño en postura. En 16 minutos la mano premiada sube unas 0,03 unidades de ángulo; eso duplica las veces que cruza su umbral (lo que mide el banco) y equivale a +0,015 de acierto en dos articulaciones, o a menos de +0,002 repartido entre las veinte de una lección.

**Lo que enseña el premio se acumula, se retiene y tiene techo** (`datos/reg/operante40.sh`, `consigna_rapida.sh`; genoma adoptado):

| Sesión operante | Ángulo de la mano premiada | Tiempo sobre el umbral (premiada / control) | Consigna de M1 |
|---|---|---|---|
| 40 min con premio, velocidad de consigna 0,003 (`p73_largo`) | −0,017 → +0,03 (sube sin parar hasta el minuto 37) | 4 % → 30 % / 14–18 % | 1,06 → 2,61 |
| Los 10 min siguientes, sin premio | +0,02 a +0,04 | 24–37 % / 13–21 % | 2,61 |
| 16 min, velocidad 0,01 (`p74_c0.01`) | −0,013 → +0,02 (desde el minuto 14) | 2 % → 25 % | 2,33 |
| 16 min, velocidad 0,03 (`p74_c0.03`) | −0,022 → +0,03 (desde el minuto 8; ya no sube) | 2 % → 30 % | 2,9 |

Con más velocidad aprende antes (cuatro veces con 0,03) y llega al mismo sitio: unas 0,05 unidades de ángulo por encima de donde empezó. Ese techo está medido en el apartado 22: lo ponían el tope de la consigna, la poca parte que la corteza tenía en la médula y un cuerpo que no llegaba a las posturas.

Con los controles acoplados, las velocidades altas siguen siendo específicas:

| Velocidad de consigna | Mano premiada (respuestas/min, primer → último tramo) | Mano de control | Acoplado (mismas gotas, sin relación) | Consigna: contingente / acoplado |
|---|---|---|---|---|
| 0,003 (`p68`) | 22 → 30 | 23 → 16,5 | 20 → 25 | 1,43 / 0,97 |
| **0,01 (`p74_c0.01`)** | **20 → 58** | 21,5 → 22 | 22,5 → 17,5 | 2,42 / 0,72 |
| 0,03 (`p74_c0.03`) | 24,5 → 59,5 | 23 → 23,5 | 24,5 → 17,5 | 2,43 / 0,72 |

**Se adopta 0,01** en `MEMORIA` (`genoma/aprendizaje.py`): con el diseño de la vía directa media el premio vuelve a enseñar con la fuerza que tenía con la vía pequeña.

**Primera lección que aprende del premio** (`datos/reg/ronda_libre_rapida.sh`: `descansar`, cuerpo suelto, 12 min, velocidad de consigna 0,01):

| Premio | Acierto sin maestro, antes → después | Parte que hace solo |
|---|---|---|
| De la lección, solo por el hombro y el codo derechos | 0,770 → **0,794 (+0,023)** | −0,066 → **+0,012** |
| Lo mismo, repetido (`p76_descansar_ret`) | 0,770 → 0,785 (+0,015); **0,788 tras 10 min de otra lección** | −0,066 → −0,007 |
| Gotas al azar, misma medida | 0,770 → 0,778 (+0,007) | −0,066 → −0,002 |
| De la lección, por las veinte articulaciones | 0,843 → 0,853 (+0,009) | −0,034 → −0,021 |
| Gotas al azar, veinte articulaciones | 0,843 → 0,852 (+0,009) | −0,034 → −0,017 |

Con el premio puesto en dos articulaciones, el alumno se acerca al maestro dos o tres veces más que con las gotas al azar (+0,015 y +0,023 frente a +0,007, dos repeticiones) y lo conserva diez minutos después. Repartido entre las veinte articulaciones, el mismo premio no se distingue del azar. En `andar`, con el premio en la cadera y la rodilla derechas, la diferencia es mínima (+0,003 frente a +0,001; esas articulaciones ya parten de 0,95). Es un efecto pequeño, de una lección y dos articulaciones: falta ver si se puede encadenar una parte del cuerpo tras otra.

**Estado.** El cerebro aprende del premio y lo retiene, con cambios pequeños. De la guía del maestro aprende un ajuste de postura pequeño que se conserva y satura en la primera sesión. Las lecciones, tal como están planteadas (el maestro lleva el cuerpo y el premio cuenta todas las articulaciones a la vez), no se aprenden: un entrenamiento de horas repetiría la primera ronda. Lo que sí enseña en una lección es soltar el cuerpo y premiar pocas articulaciones cada vez. La prueba de interfaz del 10 % pasa 45 comprobaciones y falla una por poco (frío: termogénesis 1,30, 36,0 °C frente a los 36,3 °C que pide).

Para repetirlo:

```
cd estudios/aprendizaje
bash datos/reg/validar.sh                      # par operante oficial, mando y guía sobre resultados/estado_adulto_0.1
bash datos/reg/ronda_v.sh                      # retención del operante (cola=12)
bash datos/reg/ronda_x.sh                      # lecciones con el aprendizaje por premio activado
bash datos/reg/ronda_y.sh ; bash datos/reg/ronda_y3.sh ; bash datos/reg/ronda_y4.sh ; bash datos/reg/ronda_y5.sh   # microzonas de tamaño real
bash datos/reg/validar2.sh                     # mando y par operante del diseño adoptado
bash datos/reg/ronda_cb.sh                     # retención a 25 min, con y sin las dos velocidades del cerebelo
bash datos/reg/acumula.sh                      # tres rondas con el entrenador real
bash datos/reg/ronda_libre.sh ; bash datos/reg/ronda_control.sh ; bash datos/reg/ronda_foco.sh   # lecciones con el cuerpo suelto y sus controles
bash datos/reg/operante40.sh ; bash datos/reg/consigna_rapida.sh   # acumulación y velocidad de la consigna
bash datos/reg/ronda_libre_rapida.sh           # lección con el premio en dos articulaciones
```

## 22. Por qué las lecciones no se aprendían: seis frenos, medidos uno a uno (16 de diciembre de 2026)

El apartado 21 dejó dos hechos: el cerebro aprende del premio y lo retiene, y aun así las lecciones del maestro no mejoran. Este apartado busca qué hay entre lo uno y lo otro. Todo a escala 0,1 en la GPU.

### 22.1 La vía directa de la corteza, pequeña

El premio puesto en dos articulaciones (hombro y codo derechos, lección `descansar`, cuerpo suelto, 20 min; `datos/reg/ronda_ab.sh`) enseña más del doble con la vía directa de la corteza a las motoneuronas pequeña (`sal` = 0,1) que con la que se había adoptado en el apartado 20 (0,3):

| Diseño | Velocidad de la consigna | Acierto de la parte premiada |
|---|---|---|
| `sal` = 0,1 | 0,03 | **+0,051** (llega a su meseta en el minuto 7) |
| `sal` = 0,1 | 0,01 | **+0,056** (llega en el minuto 18) |
| `sal` = 0,1, gotas al azar | 0,03 | +0,005 |
| `sal` = 0,3 | 0,03 | +0,022 |

Se vuelve a `sal` = 0,1. Con él, el par operante sale más limpio que nunca (`datos/reg/validar3.sh`): con la gota ligada a la mano, de 25 a 57–62 respuestas por minuto; con las mismas gotas sin relación con la mano, de 25 a 9. La velocidad de la consigna se queda en 0,01: con 0,03 el control acoplado sube al final (de 16 a 34).

### 22.2 Premiar una parte del cuerpo cada vez, por bloques

El entrenador tiene un método nuevo, «partes» (`python -m entrenamiento entrenar --metodo partes`, el que usa si no se dice otro): el premio mira en cada episodio una sola parte del cuerpo (un brazo, una mano, una pierna, un pie, el tronco, la cabeza, la boca) y la nota se sigue midiendo con todas. Cambiando de parte en cada episodio no enseña nada (+0,004 frente a 0,000 con gotas al azar, `partes1.sh`). Manteniendo la misma parte varios episodios seguidos (`--bloque 8`) cada parte mejora durante su bloque, y **lo pierde mientras se premia otra** (`partes2.sh`): el brazo sube de 0,534 a 0,559 en su bloque y vuelve a 0,534 dos bloques después.

### 22.3 La gota premiaba la reacción a la gota

En todos los alumnos entrenados la corteza de la cara acababa con la consigna entre 1,5 y 2,7 veces la de partida sin que nadie la premiara. Como la consigna se reparte (lo que sube una neurona lo bajan las demás de su población), se lo quitaba a brazos y piernas. La causa está en el instante de la gota (`p82_gota.py`, 130 gotas): en las cuatro décimas de segundo siguientes la corteza de la cara dispara un 10–14 % más (la gota en la lengua) y la compuerta que debe cerrar la marca cuando llega la dopamina tardaba en cerrarse, porque la dopamina necesita unas décimas para salirse de su banda. En ese hueco la regla apuntaba la reacción a la gota como si fuera lo que la ganó.

| Tiempo desde la gota | Corteza de la cara | Compuerta cerrada, antes | Compuerta cerrada, ahora |
|---|---|---|---|
| +0,1 s | ×1,12 | 18 % de las gotas | 83 % |
| +0,2 s | ×1,14 | 32 % | 83 % |
| +0,3 s | ×1,10 | 45 % | 80 % |

**Arreglo** (`sube_da` = 0,15 en `MEMORIA`, `cerebro/neuroquimica.py`): la compuerta se cierra también mientras la dopamina sube, sin esperar a que se salga de la banda. Con él la cara se queda en 1,0–1,7 y el brazo conserva lo aprendido durante el bloque de la mano (0,571 → 0,579; sin el arreglo 0,576 → 0,564) (`partes3.sh`). Con un umbral más alto (0,25) aprende menos.

### 22.4 El techo: el tope de la consigna y la parte de la corteza en la médula

Se pone a mano la consigna de los flexores del brazo derecho en la corteza y se mide toda la cadena en la lección `comer` (`p81_tope.py`):

| Consigna de los flexores | Salida de M1 | Premotoras | Motoneuronas | Fuerza | Codo (el maestro pide +0,7) |
|---|---|---|---|---|---|
| sin tocar | 4,0 Hz | 1,8 Hz | 3,9 Hz | 0,02 | −0,58 |
| 4 (el tope que había) | 15 Hz | 4,3 Hz | 6,9 Hz | 0,10 | −0,42 |
| 10 (con el tope en 12) | 30 Hz | 6,6 Hz | 9,2 Hz | 0,20 | −0,26 |

Aunque el premio llevara la corteza al tope, el codo recorría una octava parte de lo que pide el maestro. Dos cambios:

- **El tope de la consigna pasa de 4 a 12** (`CONS_MAX` en `cerebro/nucleo.py`). Con 4 la salida de M1 no pasaba de 15 Hz; con 12 llega a 30 Hz, lo que dispara una neurona corticoespinal al mover.
- **El doble de sinapsis corticoespinales** por premotora y de cada premotora sobre su músculo (`cstk` = 24, `pmk` = 20 en `GUIA_ADOPTADA`). La homeostasis del desarrollo deja cada neurona de la médula en su tasa de reposo, así que el mando de la corteza es la parte que le toca de esa excitación. Con el doble, la misma orden mueve las motoneuronas un quinto más (de 6,9 a 8,3 Hz con la consigna en 4; 11,7 Hz con 12) y el mando medido sube de +0,29 / +0,43 a +0,30 / +0,49 Hz por Hz. Con el triple (`ronda_r.sh`) las motoneuronas se quedan por debajo de su reposo (2,1 Hz) y mandan menos.

Un ensayo que no sirvió: bajar el ruido propio de las premotoras para que la corteza pesara más en ellas no cambió el mando (0,27 / 0,38), y se retiró.

### 22.5 El cuerpo no llegaba a las posturas del maestro

Con el maestro llevando el cuerpo se apunta cuánto pide a cada articulación desde su postura de reposo (`p86_alcance.py`). El esqueleto queda en reposo + G·par / (1 + rigidez), con G = 2,5, y la rigidez contaba toda la fuerza (flexor + extensor): un músculo solo, con toda su fuerza, movía como mucho 1,25, y con la fuerza que le queda tras un rato (0,7), 1,03.

| Lección | Lo que más pide | Fuerza necesaria (de 0 a 1) |
|---|---|---|
| `comer`, `ir_a_comida`, `buscar` | codo: 1,56 desde el brazo colgando | **1,67: imposible** |
| `ir_a_comida`, `buscar` | hombro: 1,03 | 0,70 |
| `andar` y las demás de pie | tobillo: 0,93 | 0,59 |
| `volver_a_casa`, `descansar`, `dormir` | tobillo 1,00, rodilla 0,93 (al sentarse) | 0,67 y 0,60 |

Ninguna fuerza llevaba la mano a la boca, cosa que un recién nacido hace. Dos cambios en `cerebro/interfaz/cuerpo.py`:

- **La rigidez es la de la cocontracción**, la fuerza que los dos músculos hacen a la vez uno contra otro, como ya decía la descripción del esqueleto. Un músculo solo mueve, no endurece.
- **G pasa de 2,5 a 5.** Con un tercio de la fuerza de un músculo la mano llega a la boca.

La prueba de la interfaz a escala 0,1 con el genoma y el cuerpo nuevos da 46 comprobaciones bien de 46 (con G = 2,5 fallaba la retirada del brazo, 45 de 46). El núcleo y el genoma anterior no cambian: con el cuerpo de antes su huella es la de siempre (`253bc72f…`). Con el cuerpo nuevo la huella de referencia de `p12_identico.py` pasa a ser `c1a95f3aca41d2b3d86a210ab934acf3ecba9c24`. **Ana y Beto llevan este mismo cuerpo: con la misma fuerza se moverán el doble.**

### 22.6 La consigna se reparte dentro de cada parte del cuerpo

Aun con la compuerta arreglada, lo que ganaba una parte lo perdía en parte al premiar otra: la consigna se repartía entre toda la capa de salida de M1, de modo que lo que subía el cuello lo bajaban el brazo y la pierna. Ahora se puede repartir dentro de cada zona del mapa del cuerpo (`consigna_zona_ancho` = 0,035 y `consigna_zona_n` = 10 en `activar_memoria`): cada segmento, con su flexor y su extensor, es una zona, y la cara otra. **Está escrito y probado una vez; todavía no está puesto por omisión en `MEMORIA`.**

La prueba (`partes5.sh`: `comer`, bloques de 8 episodios de brazo, mano y cabeza, 24 min, velocidad 0,03, cuerpo y genoma nuevos). Acierto del brazo derecho en la misma situación de evaluación:

| | Al empezar | Tras el bloque del brazo | Tras el de la mano | Al acabar |
|---|---|---|---|---|
| Reparto por zonas | 0,705 | **0,754** | 0,646 | 0,605 |
| Reparto en toda la población | 0,705 | 0,642 | 0,598 | 0,605 |
| Zonas, gotas al azar | 0,705 | 0,599 | 0,548 | 0,587 |

Durante su bloque el brazo sube episodio a episodio con el reparto por zonas (0,64 → 0,80) y baja con las gotas al azar (0,68 → 0,58). Pero al acabar las tres ramas están igual, y por debajo de la salida: el acierto de la lección pasa de 0,776 a 0,756–0,759. **Esta prueba no demuestra que la lección se aprenda**, y el apartado siguiente explica por qué tampoco demuestra lo contrario.

### 22.7 La nota no se podía comparar de una evaluación a otra

Con el cuerpo de antes, dos evaluaciones seguidas daban el mismo acierto hasta la cuarta cifra (0,7280 y 0,7282). Con el cuerpo nuevo el alumno se mueve el doble: suelta la comida a destiempo (la tiene en la mano entre 15 y 26 s según la vez), el maestro va entonces a por ella y pide cosas distintas. La misma evaluación, sin que el cerebro cambie, da el brazo entre 0,65 y 0,71. Un alumno entrenado con gotas al azar y uno sin entrenar tienen el brazo igual en la cadena (codo −0,52 y −0,49, `p81_tope.py alumno=...`): la «bajada» de la tabla anterior es en buena parte del maestro, no del cerebro.

El entrenador tiene por eso una evaluación en la que el maestro lleva el cuerpo (`--alfa-evaluacion 1`): la lección es siempre la misma y se mide lo que el cerebro manda a sus músculos. Con ella dos situaciones distintas dan 0,830 y 0,841, y la misma situación repetida cambia ±0,01 en una parte del cuerpo. También se puede entrenar con el maestro llevando el cuerpo y el premio por partes (`--alfa-partes 1`).

Con esa medida (`partes6.sh`, mismas condiciones que 22.6, reparto por zonas; media de dos situaciones; al empezar 0,8355 de acierto, 0,847 en el brazo y 0,859 en la mano):

| Entrenamiento | Acierto tras el bloque del brazo | Acierto tras el de la mano | Brazo | Mano |
|---|---|---|---|---|
| Cuerpo suelto, premio por la parte | 0,849 (+0,014) | **0,854 (+0,019)** | 0,855 (+0,008) | **0,894 (+0,035)** |
| Cuerpo suelto, gotas al azar | 0,840 (+0,005) | 0,840 (+0,004) | 0,833 (−0,014) | 0,876 (+0,017) |
| Maestro lleva el cuerpo, premio por la parte | 0,840 (+0,004) | 0,852 (+0,016) | 0,859 (+0,012) | 0,883 (+0,024) |
| Maestro lleva el cuerpo, gotas al azar | 0,846 (+0,011) | 0,851 (+0,015) | 0,848 (+0,001) | 0,886 (+0,027) |

Las dos últimas columnas son tras el bloque de la mano. Con el cuerpo suelto el premio por partes va por delante de las gotas al azar en los dos bloques (+0,014 y +0,019 frente a +0,005 y +0,004), la mano sube el doble en su bloque y el brazo no pierde lo suyo mientras se premia la mano. Con el maestro llevando el cuerpo, el premio no se distingue del azar. Las diferencias son pequeñas, de una a dos veces el ruido de la medida (±0,01), y es una sola prueba sin repetir: **es un indicio, no una demostración**. La prueba se paró tras el segundo bloque de tres (16 de los 24 minutos) a petición del usuario; los alumnos quedaron guardados en `entrenamiento/alumnos/Prueba_p89_*`.

### 22.8 Estado al cierre del 16 de diciembre y siguientes pasos

**Lo que está demostrado.**

- El cerebro aprende del premio y lo conserva: par operante limpio (25 → 57–62 respuestas por minuto; el control acoplado baja a 9), acumulación durante 40 min y retención de 10 min (apartado 21 y 22.1).
- El premio puesto en una parte del cuerpo enseña en una lección tranquila (`descansar`, brazo derecho, 20 min: +0,05 frente a +0,005 con gotas al azar), con el cuerpo y el reparto de antes.
- Las seis causas de este apartado están medidas, y cinco tienen su arreglo en el código.

**Lo que no está demostrado.**

- Que una lección entera mejore y se conserve con el entrenador «partes». La única prueba con medida fiable (22.7) da un indicio a favor con el cuerpo suelto (+0,019 frente a +0,004 en 16 min), sin repetir y sin prueba de retención.
- Que el diseño nuevo (más sinapsis corticoespinales, tope 12, compuerta, cuerpo) conserve el par operante. La validación (`validar4.sh`) se paró a medias al descubrir lo del cuerpo; solo quedó el mando: +0,30 / +0,49 Hz por Hz.

**Un límite de fondo que este apartado no resuelve.** La consigna que aprende del premio es un ajuste fijo de cada neurona: sube o baja su actividad en cualquier situación. Sirve para una postura (el brazo más flexionado siempre), no para hacer una cosa en `comer` y otra en `descansar`. Lecciones con posturas distintas compiten por el mismo ajuste. Aprender según el contexto pide que el premio cambie las sinapsis que llegan a la corteza motora desde lo que el cerebro percibe, y esa regla existe en el genoma pero enseña muy poco (apartado 15, causas 1 y 3). Sigue abierto.

**Estado del código** (nada confirmado en git):

| Cambio | Dónde | Estado |
|---|---|---|
| `sal` = 0,1; `cstk` = 24; `pmk` = 20 | `GUIA_ADOPTADA`, `cerebro/genoma/aprendizaje.py` | puesto; plantilla regenerada **solo a escala 0,1** |
| `consigna` = 0,01; `sube_da` = 0,15 | `MEMORIA`, mismo archivo | puesto |
| `CONS_MAX` = 12 | `cerebro/nucleo.py` (lo lee también `gpu.py`) | puesto; sin probar en un entrenamiento largo |
| Reparto de la consigna por zonas | `cerebro/simulador.py` | escrito; apagado por omisión |
| Rigidez de cocontracción y G = 5 | `cerebro/interfaz/cuerpo.py` | puesto; **cambia también el cuerpo de Ana y Beto** |
| Método «partes», `--bloque`, `--alfa-partes`, `--alfa-evaluacion` | `entrenamiento/` | puesto |

Las plantillas de las escalas 0,01 a 0,05 y 0,25 a 1 son del diseño anterior y **no cargan** con el código actual hasta regenerarlas.

**Los entrenamientos están parados desde la noche del 16 de diciembre, a petición del usuario.** Esa misma noche el usuario pidió investigar por qué no aprende una acción integral: apartado 23, que cambia el orden de los pasos siguientes.

**Siguientes pasos, por orden, cuando se reanude.**

1. Leer la consigna de cada mapa de M1 en los cuatro alumnos de `partes6.sh` (`entrenamiento/alumnos/Prueba_p89_*`): si el premio escribe en los músculos que tocan y el efecto es pequeño, falta ganancia; si escribe al azar, falta puntería.
2. Repetir la prueba limpia del 22.1 (`descansar`, premio en el brazo derecho, 20 min, frente a gotas al azar) con el diseño y el cuerpo nuevos, con y sin el reparto por zonas. Es la única prueba de lección que ha dado un resultado claro.
3. Hacer fiable la evaluación del cuerpo suelto: seis episodios por evaluación en vez de uno o dos.
4. Decidir si G = 5 se queda. A favor: las posturas del maestro son alcanzables y la prueba de la interfaz pasa entera. En contra: la medida se vuelve ruidosa y cambia el cuerpo de Ana y Beto. La rigidez de cocontracción se queda en cualquier caso.
5. Validar el diseño que quede: par operante (`validar4.sh`), `prueba_rapida` en CPU y GPU, `prueba_interfaz 0.1`, huella del genoma anterior, y regenerar las plantillas de todas las escalas y `python -m cerebro.documentar`.
6. Con eso, la prueba corta del entrenador que decide: dos rondas de dos lecciones, premio frente a azar, con evaluación fiable. Tiene que subir de una ronda a otra y conservarse al entrenar la otra lección.
7. Solo si el paso 6 sale bien: el entrenamiento largo de Claudio, con un informe corto cada hora, y después soltarlo en el servidor con Ana y Beto.
8. Si el paso 6 no sale: atacar el límite de fondo (aprender según el contexto) antes de entrenar nada largo.

Para repetir lo de este apartado:

```
cd estudios/aprendizaje
bash datos/reg/ronda_ab.sh ; bash datos/reg/validar3.sh       # 22.1: vía directa pequeña y su par operante
bash datos/reg/partes1.sh ; bash datos/reg/partes2.sh         # 22.2: rotar la parte en cada episodio y por bloques
python p82_gota.py minutos=5 ; bash datos/reg/partes3.sh      # 22.3: la gota y la compuerta
python p81_tope.py cons=4 solo=1 ; bash datos/reg/ronda_r.sh  # 22.4: la cadena con la consigna a mano; más sinapsis corticoespinales
ESCALA=0.01 DISPOSITIVO=cpu python p86_alcance.py             # 22.5: lo que pide el maestro y lo que alcanza el cuerpo
bash datos/reg/partes5.sh ; bash datos/reg/partes6.sh         # 22.6 y 22.7: reparto por zonas y evaluación con el maestro
```


## 23. Por qué no aprende una acción integral: andar, de punta a punta (16 de diciembre de 2026)

> **Nota del 23 de diciembre de 2026.** Los metros por minuto de P91, P92, P95 y P96 suman los pasos en cualquier dirección: también cuentan mecerse sin salir del sitio y dar vueltas. No distinguen andar de temblar (25.1).

El apartado 22 dejó un límite de fondo sin medir: el premio enseña un ajuste fijo, no una acción. Aquí se estudia una acción integral en la simulación del cuerpo (`entrenamiento/mundo.py`, con las mismas reglas de marcha que el mod de Minecraft). Se eligió **andar**: pide cadera, rodilla y tobillo de las dos piernas, cada uno en su momento, y se mide en metros. Gatear no existe en el mod ni en el mundo simulado.

**Resultado.** Andar falla por tres causas encadenadas. Arreglar solo la primera no lo resuelve (comprobado en 23.4).

| Causa | Medida |
|---|---|
| 1. Nada marca el paso: lo que enseña el premio es una orden fija, y no hay un ritmo innato | orden fija: 2 m/min; con un ritmo de dos tiempos: 83 m/min |
| 2. La corteza no sabe en qué momento del paso está el cuerpo | husos 0,51–0,65; corteza sensitiva 0,00–0,02; corteza motora 0,00 |
| 3. El premio no puede distinguir qué hizo bien la corteza | M1 explica el 0 % del avance; las motoneuronas, el 29 % |

La vía de bajada queda descartada como causa: con el ritmo puesto a mano en M1, el cuerpo anda a 31–39 m/min.

Todo está medido a escala 0,1, con un solo cerebro y sin repetir con otra semilla. «Avance» es lo que recorre el cuerpo hacia donde mira: en las pruebas sin cerebro el cuerpo gira mucho mientras anda (miles de grados por minuto), así que no es distancia en línea recta.

### 23.1 Qué clase de orden hace andar a este cuerpo

Sin cerebro: de las motoneuronas a los músculos, el esqueleto y el mundo, con ruido. Se busca la mejor orden de cada clase (`p90_marcha_cuerpo.py`).

| Orden | Mejor avance (m/min) | Mediana al azar |
|---|---|---|
| Fija por músculo (lo que enseña la consigna) | 2,0 | +0,8 |
| Ritmo con las dos piernas a la vez | 8,5 | −0,2 |
| Ritmo con las piernas alternas, fuerza ajustable por músculo | 83 | +0,4 |
| Libre según el momento del paso | 154 | +1,5 |

El maestro anda a unos 45 m/min. Con el ritmo alterno, la búsqueda llega a 54 m/min tras unas 160 pruebas de 12 s (una media hora de vida del cuerpo): la tarea se aprende deprisa **si** cada prueba informa de lo que se hizo.

En el genoma no hay nada que produzca ese ritmo: ninguna vía une las premotoras de una pierna con las de la otra y ninguna población de la médula oscila. Un recién nacido sí lo trae: al sostenerlo da pasos automáticos, con una salida alterna de la médula (Ivanenko, Dominici y cols. 2013), y sus patrones se conservan y se recombinan al crecer. En los mamíferos, la alternancia entre lados depende de las neuronas comisurales V0 (Kiehn 2016). La base de conocimiento del proyecto no lo recoge.

### 23.2 La bajada funciona

Con el cerebro entero y el ritmo puesto a mano como corriente (`p91_marcha_cerebro.py`):

| Dónde se pone el ritmo | Avance (m/min) |
|---|---|
| En ningún sitio | +1 |
| Salida de M1, corriente 10 / 20 / 40 | 13 / 31 / 39 |
| Premotoras de la médula, corriente 5 / 10 / 20 | 26 / 28 / 10 |

La cadena M1 → médula → músculo → cuerpo transmite un ritmo de 1 Hz. Falta quien lo produzca.

### 23.3 El cuerpo avisa de que se movió, pero la corteza no se entera

Cada 50 ms la interfaz devuelve al cerebro el ángulo y la velocidad reales de cada articulación (husos), la fuerza (tendones) y el tacto. Se midió cuánto del momento del paso se puede leer en cada población (1 = exacto, 0 = nada; `p92_momento.py`):

| Población | Llevado por el maestro | Andando solo |
|---|---|---|
| Husos | 0,65 | 0,51 |
| Purkinje de las microzonas | 0,34 | 0,37 |
| Premotoras de la médula | 0,36 | 0,55 |
| Tálamo VPL | 0,08 | 0,19 |
| S1, capa 4 | 0,00 | 0,02 |
| M1, premotora, VL, putamen | 0,00 | 0,00 |

Para ver dónde se pierde se puso a mano la señal de los husos (`p93_relevos.py`) y se reforzaron los relevos uno a uno (×5 husos → bulbo, ×3 cada uno de los demás):

| | Tal cual | Relevos reforzados | Reforzados y sin señales opuestas |
|---|---|---|---|
| Grácil y cuneiforme | 0,24 | 0,39 | 0,45 |
| VPL | 0,04 | 0,33 | 0,44 |
| S1, capa 4 | 0,00 | 0,21 | 0,37 |
| M1, capa 2/3 | 0,00 | 0,00 | 0,00 |

Tres pérdidas sumadas:

- **Relevos débiles.** El tacto y la actividad de fondo tapan la señal de los músculos.
- **Se mezclan los músculos opuestos.** El huso del flexor y el del extensor son vecinos en el bulbo y llevan señales contrarias, que al juntarse se anulan. Explica una parte, no todo: al quitar la oposición sin reforzar los relevos, S1 sigue en 0,02.
- **De S1 a M1 la conexión es demasiado difusa** (dispersión 0,2, cuando cada músculo ocupa 0,035 del mapa). Además, el tálamo no llega a la capa 4 de M1 en el genoma.

La base de conocimiento ya dice que S1 tiene un área para los músculos (3a) separada de la del tacto (3b). El genoma las junta desde el bulbo.

### 23.4 Con un ritmo innato, el premio sigue sin enseñar a andar

Para probar la causa 1 se puso en la médula un ritmo provisional: una corriente alterna, floja e igual para los seis músculos de cada pierna. Con él, un ajuste fijo de la corteza sí sirve de algo (`p94_palanca.py`, homeostasis parada): de 13–19 m/min a 19–23. Sin ritmo, ningún ajuste pasa de 2.

Después, 16 minutos con una gota cada vez que el último segundo avanzaba más que de costumbre, frente a las mismas gotas a destiempo (`p95_andar_premio.py`; m/min):

| Sesión | Antes | Últimos 4 min con premio | Después, sin premio |
|---|---|---|---|
| Sin ritmo, premio al avanzar | 1,0 | 1,2 | 1,0 |
| Ritmo 4, premio al avanzar | 2,9 | 2,1 | 0,6 |
| Ritmo 4, gotas a destiempo | 2,9 | 3,7 | 3,6 |
| Ritmo 5, premio al avanzar | 7,7 | 6,2 | 5,8 |
| Ritmo 5, gotas a destiempo | 7,7 | 5,5 | 7,3 |

El premio no supera a su control en ninguna. **El ritmo innato hace falta, pero no basta.**

La razón está en `p96_credito.py`: en ventanas de 1 s, sin aprender, se intenta predecir el avance desde lo que dispara cada nivel.

| Nivel | Parte del avance que explica |
|---|---|
| Salida de M1 | 0 % |
| Premotoras | 0 % |
| Motoneuronas | 29 % |

De una zancada a otra el avance varía ±15 m/min, y la corteza varía ±0,8 Hz por grupo. Estimado a partir de p94, ese cambio de la corteza mueve el avance alrededor de 1 m/min o menos. Cada gota premia sobre todo el ruido de la médula, y la consigna acaba escribiendo ruido (±10–30 %, en sentidos distintos en cada sesión). Una exploración mayor de la corteza (±4,7 Hz, mantenida 4 s) tampoco se nota con 5 minutos de datos; con tan pocos bloques, un efecto pequeño pasaría inadvertido.

Parte del ruido puede ser de la escala: al 10 % hay 6 neuronas de M1, 5 premotoras y 4 motoneuronas por músculo. No se ha medido a una escala mayor.

Esto explica también lo anterior: el premio enseñaba a subir una mano (un músculo, un efecto directo) y no una lección entera.

### 23.5 Propuesta, por orden

1. **Que el premio informe** (causa 3). Bajar el ruido de la médula con más neuronas por músculo (mínimos por grupo, como `zmin`, o escala 0,25) y hacer que la corteza explore despacio, con empujones que duren varias zancadas, premiando la media de esas zancadas. Criterio para seguir: que M1 explique al menos un 10 % del avance en `p96_credito.py`. Es lo primero porque sin esto ningún otro arreglo se puede aprender, y la prueba dura minutos.
2. **Ritmo innato de pasos en la médula** (causa 1), como circuito y no como corriente: dos medios centros por pierna con neuronas de ráfaga, como las del ritmo respiratorio que ya tiene el genoma, y alternancia entre lados por neuronas comisurales. Flojo, al nivel de un recién nacido. Añadirlo antes a la base de conocimiento con sus fuentes.
3. **Una vía propia para el sentido de los músculos** (causa 2): husos → bulbo → tálamo → área 3a → M1, separada del tacto, con flexores y extensores sin mezclar. Criterio: que en M1 se lea el momento del paso por encima de 0,2 en `p92_momento.py`. Es la que permite acciones que dependen de la situación, no solo andar.
4. Con 1 y 2, repetir `p95_andar_premio.py` frente a su control y con dos semillas. Solo si gana al control y se conserva, volver a las lecciones. Hasta entonces, ningún entrenamiento largo.

Nada de esto está adoptado: el genoma y el cuerpo no han cambiado en este apartado.

Fuentes: [Ivanenko, Dominici y cols. 2013](https://infoscience.epfl.ch/record/185357/files/Ivanenko%20et%20al%202013.pdf); [Kiehn 2016](https://www.nature.com/articles/nrn.2016.9) ([texto](https://pmc.ncbi.nlm.nih.gov/articles/PMC4844028)). Consultadas por el resumen del buscador, sin leer el artículo entero.

Para repetirlo (`ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo`, desde `estudios/aprendizaje`):

```
python p90_marcha_cuerpo.py vueltas=24        # 23.1, sin cerebro
python p91_marcha_cerebro.py                  # 23.2 (necesita datos/p90_ritmo.npy)
python p92_momento.py ; python p93_relevos.py ; python p93_relevos.py seg=60 conds=natural,natural:5:3:3:3,juntos:5:3:3:3   # 23.3
python p94_palanca.py                         # 23.4
python p95_andar_premio.py r5_con contingente ritmo=5 minutos=16 ; python p95_andar_premio.py r5_aco acoplado gotas=r5_con ritmo=5 minutos=16
python p96_credito.py minutos=5
```

## 24. Enseñar a andar: qué funciona y qué falta (17 de diciembre de 2026, provisional)

> **Nota del 23 de diciembre de 2026.** Los metros por minuto de P99 y P102 suman los pasos en cualquier dirección: también cuentan mecerse sin salir del sitio y dar vueltas. No distinguen andar de temblar (25.1).

Todo está como opción de ensayo, apagado por defecto: el genoma adoptado y las plantillas no han cambiado.

**24.1 Circuitos nuevos** (opciones de `CEREBRO_GUIA`: `mmin=16,etmin=480,paso=0.08,pses=4,pimp=0.2,mus=0.6,mtasa=35,mop=0.4,msin=0.15`; cerebro de ensayo `w1`).
- Generador innato de pasos: 1,4 Hz, flexor y extensor alternos, una pierna a contrapié de la otra. Solo, anda 5-11 m/min. Sigue oscilando, con poca fuerza, tumbado y dormido.
- Vía propia del sentido muscular: el momento del paso se lee en la salida de M1 con 0,27-0,28 (antes 0; criterio 0,2). Lo decisivo fue el freno entre músculos contrarios en el relevo (suposición del modelo) y un disparo más alto del tálamo; bajar el ruido no cambió nada.

**24.2 Premiar solo el tono de cada músculo no enseña**, ni con exploración lenta: con premio 9,7 -> 7,7 y con las mismas gotas a destiempo 9,7 -> 7,2 m/min.

**24.3 Sí enseña ajustar cómo responde M1 a cada músculo.** Banco sin cerebro (p101): 136 m/min frente a 26 con solo el tono y 3 al azar. Cerebro entero con premio perfecto puesto desde fuera (p102), de 7,4 m/min:

| | premio: aprendido, sin explorar | gotas al azar |
|---|---|---|
| semilla 0 | 15,2 | 2,2 |
| semilla 1 | 11,5 | 3,6 |

Hacen falta el mapa y el tono juntos. También aprende con el resto de la plasticidad encendida (11-17 m/min en los últimos minutos; una semilla, sin control).

**24.4 Con la gota y la dopamina de verdad todavía no aprende** (4-9 m/min). Causa medida (p104): tras cada gota la dopamina baja de su referencia y borra parte de lo escrito; parecido con lo ideal 0,72-0,75. Contando solo las subidas, con saturación, 0,91-0,93 sobre el mismo registro. Corregido en `Cerebro._mensaje`; **sin probar aún en una sesión**.

**24.5 Con la dopamina corregida (`_mensaje`, solo las subidas): no concluyente.** 24 min de premio, 3 sin premio y 3 con lo aprendido borrado (`datos/reg/mapa6.sh`), en m/min:

| | antes | últimos 4 min con premio | después, sin premio | borrado |
|---|---|---|---|---|
| premio por andar, semilla 1 | 8,7 | 7,6 | 9,2 | 5,4 |
| mismas gotas a destiempo, semilla 1 | 8,7 | 7,4 | 9,4 | 5,7 |
| premio por andar, semilla 2 | 8,0 | 8,3 | 11,7 | 3,9 |
| mismas gotas a destiempo, semilla 2 | 8,0 | 3,5 | 4,6 | 6,0 |

La semilla 2 gana a su control y lo conserva; la 1 no se distingue del suyo. No basta para adoptarlo.

**24.6 La mano, en el cerebro de ensayo `w1`** (`datos/reg/mano1.sh` a `mano3.sh`; mano premiada menos mano de control):
- Regla nueva sin la consigna (`consigna=0,explora=3,explora_mapa=0.7`): no enseña a la mano. Premiado, +0,12 a +0,05; a destiempo, acaba en +0,16.
- Las dos reglas juntas (`consigna=0.01,explora=3,explora_mapa=0.7`): la mejor hasta ahora, 0,93 frente a 0,50 en el minuto 18. **Su control a destiempo no se llegó a correr**, así que aún no prueba nada.
- La regla adoptada sola: casi sin cambio en los 11 primeros minutos (0,055 frente a 0,009). Parada a medias.

**24.7 Parado el 17 de diciembre a petición del usuario.** Nada de este apartado está adoptado. Para seguir: terminar `mano2.sh` con su control y después andar con las dos reglas juntas (`datos/reg/mapa7.sh`, dos semillas y sus controles). Si ganan y se retiene, adoptar, validar y regenerar.

**24.8 Ana y Beto, regenerados con el genoma adoptado** (el de los apartados 20 a 22, sin nada del 24): escala 0,1, semillas 2 y 3, en la GPU. Sigue pendiente de antes el par operante del diseño final (`validar4.sh`, apartado 22): la última prueba completa con su control es `validar3.sh`, anterior a los últimos ajustes.

## 25. Aprender haciendo lo que hace el maestro: andar, comer y mover cosas (23 de diciembre de 2026)

El encargo era que el cerebro aprenda de verdad tareas como andar, comer o coger cosas y moverlas, que lo conserve, y que quede registrado cómo cambian los pesos. Hasta ahora ninguna lección con guía se notaba al soltar el cuerpo (apartados 15, 16 y 21).

**Lo que hay ahora.** Con una receta nueva del genoma y del cerebelo, en minutos de práctica y a escala 0,1, un cerebro que no sabía hacerlo **anda solo** y **se lleva la comida a la boca solo**. Los controles, con el mismo entrenamiento y sin que cambien las sinapsis del cerebelo, no lo hacen. Lo aprendido sigue ahí después de otra actividad y después de guardar y volver a cargar el cerebro. **Coger cosas y dejarlas en otro sitio no está resuelto**: mueve como mucho 8 o 10 por minuto, de las 70 del maestro, y no lo sostiene (25.5). La receta todavía no es la del genoma adoptado: es la opción de ensayo `gy1` (25.9).

![Lo que hace solo cada cerebro según practica, y cómo cambian sus pesos](figuras/progreso_23_diciembre.png)

*Figura: `estudios/aprendizaje/p126_progreso.py`, con los datos de los ensayos ap13 y ap15 a ap23.*

Todo se examina igual: cuerpo suelto (α = 0), sin premio, con el aprendizaje parado y siempre en las mismas situaciones.

### 25.1 Los metros engañaban

La cifra que juzgaba la marcha (`andado`, `metros_por_minuto`) sumaba los metros **en cualquier dirección**. Unas piernas que tiemblan mecen el cuerpo adelante y atrás y suman 40 metros por minuto sin salir del sitio, y dar vueltas también puntúa. El premio por andar (P95) y los exámenes de la marcha de los apartados 23 y 24 usaban esa cifra. Ahora se cuentan los metros **hacia delante** (`adelante_por_minuto`) y hacia la meta, y además se compara la zancada con la del maestro: la amplitud, si va a tiempo y qué parte del movimiento no se parece a la suya («resto», 0 es lo ideal).

Conviene leer con esa reserva los resultados de P91, P92, P95, P96, P99 y P102 (apartados 23.4 y 24.1 a 24.5): sus m/min no distinguen andar de mecerse. `p90.metros` sí lleva signo.

### 25.2 Qué fallaba en el cerebelo

El maestro lleva el cuerpo, los músculos notan cuánto se les resiste, y ese error llega por la fibra trepadora a la microzona de cada músculo, que debería aprender a mandar lo que toca en cada momento (apartado 16). Se siguió el error eslabón a eslabón, con bancos sin cerebro (P112) y midiendo dentro del cerebro (P111 y P113 a P125).

| Causa | Cómo se vio | Arreglo (opción) |
|---|---|---|
| La regla solo sabía quitar. Sin error, los pesos volvían solos a su sitio y se perdía lo aprendido | Banco, metros por minuto hacia delante tras 3 min (semillas 1 y 2): la regla de antes, 12,0 y 11,0; la nueva, 34,1 y 28,5 | Cada microzona aprende también del error del músculo contrario, con signo opuesto (`signo`) |
| El cerebelo no sabía en qué momento del paso estaba | Banco, sin la copia del generador de pasos: 0,7 y 0,9 | Copia del generador de la médula hacia el cerebelo, con distintos retardos (`pcop`, `ubc`; Arshavsky y cols. 1978) |
| Las neuronas de cada microzona disparaban todas a la vez | Correlación entre neuronas del núcleo, 0,61; del núcleo rojo, cerca de 1. Una orden así es todo o nada | Más husos y neuronas por músculo, interneuronas en la capa molecular y núcleos de disparo gradual (`husos`, `zmin`, `mli`, `nfs`): 0,24 y 0,30 |
| La orden se perdía en la médula | La homeostasis de las premotoras y las motoneuronas dejaba sus entradas en 0,12 y 0,27: la orden entera de una microzona movía el músculo 1 o 2 Hz | Que ajusten su umbral en vez de sus sinapsis (`pint`, `mint`; Wilhelm, Rich y Wenner 2009) y entradas más lentas (`pnm`, `mnm`) |
| El reflejo del tendón tapaba el error | Al corregir la médula por su cuenta, el cerebelo no veía nada que corregir | Sin ese reflejo en la receta (`ib=0`) |
| La boca y el giro de la cabeza no podían aprender | No tenían ni microzona ni señal de error | Una microzona para cada uno (`cabz`) y la carga de esos músculos en los sentidos |
| Todo el cuerpo compartía las mismas fibras | Lo que hacía una parte del cuerpo movía las órdenes de las demás | Un mapa por parte del cuerpo y el tacto de la mano (`sep`, `tacmin`) |
| El brazo no tenía fuerza para llegar a la boca | La microzona del codo estaba al máximo y la motoneurona no pasaba de 8 Hz | Premotoras propias para el cuello y el brazo, que sostienen la orden (`prb`): 2,3 veces la fuerza y la mitad de temblor (P119). Puestas también en las piernas les estropeaban el paso |

El marcapasos innato de la marcha se dejó casi en silencio (`paso=0.0005`): con el del apartado 24 el cerebro ya andaba al nacer, y no quedaba claro qué había aprendido.

### 25.3 Andar

Lección nueva, `pasos`: pasos seguidos hacia delante, con el maestro al compás del generador del alumno. Metros por minuto hacia delante; el maestro va a 32.

| Cerebro | Antes | 1 min | 2 min | Tras 5 min haciendo otra cosa | Guardado y cargado |
|---|---|---|---|---|---|
| receta gs3, semilla 1 | −9,9 | 22,9 | 21,7 | 34,9 | 32,1 |
| su control | −9,9 | −8,9 | −8,9 | −6,6 | |
| receta gs3, semilla 2 | 3,9 | 12,5 | 14,8 | 5,7 | 10,0 |
| su control | 3,9 | 2,7 | 2,7 | 2,7 | |

**El paso cambiaba de un minuto a otro.** Con más práctica la velocidad subía y bajaba (por ejemplo, 47,5 → 3,1 → 20,8 → −1,1). Los pesos no se asientan: cada error los mueve y el examen depende del último. Al examinar el mismo cerebro con la **media de sus pesos en los dos últimos minutos**, el paso salía firme en casi todas las medidas:

| Receta gh3, α = 1, m/min («resto») | 1 min | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| con los pesos del momento | 21,8 (0,51) | 13,0 (0,41) | 10,2 (0,46) | 18,9 (0,40) | 9,9 (0,58) | 17,7 (0,41) |
| con la media de los dos últimos minutos | 26,6 (0,71) | 13,1 (0,46) | 17,2 (0,32) | 22,0 (0,27) | 17,5 (0,30) | 23,3 (0,14) |

**Faltaba una memoria lenta.** El motor ya la tenía, apagada: cada sinapsis del cerebelo guarda un peso rápido, que aprende, y otro lento, que lo sigue (Smith, Ghazizadeh y Shadmehr 2006). Se probaron tres ajustes con el mismo cerebro, examinando justo después de practicar, tras un minuto de descanso y tras cinco minutos caminando por su cuenta con el aprendizaje en marcha:

| Receta gy1, semilla 1, m/min («resto») | 2 min | tras 1 min de reposo | 4 min | reposo | 6 min | reposo | 5 min solo |
|---|---|---|---|---|---|---|---|
| sin memoria lenta | 7,9 (1,42) | 23,6 (1,96) | 23,4 (0,84) | 26,1 (0,95) | 27,7 (0,95) | 39,0 (1,12) | 16,1 (1,21) |
| lenta en 120 s, vuelta en 60 s | 19,7 (0,80) | 31,9 (0,81) | 26,9 (0,85) | 24,4 (0,74) | 20,4 (0,70) | 31,0 (0,92) | 24,4 (0,79) |
| lenta en 120 s, vuelta en 15 s | 9,8 (0,65) | 28,7 (0,80) | 21,4 (0,84) | 27,9 (0,55) | 14,0 (0,67) | 30,6 (0,69) | 23,8 (0,78) |

No anda más deprisa: anda más parecido al maestro, y cinco minutos a solas ya no se lo estropean. Con la vuelta en 15 s, además, los pesos se mueven la mitad y lo que queda tras el reposo apenas cambia (28 a 31 m/min). Es el ajuste elegido. Con él, las otras dos semillas:

| Receta gy1, lenta en 120 s, vuelta en 15 s | Antes | 2 min | reposo | 4 min | reposo | 6 min | reposo | 5 min mirando | Guardado y cargado |
|---|---|---|---|---|---|---|---|---|---|
| semilla 2 | 2,3 | 11,6 (0,72) | 29,7 (0,67) | 5,6 (0,60) | 17,6 (0,63) | 19,5 (0,56) | 17,3 (0,62) | 17,0 (0,51) | |
| semilla 3 | −2,0 | 30,5 (0,39) | 18,3 (0,63) | 25,2 (0,23) | 31,4 (0,44) | 24,2 (0,44) | 37,9 (0,39) | 27,6 (0,55) | 24,1 |

Estas dos pasan los cinco minutos mirando a su alrededor, en vez de andando solas. Con esta receta solo tiene control la semilla 1 (de 2,2 a 1,9 en 2 min de práctica); el de la semilla 2 se cortó y no se ha repetido.

**Dos pruebas más, una semilla cada una.** Con músculos cuya fuerza depende de su longitud (`CEREBRO_CUERPO="ganancia=7,largo=0.6"`), la receta gz1 y un maestro que solo ayuda cuando el alumno se equivoca, anda más deprisa que el maestro (de 2,6 a 51, 57 y 54 m/min) porque da la zancada 2,2 veces más grande que la suya. Con esos músculos y la receta gy1, contar con que el error de las piernas tarda más en volver (25.5) empeora lo que hace solo: 3,5, 0,6 y 0 m/min, frente a 15,2, 9,0 y 19,5.

### 25.4 Comer

Lección `comer`: la comida ya está en la mano; hay que llevarla a la boca, abrirla y morder. Bocados por minuto; el maestro da 12.

| Cerebro | Antes | 2 min | 4 min | Tras 3 min haciendo otra cosa | Guardado y cargado |
|---|---|---|---|---|---|
| receta gu2, semilla 1 | 0 | 7 | 11 | 10 | 10 |
| receta gu2, semilla 2 | 0 | 9 | 12 | | |
| sus controles | 0 | 0 | 0 | | |
| receta gy1 con memoria lenta, semilla 1 | 0 | 9 | 12 | 10 | |
| receta gy1 con memoria lenta, semilla 2 | 0 | 8 | 11 | 11 | |
| receta gy1 con memoria lenta, semilla 3 | 0 | 12 | 12 | 12 | |
| control de la gy1, semilla 2 | 0 | 0 | | | |

Lo que aprende es sobre todo **una postura que mantiene**: la mano en la boca y la boca abierta. No es todavía la secuencia de coger, llevar, morder y volver.

### 25.5 Coger cosas y moverlas

**Sin resolver.** Lección nueva, `pasar`: coger lo que aparece siempre en el mismo sitio de la mesa y dejarlo un poco más allá. Cosas movidas por minuto, con el cuerpo suelto; el maestro mueve 70:

| Receta y manera de guiar | Antes | 1 min | 2 min | 4 min |
|---|---|---|---|---|
| gy1, el maestro sigue un guion (31 por minuto) | 1,3 | 2,0 | 0,7 | 0,7 |
| gy1, el maestro responde a lo que hace la mano del alumno | 1,3 | 0 | 0 | 0 |
| gz2, así y llevando el cuerpo del todo | 1,3 | 8,0 | 4,0 | 8,0 |
| gz2, retirando la guía de 0,9 a 0,4 | 1,0 | 6,0 | 3,0 | 2,0 |
| gz2, el maestro solo ayuda cuando se equivoca | 2,0 | 3,0 | 1,0 | 8,0 |
| gz2, contando con que el error tarda 300 ms | 2,0 | 5,0 | 4,0 | 1,0 |
| lo mismo, con cambios diez veces más pequeños y sin memoria lenta | 2,0 | 7,0 | 2,0 | 1,0 |

Son 7 de 18 ensayos; en los otros 11 no pasa de 8. Cada examen son 2 o 3 episodios de medio minuto, así que una diferencia de 2 o 3 no significa nada, y no hay control de esta lección. El dibujo se repite: lo mejor llega al minuto o a los dos, y practicar más lo estropea.

La receta gz2 es la gy1 con una inhibición lenta de las Purkinje sobre el núcleo del cerebelo. Los músculos son los que dependen de su longitud.

Antes hubo que arreglar la propia lección (`173d94a`). Una de las tres mesas está bajo un árbol y las cosas caían en la copa, a 5 m, donde ni el maestro las alcanzaba; y nadie sujetaba al alumno, que se iba apartando de la mesa. Las cifras de `recoger` e `ir_a_comida` anteriores al 23 de diciembre tienen ese defecto.

**Lo que se ha medido que falla:**

| Qué pasa | Cómo se vio | En qué está |
|---|---|---|
| **La corrección llega a destiempo.** El efecto de una orden del cerebelo tarda en volver como error entre 300 y 450 ms en el brazo con la receta gz2, entre 200 y 300 con la gy1 y entre 120 y 245 en la pierna. La regla cuenta con unos 30 | P124: empujones a las Purkinje con el miembro sujeto. A 1,2 Hz, el ritmo de estos gestos, la corrección va de 124° a 191° tarde con la gz2; a más de 90°, agranda el error en vez de quitarlo | Se puede cambiar (`plz` en el genoma, `plazo` en los ensayos). Con 350 ms el temblor baja a la mitad, pero la lección no mejora: no es la única causa |
| **La orden media se rehace en segundos** | P125: sujeto en una postura, en menos de 4 s ya quiere esa, también con cambios cuatro veces más pequeños. Lo que queda depende de en qué momento se deja de practicar | Sin arreglar |
| **Lo aprendido no depende de dónde está la mano** | P125, receta gz2: tras 3 min de `pasar`, se le ponga donde se le ponga el brazo, quiere casi lo mismo: hombro entre +0,3 y +0,5, codo entre −0,4 y −0,55. Es la postura media de la lección (+0,31 y −0,33). El maestro pide, según la fase, el hombro entre +0,17 y +0,52 y el codo entre −0,04 y −0,74 | Sin arreglar. Hipótesis: a 70 cosas por minuto, la mano cruza cada postura en los dos sentidos antes de que vuelva el error, y lo que se aprende al ir se borra al volver |
| **Llevado del todo, aprende a querer la postura en la que ya está** | P123: mientras lo llevan, su postura y la que pide el maestro son la misma en todo momento (correlación 1,00) | `Ayuda`: el maestro deja intentar y solo lo lleva cuando se equivoca. En el banco es lo mejor que hay; en el cerebro no basta |
| **El brazo tiembla** | P119 y P122: las Purkinje de una microzona comparten fibras y disparan algo sincronizadas, y al sumarse veinte en cada neurona del núcleo todo el núcleo late a la vez | Con la inhibición lenta (`pcl`), en el banco de la cadena el codo distingue 9 posturas en vez de 2 o 3. En el cerebro entero, el brazo suelto sigue temblando ±0,2 |
| **La fibra trepadora empujaba al revés** | P120, sin practicar: con ella a su fuerza el hombro suelto se va a −0,59 ± 0,32; con la décima parte se queda en su reposo, −0,29 ± 0,16 | Rebajada en los ensayos (`vias=`); falta llevarlo al genoma (`cfw`) |
| **Ocho neuronas frenan a la vez a todos los extensores de un miembro** | P120: `med.asta.{lado}.inhibidora` | Cortada en los ensayos; falta un arreglo en el genoma |

**Lo que no era:**

- **Falta de información.** De las granulosas se puede leer, en datos que no se usaron para ajustar, si lleva algo en la mano (0,91) y lo que el maestro pide a cada articulación (0,95 a 0,98) (P123).
- **El ruido de las granulosas.** Con más freno de las células de Golgi, la suma de la capa del brazo pasa de variar ±13,4 % a ±4,4 % (el azar daría ±3,4 %), y no aprende mejor (P122).
- **Solo el retraso.** En el banco sin cerebro, con la orden pasada por un filtro de 100 a 300 ms, mueve entre 3 y 27,5 al acabar 4 minutos; sin él, 9,5 y 31 al acabar 6.

En ese banco (P112), el maestro que solo ayuda cuando hace falta llega a 34 y 41 cosas por minuto (semillas 1 y 2), y al acabar quedan 9,5 y 31: también ahí practicar de más lo estropea. **El último ensayo quedó a medias al parar el entrenamiento**: un maestro lento, que enseña a dónde hay que llegar en vez de por dónde va el brazo. Mueve menos (a los 1, 2 y 4 minutos, 6, 10 y 10 con una semilla y 11,5, 10,5 y 9,5 con la otra), pero en esos cuatro minutos no empeora con la práctica. Es por donde merece la pena seguir.

### 25.6 La escuela: lecciones por etapas, con registro

`python -m entrenamiento.escuela entrenar NOMBRE --plan pasos:2,comer:4,vivir:3,pasar:6` da varias lecciones seguidas, con repasos de las anteriores, y tras cada una examina todas. Guarda por alumno las etapas, la nota de cada examen, las tasas de disparo y **cómo han cambiado los pesos de cada vía y de cada músculo** (`cerebro/registro.py`), y dibuja un informe con el progreso y los pesos. `vivir` es tiempo sin maestro, con el aprendizaje en marcha: lo aprendido tiene que seguir ahí. `--control` repite el mismo plan sin que aprenda el cerebelo y `--recarga` vuelve a examinar el cerebro guardado.

Solo se ha probado con tres alumnos de dos minutos y una receta que se descartó, la gw1: 4,5 → 3,7 m/min, su control 4,5 → 6,9, y otra semilla −2,7 → 0,6; no aprendieron. **Ningún cerebro con la receta gy1 ha pasado todavía por una escuela entera.** La escuela guarda la receta del genoma de cada alumno, pero no la memoria lenta ni los músculos (`CEREBRO_MEMORIA`, `CEREBRO_CUERPO`): al reanudar hay que volver a ponerlos.

### 25.7 Otros fallos que cambian la lectura de lo anterior

- **En la tarjeta, la misma semilla no daba el mismo cerebro.** Las sinapsis nuevas competían por los últimos huecos de cada neurona según qué hilo llegara antes, y dos desarrollos iguales se separaban a los 0,2 s. Ya está corregido (`cerebro/gpu.py`): dos cerebros con la misma receta y semilla son idénticos. Las comparaciones anteriores entre una rama y su control hechas en la tarjeta partían de cerebros que se separaban por azar.
- **Un cerebro guardado y vuelto a cargar no era el mismo** (cinco diferencias, corregidas en `ba83088`).
- **El tobillo del cuerpo doblaba al revés** (`d45de86`). El genoma contrae a la vez los flexores de cadera, rodilla y tobillo para levantar el pie, y el flexor del tobillo bajaba la punta. El maestro tenía el mismo error, así que en sus lecciones no se notaba. En `comer` y `pasar` pedía de pie el tobillo a −0,58, y los pesos que más cambian en la figura son los de los tobillos. Corregido en el mundo de entrenamiento y en el mod. **Todas las cifras de este apartado son de antes**; en `pasos` el maestro deja el tobillo quieto.
- **En Minecraft, el cerebro no notaba la mano que lo llevaba** ni podía levantarse solo de un asiento: el mod tomaba por voluntad del cerebro el ángulo que él mismo le había puesto. En los registros, Ana y Beto se sentaron 46 veces y no se levantaron ninguna; el Maestro, que va por programa, 253. Corregido en `0a150f1`; falta instalar el mod nuevo y verlo en el servidor.

### 25.8 Qué falta, por orden

El entrenamiento está parado desde el 23 de diciembre a las 14:11, a petición del usuario. Se reanudará en su simulador físico, [trainig-physics-simulator](https://github.com/megidragon/trainig-physics-simulator), y no en Minecraft, cuando estén terminados el cuerpo, la interfaz y las lecciones. Entonces:

1. **Repetir andar y comer** con el cuerpo nuevo y el tobillo corregido (25.7), con control en las tres semillas. Aquí el cuerpo no podía caerse: nada de lo medido dice si el cerebro sabe guardar el equilibrio.
2. **Mover cosas.** Un plazo distinto para cada miembro, el maestro lento que enseña la meta, y que lo aprendido en una postura no se lleve por delante lo de las demás. Primero en el banco y después en el cerebro.
3. **Que la palma note lo que va a coger.** Hoy el cerebro no siente el objeto hasta que ya lo tiene. Depende del simulador.
4. **Que dure.** Está medido hasta 5 minutos haciendo otra cosa y al recargar. Falta después de dormir, y ver si una lección se lleva por delante a otra.
5. **Una escuela entera** con la receta elegida, su control y dos semillas.
6. **Aprender sin maestro.** Todo lo de este apartado se aprende porque alguien lleva el cuerpo. Buscar comida o descansar por necesidad pide que enseñe el premio, y eso sigue sin ser concluyente en una acción completa (24.5). Con la receta gy1, además, la corteza motora casi no manda sobre el brazo.
7. **Adoptar la receta**: cambia la firma del genoma, así que hay que guardar a Ana y Beto y regenerar plantillas e informes.
8. **Minecraft, aparcado** por decisión del usuario. Si se vuelve, hay que instalar antes el mod nuevo y ver allí si notan la mano que los lleva.

### 25.9 Cómo repetirlo

La receta `gy1` está completa en `estudios/aprendizaje/datos/guia_gy1.txt`. Desde `estudios/aprendizaje`:

```sh
export ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo HILOS=2 PYTHONIOENCODING=utf-8
export CEREBRO_GUIA="$(cat datos/guia_gy1.txt)"
export CEREBRO_MEMORIA="tau_cons_cb_s=120,tau_vuelta_cb_s=15"
NOMBRE=gy1 python p40_desarrollar.py                                        # un minuto y pico
PLANTILLA=datos/estado_p40_gy1_e0.1 python p113_aprende.py SALIDA leccion=pasos sigues=0.6 minutos=6 etapas=2,4,6 etas=0.05 evals=3 seg=12 reposo=60 pausa=mirar:5 recarga=1
PLANTILLA=datos/estado_p40_gy1_e0.1 python p113_aprende.py SALIDA leccion=comer minutos=4 etapas=2,4 alfas=1,0.5 etas=0.05 evals=2 seg=30
# mover cosas: otra receta (gz2) y otros músculos
export CEREBRO_GUIA="$(cat datos/guia_gz2.txt)" CEREBRO_CUERPO="ganancia=7,largo=0.6"
NOMBRE=gz2 python p40_desarrollar.py
PLANTILLA=datos/estado_p40_gz2_e0.1 python p113_aprende.py SALIDA leccion=pasar cerca=0.25 minutos=4 etapas=1,2,4 alfas=1 etas=0.02 evals=3 seg=30
```

`control=1` repite cada ensayo sin que aprenda el cerebelo. Los datos de cada ensayo están en `datos/ap*.json`: una entrada por etapa, con los pesos de cada microzona y de cada vía. Los del banco están en `datos/p112_banco.txt`, y los de P120 a P125, en `datos/p12*.txt`, con sus opciones.

## 26. Sostener la cabeza: qué hace falta y por qué no lo aprende (23 de diciembre de 2026)

Es el primer objetivo de la escalera del [simulador de física](ENTRENAMIENTO_FISICO.md): dejar la cabeza derecha mientras la silla se inclina. Lo mismo hará falta para sentarse sin correa y para estar de pie.

**Lo que hay.** En diez minutos de práctica, un cerebro con la receta gy1 pasa de 0,03 a 0,14, y se aprueba con 0,80. Su control, que practica lo mismo sin que aprenda el cerebelo, pasa de 0,03 a 0,00. Algo aprende, pero más minutos no lo arreglan: para sostener la cabeza hay que tensar a la vez los dos lados del cuello, y eso es justo lo que su regla no puede aprender. Además, la señal de error se apaga sola en un par de minutos.

**Ya está resuelto**: el [apartado 27](#27-sostenerse-el-circuito-y-la-regla-que-lo-aprenden-24-de-diciembre-de-2026) cuenta cómo. Aquí queda el diagnóstico, con las medidas de ese día.

![Qué hace falta para sostener la cabeza, y por qué el cerebro no lo aprende](figuras/sostener_la_cabeza.png)

*Figura: `estudios/aprendizaje/p133_figura_sostener.py`. Arriba no hay cerebro: una fórmula mueve los músculos del cuello en el examen de verdad (P129). Abajo a la izquierda, un solo cerebro y su control, de la misma semilla. Abajo a la derecha, las neuronas de la oliva sueltas, sin el resto del cerebro (P132).*

### 26.1 Qué hace falta

Una cabeza es un péndulo boca abajo: si nadie la sujeta, se cae hacia un lado o hacia el otro. Hay dos maneras de evitarlo, y se han medido las dos sin cerebro (`p129_sostener.py`):

- **Tensar a la vez los músculos contrarios.** Un músculo tenso se resiste a que lo estiren sin esperar a ningún nervio. Desde un 30 % de su fuerza saca 1,00, si el reparto es bueno. El que baja la cabeza es más débil, y tiene que tensarse entre 1,15 y 1,45 veces más; cuanto más tensos están los dos, más margen hay.
- **Corregir según se cae.** Solo sirve si la corrección llega en 60 ms. Con 100 ms, la mejor de las seis probadas saca 0,39. La vía del cerebelo tarda entre 200 y 300 ms en este modelo.

Las personas hacen lo primero cuando lo que sujetan no es estable: aprenden a poner más rígido el brazo ([Burdet y cols. 2001](https://doi.org/10.1038/35106566)), y esa tensión aparece ya en el segundo intento ([Milner y Franklin 2005](https://doi.org/10.1113/jphysiol.2005.090449)).

### 26.2 El circuito puede, y la regla no

**El circuito puede.** Se pusieron a mano los pesos de las fibras paralelas de las dos microzonas del cuello, como si ya hubiera aprendido (`p130_tensar.py`). Con menos peso la Purkinje calla, y la microzona manda más:

| Peso, en partes de su tope (el que baja : el que levanta) | Tensión del que baja la cabeza | Tensión del que la levanta | Inclinación media | Nota |
|---|---:|---:|---:|---:|
| el que aprendió (0,49 : 0,51) | 0,14 | 0,06 | 56° adelante | 0,00 |
| 0,5 : 0,5 | 0,04 | 0,11 | 39° atrás | 0,00 |
| 0,25 : 0,25 | 0,77 | 0,75 | 21° atrás | 0,10 |
| 0 : 0 | 0,80 | 0,79 | 21° atrás | 0,10 |

Con el mismo peso en los dos lados, los dos músculos se tensan con fuerza y a la vez. Falta el reparto: se tensan casi igual, y el que baja la cabeza necesita más. Todavía no se ha probado un reparto desigual, así que falta ver un par de pesos con el que este cerebro apruebe.

**La regla no puede.** Cada microzona aprende del error de su músculo y, con signo contrario, del error del músculo opuesto. Con eso aprendió a andar (25.2), pero lo que gana un músculo lo pierde el otro. La suma de los dos no cambia nunca, así que practicar no puede tensarlos a la vez.

En monos, cuando los dos músculos se contraen a la vez, la mayoría de las Purkinje que cambian bajan su descarga ([Frysinger y cols. 1984](https://doi.org/10.1152/jn.1984.51.1.32)) y casi todas las neuronas de los núcleos la suben ([Wetts y cols. 1985](https://doi.org/10.1152/jn.1985.54.2.231)). El cerebelo de verdad sí manda tensar los dos. La regla que lo aprende puede ser como la que [Franklin y cols. (2008)](https://doi.org/10.1523/jneurosci.3099-08.2008) proponen para el brazo: el error de cualquiera de los dos músculos tensa a los dos, más al suyo, y cuando no hay error se aflojan poco a poco.

### 26.3 La oliva se acostumbra al error

La oliva avisa del error a cada microzona. Como casi todas las neuronas del modelo, ajusta su umbral para disparar de media una vez por segundo. En el adulto eso ya estaba quitado en las Purkinje y los núcleos de las microzonas, para que lo aprendido se quede. En la oliva seguía puesto.

Se calculó aparte, con las neuronas de dos olivas y tirones como los de la práctica durante tres minutos (`p132_oliva.py`):

| | Como es hoy | Sin acostumbrarse |
|---|---:|---:|
| Avisos por segundo al empezar el error | 5,1 | 5,8 |
| Un minuto después | 2,3 | 5,8 |
| A los tres minutos, con el mismo error | 1,1 | 5,8 |
| Segundos que pasa muda cuando el error se acaba | unos 90 | 0 |
| De lo que escribió, lo que se borra en ese silencio | 45 % | 0 % |

Lo que se borra se borra porque la oliva del músculo contrario sigue con su descarga de fondo, y esa resta. Toda corrección constante pierde así casi la mitad, y sostener un peso es una corrección constante.

### 26.4 Lo que el cerebelo no sabe

El cuello y el brazo aprenden en el lóbulo VIII. Ahí llegan lo que sienten el cuello, el brazo y la cara, y una copia de lo que manda la corteza motora. No llegan **el oído interno, el tronco ni la vista**. Se midió qué falta con el cuerpo en posturas al azar (`p127_informacion.py`): se intenta leer en cada sitio la postura que pide el maestro, y 1 es acertarla del todo.

| Lección | Qué hay que saber | En lo que siente el cuerpo | En el lóbulo VIII |
|---|---|---:|---:|
| `cabeza` | Cuánto se ha inclinado la silla | 0,96 | 0,25 |
| `mirar` | Dónde está lo que aparece | −0,06 | 0,01 |
| `tocar` | Dónde está lo que le ofrecen | 0,06 | 0,05 |

- **En `cabeza`, la información existe y no llega.** Para tensar los dos lados no hace falta; para compensar una inclinación mayor, sí.
- **En `mirar` y `tocar`, la medida no basta para la vista:** tampoco salió de la imagen misma, así que esa lectura es demasiado simple. Pero por los cables se sabe que la vista no llega al lóbulo VIII, y en la copia de la corteza motora tampoco se leyó nada. Mientras siga así, practicar no puede enseñarle a mirar ni a alcanzar.
- **Lo que aprende en una postura lo aplica en las demás.** Entre el 76 y el 88 % de una corrección aprendida en una postura aparece también en otra cualquiera, y una orden que dependa de la postura se aprende entre 12 y 25 veces más despacio que una constante (`p128_especificidad.py`, con las fibras del lado derecho). Es uno de los motivos por los que coger cosas no sale (25.5).

### 26.5 Otra cosa que se vio de paso

En el banco de mover cosas (P112), restarle a cada fibra paralela su actividad media hace que se aprenda antes: entre 32 y 35 cosas por minuto tras el primer minuto de práctica, frente a 22, 24,5 y 16,5 sin ello, en tres semillas (opción `pre`, con la velocidad a 0,02; sin ella, a 0,012). No cura que practicar más lo estropee: a los seis minutos queda entre 6 y 13,5, y sin ello entre 1 y 6,5.

### 26.6 Qué falta, por orden

1. ~~Probar la regla que tensa y la oliva que no se acostumbra, con control, en `cabeza`.~~ Hecho: no bastaban, y lo que faltaba está en el apartado 27.
2. **Que lleguen al lóbulo VIII el oído interno y el tronco**, y al cerebelo, dónde están las cosas. Son vías conocidas en animales. Cambian la firma del genoma, así que piden un cerebro nuevo desde cero.
3. **Seguir con la escalera**: tronco, de pie, agarrar, y después mirar y alcanzar.

### 26.7 Cómo repetirlo

Desde `estudios/aprendizaje`, con el simulador compilado al lado ([cómo se prepara](ENTRENAMIENTO_FISICO.md)):

```sh
export PYTHONIOENCODING=utf-8 CEREBRO_DISPOSITIVO=gpu CEREBRO_GUIA="$(cat datos/guia_gy1.txt)" CEREBRO_MEMORIA="tau_cons_cb_s=120,tau_vuelta_cb_s=15"
python p129_sostener.py tensar && python p129_sostener.py corregir           # sin cerebro
python p132_oliva.py                                                          # sin cerebro ni simulador
python p127_informacion.py datos/estado_p40_gy1_e0.1 cabeza,mirar,tocar
python p128_especificidad.py datos/estado_p40_gy1_e0.1 tocar,cabeza
```

El alumno y su control, desde la raíz, y después sus pesos puestos a mano:

```sh
python -m entrenamiento.fisica entrenar fis_gy1 --minutos 10 --etapa 5 --plantilla estudios/aprendizaje/datos/estado_p40_gy1_e0.1 --eta 0.05
python -m entrenamiento.fisica entrenar fis_gy1_control --como fis_gy1 --control --plantilla estudios/aprendizaje/datos/estado_p40_gy1_e0.1 --eta 0.05
python estudios/aprendizaje/p130_tensar.py entrenamiento/alumnos/fis_gy1/cerebro
```

## 27. Sostenerse: el circuito y la regla que lo aprenden (24 de diciembre de 2026)

**Lo que hay ahora.** Dos cerebros recién nacidos, de dos semillas, han aprendido seguido a sostener la cabeza, a sentarse erguidos y a tenerse de pie en un andador sujeto. Les ha costado unos 35 minutos de práctica, y cada cosa la aprueban solos, también en situaciones que no habían visto. Con las ruedas sueltas todavía no se tienen. Y practicar de pie les estropea en parte lo de estar sentados.

Falta examinar a los gemelos de estos dos, que practican lo mismo sin que cambien las sinapsis de su cerebelo. Los dos gemelos que hay son de recetas anteriores, y se quedaron como estaban.

Es una receta de ensayo, [sostenerse.toml](../entrenamiento/fisica/recetas/sostenerse.toml): el genoma adoptado no cambia.

### 27.1 Qué aprende

La nota va de 0 a 1. Se aprueba con 0,80, y sentado, con 0,70. Se examina solo, sin nadie que lo sujete y sin aprender, en dos situaciones de 40 o 60 segundos; cuando aprueba, otra vez en dos que no ha visto nunca.

![Lo que sacan los dos alumnos en cada examen, según practican](figuras/aprender_a_sostenerse.png)

Cada casilla lleva la semilla 1 y la semilla 2. Los minutos son de práctica, desde que nacen y contándolo todo:

| Objetivo | Nota la primera vez | Aprueba a los | Con | En situaciones nuevas |
|---|---:|---:|---:|---:|
| Sostener la cabeza | 0,13 · 0,26 | 10 · 5 min | 0,83 · 0,96 | 0,87 · 0,93 |
| Sentarse erguido | 0,00 · 0,30 | 16 · 17 min | 0,75 · 0,73 | 0,82 · 0,84 |
| De pie, en un andador sujeto | 0,71 · 0,29 | 34 · 35 min | 0,96 · 0,95 | 0,87 · 0,96 |
| De pie, en un andador que rueda | 0,00 · 0,00 | todavía no | 0,29 · 0,22 al final; lo mejor, 0,29 · 0,57 | |

De pie en el andador sujeto no empiezan de cero porque antes habían practicado diez minutos con ruedas.

Los dos gemelos sin aprendizaje, de cinco minutos cada uno:

| | Antes | Después | El que sí aprende |
|---|---:|---:|---:|
| Sostener la cabeza, semilla 2, primera receta (hd3) | 0,25 | 0,24 | 0,90 |
| Sostener lo que le ponen en la mano (27.7), semilla 1 | 0,00 | 0,00 | 0,86 |

Con esa primera receta, los dos alumnos aprobaron la cabeza a los 15 y a los 5 minutos. Con la de ayer (gy1), el de la semilla 1 sacaba 0,14 a los diez.

### 27.2 Por qué no bastaba con dejarle tensar los dos lados

El apartado 26 acababa en dos arreglos: una regla que deja tensar a la vez los dos músculos contrarios, y una oliva que no se acostumbra al error. Solos no sirven. Lo que falta se fue viendo paso a paso, siempre con la semilla 1:

| Qué lleva el alumno | Cabeza a los 10 min |
|---|---:|
| Los dos arreglos, con la receta gy1 | 0,00 |
| Además, un reflejo de estiramiento en el cuello y el tronco | 0,43 |
| Además, un cuerpo que se cansa a la velocidad de verdad, y una regla que afloja | 0,59 |
| Además, los techos de fuerza ajustados (receta hd3) | 0,84 |

- **Nada corregía deprisa.** Sin cerebro y con órdenes constantes, el tronco no se sostiene con ninguna de las cuatro tensiones que se probaron. Con un reflejo que tira en contra de lo que se estira, se sostiene con todas (`p129_sostener.py tronco`).
- **El cuerpo se cansaba 72 veces más deprisa de lo debido.** Seguía el reloj de Minecraft, donde un día dura veinte minutos.
- **La cabeza descansaba 15° atrás.** Los músculos que la levantan tienen vez y media la fuerza de los que la bajan, y el alumno los tensaba igual.
- **El cuello se quedaba al límite y el tronco no llegaba.** La microzona del cuello mandaba hasta el 92 % de la fuerza, y ahí el reflejo ya no puede añadir nada. La del tronco no pasaba de un 10 %.

**El circuito nuevo** es ese reflejo: los husos de cada músculo del cuello y del tronco excitan a sus propias motoneuronas, y más cuanto más tenso está el músculo. Las fuentes están en la [base de conocimiento](../brain-map/04-funcional/03-sistemas-funcionales.md) (2.2). Con los pesos de las microzonas puestos a mano, como si ya hubiera aprendido, la receta hd3 puede (`p130_tensar.py`, un examen de 20 segundos):

| Pesos de las fibras paralelas | Cabeza | Tronco |
|---|---:|---:|
| los de nacimiento | 0,18 | 0,00 |
| un quinto de su tope, en los dos lados | 0,66 | 1,00 |
| cero, en los dos lados | 0,90 | 1,00 |

El recién nacido sigue sin sostenerse. El reflejo solo ayuda a un músculo que ya esté tenso, y tensarlo es lo que tiene que aprender.

### 27.3 La regla

Cada músculo aprende de su propio error, y el de su contrario le quita la mitad de lo que le daría el suyo (`coac_cb=-0.5`). Como la cabeza se va unas veces hacia un lado y otras hacia el otro, los dos se tensan, y el que se pasa cede. `postura_cb=2` aplica esta regla al cuello, al tronco y a las piernas; los brazos siguen con la de siempre. Además, cada espiga de una fibra paralela afloja un poco (`afloja_cb=0.02`): sin eso acaba tenso todo el cuerpo, también lo que nadie corrige. Y la oliva no se acostumbra (`homeo_oliva=0`).

La primera versión no quitaba nada (`coac_cb=0`). Un alumno aprendía a sostener la cabeza y el otro la dejaba caer de lado o hacia atrás (27.9).

En el banco sin cerebro (`p131_banco_fisico.py`, una semilla) se compararon varias reglas. La de siempre no pasa de 0,16 en diez minutos y las que tensan llegan a 0,97. Entre estas las diferencias son pequeñas y cambian de un minuto a otro. Con el temblor de la orden que tiene el cerebro bajan todas, y lo que más las sube es el reflejo: de 0,44 a 0,60 a los dos minutos.

### 27.4 El cuerpo estaba flojo de lado

Tras practicar el tronco, un alumno lo tensaba bien y no se caía hacia delante ni hacia atrás, pero se vencía 25° hacia un lado. Con el mismo cerebro ya entrenado y un cuerpo más fuerte de lado, la nota de 26 segundos pasa de 0,23 a 1,00. No era cosa de aprender.

El modelo repartía a cada costado 72 N·m. En hombres sanos se han medido 143 hacia la izquierda y 151 hacia la derecha, casi lo mismo que hacia delante, 149 ([McNeill y cols. 1980](https://stacks.cdc.gov/view/cdc/224853), tabla 3). Con 148 N·m, ese alumno saca 1,00 en el examen entero, en las dos situaciones. El cambio está en el módulo del cuerpo del simulador, [megidragon/trainig-physics-simulator#6](https://github.com/megidragon/trainig-physics-simulator/pull/6).

### 27.5 Practicar una cosa le hacía olvidar la otra

En la lección del tronco, el maestro le sujetaba la cabeza. Con la cabeza quieta el cuello no tiene errores, y la regla que afloja lo que nadie corrige iba borrando lo aprendido: en cinco minutos de tronco, la cabeza baja de 0,89 a 0,21.

Lo que lo arregla es lo que hace cualquiera con un bebé: **dejar de sujetarle lo que ya sabe sostener**. Así lo sigue practicando mientras aprende otra cosa. Con eso la cabeza se queda en 0,97, y el tronco sube además más deprisa: a 0,95 en cinco minutos, frente a 0,64. El entrenador lo hace ahora siempre; `--sujetar-siempre` vuelve a lo de antes, para comparar.

### 27.6 Estar de pie: hacía falta fuerza

De pie en el andador, que lleva parte del peso, un cuerpo sin cerebro se sostiene con órdenes constantes si los extensores de las piernas tiran bastante más que los flexores: con una diferencia de tres décimas de su fuerza saca 0,98 o más, y con una décima, menos de 0,10 (`p141_de_pie.py`). No hace falta equilibrio fino; hace falta empujar.

El cerebro no podía dar esa fuerza. Con los pesos puestos a mano para que empujara todo lo posible, la microzona de cada extensor llegaba a entre 0,15 y 0,18 de su fuerza. Subir cuánto manda sobre las piernas lo cambia (`p138_techo.py`: un examen de 20 segundos con cada uno de tres pesos, 0, 0,25 y 0,3 veces su tope):

| En las piernas | Fuerza de los extensores | De pie, según el peso |
|---|---:|---:|
| el cerebelo manda 2,5 veces más (`psal`) | 0,14 a 0,24 | 0,31 · 0,20 · 0,16 |
| manda 5 veces más | 0,60 a 0,82 | 1,00 · 1,00 · 1,00 |
| 2,5 veces más, y un reflejo de estiramiento flojo (`miop=0.4`) | 0,23 a 0,35 | 0,12 · 0,16 · 0,14 |
| 2,5 veces más, y un reflejo fuerte (`miop=0.8`) | 0,37 a 0,55 | 0,04 · 0,03 · 0,11 |

El reflejo que sostiene el tronco no sirve en las piernas: también tensa los flexores.

### 27.7 Lo innato: agarrar y dar pasos

- **La mano.** Con el reflejo de prensión ([base de conocimiento](../brain-map/04-funcional/03-sistemas-funcionales.md), 2.3), el recién nacido tiene el palito en la mano la mitad del tiempo, pero lo suelta antes de los tres segundos que pide el examen: aguanta 2 veces de 14. Practicar no lo mejoraba, y las causas estaban en cómo se le enseñaba:
  - Notaba como una corrección que alguien le abriera la mano para dárselo, y aprendía a abrirla: 0,14 → 0,00 en cinco minutos.
  - Sin ese aviso falso, 0,14 → 0,57 → 0,43 en diez minutos, pero no es aprendizaje: las notas de práctica no suben y los pesos de sus dedos no cambian. El palito se escapa porque la mano afloja poco a poco: aprieta menos, nota menos contacto, y el reflejo se apaga. El maestro solo ayudaba cuando ya se había caído, y así le enseñaba a cerrar una mano vacía.
  - **Ahora le aprieta la mano en cuanto afloja, y aprende a sostener**: de 0,00 a 0,86 en cinco minutos, y lo mismo en situaciones nuevas. Su gemelo sin aprendizaje se queda en 0,00.
  - Falta la otra mitad: abrirla para coger lo siguiente (`agarrar`). En diez minutos más no pasa de 0,14, y sostener le baja a 0,43.
- **Los pasos.** Ayer se silenció el generador de pasos de la médula para ver qué se aprendía de cero (25.2). Así, diez minutos de práctica llevan la nota de 0,13 a 0,19. Pero un recién nacido sí da pasos si lo sostienen de pie. Con una pizca de ese generador (`paso=0.02` en vez de 0,0005) da 60 por minuto sin haber practicado, y se aprueba con esos. La receta lleva la mitad, 0,01, para que quede algo que aprender.

### 27.8 Respirar según el esfuerzo

Con las piernas cinco veces más fuertes, el alumno se ahogaba. Al nervio del diafragma solo le llegaba el compás del centro respiratorio, una espiga por respiración, así que seguía respirando como en reposo mientras el cuerpo gastaba cuatro veces más. Sin aire pierden fuerza todos los músculos, y el descanso no se la devolvía.

Ahora le llegan también la orden que mueve el cuerpo y el CO₂ de la sangre (`resp` y `quim`; las fuentes están en la [base de conocimiento](../brain-map/04-funcional/03-sistemas-funcionales.md), 2.4). Tras un minuto empujando con las piernas y el tronco todo lo que pueden (`p144_respirar.py`):

| | Lo que gasta | Lo que respira | CO₂ (normal: 1) | Fuerza que le queda |
|---|---:|---:|---:|---:|
| antes | 3,59 | 0,73 | 3,00 | 0,23 |
| ahora, semilla 1 | 3,76 | 3,35 | 1,11 | 1,00 |
| ahora, semilla 2 | 3,43 | 3,20 | 1,07 | 1,00 |

De pie durante 40 segundos, con los pesos de las piernas puestos a mano, saca 0,78 o 0,52 con el aire de antes, según el peso, y 1,00 en los dos casos con el de ahora (`p138_techo.py`).

### 27.9 Caerse de lado, y ponerse de pie

Los primeros alumnos con esa receta se atascaron en cuatro sitios, y ninguno era falta de práctica:

- **La cabeza se le caía de lado y nadie se lo decía.** El examen cuenta cuánto se inclina hacia cualquier parte, pero el maestro solo corregía el cabeceo. Un alumno la llevaba 16° ladeada y se quedó entre 0,40 y 0,65 durante media hora. Ahora el maestro corrige también el ladeo, y al cerebro le llega ese tirón.
- **Los dos músculos contrarios acababan tensos hasta el límite.** Con `coac_cb=0` cada uno aprende solo de su error, así que los dos suben sin que nada los baje. Entonces manda el más fuerte: la cabeza se iba 12° hacia atrás y los tobillos empujaban el cuerpo hasta su tope. Con `coac_cb=-0.5`, el error de un músculo afloja a medias a su contrario: se tensan los dos, y el que se pasa cede. `postura_cb=2` lleva la regla también a las piernas.
- **Le pedían las rodillas dobladas, y subir y bajar.** El error de cada músculo venía unas veces de un lado y otras del otro. Con las piernas rectas, doblarse es siempre el mismo error. Sobre una copia del mismo cerebro, de pie: 0,01 → 0,30 en diez minutos con la regla de antes, y 0,74 con tres minutos más de la nueva.
- **El andador rodaba.** Un alumno que ya empujaba con las dos piernas rectas se iba con las ruedas. Los mismos dos cerebros, sin practicar más, pasan de 0,18 y 0,08 a 0,50 y 1,00 si alguien les sujeta el andador. Ahora se empieza así (`de_pie-fijo`), como un bebé que se agarra a un mueble, y las ruedas vienen después.

### 27.10 Una postura estropea la otra

Quitarle lo que ya sabe sostener basta para que no olvide la cabeza (27.5). Con el tronco no basta. Lo que sacan sentados mientras practican de pie, cada cinco o seis minutos:

| | Al aprobarlo | Después |
|---|---:|---|
| semilla 1 | 0,75 | 0,56 · 0,84 · 0,67 · 0,31 |
| semilla 2 | 0,73 | 0,80 · 0,77 · 0,85 · 0,60 · 0,67 |

Cinco minutos de repaso le devuelven el tronco al de la semilla 1, a 0,84. Pero de pie en el andador sujeto ya no se tiene igual: de 0,96 baja a 0,38 tras practicar con ruedas y sentado. El de la semilla 2, solo con las ruedas, baja de 0,95 a 0,61.

El tronco y las caderas trabajan en todas esas posturas, con fuerzas distintas, y lo que se aprende en una se aplica casi igual en las demás (26.4). Lo más probable es que ponga la fuerza media de todas, sin distinguir en cuál está.

### 27.11 Acierta cuánta fuerza de media, y el ruido tapa lo demás

Llevarse la mano a la boca pide fuerzas distintas en cada momento, y practicar no lo mejora: 0,00 · 0,57 · 0,13 · 0,21 en quince minutos, y eso empezando cerca de la boca. `p145_cuando.py` compara la fuerza que hace falta en cada momento con la que pone el alumno:

| Minutos de práctica | Fuerza media en el hombro (hacen falta 7,7 N·m) | En el codo (hacen falta 3,9) | A tiempo: hombro · codo · muñeca · mandíbula | Sin poner: hombro · codo |
|---|---:|---:|---:|---:|
| recién nacido | −1,4 | −0,4 | 0,14 · 0,14 · 0,10 · −0,07 | 1,25 · 1,28 |
| 15 min | 7,0 | 3,6 | 0,04 · 0,01 · −0,15 · −0,17 | 0,76 · 0,88 |
| 21 min | 5,9 | 3,2 | −0,15 · −0,10 · −0,24 · −0,25 | 0,73 · 0,82 |
| 21 min, olvida menos | 7,4 | 2,5 | −0,12 · −0,14 · −0,11 · −0,24 | 0,78 · 0,85 |
| 21 min, olvida menos y aprende 4 veces más deprisa | 5,4 | 6,9 | −0,30 · −0,08 · −0,36 · −0,50 | 0,91 · 1,34 |
| 21 min, no olvida y aprende 4 veces más deprisa | 9,5 | 4,6 | −0,14 · −0,16 · −0,29 · −0,24 | 0,97 · 1,07 |

«A tiempo» es la correlación entre la fuerza que hace falta y la que pone: 1 si sube y baja cuando debe, y 0 si no depende del momento. «Sin poner» es lo que queda por poner, en partes de lo que hace falta: 0 si no falta nada, 1 como si no hiciera nada, y más de 1 si estorba. **A los quince minutos el brazo ya pone de media la fuerza que hace falta.** Seis minutos más no lo mejoran, se olvide más o menos, y aprender cuatro veces más deprisa lo empeora.

**En el brazo, lo que sube y baja es casi todo ruido.** Con el mismo cerebro y la misma escena, la segunda vez tira de otra manera (`veces=2`). A los quince minutos de práctica:

| | Hace falta (N·m) | Pone de media | Ruido | Se repite | Techo de «a tiempo» |
|---|---:|---:|---:|---:|---:|
| Hombro | 7,7 ± 1,1 | 7,0 | ± 5,8 | 0,02 | 0,19 |
| Codo | 3,8 ± 0,9 | 3,7 | ± 3,1 | 0,30 | 0,29 |
| Muñeca | −0,1 ± 0,3 | 1,0 | ± 0,9 | −0,06 | 0,34 |
| Mandíbula | 0,4 ± 0,6 | 0,1 | ± 0,1 | 0,37 | 0,98 |

El ruido está medido en ventanas de 0,2 segundos. «Se repite» es la correlación entre una vez y la otra, y el techo es lo que sacaría en «a tiempo» un alumno que pusiera justo lo que hace falta, con ese ruido encima. En el hombro el ruido es cinco veces mayor que el cambio que pide la lección, y nadie pasaría de 0,19. **Así que en el brazo la primera tabla no dice si ha aprendido el momento o no. En la mandíbula, donde casi no hay ruido, sí: no lo ha aprendido.**

**El ruido crece por el camino.** Es el de los flexores del hombro y del codo, los que cargan con el brazo (`p148_ruido.py`):

| | Espigas por segundo | Ruido | Veces el de unas neuronas que fueran cada una por su cuenta |
|---|---:|---:|---:|
| Purkinje | 29 · 29 | 9 % · 9 % | 2,3 · 2,3 |
| Núcleo | 45 · 42 | 13 % · 15 % | 4,6 · 5,0 |
| Premotoras | 9 · 9 | 33 % · 38 % | 5,1 · 5,8 |
| Motoneuronas | 5 · 6 | 57 % · 56 % | 6,6 · 6,7 |

Las Purkinje de un músculo suben y bajan algo a la vez, y cada paso lo agranda. Lo más probable es que sea porque las neuronas siguientes solo disparan a partir de un umbral: un cambio pequeño en las de antes es grande en ellas. La corteza motora explica una cuarta parte del de las premotoras. Qué mueve a la vez a las Purkinje está por medir. El total de las granulosas explica solo entre el 7 y el 13 %; faltan la suma que le llega de verdad a cada músculo, el freno de las interneuronas y la oliva, y `p148_ruido.py` ya los apunta.

**Lo que se sabe de la causa:**

- **La información parece estar.** Se grabaron 120 segundos de las fibras paralelas de un recién nacido, en el lóbulo VIII, con el maestro llevándole el cuerpo. Un lector que las sume todas acierta entre el 88 y el 92 % de lo que varía la postura que toca.
- **Puede que se borre justo eso.** El peso que transmite vuelve al consolidado en 15 segundos, y el consolidado tarda dos minutos en seguirlo. Con esas fibras y sin cerebro, esto es lo que se aprende en cinco minutos (`p142_distinguir.py`; 1 es acertar siempre, 0 es mandar siempre lo mismo, y negativo es peor que eso):

| Vuelve en : se consolida en | Hombro | Codo | Muñeca | Mandíbula |
|---|---:|---:|---:|---:|
| no se olvida | 0,56 | −0,34 | 0,80 | 0,75 |
| 60 s : 30 s | 0,37 | −0,77 | 0,73 | 0,65 |
| 15 s : 120 s, la receta | −3,19 | −18,49 | 0,20 | 0,11 |

- **Pero olvidar menos no lo arregla en el cerebro entero**, ni aprender cuatro veces más deprisa. Son las tres últimas filas de la primera tabla: «olvida menos» es 60 s : 30 s. Falta algo más.
- **La oliva casi no distingue un error grande de uno pequeño.** Ya avisa todo lo que puede cuando el maestro tira con entre el 4 y el 7 % de la fuerza del músculo. En la boca eso hace daño: en reposo queda 3° abierta y el maestro la pide cerrada del todo. Ese tironcito de 0,07 N·m, que dura casi toda la lección, hace avisar a la oliva que la cierra hasta 8,5 veces por segundo. Abrirla de verdad pide 0,43 N·m y da 10,7, pero dura mucho menos. Está medido y sin arreglar.
- **En el brazo, la oliva oye sobre todo el ruido.** El maestro tira con lo que falta, y ahí va entero el ruido de la orden, que es del 7 % de la fuerza del músculo. Eso ya basta para hacerla avisar todo lo que puede.

**De pie con ruedas también cuenta la exactitud.** Un cuerpo sin cerebro se tiene con órdenes constantes, pero tienen que ser más exactas (`p147_precision.py`, 20 segundos, 12 o 18 cuerpos):

| Las órdenes se apartan de las buenas un… | Andador sujeto | Con ruedas |
|---|---:|---:|
| 15 % | | 0,89 |
| 30 % | 1,00 | 0,67 |
| 50 % | 0,95 | 0,57 |

Ponerle a las ruedas más rozamiento no cambia nada (0,91 · 0,67 · 0,61).

### 27.12 Mirar: los ojos todavía no van a lo que aparece

Con la receta, dónde aparece un disco de 25° apenas se lee en ninguna parte del cerebro (correlación de 0,38 como mucho), y los ojos no van hacia él (`p143_ver.py`). Al 10 % de su tamaño, que es como se entrena, cada mitad de la retina son 10 × 6 puntos, y al músculo que lleva el ojo hacia fuera lo mueven tres neuronas.

Con las opciones nuevas del genoma, apagadas de fábrica, mejora y no llega. `vis` da a la retina, al colículo y a los ojos más neuronas, las que tendrían a escala 1. Con ella se lee dónde está un disco de 12° en la retina, el tálamo y el colículo (correlación de 0,50 a 0,61), y los ojos lo siguen de lado a lado con 0,42. Lo que estorba es que los dos vagan unos 10° a un lado y a otro sin nada que mirar. Mientras no sigan un disco mucho mejor, con más de 0,8, no tiene sentido practicar ni `mirar` ni `tocar`.

### 27.13 Qué falta, por orden

1. **Los gemelos sin aprendizaje** de los dos alumnos de 27.1: dos o tres horas de reloj, los dos a la vez.
2. **Que la orden tiemble menos** (27.11). Con el ruido que hay, en el brazo no se puede aprender el momento, ni ver si se aprende. Lo primero que probar, la inhibición lenta de las Purkinje al núcleo (`pcl`): en el banco de la cadena, el codo pasó de distinguir 2 o 3 posturas a 9 (25.5), y no se ha puesto en esta receta.
3. **Aprender qué hacer en cada momento** (27.10 y 27.11): que el maestro pida la boca como queda en reposo, y que la oliva avise más de un error grande que de uno pequeño.
4. **Que lo aprendido dure**: medirlo después de dormir.
5. **Mirar y alcanzar**: ojos quietos, y que al cerebelo le llegue dónde están las cosas (26.4).
6. **Andar sin andador.** El experto que marca el techo de los exámenes tampoco guarda el equilibrio, así que hoy no se podría ni examinar.

### 27.14 Cómo repetirlo

Con el simulador compilado al lado ([cómo se prepara](ENTRENAMIENTO_FISICO.md)) y la tarjeta gráfica:

```sh
python -m entrenamiento.fisica entrenar ana_fisica --receta sostenerse --minutos 60 --etapa 5 --lecciones cabeza,tronco,de_pie,pasos --dispositivo gpu
python -m entrenamiento.fisica entrenar ana_control --como ana_fisica --control --dispositivo gpu
```

La receta `sostenerse` es la hd3 con lo de 27.6, 27.7 y 27.8 y la regla de 27.3; las otras filas de la tabla de 27.6 son la hd3 con lo de 27.6 y 27.7, `psal=2.5` y `paso=0.0005`, y con `miop` en las dos últimas. Las notas de todos los alumnos están en `datos/p140_alumnos.json`; los de 27.1 son `fis_b1` y `fis_b2`, los gemelos, `fis_noche2_c` y `fis_aire_mano_c`, y el de la boca, `fis_boca1`. Se entrenaron con el cuerpo de [megidragon/trainig-physics-simulator#6](https://github.com/megidragon/trainig-physics-simulator/pull/6). Mientras no esté en su `main`, hay que compilar esa rama y decir dónde está con la variable `SIMULADOR`.

Las medidas sin alumno, desde la raíz:

```sh
export PYTHONIOENCODING=utf-8 CEREBRO_DISPOSITIVO=gpu CEREBRO_GUIA="$(cat estudios/aprendizaje/datos/guia_hd3.txt)"
python estudios/aprendizaje/p129_sostener.py tronco leccion=tronco                    # sin cerebro
python estudios/aprendizaje/p141_de_pie.py K=0 c=0.05,0.1,0.2 mas=0.1,0.15,0.2,0.3,0.4    # sin cerebro
python estudios/aprendizaje/p130_tensar.py CARPETA_DEL_CEREBRO parte=tronco pares=como:como,0.2:0.2,0:0 fresco=1
python estudios/aprendizaje/p139_recien_nacido.py CARPETA_DEL_CEREBRO objetivos=pasos,de_pie seg=20
python estudios/aprendizaje/p147_precision.py aparta=0.15,0.3,0.5 freno=0              # sin cerebro
```

Lo de 27.11 pide en `CEREBRO_GUIA` el genoma de `sostenerse.toml`. Las dos primeras órdenes, con un alumno que haya practicado `boca-cerca`; la tercera, con un recién nacido:

```sh
python estudios/aprendizaje/p145_cuando.py CARPETA_DEL_CEREBRO leccion=boca 'dif={"camino": 0.4}' veces=2 seg=30
python estudios/aprendizaje/p148_ruido.py CARPETA_DEL_CEREBRO leccion=boca 'dif={"camino": 0.4}'
python estudios/aprendizaje/p142_distinguir.py graba CARPETA_DEL_RECIEN_NACIDO boca prefijo=RUTA seg=120
python estudios/aprendizaje/p142_distinguir.py aprende prefijo=RUTA lecciones=boca minutos=5 memoria=0:0,60:30,15:120
python estudios/aprendizaje/p146_figura_alumnos.py                                     # la figura de 27.1
```
