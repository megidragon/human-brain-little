# Desarrollo de la red · escala 0.25

- Neuronas: **2.000.691** (3.908 receptoras, 405.101 dinámicas, 1.591.682 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **45.538.659** (corteza 26.604.838, cerebelo 18.099.051, resto 834.770).
- Máximo durante la sobreproducción: 53.969.703.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 56 s el desarrollo, 78 s hasta el adulto, 105 s en total (12 hilos, 601 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.25.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 45.259 | 82.7 | 7.55 | 41.13 | 4.18 | 118.3 | 0.77 |
| 3.0 | 50.587 | 92.5 | 5.19 | 33.92 | 4.15 | 98.6 | 0.62 |
| 4.5 | 51.862 | 94.8 | 2.96 | 23.04 | 7.38 | 71.4 | 0.61 |
| 6.0 | 52.217 | 95.5 | 0.91 | 13.19 | 7.95 | 57.4 | 0.73 |
| 7.5 | 52.516 | 96.0 | 1.09 | 10.50 | 5.53 | 47.4 | 0.91 |
| 9.0 | 53.001 | 96.9 | 3.12 | 10.28 | 5.89 | 41.4 | 0.93 |
| 10.5 | 53.342 | 97.5 | 3.28 | 6.70 | 3.20 | 43.4 | 0.92 |
| 12.0 | 53.542 | 97.9 | 3.51 | 7.29 | 4.17 | 39.9 | 0.90 |
| 13.5 | 53.707 | 98.2 | 3.31 | 7.68 | 2.86 | 40.7 | 0.88 |
| 15.0 | 53.777 | 98.3 | 2.82 | 7.67 | 3.21 | 38.7 | 0.89 |
| 16.5 | 53.877 | 98.5 | 3.21 | 10.42 | 5.16 | 38.1 | 0.90 |
| 18.0 | 53.908 | 98.5 | 3.31 | 9.76 | 8.97 | 40.4 | 0.87 |
| 19.5 | 53.970 | 98.7 | 2.90 | 6.90 | 4.22 | 39.3 | 0.88 |
| 21.0 | 52.986 | 99.5 | 2.44 | 6.78 | 3.01 | 35.6 | 0.91 |
| 22.5 | 51.621 | 100.3 | 2.44 | 7.50 | 2.96 | 41.6 | 0.99 |
| 24.0 | 49.550 | 99.8 | 2.87 | 7.47 | 2.22 | 36.7 | 1.00 |
| 25.5 | 48.163 | 100.6 | 3.30 | 9.76 | 4.42 | 38.9 | 1.00 |
| 27.0 | 46.034 | 99.9 | 2.22 | 5.50 | 2.10 | 40.2 | 1.02 |
| 28.5 | 45.725 | 100.0 | 3.23 | 8.99 | 2.56 | 40.4 | 1.05 |
| 30.0 | 45.531 | 99.6 | 3.46 | 9.43 | 6.18 | 39.6 | 1.02 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.17 | 3.09 |
| corteza · interneuronas | 6.64 | 6.75 |
| tálamo · relevo | 7.93 | 8.00 |
| tálamo · reticular | 9.47 | 10.00 |
| estriado · vía directa (D1) | 0.97 | 1.00 |
| estriado · vía indirecta (D2) | 0.97 | 1.00 |
| pálido externo | 40.14 | 40.00 |
| subtalámico | 19.75 | 20.00 |
| salida GB (GPi/SNr) | 60.04 | 60.00 |
| dopamina (SNc/ATV) | 3.59 | 4.00 |
| serotonina (rafe) | 1.41 | 1.50 |
| noradrenalina (LC) | 1.86 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 3.84 | 4.00 |
| histamina y orexina | 3.03 | 3.00 |
| hipocampo · principales | 1.00 | 1.65 |
| amígdala | 3.64 | 3.87 |
| hipotálamo | 4.69 | 5.00 |
| mesencéfalo | 5.65 | 5.02 |
| protuberancia y bulbo | 4.36 | 4.43 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 38.84 | 40.00 |
| cerebelo · núcleos profundos | 25.24 | 25.00 |
| oliva inferior | 0.99 | 1.00 |
| salida · motoneuronas | 3.89 | 3.37 |
| salida · autónoma | 3.12 | 3.00 |
| salida · neuroendocrina | 2.09 | 2.00 |
| entradas (receptoras) | 5.66 | — |

![raster](raster_0.25.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.45**.
- Pico del espectro: **4.4 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.15**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.03 |
| delta (1-4) | 0.20 |
| theta (4-8) | 0.32 |
| alfa (8-13) | 0.23 |
| beta (13-30) | 0.16 |
| gamma baja (30-50) | 0.06 |

![espectro](espectro_0.25.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 13.853.094 | 1.00 |
| stdp | 18.792.984 | 0.56 |
| dopamina_D1 | 110.159 | 0.44 |
| dopamina_D2 | 110.196 | 0.50 |
| cerebelo | 6.798.365 | 0.40 |
| inhibitoria | 5.873.861 | 0.86 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.90 | 0.87 | 0.92 | 0.96 | 1.00 | 1.02 | 0.99 | 1.03 | 1.13 | 1.04 | 1.03 | 0.98 | 1.00 |
