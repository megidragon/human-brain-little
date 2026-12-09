# Ritmo beta del subtalámico y del pálido externo · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (450 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (500 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 21.54 (21.40 a 21.81) | 21.88 (21.72 a 22.01) | +2 % | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 27.1 (27.0 a 27.2) | 27.7 (27.2 a 28.0) | +0.6 Hz | ↑ ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 2.24 (1.93 a 2.97) | 7.17 (6.27 a 8.39) | **+220 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 100.8 (92.4 a 116.3) | 90.8 (77.4 a 105.0) | -10 % | ↓ ↓ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 25.5 (22.7 a 27.5) | 29.9 (23.6 a 36.3) | +17 % | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.78 (0.77 a 0.79) | 0.71 (0.70 a 0.72) | **-9 %** | ↓ ↓ ↓ ↓ |

### globo pálido externo (1.000 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 40.00 (39.83 a 40.15) | 37.09 (36.83 a 37.19) | **-7 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.2 (27.0 a 27.4) | 27.7 (27.2 a 28.0) | +0.5 Hz | ↑ ↑ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.80 (0.45 a 1.54) | 8.43 (6.96 a 10.3) | **+7.6 Hz²** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 64.8 (56.7 a 75.1) | 59.6 (53.6 a 65.2) | -8 % | ↓ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 32.6 (30.0 a 35.6) | 44.6 (41.1 a 47.7) | **+37 %** | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.66 (0.63 a 0.69) | 0.53 (0.50 a 0.56) | **-20 %** | ↓ ↓ ↓ ↓ |

### corteza motora · capa 5 (10.126 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.45 (4.37 a 4.51) | 4.33 (4.27 a 4.49) | -3 % | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 16.6 (15.2 a 19.4) | 17.4 (15.0 a 24.0) | +0.8 Hz | ↓ ↓ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 3.93 (3.11 a 4.64) | 4.29 (3.72 a 4.83) | +9 % | ↓ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 9.21 (7.93 a 11.3) | 8.63 (7.75 a 10.6) | -6 % | ↓ ↑ ↓ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 3.07 (2.49 a 3.49) | 3.22 (2.57 a 4.28) | +5 % | ↓ ↑ ↑ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.57 (0.54 a 0.59) | 0.54 (0.51 a 0.55) | -6 % | ↑ ↓ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico oscila a 27.1 Hz y el pálido externo a 27.2 Hz, y entre 13 y 30 Hz está el 78 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.1 a 27.7 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 100.8 a 90.8 Hz² (-10 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 64.8 a 59.6 Hz² (-8 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 9.21 a 8.63 Hz² (-6 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** Cambia con claridad: núcleo subtalámico, por debajo de 13 Hz: de 2.24 a 7.17 Hz²; globo pálido externo, por debajo de 13 Hz: de 0.80 a 8.43 Hz²; globo pálido externo, entre 30 y 100 Hz: de 32.6 a 44.6 Hz².
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
