# Ritmo beta del subtalámico y del pálido externo · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (450 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (500 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 20.54 (20.37 a 20.68) | 21.02 (20.83 a 21.19) | **+2 %** | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 27.0 (26.4 a 27.6) | 27.6 (27.2 a 28.0) | +0.6 Hz | ↓ ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 2.02 (1.10 a 3.18) | 8.37 (7.15 a 9.65) | **+315 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 77.7 (49.2 a 94.4) | 89.9 (78.1 a 101.9) | +16 % | ↓ ↑ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 18.9 (16.3 a 22.5) | 23.6 (19.6 a 28.6) | +25 % | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.78 (0.67 a 0.84) | 0.74 (0.70 a 0.78) | -5 % | ↓ ↑ ↓ ↓ |

### globo pálido externo (1.000 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 40.52 (40.32 a 40.76) | 37.64 (37.46 a 37.89) | **-7 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.1 (26.4 a 27.6) | 27.7 (27.2 a 28.2) | +0.7 Hz | ↓ ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.22 (0.00 a 0.66) | 8.89 (5.54 a 10.5) | **+8.7 Hz²** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 50.4 (29.2 a 63.6) | 57.0 (49.4 a 65.3) | +13 % | ↓ ↑ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 25.0 (22.6 a 27.5) | 36.7 (32.6 a 39.5) | **+47 %** | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.66 (0.52 a 0.74) | 0.55 (0.51 a 0.59) | -16 % | ↓ ↓ ↓ ↓ |

### corteza motora · capa 5 (10.114 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.17 (4.06 a 4.30) | 4.18 (4.06 a 4.26) | +0 % | ↑ ↑ ↓ ↑ |
| frecuencia del pico (Hz) | 17.6 (15.0 a 24.0) | 12.1 (8.0 a 24.2) | -5.5 Hz | ↓ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 3.41 (2.13 a 5.05) | 5.04 (3.99 a 5.98) | +48 % | ↑ ↑ ↓ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 7.86 (5.73 a 11.8) | 8.53 (7.42 a 10.1) | +9 % | ↑ ↑ ↓ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 2.58 (1.64 a 3.83) | 3.24 (2.54 a 3.71) | +26 % | ↑ ↑ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.57 (0.49 a 0.63) | 0.51 (0.47 a 0.53) | -11 % | ↓ ↑ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico oscila a 27.0 Hz y el pálido externo a 27.1 Hz, y entre 13 y 30 Hz está el 78 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.0 a 27.6 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 77.7 a 89.9 Hz² (+16 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 50.4 a 57.0 Hz² (+13 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 7.86 a 8.53 Hz² (+9 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** Cambia con claridad: núcleo subtalámico, por debajo de 13 Hz: de 2.02 a 8.37 Hz²; globo pálido externo, por debajo de 13 Hz: de 0.22 a 8.89 Hz²; globo pálido externo, entre 30 y 100 Hz: de 25.0 a 36.7 Hz².
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
