# Ritmo beta del subtalámico y del pálido externo · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados. La pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al parkinsonismo?

Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta (450 neuronas de dopamina). Hay 4 repeticiones de cada condición, cada una con otra realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan 1.5 s y se registran 5 s de **todas** las espigas de cada población.

Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por repetición» da el sentido del cambio en cada una de las 4 parejas (mismo ruido de fondo, con y sin lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos los de la otra; con 4 repeticiones, eso ocurre por azar unas 3 veces de cada 100.

### núcleo subtalámico (500 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 21.20 (20.97 a 21.66) | 21.52 (21.37 a 21.64) | +2 % | ↑ ↓ ↑ ↑ |
| frecuencia del pico (Hz) | 27.5 (27.2 a 27.6) | 27.6 (26.6 a 28.2) | +0.1 Hz | ↓ ↑ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 2.75 (2.47 a 3.06) | 9.07 (6.81 a 13.2) | **+230 %** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 99.7 (86.0 a 124.5) | 72.5 (47.0 a 85.4) | **-27 %** | ↓ ↓ ↓ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 23.4 (18.2 a 27.9) | 29.8 (28.8 a 31.5) | **+27 %** | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.79 (0.74 a 0.82) | 0.64 (0.56 a 0.69) | **-19 %** | ↓ ↓ ↓ ↓ |

### globo pálido externo (1.000 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 40.21 (40.06 a 40.36) | 37.25 (36.86 a 37.58) | **-7 %** | ↓ ↓ ↓ ↓ |
| frecuencia del pico (Hz) | 27.5 (27.2 a 27.6) | 27.7 (27.2 a 28.2) | +0.2 Hz | ↑ ↓ ↓ ↑ |
| potencia por debajo de 13 Hz (Hz²) | 0.51 (0.00 a 0.99) | 11.4 (8.88 a 16.2) | **+10.9 Hz²** | ↑ ↑ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 63.1 (54.3 a 76.2) | 44.9 (27.9 a 53.6) | **-29 %** | ↓ ↓ ↓ ↓ |
| potencia entre 30 y 100 Hz (Hz²) | 29.7 (25.2 a 36.4) | 44.4 (40.4 a 46.7) | **+50 %** | ↑ ↑ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.67 (0.60 a 0.72) | 0.44 (0.36 a 0.49) | **-35 %** | ↓ ↓ ↓ ↓ |

### corteza motora · capa 5 (10.126 neuronas)

| Lectura | sano | lesión de la SNc | cambio | por repetición |
|---|---:|---:|---:|:---:|
| tasa media (Hz) | 4.26 (4.16 a 4.35) | 4.32 (4.09 a 4.52) | +2 % | ↑ ↓ ↓ ↑ |
| frecuencia del pico (Hz) | 17.3 (14.6 a 24.2) | 20.2 (8.4 a 24.4) | +2.9 Hz | ↑ ↑ ↑ ↓ |
| potencia por debajo de 13 Hz (Hz²) | 4.52 (3.75 a 5.09) | 5.95 (4.24 a 8.61) | +32 % | ↑ ↓ ↑ ↑ |
| potencia entre 13 y 30 Hz (beta) (Hz²) | 9.63 (8.07 a 10.6) | 10.6 (8.36 a 12.7) | +10 % | ↑ ↓ ↑ ↑ |
| potencia entre 30 y 100 Hz (Hz²) | 3.00 (2.16 a 3.46) | 4.45 (3.23 a 5.45) | +49 % | ↑ ↓ ↑ ↑ |
| fracción de la potencia entre 13 y 30 Hz | 0.56 (0.54 a 0.60) | 0.51 (0.47 a 0.54) | -10 % | ↓ ↓ ↓ ↓ |

## Lectura

- **El ritmo ya está en la red sana.** El subtalámico y el pálido externo oscilan a la misma frecuencia, 27.5 Hz, y entre 13 y 30 Hz está el 79 % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que la red tiene de por sí, no una consecuencia de la falta de dopamina.
- **Frecuencia tras la lesión.** El pico del subtalámico pasa de 27.5 a 27.6 Hz, un cambio que no se separa de lo que varía de una repetición a otra.
- **Potencia entre 13 y 30 Hz tras la lesión.** núcleo subtalámico: baja de 99.7 a 72.5 Hz² (-27 %); globo pálido externo: baja de 63.1 a 44.9 Hz² (-29 %); corteza motora · capa 5: de 9.63 a 10.6 Hz² (+10 %), sin separarse de lo que varía de una repetición a otra.
- **Fuera de esa banda.** Cambia con claridad: núcleo subtalámico, por debajo de 13 Hz: de 2.75 a 9.07 Hz²; núcleo subtalámico, entre 30 y 100 Hz: de 23.4 a 29.8 Hz²; globo pálido externo, por debajo de 13 Hz: de 0.51 a 11.4 Hz²; globo pálido externo, entre 30 y 100 Hz: de 29.7 a 44.4 Hz².
- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y 30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo. En el núcleo subtalámico y en el globo pálido externo, de hecho, baja.

La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por eso sus cifras no coinciden con las de aquí, que son la medida fina.
