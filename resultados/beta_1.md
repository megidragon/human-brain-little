# Ritmo beta del subtalámico y del pálido externo · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (450 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (500 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 22.33 (22.16 a 22.59) | 22.45 (21.97 a 22.80) | +1 % | ↓ ↓ ↑ ↑ |
| frecuencia del pico (Hz) | 27.7 (27.4 a 27.8) | 27.5 (27.2 a 27.8) | -0.2 Hz | ↓ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 3.42 (2.65 a 3.70) | 10.9 (10.2 a 11.6) | **+219 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 116.5 (83.2 a 148.2) | 107.1 (79.6 a 119.9) | -8 % | ↓ ↓ ↓ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 36.9 (32.7 a 41.4) | 38.6 (33.1 a 41.1) | +5 % | ↓ ↓ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.74 (0.65 a 0.80) | 0.68 (0.64 a 0.70) | -7 % | ↓ ↓ ↓ ↓ |

### globo pálido externo (1.000 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 39.82 (39.68 a 39.96) | 36.60 (36.15 a 36.82) | **-8 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.7 (27.4 a 27.8) | 27.9 (27.6 a 28.4) | +0.2 Hz | ↑ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 1.17 (0.97 a 1.35) | 12.8 (11.7 a 14.9) | **+993 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 71.8 (48.7 a 94.3) | 65.4 (44.7 a 77.7) | -9 % | ↓ ↓ ↓ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 43.1 (38.2 a 47.8) | 56.5 (48.6 a 61.5) | **+31 %** | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.61 (0.50 a 0.68) | 0.48 (0.41 a 0.52) | -21 % | ↓ ↓ ↓ ↓ |

### corteza motora · capa 5 (10.108 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.42 (4.37 a 4.47) | 4.41 (4.30 a 4.51) | -0 % | ↑ ↓ ↑ ↓ |
| frecuencia del pico (Hz) | 16.7 (15.4 a 19.8) | 10.2 (8.2 a 15.4) | -6.5 Hz | ↓ ↓ ↓ = |
| potencia por debajo de 13 Hz (Hz²) | 4.57 (4.18 a 4.94) | 6.72 (5.90 a 7.06) | **+47 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 10.0 (7.78 a 11.6) | 10.7 (10.3 a 11.1) | +7 % | ↓ ↑ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 3.42 (2.97 a 3.79) | 4.23 (3.23 a 6.17) | +24 % | ↑ ↑ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.55 (0.52 a 0.58) | 0.50 (0.46 a 0.51) | **-10 %** | ↓ ↓ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico y el pálido externo oscilan a la misma frecuencia, 27.7 Hz, y entre 13 y 30 Hz está el 74 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.7 a 27.5 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 116.5 a 107.1 Hz² (-8 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 71.8 a 65.4 Hz² (-9 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 10.0 a 10.7 Hz² (+7 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** Cambia con claridad: núcleo subtalámico, por debajo de 13 Hz: de 3.42 a 10.9 Hz²; globo pálido externo, por debajo de 13 Hz: de 1.17 a 12.8 Hz²; globo pálido externo, entre 30 y 100 Hz: de 43.1 a 56.5 Hz².
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
