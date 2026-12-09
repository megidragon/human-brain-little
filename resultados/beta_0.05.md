# Ritmo beta del subtalámico y del pálido externo · escala 0.05

Red de 400.148 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (22 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (24 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 20.07 (19.79 a 20.25) | 20.79 (20.42 a 21.08) | **+4 %** | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 27.1 (25.6 a 28.6) | 26.6 (25.8 a 27.8) | -0.5 Hz | ↑ ↓ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 109.9 (88.9 a 128.5) | 91.4 (77.4 a 102.2) | -17 % | ↓ ↓ ↓ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 24.9 (1.49 a 44.0) | 50.1 (43.4 a 54.3) | +101 % | ↑ ↑ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.95 (0.78 a 1.19) | 0.70 (0.66 a 0.74) | **-26 %** | ↓ ↓ ↓ ↓ |

### globo pálido externo (50 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 40.04 (39.89 a 40.21) | 37.01 (36.73 a 37.24) | **-8 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.2 (26.2 a 28.6) | 28.4 (26.8 a 30.6) | +1.2 Hz | ↑ ↑ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 68.5 (56.2 a 83.5) | 52.5 (39.3 a 59.2) | -23 % | ↓ ↓ ↓ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 112.7 (94.8 a 122.0) | 129.1 (110.9 a 153.0) | +15 % | ↓ ↑ ↑ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.42 (0.35 a 0.50) | 0.31 (0.24 a 0.37) | -26 % | ↓ ↓ ↓ ↓ |

### corteza motora · capa 5 (504 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.10 (4.01 a 4.27) | 4.09 (3.97 a 4.17) | -0 % | ↑ ↑ ↓ ↓ |
| frecuencia del pico (Hz) | 15.6 (12.6 a 19.2) | 12.3 (6.6 a 15.4) | -3.2 Hz | ↑ ↓ = ↓ |
| potencia por debajo de 13 Hz (Hz²) | 2.07 (1.76 a 2.45) | 2.43 (2.36 a 2.47) | +17 % | ↑ ↓ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 4.38 (3.80 a 4.93) | 4.18 (4.05 a 4.37) | -5 % | ↑ ↓ ↓ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 1.96 (1.75 a 2.20) | 1.94 (1.74 a 2.08) | -1 % | ↓ ↓ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.52 (0.50 a 0.54) | 0.49 (0.48 a 0.51) | -6 % | ↑ ↓ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico oscila a 27.1 Hz y el pálido externo a 27.2 Hz, y entre 13 y 30 Hz está el 95 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.1 a 26.6 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 109.9 a 91.4 Hz² (-17 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 68.5 a 52.5 Hz² (-23 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 4.38 a 4.18 Hz² (-5 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** En el subtalámico y el pálido externo nada cambia con claridad.
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
