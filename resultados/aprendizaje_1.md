# Aprendizaje biológico · escala 1

Red de 8.000.000 neuronas. Cableado y homeostasis congelados para que lo único que cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: ninguna sinapsis «conoce» el objetivo del experimento.

## A) Dopamina: el tercer factor del aprendizaje por refuerzo

Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa (receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.

**Protocolo** (6 ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía «inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra y del área tegmental ventral cuando el sabor llega por las vías gustativas.

### Cambio del peso medio de cada vía (%)

| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 | Lejana D1 | Lejana D2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| recompensa (dulce) | +0.12 | +11.0 | -5.8 | +0.1 | +1.8 | +1.9 | +0.1 | +2.5 | -0.1 |
| sin consecuencia | -0.04 | +2.4 | -1.1 | -2.7 | +5.1 | +0.3 | +0.6 | -0.2 | +2.0 |
| castigo (amargo) | -0.24 | -2.6 | +4.9 | -5.9 | +12.1 | -1.0 | +1.7 | -2.5 | +6.2 |
| ráfaga de serotonina (estimulación del rafe dorsal) | -0.80 | -18.0 | +29.9 | -13.3 | +29.2 | -3.1 | +1.8 | -8.1 | +18.9 |
| recompensa, sin neuronas de dopamina | -0.82 | -3.8 | +43.6 | -3.2 | +35.9 | -0.5 | -4.6 | -1.9 | +22.8 |
| recompensa, traza de elegibilidad corta | +0.13 | +2.9 | -1.8 | -0.4 | +1.2 | +0.4 | +0.2 | +0.6 | +0.2 |
| sin consecuencia, traza de elegibilidad corta | -0.09 | +1.1 | -0.5 | -0.3 | +0.7 | +0.2 | +0.2 | +0.0 | +0.5 |
| recompensa, sin rafe dorsal | +0.33 | +9.6 | -4.1 | +3.5 | -1.5 | +3.0 | -0.8 | +4.0 | -1.5 |
| sin consecuencia, sin rafe dorsal | +0.08 | +5.5 | -2.8 | +1.5 | -0.9 | +1.6 | -0.5 | +1.9 | -0.8 |

¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina (la mitad de su aumento fásico).

Vías medidas:

- **inmediata**: M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia); peso medio inicial (w / w_max): D1 0.352, D2 0.608.
- **retrasada**: M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia); peso medio inicial (w / w_max): D1 0.347, D2 0.614.
- **vecina**: área motora suplementaria → putamen (mismas neuronas diana, sin estimular); peso medio inicial (w / w_max): D1 0.407, D2 0.485.
- **lejana**: prefrontal dorsolateral → caudado (otro territorio, sin estimular); peso medio inicial (w / w_max): D1 0.392, D2 0.516.

### Los dos papeles de la serotonina

**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de dopamina no cambien su disparo: serotonina del putamen ×3.26, señal -0.80.

**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.

| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |
|---|---:|---:|---:|---:|---:|
| rafe intacto | 1.64 | 986 | +8.55 | +2.81 | 0.33 |
| rafe intacto, traza acortada a 180 ms (contrafactual) | 1.63 | 180 | +1.74 | -0.05 | -0.03 |
| sin rafe dorsal (lesión) | 0.01 | 180 | +4.07 | +2.06 | 0.51 |

La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la que solo se acorta la vida de la traza al valor que tendría sin serotonina (180 ms); aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» de la primera tabla), de modo que ahí se mezclan los dos papeles.

### Consecuencia funcional

Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el aprendizaje congelado, antes y después del entrenamiento (5 pulsos).

| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |
|---|---:|---:|---:|---:|
| putamen derecho · dMSN | +0.68 | +0.56 | +0.63 | +0.54 |
| putamen derecho · iMSN | +0.68 | +0.22 | +0.31 | +0.54 |
| putamen izquierdo · dMSN | +0.66 | +0.56 | +0.52 | +0.40 |
| putamen izquierdo · iMSN | +0.49 | +0.72 | +0.49 | +0.92 |

## B) Cerebelo: la fibra trepadora enseña

Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.

**Protocolo** (6 ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia el mismo hemisferio; durante el emparejamiento la oliva dispara a 9.0 Hz); contexto Y = núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo hacen de experimento y de control en la misma simulación.

| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |
|---|---:|---:|---:|---:|---:|---:|
| derecho (contexto + error) | 3.456.000 | 0.317 | 0.252 | -20.3 % | 49.1 % | 0.0 % |
| izquierdo (contexto sin error) | 3.456.000 | 0.316 | 0.307 | -2.6 % | 17.9 % | 7.4 % |

¹ Sinapsis cuyo peso relativo cambió más de 0,05.

Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):

| Hemisferio | Lectura | Antes | Después |
|---|---|---|---|
| derecho (contexto + error) | granulosas | 0.07 → 0.74 (+0.67) | 0.10 → 0.82 (+0.72) |
| derecho (contexto + error) | Purkinje | 37.91 → 45.39 (+7.48) | 38.38 → 44.75 (+6.37) |
| derecho (contexto + error) | núcleo dentado | 24.16 → 27.99 (+3.83) | 25.17 → 29.86 (+4.69) |
| izquierdo (contexto sin error) | granulosas | 0.27 → 1.79 (+1.52) | 0.38 → 2.16 (+1.78) |
| izquierdo (contexto sin error) | Purkinje | 39.35 → 52.47 (+13.13) | 39.83 → 51.67 (+11.84) |
| izquierdo (contexto sin error) | núcleo dentado | 25.91 → 24.92 (-0.99) | 26.94 → 28.63 (+1.68) |

## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical

La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.

**Protocolo**: 6 tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a sinapsis, los 264.800 contactos con STDP del tálamo auditivo y de la corteza auditiva primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el cociente entre ambas aísla el efecto de la puerta.

| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 1.09 | 1.13 | 1.11 | 11.6 | 4.6 | 28.71 | — | — |
| fisostigmina (más acetilcolina) | 4.20 | 1.44 | 2.96 | 18.9 | 5.8 | 76.44 | 34.92 | ×2.19 |
| sin núcleo basal de Meynert (sin acetilcolina cortical) | 0.00 | 1.02 | 0.41 | 11.3 | 3.9 | 10.61 | 24.36 | ×0.44 |
| sin locus coeruleus (sin noradrenalina) | 0.60 | 0.01 | 0.37 | 4.8 | 2.7 | 7.80 | 18.52 | ×0.42 |

Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la fórmula aplicada a las medias de la tabla.
