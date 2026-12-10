# Ritmo beta del subtalámico y del pálido externo · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (450 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (500 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 21.90 (21.44 a 22.16) | 22.28 (21.92 a 22.51) | +2 % | ↑ ↓ ↑ ↑ |
| frecuencia del pico (Hz) | 27.2 (26.8 a 27.4) | 27.8 (27.4 a 28.2) | +0.6 Hz | ↑ ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 2.60 (1.81 a 3.36) | 9.69 (8.58 a 10.5) | **+272 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 124.7 (77.0 a 234.5) | 110.9 (87.3 a 128.8) | -11 % | ↑ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 30.4 (24.7 a 35.7) | 32.4 (23.2 a 39.4) | +7 % | ↑ ↓ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.77 (0.67 a 0.86) | 0.72 (0.69 a 0.76) | -5 % | ↓ ↓ ↓ ↑ |

### globo pálido externo (1.000 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 39.65 (39.43 a 40.01) | 36.46 (36.26 a 36.64) | **-8 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.4 (27.2 a 27.6) | 28.0 (27.6 a 28.2) | +0.6 Hz | ↑ ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.94 (0.46 a 1.13) | 12.4 (9.53 a 14.3) | **+11.4 Hz²** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 78.9 (49.1 a 150.0) | 78.6 (60.0 a 93.0) | -0 % | ↑ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 39.3 (33.8 a 48.5) | 46.7 (31.9 a 54.2) | +19 % | ↑ ↓ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.63 (0.50 a 0.80) | 0.57 (0.50 a 0.63) | -9 % | ↓ ↓ ↓ ↑ |

### corteza motora · capa 5 (10.108 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.38 (4.26 a 4.55) | 4.29 (4.18 a 4.44) | -2 % | ↓ ↓ ↑ ↓ |
| frecuencia del pico (Hz) | 15.7 (15.4 a 15.8) | 18.1 (8.4 a 24.2) | +2.4 Hz | ↑ ↑ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 4.16 (3.80 a 4.33) | 5.77 (4.52 a 7.07) | **+39 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 11.1 (8.93 a 13.3) | 10.8 (8.51 a 11.6) | -3 % | ↓ ↓ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 3.53 (2.55 a 4.43) | 4.40 (3.12 a 5.44) | +25 % | ↓ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.59 (0.56 a 0.62) | 0.52 (0.48 a 0.55) | **-12 %** | ↓ ↓ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico oscila a 27.2 Hz y el pálido externo a 27.4 Hz, y entre 13 y 30 Hz está el 77 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.2 a 27.8 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 124.7 a 110.9 Hz² (-11 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 78.9 a 78.6 Hz² (-0 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 11.1 a 10.8 Hz² (-3 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** Cambia con claridad: núcleo subtalámico, por debajo de 13 Hz: de 2.60 a 9.69 Hz²; globo pálido externo, por debajo de 13 Hz: de 0.94 a 12.4 Hz².
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
