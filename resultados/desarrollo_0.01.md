# Desarrollo de la red · escala 0.01

- Neuronas: **81.506** (396 receptoras, 17.388 dinámicas, 63.722 granulosas del cerebelo por eventos).
- Poblaciones: 1065 · proyecciones permitidas por el genoma: 9055.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **1.947.012** (corteza 1.065.912, cerebelo 829.613, resto 51.487).
- Máximo durante la sobreproducción: 2.274.008.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 49 s el desarrollo, 57 s hasta el adulto, 63 s en total (2 hilos, 29 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.01.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 1.914 | 82.2 | 8.77 | 45.44 | 5.85 | 103.3 | 0.76 |
| 3.0 | 2.136 | 91.7 | 7.11 | 39.21 | 6.03 | 90.5 | 0.55 |
| 4.5 | 2.187 | 93.9 | 4.67 | 26.45 | 8.79 | 61.2 | 0.49 |
| 6.0 | 2.204 | 94.7 | 2.50 | 17.32 | 7.07 | 43.9 | 0.53 |
| 7.5 | 2.218 | 95.3 | 1.92 | 12.61 | 4.97 | 41.2 | 0.60 |
| 9.0 | 2.228 | 95.7 | 2.20 | 11.17 | 4.94 | 39.5 | 0.68 |
| 10.5 | 2.241 | 96.3 | 3.04 | 10.01 | 6.32 | 41.3 | 0.70 |
| 12.0 | 2.249 | 96.6 | 2.87 | 9.37 | 3.52 | 38.9 | 0.70 |
| 13.5 | 2.257 | 97.0 | 2.99 | 7.97 | 5.85 | 40.0 | 0.72 |
| 15.0 | 2.262 | 97.2 | 2.89 | 6.84 | 3.76 | 37.0 | 0.71 |
| 16.5 | 2.268 | 97.4 | 3.31 | 9.00 | 3.47 | 38.6 | 0.70 |
| 18.0 | 2.270 | 97.5 | 3.15 | 8.28 | 4.75 | 37.9 | 0.69 |
| 19.5 | 2.274 | 97.7 | 3.09 | 8.50 | 4.92 | 40.0 | 0.70 |
| 21.0 | 2.248 | 99.1 | 2.76 | 7.34 | 3.44 | 38.5 | 0.72 |
| 22.5 | 2.198 | 100.1 | 2.79 | 7.37 | 2.80 | 37.8 | 0.72 |
| 24.0 | 2.115 | 99.6 | 3.04 | 7.41 | 4.10 | 39.7 | 0.73 |
| 25.5 | 2.059 | 100.4 | 3.34 | 8.94 | 4.78 | 38.8 | 0.73 |
| 27.0 | 1.973 | 99.8 | 2.61 | 8.40 | 4.02 | 37.7 | 0.73 |
| 28.5 | 1.956 | 99.6 | 2.55 | 7.46 | 3.50 | 40.3 | 0.78 |
| 30.0 | 1.946 | 99.1 | 3.05 | 9.13 | 3.05 | 38.7 | 0.80 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.28 | 3.09 |
| corteza · interneuronas | 7.44 | 6.72 |
| tálamo · relevo | 8.55 | 8.00 |
| tálamo · reticular | 10.96 | 10.00 |
| estriado · vía directa (D1) | 1.27 | 1.00 |
| estriado · vía indirecta (D2) | 0.97 | 1.00 |
| pálido externo | 40.18 | 40.00 |
| subtalámico | 20.40 | 20.00 |
| salida GB (GPi/SNr) | 59.63 | 60.00 |
| dopamina (SNc/ATV) | 4.11 | 4.00 |
| serotonina (rafe) | 1.54 | 1.50 |
| noradrenalina (LC) | 2.21 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.19 | 4.00 |
| histamina y orexina | 3.00 | 3.00 |
| hipocampo · principales | 2.69 | 1.63 |
| amígdala | 5.29 | 4.71 |
| hipotálamo | 4.97 | 5.00 |
| mesencéfalo | 6.41 | 6.42 |
| protuberancia y bulbo | 4.91 | 4.88 |
| cerebelo · granulosas | 0.31 | 0.30 |
| cerebelo · Purkinje | 40.15 | 40.00 |
| cerebelo · núcleos profundos | 24.75 | 25.00 |
| oliva inferior | 1.17 | 1.00 |
| salida · motoneuronas | 3.83 | 3.66 |
| salida · autónoma | 2.80 | 3.00 |
| salida · neuroendocrina | 1.98 | 2.00 |
| entradas (receptoras) | 6.10 | — |

![raster](raster_0.01.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.38**.
- Pico del espectro: **4.6 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.43**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.06 |
| delta (1-4) | 0.10 |
| theta (4-8) | 0.28 |
| alfa (8-13) | 0.16 |
| beta (13-30) | 0.29 |
| gamma baja (30-50) | 0.12 |

![espectro](espectro_0.01.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 584.464 | 1.00 |
| stdp | 757.134 | 0.57 |
| dopamina_D1 | 4.296 | 0.41 |
| dopamina_D2 | 4.295 | 0.51 |
| cerebelo | 359.965 | 0.41 |
| inhibitoria | 236.858 | 0.91 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.95 | 1.05 | 1.14 | 1.07 | 1.03 | 0.94 | 1.07 | 1.04 | 0.95 | 1.03 | 1.02 | 1.01 | 1.02 |
