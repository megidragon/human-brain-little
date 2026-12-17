# Desarrollo de la red · escala 0.02

- Neuronas: **163.030** (550 receptoras, 35.144 dinámicas, 127.336 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **4.508.866** (corteza 2.125.778, cerebelo 2.292.414, resto 90.674).
- Máximo durante la sobreproducción: 5.154.345.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 18 s el desarrollo, 25 s hasta el adulto, 33 s en total (12 hilos, 60 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.02.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 4.390 | 83.3 | 8.44 | 44.42 | 5.39 | 137.7 | 0.77 |
| 3.0 | 4.853 | 92.1 | 6.37 | 37.73 | 7.87 | 94.4 | 0.58 |
| 4.5 | 4.959 | 94.1 | 3.77 | 24.70 | 7.46 | 85.8 | 0.54 |
| 6.0 | 5.000 | 94.9 | 2.12 | 16.71 | 6.08 | 55.9 | 0.61 |
| 7.5 | 5.030 | 95.4 | 1.64 | 11.75 | 5.24 | 60.1 | 0.72 |
| 9.0 | 5.056 | 95.9 | 1.98 | 10.46 | 5.00 | 40.5 | 0.79 |
| 10.5 | 5.080 | 96.4 | 2.67 | 9.99 | 3.72 | 51.5 | 0.87 |
| 12.0 | 5.105 | 96.9 | 3.49 | 8.75 | 7.05 | 44.4 | 0.81 |
| 13.5 | 5.122 | 97.2 | 3.24 | 6.94 | 4.86 | 40.0 | 0.81 |
| 15.0 | 5.130 | 97.3 | 2.69 | 6.55 | 3.92 | 46.5 | 0.82 |
| 16.5 | 5.140 | 97.5 | 3.09 | 9.07 | 3.94 | 33.9 | 0.84 |
| 18.0 | 5.147 | 97.7 | 3.23 | 8.00 | 4.22 | 45.4 | 0.82 |
| 19.5 | 5.154 | 97.8 | 3.19 | 9.20 | 3.14 | 42.5 | 0.82 |
| 21.0 | 5.102 | 99.0 | 2.63 | 7.61 | 2.46 | 34.3 | 0.83 |
| 22.5 | 5.004 | 99.9 | 2.97 | 7.84 | 1.40 | 45.2 | 0.84 |
| 24.0 | 4.839 | 99.5 | 2.75 | 7.25 | 3.05 | 33.4 | 0.84 |
| 25.5 | 4.727 | 100.2 | 2.66 | 7.57 | 4.83 | 37.6 | 0.86 |
| 27.0 | 4.555 | 99.6 | 2.80 | 7.90 | 5.98 | 46.4 | 0.91 |
| 28.5 | 4.526 | 99.6 | 3.24 | 8.71 | 4.14 | 35.2 | 0.91 |
| 30.0 | 4.508 | 99.2 | 3.48 | 8.45 | 3.66 | 34.4 | 0.87 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.12 | 3.09 |
| corteza · interneuronas | 6.89 | 6.75 |
| tálamo · relevo | 7.46 | 8.00 |
| tálamo · reticular | 9.39 | 10.00 |
| estriado · vía directa (D1) | 0.93 | 1.00 |
| estriado · vía indirecta (D2) | 1.09 | 1.00 |
| pálido externo | 39.98 | 40.00 |
| subtalámico | 19.57 | 20.00 |
| salida GB (GPi/SNr) | 60.03 | 60.00 |
| dopamina (SNc/ATV) | 3.58 | 4.00 |
| serotonina (rafe) | 1.34 | 1.50 |
| noradrenalina (LC) | 1.74 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.04 | 4.00 |
| histamina y orexina | 2.85 | 3.00 |
| hipocampo · principales | 1.57 | 1.65 |
| amígdala | 4.37 | 4.11 |
| hipotálamo | 5.12 | 5.00 |
| mesencéfalo | 3.19 | 3.73 |
| protuberancia y bulbo | 2.86 | 2.91 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 39.91 | 40.00 |
| cerebelo · núcleos profundos | 24.50 | 25.00 |
| oliva inferior | 0.84 | 1.00 |
| salida · motoneuronas | 3.32 | 3.66 |
| salida · autónoma | 3.19 | 3.00 |
| salida · neuroendocrina | 2.04 | 2.00 |
| entradas (receptoras) | 5.14 | — |

![raster](raster_0.02.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.38**.
- Pico del espectro: **3.2 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.57**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.07 |
| delta (1-4) | 0.21 |
| theta (4-8) | 0.27 |
| alfa (8-13) | 0.14 |
| beta (13-30) | 0.21 |
| gamma baja (30-50) | 0.09 |

![espectro](espectro_0.02.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 1.132.102 | 1.00 |
| stdp | 1.502.896 | 0.56 |
| dopamina_D1 | 8.887 | 0.45 |
| dopamina_D2 | 8.881 | 0.52 |
| cerebelo | 1.385.469 | 0.45 |
| inhibitoria | 470.631 | 0.90 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.81 | 0.78 | 0.88 | 1.05 | 0.93 | 1.04 | 0.91 | 1.06 | 1.13 | 1.01 | 1.05 | 1.06 | 1.00 |
