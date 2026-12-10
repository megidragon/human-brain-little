# Desarrollo de la red · escala 1

- Neuronas: **8.000.000** (14.856 receptoras, 1.612.824 dinámicas, 6.372.320 granulosas del cerebelo por eventos).
- Poblaciones: 1065 · proyecciones permitidas por el genoma: 9055.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **174.372.037** (corteza 106.736.205, cerebelo 64.429.422, resto 3.206.410).
- Máximo durante la sobreproducción: 208.413.285.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 599 s el desarrollo, 818 s hasta el adulto, 1022 s en total (5 hilos, 2300 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_1.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 176.348 | 83.5 | 7.60 | 38.58 | 3.12 | 102.7 | 0.78 |
| 3.0 | 196.258 | 92.9 | 5.47 | 30.25 | 2.56 | 88.5 | 0.62 |
| 4.5 | 200.682 | 95.0 | 3.02 | 21.99 | 7.49 | 59.6 | 0.61 |
| 6.0 | 201.604 | 95.5 | 0.66 | 10.55 | 8.08 | 44.1 | 0.74 |
| 7.5 | 202.716 | 96.0 | 0.94 | 9.29 | 7.60 | 41.4 | 0.92 |
| 9.0 | 204.689 | 96.9 | 3.29 | 10.45 | 5.79 | 40.1 | 0.95 |
| 10.5 | 206.025 | 97.6 | 2.68 | 5.41 | 3.71 | 38.3 | 0.94 |
| 12.0 | 207.000 | 98.0 | 4.11 | 8.12 | 3.90 | 39.5 | 0.89 |
| 13.5 | 207.637 | 98.3 | 3.73 | 8.50 | 4.32 | 40.1 | 0.86 |
| 15.0 | 207.879 | 98.4 | 3.13 | 8.19 | 3.21 | 38.3 | 0.84 |
| 16.5 | 208.148 | 98.6 | 3.00 | 10.14 | 3.92 | 40.3 | 0.88 |
| 18.0 | 208.141 | 98.6 | 2.82 | 7.97 | 2.96 | 38.8 | 0.91 |
| 19.5 | 208.413 | 98.7 | 2.98 | 8.90 | 4.42 | 39.0 | 0.92 |
| 21.0 | 204.307 | 99.5 | 2.50 | 6.49 | 2.98 | 38.1 | 0.94 |
| 22.5 | 198.876 | 100.4 | 3.21 | 9.66 | 3.88 | 39.8 | 0.98 |
| 24.0 | 190.545 | 99.8 | 2.72 | 6.36 | 3.50 | 38.5 | 0.98 |
| 25.5 | 184.954 | 100.7 | 2.94 | 8.05 | 3.36 | 38.4 | 0.99 |
| 27.0 | 176.411 | 100.0 | 2.55 | 7.11 | 4.13 | 37.6 | 1.00 |
| 28.5 | 175.168 | 100.1 | 3.01 | 9.15 | 3.61 | 39.0 | 1.00 |
| 30.0 | 174.355 | 99.6 | 3.10 | 9.12 | 3.78 | 39.2 | 1.01 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.52 | 3.09 |
| corteza · interneuronas | 7.89 | 6.75 |
| tálamo · relevo | 9.25 | 8.00 |
| tálamo · reticular | 10.86 | 10.00 |
| estriado · vía directa (D1) | 1.16 | 1.00 |
| estriado · vía indirecta (D2) | 1.33 | 1.00 |
| pálido externo | 39.55 | 40.00 |
| subtalámico | 21.21 | 20.00 |
| salida GB (GPi/SNr) | 60.44 | 60.00 |
| dopamina (SNc/ATV) | 4.11 | 4.00 |
| serotonina (rafe) | 1.61 | 1.50 |
| noradrenalina (LC) | 2.29 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.14 | 4.00 |
| histamina y orexina | 3.16 | 3.00 |
| hipocampo · principales | 2.15 | 1.65 |
| amígdala | 4.33 | 3.87 |
| hipotálamo | 4.97 | 5.00 |
| mesencéfalo | 5.77 | 5.68 |
| protuberancia y bulbo | 5.07 | 4.81 |
| cerebelo · granulosas | 0.32 | 0.30 |
| cerebelo · Purkinje | 40.30 | 40.00 |
| cerebelo · núcleos profundos | 26.01 | 25.00 |
| oliva inferior | 1.05 | 1.00 |
| salida · motoneuronas | 3.95 | 3.37 |
| salida · autónoma | 2.74 | 3.00 |
| salida · neuroendocrina | 1.94 | 2.00 |
| entradas (receptoras) | 6.06 | — |

![raster](raster_1.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.46**.
- Pico del espectro: **6.7 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.02**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.05 |
| delta (1-4) | 0.11 |
| theta (4-8) | 0.34 |
| alfa (8-13) | 0.26 |
| beta (13-30) | 0.17 |
| gamma baja (30-50) | 0.08 |

![espectro](espectro_1.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 55.294.857 | 1.00 |
| stdp | 75.406.998 | 0.55 |
| dopamina_D1 | 441.260 | 0.40 |
| dopamina_D2 | 441.522 | 0.52 |
| cerebelo | 19.200.000 | 0.37 |
| inhibitoria | 23.587.400 | 0.85 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.01 | 1.17 | 1.14 | 1.04 | 1.15 | 0.99 | 1.00 | 1.02 | 0.99 | 1.02 | 1.01 | 1.02 | 1.03 |
