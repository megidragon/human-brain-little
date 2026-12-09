# Aprendizaje biológico · escala 0.05

Red de 400.156 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (8 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | +0.10 | +10.1 | -5.6 | +3.3 | -0.5 | +3.6 | +0.2 | +3.0 | +0.3 |
| sin consecuencia | -0.06 | +5.8 | -1.6 | +2.0 | +1.6 | +3.0 | +0.7 | +2.9 | +1.2 |
| castigo (amargo) | -0.11 | +6.9 | -2.1 | +0.6 | +3.0 | +2.9 | +0.5 | +1.1 | +2.0 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.68 | -13.5 | +18.5 | -11.9 | +21.1 | -2.6 | +5.1 | -3.3 | +12.8 |
| recompensa, sin neuronas de dopamina | -0.72 | -6.2 | +36.7 | -4.9 | +37.1 | -1.0 | +5.1 | -1.1 | +20.9 |
| recompensa, traza de elegibilidad corta | +0.13 | +5.6 | -1.9 | +1.8 | +0.2 | +1.6 | +0.1 | +1.9 | -0.3 |
| sin consecuencia, traza de elegibilidad corta | -0.08 | +1.9 | -0.2 | +0.4 | +1.3 | +1.1 | +0.2 | +0.6 | +0.6 |
| recompensa, sin rafe dorsal | +0.29 | +13.6 | -5.3 | +7.4 | -2.4 | +4.7 | -0.9 | +4.4 | -1.4 |
| sin consecuencia, sin rafe dorsal | +0.11 | +9.4 | -4.3 | +4.0 | -1.8 | +3.3 | -0.5 | +3.1 | -1.3 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.343, D2 0.627.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.338, D2 0.619.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.392, D2 0.492.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.386, D2 0.510.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×2.88, señal -0.68.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.34 | 806 | +4.30 | +1.32 | 0.31 |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.34 | 180 | +3.70 | +1.39 | 0.38 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +4.20 | +3.44 | 0.82 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.72 | +0.82 | +0.61 | +0.95 |
| putamen derecho · iMSN | +0.57 | +0.74 | +0.23 | +0.24 |
| putamen izquierdo · dMSN | +0.87 | +0.80 | +0.37 | +0.67 |
| putamen izquierdo · iMSN | +0.88 | +1.07 | +0.64 | +0.75 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (8 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 8.1 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 170.292 | 0.391 | 0.235 | -40.0 % | 83.0 % | 0.1 % |
| izquierdo (contexto sin error) | 170.261 | 0.405 | 0.362 | -10.6 % | 39.7 % | 5.6 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.33 → 2.58 (+2.25) | 0.41 → 2.54 (+2.12) |
| derecho (contexto + error) | Purkinje | 39.63 → 60.07 (+20.44) | 38.78 → 45.72 (+6.94) |
| derecho (contexto + error) | núcleo dentado | 25.62 → 22.16 (-3.46) | 27.25 → 29.88 (+2.63) |
| izquierdo (contexto sin error) | granulosas | 0.30 → 2.80 (+2.50) | 0.31 → 2.85 (+2.55) |
| izquierdo (contexto sin error) | Purkinje | 39.89 → 59.74 (+19.85) | 41.20 → 59.14 (+17.95) |
| izquierdo (contexto sin error) | núcleo dentado | 25.13 → 20.72 (-4.41) | 26.02 → 26.60 (+0.57) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 8 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 13.214 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 0.92 | 1.15 | 1.01 | 8.9 | 3.5 | 26.98 | — | — |
| fisostigmina (más acetilcolina) | 3.29 | 1.35 | 2.50 | 14.9 | 4.9 | 65.28 | 31.69 | ×2.06 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.15 | 0.46 | 8.7 | 2.7 | 10.83 | 20.33 | ×0.53 |
| sin locus coeruleus (sin noradrenalina) | 0.78 | 0.01 | 0.49 | 4.9 | 2.2 | 8.93 | 19.83 | ×0.45 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
