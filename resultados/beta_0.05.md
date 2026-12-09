# Ritmo beta del subtalámico y del pálido externo · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (22 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (24 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 20.36 (20.26 a 20.48) | 21.00 (20.69 a 21.61) | **+3 %** | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 27.6 (26.0 a 29.6) | 27.2 (25.0 a 29.8) | -0.4 Hz | ↓ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 101.9 (69.2 a 123.9) | 112.5 (86.8 a 133.3) | +10 % | ↑ ↑ ↓ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 48.1 (27.1 a 61.8) | 49.5 (28.5 a 61.3) | +3 % | ↓ ↑ ↑ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.74 (0.59 a 0.90) | 0.75 (0.67 a 0.87) | +2 % | ↑ ↑ ↓ ↑ |

### globo pálido externo (50 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 39.69 (39.56 a 39.79) | 36.95 (36.86 a 36.98) | **-7 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.6 (26.0 a 29.6) | 28.4 (26.0 a 29.8) | +0.7 Hz | ↑ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 62.1 (32.4 a 82.9) | 63.4 (45.0 a 73.1) | +2 % | ↑ ↑ ↓ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 135.4 (120.3 a 147.1) | 146.4 (118.5 a 166.9) | +8 % | ↑ ↑ ↑ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.33 (0.24 a 0.41) | 0.32 (0.23 a 0.37) | -5 % | ↑ ↓ ↓ ↑ |

### corteza motora · capa 5 (504 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.08 (4.01 a 4.12) | 4.01 (3.88 a 4.13) | -2 % | ↑ ↑ ↓ ↓ |
| frecuencia del pico (Hz) | 14.3 (5.4 a 23.0) | 18.1 (12.6 a 24.0) | +3.8 Hz | ↓ ↑ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 2.21 (1.49 a 2.47) | 2.47 (2.14 a 3.00) | +12 % | ↑ ↓ ↓ ↓ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 4.32 (3.89 a 5.38) | 3.98 (3.71 a 4.19) | -8 % | ↑ ↓ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 1.96 (1.68 a 2.24) | 1.83 (1.58 a 2.13) | -7 % | ↑ ↓ ↓ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.51 (0.47 a 0.55) | 0.48 (0.45 a 0.50) | -5 % | ↓ ↓ ↑ ↑ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico y el pálido externo oscilan a la misma frecuencia, 27.6 Hz, y entre 13 y 30 Hz está el 74 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.6 a 27.2 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 101.9 a 112.5 Hz² (+10 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 62.1 a 63.4 Hz² (+2 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 4.32 a 3.98 Hz² (-8 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** En el subtalámico y el pálido externo nada cambia con claridad.
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
