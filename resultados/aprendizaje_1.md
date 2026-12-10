# Aprendizaje biológico · escala 1

Red de 8.000.000 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (6 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | +0.04 | -4.0 | +6.2 | -1.4 | +2.5 | -0.3 | +2.1 | -1.0 | +3.4 |
| sin consecuencia | -0.13 | -8.2 | +14.4 | -4.2 | +6.7 | -1.7 | +3.5 | -1.7 | +5.1 |
| castigo (amargo) | -0.31 | -8.2 | +15.4 | -6.4 | +11.3 | -2.1 | +3.7 | -3.0 | +7.9 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.86 | -20.2 | +42.5 | -19.8 | +36.7 | -7.6 | +2.9 | -8.3 | +21.8 |
| recompensa, sin neuronas de dopamina | -0.82 | -7.9 | +46.1 | -4.7 | +41.3 | -2.4 | -12.7 | -2.0 | +20.4 |
| recompensa, traza de elegibilidad corta | +0.05 | -0.0 | +0.9 | +0.3 | +0.5 | +0.3 | +0.3 | +0.1 | +0.6 |
| sin consecuencia, traza de elegibilidad corta | -0.13 | -1.8 | +3.2 | -0.8 | +1.5 | -0.3 | +0.8 | -0.3 | +1.1 |
| recompensa, sin rafe dorsal | +0.32 | +11.5 | -6.0 | +9.7 | -4.8 | +4.3 | -1.6 | +4.2 | -2.1 |
| sin consecuencia, sin rafe dorsal | +0.08 | +5.2 | -3.0 | +2.9 | -1.8 | +1.8 | -0.7 | +1.8 | -1.0 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.334, D2 0.629.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.343, D2 0.625.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.396, D2 0.504.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.387, D2 0.521.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×3.34, señal -0.86.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.73 | 1036 | +4.23 | +2.84 | 0.67 |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.70 | 180 | +1.82 | +1.07 | 0.59 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +6.31 | +6.83 | 1.08 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.36 | +0.60 | +0.54 | +0.60 |
| putamen derecho · iMSN | +0.24 | -0.25 | +0.05 | +0.78 |
| putamen izquierdo · dMSN | +0.74 | +0.91 | +0.82 | +0.77 |
| putamen izquierdo · iMSN | +0.77 | +0.92 | +0.67 | +1.17 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (6 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 10.5 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 3.456.000 | 0.317 | 0.202 | -36.3 % | 73.6 % | 0.0 % |
| izquierdo (contexto sin error) | 3.456.000 | 0.332 | 0.313 | -5.8 % | 24.8 % | 7.4 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.24 → 2.12 (+1.88) | 0.17 → 2.03 (+1.87) |
| derecho (contexto + error) | Purkinje | 39.56 → 54.88 (+15.32) | 38.05 → 45.91 (+7.87) |
| derecho (contexto + error) | núcleo dentado | 24.93 → 23.68 (-1.25) | 25.22 → 30.24 (+5.02) |
| izquierdo (contexto sin error) | granulosas | 0.44 → 2.40 (+1.97) | 0.39 → 1.90 (+1.51) |
| izquierdo (contexto sin error) | Purkinje | 41.03 → 55.64 (+14.61) | 40.43 → 52.04 (+11.61) |
| izquierdo (contexto sin error) | núcleo dentado | 25.51 → 24.52 (-0.99) | 26.80 → 23.63 (-3.17) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 6 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 264.709 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 1.16 | 1.26 | 1.20 | 11.8 | 4.4 | 30.69 | — | — |
| fisostigmina (más acetilcolina) | 4.92 | 1.68 | 3.00 | 19.9 | 5.9 | 77.60 | 34.41 | ×2.25 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.14 | 0.45 | 11.4 | 3.7 | 11.34 | 23.26 | ×0.49 |
| sin locus coeruleus (sin noradrenalina) | 0.69 | 0.01 | 0.42 | 5.3 | 2.7 | 9.26 | 20.60 | ×0.45 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
