# Ritmo beta del subtalámico y del pálido externo · escala 0.05

Red de 400.176 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (22 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (24 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 20.27 (20.11 a 20.59) | 21.40 (21.22 a 21.66) | **+6 %** | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 26.8 (26.4 a 27.8) | 27.6 (26.0 a 28.8) | +0.8 Hz | ↑ ↑ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 94.1 (71.3 a 105.5) | 115.2 (75.7 a 135.4) | +22 % | ↑ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 41.2 (28.4 a 53.3) | 62.1 (51.7 a 81.1) | +51 % | ↑ ↑ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.77 (0.71 a 0.87) | 0.70 (0.65 a 0.76) | -9 % | ↓ ↓ ↑ ↓ |

### globo pálido externo (50 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 39.65 (39.54 a 39.72) | 36.39 (36.13 a 36.68) | **-8 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.3 (26.6 a 28.4) | 29.1 (27.8 a 30.0) | +1.7 Hz | ↑ ↑ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 55.6 (40.7 a 64.1) | 72.1 (48.9 a 91.9) | +30 % | ↑ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 117.5 (108.2 a 122.9) | 150.9 (143.3 a 158.6) | **+28 %** | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.35 (0.31 a 0.37) | 0.33 (0.25 a 0.40) | -5 % | ↑ ↓ ↑ ↓ |

### corteza motora · capa 5 (504 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.10 (3.95 a 4.17) | 4.05 (3.97 a 4.09) | -1 % | ↓ ↓ ↓ ↑ |
| frecuencia del pico (Hz) | 17.5 (14.8 a 23.4) | 15.9 (9.2 a 25.8) | -1.6 Hz | ↓ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 2.33 (2.03 a 2.87) | 1.91 (1.57 a 2.39) | -18 % | ↓ ↓ ↓ ↓ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 4.08 (3.36 a 4.54) | 3.97 (3.27 a 4.35) | -3 % | ↓ ↑ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 2.13 (1.90 a 2.44) | 2.13 (1.98 a 2.49) | -0 % | ↓ ↑ ↑ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.48 (0.44 a 0.52) | 0.50 (0.46 a 0.54) | +4 % | ↓ ↓ ↑ ↑ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico oscila a 26.8 Hz y el pálido externo a 27.3 Hz, y entre 13 y 30 Hz está el 77 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 26.8 a 27.6 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 94.1 a 115.2 Hz² (+22 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 55.6 a 72.1 Hz² (+30 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 4.08 a 3.97 Hz² (-3 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** Cambia con claridad: globo pálido externo, entre 30 y 100 Hz: de 117.5 a 150.9 Hz².
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
