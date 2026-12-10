# Desarrollo de la red · escala 0.02

- Neuronas: **160.970** (470 receptoras, 33.056 dinámicas, 127.444 granulosas del cerebelo por eventos).
- Poblaciones: 1065 · proyecciones permitidas por el genoma: 9055.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **3.531.227** (corteza 2.133.948, cerebelo 1.320.554, resto 76.725).
- Máximo durante la sobreproducción: 4.177.043.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 33 s el desarrollo, 45 s hasta el adulto, 55 s en total (2 hilos, 48 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.02.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 3.441 | 80.3 | 8.32 | 43.52 | 4.14 | 102.3 | 0.76 |
| 3.0 | 3.878 | 90.4 | 6.30 | 38.23 | 5.62 | 88.5 | 0.57 |
| 4.5 | 3.985 | 93.0 | 3.89 | 25.95 | 8.81 | 60.1 | 0.53 |
| 6.0 | 4.025 | 93.9 | 2.17 | 16.35 | 7.38 | 46.1 | 0.59 |
| 7.5 | 4.056 | 94.6 | 1.75 | 11.57 | 7.11 | 42.0 | 0.67 |
| 9.0 | 4.080 | 95.2 | 2.22 | 11.60 | 5.86 | 40.7 | 0.75 |
| 10.5 | 4.104 | 95.7 | 2.51 | 8.92 | 3.98 | 39.7 | 0.81 |
| 12.0 | 4.125 | 96.2 | 3.31 | 8.73 | 4.43 | 39.5 | 0.81 |
| 13.5 | 4.143 | 96.6 | 3.25 | 7.37 | 4.69 | 38.4 | 0.78 |
| 15.0 | 4.153 | 96.9 | 3.32 | 8.73 | 4.41 | 39.3 | 0.78 |
| 16.5 | 4.166 | 97.2 | 3.68 | 11.05 | 3.92 | 39.5 | 0.75 |
| 18.0 | 4.169 | 97.2 | 2.67 | 6.69 | 4.28 | 38.8 | 0.74 |
| 19.5 | 4.177 | 97.4 | 3.12 | 9.50 | 4.22 | 38.2 | 0.77 |
| 21.0 | 4.124 | 98.9 | 2.64 | 7.15 | 3.23 | 39.6 | 0.79 |
| 22.5 | 4.024 | 100.0 | 2.85 | 7.96 | 4.51 | 38.7 | 0.82 |
| 24.0 | 3.858 | 99.4 | 2.99 | 7.05 | 3.82 | 38.3 | 0.81 |
| 25.5 | 3.747 | 100.3 | 3.24 | 8.68 | 3.98 | 40.7 | 0.81 |
| 27.0 | 3.575 | 99.6 | 3.09 | 9.17 | 4.10 | 38.8 | 0.83 |
| 28.5 | 3.546 | 99.5 | 2.88 | 7.09 | 3.64 | 39.0 | 0.85 |
| 30.0 | 3.529 | 99.1 | 2.71 | 7.84 | 3.63 | 38.8 | 0.86 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.03 | 3.09 |
| corteza · interneuronas | 6.53 | 6.75 |
| tálamo · relevo | 7.23 | 8.00 |
| tálamo · reticular | 9.16 | 10.00 |
| estriado · vía directa (D1) | 0.87 | 1.00 |
| estriado · vía indirecta (D2) | 0.87 | 1.00 |
| pálido externo | 40.33 | 40.00 |
| subtalámico | 19.86 | 20.00 |
| salida GB (GPi/SNr) | 60.23 | 60.00 |
| dopamina (SNc/ATV) | 4.12 | 4.00 |
| serotonina (rafe) | 1.28 | 1.50 |
| noradrenalina (LC) | 1.70 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.04 | 4.00 |
| histamina y orexina | 2.83 | 3.00 |
| hipocampo · principales | 1.78 | 1.65 |
| amígdala | 3.79 | 4.11 |
| hipotálamo | 5.06 | 5.00 |
| mesencéfalo | 6.33 | 6.17 |
| protuberancia y bulbo | 4.90 | 4.86 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 39.81 | 40.00 |
| cerebelo · núcleos profundos | 24.85 | 25.00 |
| oliva inferior | 1.18 | 1.00 |
| salida · motoneuronas | 3.59 | 3.66 |
| salida · autónoma | 3.20 | 3.00 |
| salida · neuroendocrina | 1.96 | 2.00 |
| entradas (receptoras) | 6.09 | — |

![raster](raster_0.02.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.37**.
- Pico del espectro: **4.9 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.43**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.07 |
| delta (1-4) | 0.14 |
| theta (4-8) | 0.33 |
| alfa (8-13) | 0.15 |
| beta (13-30) | 0.23 |
| gamma baja (30-50) | 0.08 |

![espectro](espectro_0.02.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 1.105.399 | 1.00 |
| stdp | 1.510.209 | 0.57 |
| dopamina_D1 | 8.864 | 0.41 |
| dopamina_D2 | 8.868 | 0.49 |
| cerebelo | 425.529 | 0.43 |
| inhibitoria | 472.358 | 0.89 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.98 | 0.91 | 0.82 | 1.01 | 0.92 | 0.98 | 0.90 | 1.06 | 1.18 | 0.88 | 0.98 | 1.01 | 1.00 |
