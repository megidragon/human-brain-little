# Aprendizaje biológico · escala 0.05

Red de 400.176 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (6 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | -0.00 | -0.2 | +4.2 | +2.6 | +0.5 | +1.2 | +2.1 | +1.0 | +2.4 |
| sin consecuencia | -0.14 | -0.8 | +3.7 | -0.7 | +2.9 | +0.4 | +2.0 | +0.5 | +2.6 |
| castigo (amargo) | -0.21 | -4.0 | +9.0 | +0.6 | +2.6 | +0.0 | +2.4 | -0.3 | +3.7 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.66 | -13.2 | +33.4 | -4.6 | +13.7 | -2.4 | +6.7 | -1.8 | +10.4 |
| recompensa, sin neuronas de dopamina | -0.71 | -5.8 | +45.1 | -3.7 | +30.3 | -1.5 | +7.1 | -0.9 | +17.7 |
| recompensa, traza de elegibilidad corta | +0.03 | +1.2 | +0.4 | +2.1 | -0.8 | +0.8 | +0.3 | +0.9 | +0.1 |
| sin consecuencia, traza de elegibilidad corta | -0.10 | +0.4 | +0.2 | +1.5 | +0.1 | +0.6 | +0.3 | +0.5 | +0.4 |
| recompensa, sin rafe dorsal | +0.21 | +4.3 | -3.1 | +6.0 | -3.4 | +2.5 | -0.7 | +2.9 | -1.1 |
| sin consecuencia, sin rafe dorsal | +0.09 | +3.2 | -2.4 | +3.7 | -1.7 | +1.8 | -0.3 | +1.9 | -0.5 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.361, D2 0.593.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.336, D2 0.637.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.399, D2 0.491.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.385, D2 0.512.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×2.62, señal -0.66.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.37 | 820 | +0.59 | +3.33 | 5.68 |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.26 | 180 | +0.81 | +0.61 | 0.75 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +1.15 | +2.23 | 1.94 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.78 | +0.32 | +0.44 | +0.24 |
| putamen derecho · iMSN | +1.37 | +1.49 | +1.26 | +1.55 |
| putamen izquierdo · dMSN | +0.02 | +0.50 | +0.49 | +0.80 |
| putamen izquierdo · iMSN | +0.36 | +1.06 | +1.35 | +1.50 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (6 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 10.0 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 170.309 | 0.394 | 0.266 | -32.5 % | 75.1 % | 0.2 % |
| izquierdo (contexto sin error) | 170.292 | 0.388 | 0.381 | -1.8 % | 19.0 % | 8.3 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.19 → 1.52 (+1.33) | 0.24 → 1.79 (+1.55) |
| derecho (contexto + error) | Purkinje | 38.96 → 56.02 (+17.06) | 37.28 → 47.70 (+10.42) |
| derecho (contexto + error) | núcleo dentado | 26.10 → 22.56 (-3.54) | 28.00 → 31.68 (+3.68) |
| izquierdo (contexto sin error) | granulosas | 0.23 → 1.79 (+1.56) | 0.27 → 1.82 (+1.54) |
| izquierdo (contexto sin error) | Purkinje | 38.91 → 53.19 (+14.28) | 39.96 → 53.98 (+14.03) |
| izquierdo (contexto sin error) | núcleo dentado | 25.07 → 23.56 (-1.51) | 25.00 → 25.48 (+0.48) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 6 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 13.253 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 1.22 | 1.14 | 1.19 | 10.1 | 3.8 | 27.79 | — | — |
| fisostigmina (más acetilcolina) | 4.35 | 1.51 | 2.97 | 17.6 | 5.0 | 72.26 | 32.78 | ×2.20 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.09 | 0.44 | 9.9 | 2.7 | 8.73 | 19.42 | ×0.45 |
| sin locus coeruleus (sin noradrenalina) | 0.94 | 0.01 | 0.57 | 5.3 | 2.5 | 10.79 | 17.45 | ×0.62 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
