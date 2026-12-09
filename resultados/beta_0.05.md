# Ritmo beta del subtalámico y del pálido externo · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (22 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (24 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 20.18 (19.72 a 20.63) | 20.87 (20.47 a 21.42) | +3 % | ↑ ↑ ↑ ↑ |
| frecuencia del pico (Hz) | 26.8 (26.4 a 27.8) | 27.5 (25.8 a 30.0) | +0.7 Hz | = ↓ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 106.1 (60.3 a 137.9) | 101.5 (81.5 a 125.3) | -4 % | ↓ ↑ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 42.7 (28.8 a 51.0) | 53.1 (28.4 a 81.1) | +24 % | ↑ ↓ ↓ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.78 (0.62 a 0.90) | 0.72 (0.61 a 0.90) | -7 % | ↓ ↑ ↑ ↓ |

### globo pálido externo (50 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 40.13 (39.94 a 40.21) | 37.35 (37.20 a 37.56) | **-7 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 26.8 (26.4 a 27.8) | 28.2 (25.8 a 32.8) | +1.4 Hz | = ↓ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.00 (0.00 a 0.00) | 0.00 (0.00 a 0.00) | +0.0 Hz² | = = = = |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 66.2 (34.2 a 89.5) | 67.7 (56.3 a 76.4) | +2 % | ↓ ↑ ↑ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 131.1 (119.3 a 148.1) | 139.1 (125.9 a 154.6) | +6 % | ↓ ↓ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.36 (0.23 a 0.41) | 0.34 (0.28 a 0.38) | -4 % | ↓ ↑ ↓ ↓ |

### corteza motora · capa 5 (504 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 3.88 (3.70 a 4.00) | 3.77 (3.58 a 3.85) | -3 % | ↓ ↑ ↓ ↓ |
| frecuencia del pico (Hz) | 19.1 (15.8 a 23.2) | 18.5 (11.2 a 23.4) | -0.6 Hz | ↓ ↓ ↑ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 1.66 (1.52 a 1.89) | 1.83 (1.74 a 1.94) | +10 % | ↑ ↑ ↓ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 3.57 (3.11 a 4.17) | 2.99 (2.43 a 3.43) | -16 % | ↓ ↑ ↓ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 1.76 (1.46 a 2.01) | 1.58 (1.39 a 1.77) | -11 % | ↓ ↓ ↓ ↓ |
| fracción de la potencia entre 13 y 30 Hz | 0.51 (0.48 a 0.54) | 0.47 (0.44 a 0.49) | -8 % | ↓ ↑ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico y el pálido externo oscilan a la misma frecuencia, 26.8 Hz, y entre 13 y 30 Hz está el 78 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 26.8 a 27.5 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: de 106.1 a 101.5 Hz² (-4 %), sin separarse de lo que varía de una repetición a otra; globo pálido externo: de 66.2 a 67.7 Hz² (+2 %), sin separarse de lo que varía de una repetición a otra; corteza motora · capa 5: de 3.57 a 2.99 Hz² (-16 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** En el subtalámico y el pálido externo nada cambia con claridad.
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
