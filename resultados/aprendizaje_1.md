# Aprendizaje biológico · escala 1

Red de 8.000.000 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (6 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | +0.20 | +19.6 | -12.2 | +7.7 | -3.4 | +5.3 | -1.8 | +5.0 | -2.4 |
| sin consecuencia | -0.03 | +0.0 | +0.8 | +1.5 | +0.0 | +0.9 | +0.4 | +0.2 | +0.8 |
| castigo (amargo) | -0.24 | -7.9 | +12.7 | -0.1 | +1.6 | -0.8 | +2.0 | -1.6 | +3.3 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.75 | -22.0 | +44.9 | -11.8 | +21.9 | -7.0 | +8.1 | -8.9 | +17.4 |
| recompensa, sin neuronas de dopamina | -0.81 | -8.7 | +56.7 | -3.8 | +37.9 | -2.4 | -7.6 | -2.4 | +17.8 |
| recompensa, traza de elegibilidad corta | +0.13 | +4.3 | -3.0 | +1.0 | -0.2 | +0.9 | -0.1 | +1.1 | -0.3 |
| sin consecuencia, traza de elegibilidad corta | -0.02 | +1.8 | -1.2 | +0.1 | +0.3 | +0.3 | +0.1 | +0.4 | +0.0 |
| recompensa, sin rafe dorsal | +0.38 | +15.0 | -9.5 | +8.8 | -3.2 | +5.2 | -2.1 | +5.6 | -2.7 |
| sin consecuencia, sin rafe dorsal | +0.10 | +9.2 | -6.6 | +6.5 | -2.8 | +3.1 | -1.4 | +3.6 | -2.0 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.377, D2 0.584.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.349, D2 0.605.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.409, D2 0.498.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.400, D2 0.520.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×3.24, señal -0.75.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.64 | 985 | +19.58 | +6.16 | 0.31 |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.65 | 180 | +2.48 | +0.91 | 0.36 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +5.85 | +2.34 | 0.40 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.90 | +0.97 | +0.79 | +0.88 |
| putamen derecho · iMSN | +0.93 | +0.44 | +0.58 | +0.95 |
| putamen izquierdo · dMSN | +0.84 | +1.12 | +0.86 | +0.99 |
| putamen izquierdo · iMSN | +0.53 | +0.70 | +0.64 | +0.66 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (6 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 10.0 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 3.456.000 | 0.326 | 0.227 | -30.4 % | 68.0 % | 0.0 % |
| izquierdo (contexto sin error) | 3.456.000 | 0.335 | 0.311 | -7.1 % | 27.4 % | 6.5 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.08 → 1.13 (+1.05) | 0.13 → 1.10 (+0.97) |
| derecho (contexto + error) | Purkinje | 38.30 → 48.39 (+10.09) | 37.90 → 44.15 (+6.25) |
| derecho (contexto + error) | núcleo dentado | 24.32 → 28.40 (+4.07) | 25.17 → 32.68 (+7.51) |
| izquierdo (contexto sin error) | granulosas | 0.27 → 1.81 (+1.55) | 0.34 → 2.12 (+1.78) |
| izquierdo (contexto sin error) | Purkinje | 40.40 → 52.42 (+12.02) | 40.28 → 52.11 (+11.83) |
| izquierdo (contexto sin error) | núcleo dentado | 26.62 → 24.34 (-2.28) | 27.72 → 29.16 (+1.44) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 6 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 265.240 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 1.28 | 1.22 | 1.25 | 12.4 | 4.5 | 32.67 | — | — |
| fisostigmina (más acetilcolina) | 4.35 | 1.38 | 2.99 | 18.6 | 5.5 | 75.73 | 33.37 | ×2.27 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.11 | 0.44 | 12.1 | 3.8 | 10.60 | 22.55 | ×0.47 |
| sin locus coeruleus (sin noradrenalina) | 0.69 | 0.01 | 0.42 | 5.0 | 2.7 | 8.80 | 19.05 | ×0.46 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
