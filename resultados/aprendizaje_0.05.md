# Aprendizaje biológico · escala 0.05

Red de 400.148 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (6 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | -0.04 | -3.5 | +9.5 | +0.9 | +1.9 | +0.6 | +2.3 | +0.7 | +2.3 |
| sin consecuencia | -0.19 | -3.3 | +9.5 | -2.4 | +5.2 | -0.0 | +2.7 | -0.3 | +2.9 |
| castigo (amargo) | -0.21 | -3.8 | +11.6 | -1.9 | +4.2 | +0.3 | +2.3 | +0.2 | +3.4 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.66 | -6.2 | +27.0 | -10.5 | +17.0 | -2.0 | +5.0 | -1.2 | +9.3 |
| recompensa, sin neuronas de dopamina | -0.76 | -2.7 | +36.6 | -4.5 | +31.8 | -0.6 | +7.0 | -0.4 | +21.2 |
| recompensa, traza de elegibilidad corta | +0.02 | -0.7 | +1.9 | +1.6 | -0.4 | +0.5 | +0.6 | +0.3 | +0.6 |
| sin consecuencia, traza de elegibilidad corta | -0.16 | -1.0 | +2.2 | +0.3 | +0.9 | +0.2 | +0.4 | +0.1 | +0.7 |
| recompensa, sin rafe dorsal | +0.20 | +2.8 | -1.6 | +6.8 | -3.9 | +2.5 | -0.5 | +1.9 | -0.5 |
| sin consecuencia, sin rafe dorsal | +0.05 | +0.8 | +0.1 | +5.4 | -2.9 | +1.5 | +0.1 | +1.3 | -0.0 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.334, D2 0.626.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.332, D2 0.649.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.387, D2 0.485.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.375, D2 0.513.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×2.61, señal -0.66.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.44 | 862 | -0.24 | +3.31 | nan |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.41 | 180 | +0.31 | +1.30 | 4.12 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +2.01 | +1.46 | 0.73 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.50 | +0.43 | +0.50 | +0.02 |
| putamen derecho · iMSN | +0.62 | +1.29 | +1.13 | +0.42 |
| putamen izquierdo · dMSN | +0.87 | +0.84 | +0.46 | +0.52 |
| putamen izquierdo · iMSN | +1.42 | +1.20 | +1.01 | +0.85 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (6 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 9.4 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 170.264 | 0.388 | 0.244 | -37.2 % | 81.9 % | 0.0 % |
| izquierdo (contexto sin error) | 170.256 | 0.375 | 0.288 | -23.0 % | 60.6 % | 0.8 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.26 → 2.05 (+1.79) | 0.27 → 2.03 (+1.76) |
| derecho (contexto + error) | Purkinje | 39.22 → 58.63 (+19.41) | 38.00 → 47.32 (+9.31) |
| derecho (contexto + error) | núcleo dentado | 25.92 → 24.24 (-1.68) | 27.48 → 30.20 (+2.72) |
| izquierdo (contexto sin error) | granulosas | 0.32 → 2.07 (+1.76) | 0.30 → 2.27 (+1.97) |
| izquierdo (contexto sin error) | Purkinje | 40.95 → 56.72 (+15.77) | 39.51 → 52.88 (+13.37) |
| izquierdo (contexto sin error) | núcleo dentado | 25.23 → 25.04 (-0.19) | 24.40 → 25.20 (+0.80) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 6 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 13.250 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 1.12 | 1.31 | 1.20 | 10.3 | 3.8 | 27.55 | — | — |
| fisostigmina (más acetilcolina) | 3.58 | 1.32 | 2.64 | 14.8 | 4.9 | 65.94 | 30.94 | ×2.13 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.07 | 0.43 | 8.7 | 2.7 | 8.56 | 18.43 | ×0.46 |
| sin locus coeruleus (sin noradrenalina) | 0.78 | 0.01 | 0.47 | 4.9 | 2.2 | 8.49 | 17.56 | ×0.48 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
