# Desarrollo de la red · escala 0.1

- Neuronas: **801.409** (1.568 receptoras, 163.167 dinámicas, 636.674 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **18.349.156** (corteza 10.640.008, cerebelo 7.364.746, resto 344.402).
- Máximo durante la sobreproducción: 21.661.375.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 38 s el desarrollo, 52 s hasta el adulto, 69 s en total (12 hilos, 245 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.1.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 17.934 | 81.3 | 7.84 | 40.53 | 4.53 | 118.5 | 0.77 |
| 3.0 | 20.135 | 91.2 | 5.43 | 34.89 | 7.49 | 97.8 | 0.61 |
| 4.5 | 20.678 | 93.7 | 2.87 | 24.45 | 7.15 | 70.1 | 0.60 |
| 6.0 | 20.883 | 94.6 | 1.30 | 15.14 | 7.27 | 54.0 | 0.70 |
| 7.5 | 21.030 | 95.3 | 1.31 | 11.04 | 5.39 | 48.9 | 0.86 |
| 9.0 | 21.200 | 96.1 | 2.46 | 10.06 | 4.66 | 41.5 | 0.93 |
| 10.5 | 21.355 | 96.8 | 3.19 | 8.09 | 3.31 | 41.7 | 0.93 |
| 12.0 | 21.452 | 97.2 | 3.68 | 8.91 | 8.12 | 40.2 | 0.89 |
| 13.5 | 21.517 | 97.5 | 3.02 | 7.23 | 3.10 | 39.9 | 0.88 |
| 15.0 | 21.558 | 97.7 | 3.10 | 8.81 | 6.00 | 40.7 | 0.89 |
| 16.5 | 21.606 | 97.9 | 3.00 | 8.59 | 3.47 | 37.2 | 0.89 |
| 18.0 | 21.624 | 98.0 | 3.00 | 8.51 | 3.61 | 42.7 | 0.91 |
| 19.5 | 21.661 | 98.1 | 3.40 | 9.64 | 4.79 | 38.6 | 0.90 |
| 21.0 | 21.330 | 99.2 | 2.60 | 6.48 | 3.88 | 38.4 | 0.92 |
| 22.5 | 20.786 | 100.1 | 3.16 | 8.81 | 4.67 | 41.3 | 0.95 |
| 24.0 | 19.963 | 99.6 | 2.76 | 6.66 | 2.89 | 37.6 | 0.95 |
| 25.5 | 19.402 | 100.4 | 2.53 | 7.66 | 2.13 | 38.1 | 0.99 |
| 27.0 | 18.553 | 99.7 | 3.02 | 8.96 | 4.53 | 37.8 | 1.00 |
| 28.5 | 18.424 | 99.8 | 3.22 | 8.94 | 5.30 | 41.8 | 1.00 |
| 30.0 | 18.347 | 99.4 | 3.05 | 6.66 | 4.48 | 39.8 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.55 | 3.09 |
| corteza · interneuronas | 8.18 | 6.75 |
| tálamo · relevo | 10.71 | 8.00 |
| tálamo · reticular | 11.41 | 10.00 |
| estriado · vía directa (D1) | 1.56 | 1.00 |
| estriado · vía indirecta (D2) | 1.07 | 1.00 |
| pálido externo | 40.27 | 40.00 |
| subtalámico | 21.83 | 20.00 |
| salida GB (GPi/SNr) | 59.93 | 60.00 |
| dopamina (SNc/ATV) | 4.47 | 4.00 |
| serotonina (rafe) | 1.93 | 1.50 |
| noradrenalina (LC) | 2.39 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.64 | 4.00 |
| histamina y orexina | 3.46 | 3.00 |
| hipocampo · principales | 2.66 | 1.65 |
| amígdala | 5.21 | 3.87 |
| hipotálamo | 5.41 | 4.92 |
| mesencéfalo | 4.74 | 4.47 |
| protuberancia y bulbo | 4.11 | 4.00 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 40.86 | 40.00 |
| cerebelo · núcleos profundos | 25.33 | 25.00 |
| oliva inferior | 0.90 | 1.00 |
| salida · motoneuronas | 3.54 | 3.38 |
| salida · autónoma | 2.72 | 3.00 |
| salida · neuroendocrina | 2.02 | 2.00 |
| entradas (receptoras) | 5.70 | — |

![raster](raster_0.1.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.37**.
- Pico del espectro: **4.2 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.32**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.05 |
| delta (1-4) | 0.18 |
| theta (4-8) | 0.31 |
| alfa (8-13) | 0.21 |
| beta (13-30) | 0.19 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.1.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 5.518.709 | 1.00 |
| stdp | 7.514.601 | 0.56 |
| dopamina_D1 | 44.078 | 0.45 |
| dopamina_D2 | 44.088 | 0.49 |
| cerebelo | 2.877.576 | 0.43 |
| inhibitoria | 2.350.104 | 0.87 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.07 | 1.11 | 1.29 | 1.18 | 1.17 | 1.00 | 1.00 | 0.81 | 1.06 | 1.08 | 1.04 | 1.10 | 1.02 |
