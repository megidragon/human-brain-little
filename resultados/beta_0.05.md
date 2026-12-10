# Ritmo beta del subtalámico y del pálido externo · escala 0.05

Red de 400.176 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (22 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (24 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 21.17 (21.01 a 21.37) | 21.77 (21.58 a 21.93) | **+3 %** | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 26.6 (25.4 a 27.2) | 27.4 (27.0 a 27.8) | +0.9 Hz | = ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 110.6 (102.4 a 116.9) | 110.0 (101.5 a 123.9) | -1 % | ↓ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 56.8 (52.1 a 66.2) | 68.2 (49.2 a 84.5) | +20 % | ↑ ↑ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.72 (0.67 a 0.75) | 0.67 (0.63 a 0.75) | -6 % | ↓ ↓ ↑ ↓ |

### globo pálido externo (50 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 39.52 (39.41 a 39.72) | 36.24 (36.00 a 36.50) | **-8 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.6 (26.4 a 29.0) | 28.3 (27.8 a 29.0) | +0.8 Hz | ↑ ↑ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 66.2 (60.5 a 70.7) | 71.3 (65.3 a 87.4) | +8 % | ↓ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 125.9 (110.3 a 137.3) | 157.7 (136.3 a 194.7) | +25 % | ↑ ↑ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.38 (0.35 a 0.42) | 0.33 (0.31 a 0.34) | **-14 %** | ↓ ↓ ↓ ↓ |

### corteza motora · capa 5 (504 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.29 (4.15 a 4.40) | 4.14 (4.11 a 4.16) | -3 % | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 18.9 (15.4 a 25.4) | 19.8 (12.4 a 26.0) | +0.9 Hz | = ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 2.31 (1.74 a 2.93) | 1.98 (1.65 a 2.48) | -14 % | ↓ ↓ ↓ ↓ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 5.32 (4.82 a 5.77) | 4.27 (3.45 a 5.07) | -20 % | ↓ ↓ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 2.31 (2.04 a 2.66) | 2.13 (1.85 a 2.51) | -8 % | ↑ ↓ ↓ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.54 (0.47 a 0.57) | 0.51 (0.46 a 0.55) | -5 % | ↓ ↓ ↑ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico oscila a 26.6 Hz y el pálido externo a 27.6 Hz, y entre 13 y 30 Hz está el 72 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 26.6 a 27.4 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 110.6 a 110.0 Hz² (-1 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 66.2 a 71.3 Hz² (+8 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 5.32 a 4.27 Hz² (-20 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** En el subtalámico y el pálido externo nada cambia con claridad.
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
