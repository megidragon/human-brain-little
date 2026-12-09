# Desarrollo de la red · escala 0.02

- Neuronas: **160.930** (454 receptoras, 33.032 dinámicas, 127.444 granulosas del cerebelo por eventos).
- Poblaciones: 1059 · proyecciones permitidas por el genoma: 9033.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **3.506.326** (corteza 2.109.815, cerebelo 1.320.846, resto 75.665).
- Máximo durante la sobreproducción: 4.176.240.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 22 s el desarrollo, 31 s hasta el adulto, 37 s en total (3 hilos, 48 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.02.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 3.442 | 80.3 | 8.45 | 42.88 | 4.91 | 102.2 | 0.76 |
| 3.0 | 3.878 | 90.5 | 6.32 | 38.45 | 5.75 | 88.8 | 0.57 |
| 4.5 | 3.983 | 92.9 | 4.00 | 26.03 | 8.14 | 59.6 | 0.53 |
| 6.0 | 4.024 | 93.9 | 2.04 | 16.43 | 6.12 | 45.5 | 0.59 |
| 7.5 | 4.050 | 94.5 | 1.63 | 11.40 | 6.46 | 42.4 | 0.70 |
| 9.0 | 4.078 | 95.1 | 2.43 | 10.97 | 5.70 | 40.8 | 0.78 |
| 10.5 | 4.107 | 95.8 | 3.13 | 10.37 | 4.48 | 41.2 | 0.78 |
| 12.0 | 4.125 | 96.2 | 2.98 | 7.63 | 5.48 | 38.8 | 0.78 |
| 13.5 | 4.142 | 96.6 | 3.05 | 8.19 | 4.13 | 39.4 | 0.76 |
| 15.0 | 4.152 | 96.9 | 2.85 | 7.25 | 4.63 | 39.8 | 0.77 |
| 16.5 | 4.163 | 97.1 | 3.09 | 8.71 | 4.04 | 39.3 | 0.77 |
| 18.0 | 4.167 | 97.2 | 2.69 | 6.95 | 3.73 | 38.4 | 0.78 |
| 19.5 | 4.176 | 97.4 | 3.17 | 8.79 | 3.62 | 39.0 | 0.78 |
| 21.0 | 4.123 | 98.9 | 3.33 | 8.84 | 3.61 | 40.1 | 0.79 |
| 22.5 | 4.024 | 100.0 | 3.06 | 7.69 | 5.08 | 38.6 | 0.77 |
| 24.0 | 3.859 | 99.4 | 2.48 | 6.28 | 4.11 | 38.7 | 0.80 |
| 25.5 | 3.748 | 100.3 | 3.03 | 8.86 | 3.59 | 39.2 | 0.83 |
| 27.0 | 3.575 | 99.6 | 3.16 | 8.06 | 3.25 | 38.8 | 0.84 |
| 28.5 | 3.546 | 99.5 | 3.00 | 8.31 | 3.43 | 38.7 | 0.85 |
| 30.0 | 3.529 | 99.1 | 3.15 | 8.80 | 3.74 | 39.7 | 0.85 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.02 | 3.09 |
| corteza · interneuronas | 6.82 | 6.75 |
| tálamo · relevo | 7.93 | 8.00 |
| tálamo · reticular | 10.34 | 10.00 |
| estriado · vía directa (D1) | 1.02 | 1.00 |
| estriado · vía indirecta (D2) | 0.85 | 1.00 |
| pálido externo | 39.70 | 40.00 |
| subtalámico | 20.22 | 20.00 |
| salida GB (GPi/SNr) | 60.44 | 60.00 |
| dopamina (SNc/ATV) | 4.20 | 4.00 |
| serotonina (rafe) | 1.35 | 1.50 |
| noradrenalina (LC) | 1.99 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.05 | 4.00 |
| histamina y orexina | 2.90 | 3.00 |
| hipocampo · principales | 2.15 | 1.65 |
| amígdala | 4.05 | 4.11 |
| hipotálamo | 5.81 | 5.33 |
| mesencéfalo | 6.26 | 6.17 |
| protuberancia y bulbo | 4.94 | 4.86 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 40.08 | 40.00 |
| cerebelo · núcleos profundos | 24.39 | 25.00 |
| oliva inferior | 0.90 | 1.00 |
| salida · motoneuronas | 3.51 | 3.66 |
| salida · autónoma | 2.78 | 3.00 |
| salida · neuroendocrina | 2.08 | 2.00 |
| entradas (receptoras) | 6.28 | — |

![raster](raster_0.02.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.36**.
- Pico del espectro: **3.5 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.40**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.09 |
| delta (1-4) | 0.13 |
| theta (4-8) | 0.33 |
| alfa (8-13) | 0.12 |
| beta (13-30) | 0.24 |
| gamma baja (30-50) | 0.10 |

![espectro](espectro_0.02.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 1.105.268 | 1.00 |
| stdp | 1.487.668 | 0.56 |
| dopamina_D1 | 8.734 | 0.41 |
| dopamina_D2 | 8.719 | 0.50 |
| cerebelo | 425.534 | 0.44 |
| inhibitoria | 470.403 | 0.89 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.01 | 1.11 | 1.01 | 0.98 | 0.93 | 1.00 | 0.99 | 0.95 | 1.31 | 1.02 | 0.99 | 0.95 | 0.99 |
