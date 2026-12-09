# Aprendizaje biológico · escala 0.05

Red de 400.156 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (6 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | +0.06 | +12.8 | -6.9 | +5.3 | -1.7 | +2.7 | +0.3 | +3.3 | -0.8 |
| sin consecuencia | -0.07 | +6.1 | -2.7 | +5.3 | -1.3 | +1.9 | +0.7 | +2.3 | -0.1 |
| castigo (amargo) | -0.21 | +4.6 | -0.2 | +2.8 | -0.4 | +2.2 | +0.5 | +1.9 | +0.5 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.71 | -16.1 | +30.2 | -11.7 | +21.7 | -2.4 | +4.9 | -2.3 | +10.0 |
| recompensa, sin neuronas de dopamina | -0.71 | -5.6 | +41.6 | -4.4 | +32.1 | -1.4 | +1.9 | -0.7 | +17.1 |
| recompensa, traza de elegibilidad corta | +0.03 | +2.5 | -0.7 | +1.3 | +0.5 | +0.8 | +0.3 | +1.0 | -0.0 |
| sin consecuencia, traza de elegibilidad corta | -0.11 | +1.6 | -0.3 | +1.1 | +0.6 | +0.8 | +0.1 | +0.4 | +0.3 |
| recompensa, sin rafe dorsal | +0.27 | +10.9 | -6.3 | +6.4 | -2.8 | +3.2 | -0.4 | +3.4 | -1.5 |
| sin consecuencia, sin rafe dorsal | -0.01 | +4.9 | -3.1 | +3.8 | -1.6 | +1.8 | -0.3 | +1.7 | -0.4 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.357, D2 0.593.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.332, D2 0.615.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.410, D2 0.482.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.387, D2 0.512.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×2.87, señal -0.71.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.29 | 776 | +6.68 | +0.08 | 0.01 |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.29 | 180 | +0.92 | +0.25 | 0.27 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +5.93 | +2.65 | 0.45 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.80 | +1.00 | +0.57 | +0.28 |
| putamen derecho · iMSN | +0.97 | +0.81 | +1.56 | +0.89 |
| putamen izquierdo · dMSN | +0.56 | +1.04 | +0.52 | +0.63 |
| putamen izquierdo · iMSN | +1.02 | +0.93 | +0.79 | +0.48 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (6 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 9.2 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 170.259 | 0.390 | 0.246 | -36.9 % | 80.0 % | 0.1 % |
| izquierdo (contexto sin error) | 170.269 | 0.373 | 0.343 | -8.1 % | 31.0 % | 5.6 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.30 → 2.14 (+1.84) | 0.35 → 2.47 (+2.12) |
| derecho (contexto + error) | Purkinje | 40.36 → 59.14 (+18.78) | 39.69 → 49.02 (+9.32) |
| derecho (contexto + error) | núcleo dentado | 26.25 → 23.20 (-3.05) | 27.05 → 29.60 (+2.55) |
| izquierdo (contexto sin error) | granulosas | 0.34 → 2.33 (+1.99) | 0.31 → 2.22 (+1.91) |
| izquierdo (contexto sin error) | Purkinje | 40.64 → 57.25 (+16.61) | 39.66 → 57.11 (+17.45) |
| izquierdo (contexto sin error) | núcleo dentado | 25.50 → 24.40 (-1.10) | 25.75 → 24.88 (-0.87) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 6 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 13.203 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 1.14 | 1.10 | 1.13 | 9.3 | 3.4 | 26.21 | — | — |
| fisostigmina (más acetilcolina) | 3.66 | 1.35 | 2.71 | 15.6 | 4.8 | 65.39 | 30.57 | ×2.14 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.07 | 0.43 | 8.9 | 2.7 | 9.88 | 18.25 | ×0.54 |
| sin locus coeruleus (sin noradrenalina) | 0.78 | 0.01 | 0.48 | 4.7 | 2.0 | 6.90 | 15.75 | ×0.44 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
