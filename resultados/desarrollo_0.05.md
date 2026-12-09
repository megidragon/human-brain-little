# Desarrollo de la red · escala 0.05

- Neuronas: **400.156** (718 receptoras, 80.820 dinámicas, 318.618 granulosas del cerebelo por eventos).
- Poblaciones: 1042 · proyecciones permitidas por el genoma: 8947.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **8.632.540** (corteza 5.280.640, cerebelo 3.193.987, resto 157.913).
- Máximo durante la sobreproducción: 10.305.763.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 97 s el desarrollo, 133 s hasta el adulto, 163 s en total (3 hilos, 115 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.05.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 8.347 | 79.0 | 8.09 | 40.53 | 3.64 | 102.4 | 0.76 |
| 3.0 | 9.472 | 89.7 | 5.63 | 35.68 | 4.53 | 89.7 | 0.59 |
| 4.5 | 9.759 | 92.4 | 3.35 | 25.14 | 7.92 | 59.3 | 0.58 |
| 6.0 | 9.880 | 93.6 | 1.87 | 16.30 | 7.55 | 45.4 | 0.66 |
| 7.5 | 9.957 | 94.3 | 1.25 | 11.36 | 6.24 | 41.5 | 0.79 |
| 9.0 | 10.036 | 95.0 | 1.94 | 9.42 | 4.67 | 39.8 | 0.89 |
| 10.5 | 10.125 | 95.9 | 3.04 | 9.54 | 5.96 | 39.9 | 0.90 |
| 12.0 | 10.182 | 96.4 | 3.32 | 7.33 | 3.64 | 38.8 | 0.88 |
| 13.5 | 10.229 | 96.9 | 3.49 | 8.64 | 3.76 | 40.2 | 0.84 |
| 15.0 | 10.259 | 97.1 | 3.53 | 9.59 | 5.11 | 38.7 | 0.81 |
| 16.5 | 10.282 | 97.4 | 2.91 | 8.40 | 3.81 | 38.8 | 0.81 |
| 18.0 | 10.289 | 97.4 | 2.56 | 7.80 | 4.06 | 39.8 | 0.87 |
| 19.5 | 10.306 | 97.6 | 2.26 | 6.50 | 3.39 | 38.8 | 0.91 |
| 21.0 | 10.181 | 99.1 | 2.92 | 7.98 | 4.06 | 38.3 | 0.93 |
| 22.5 | 9.918 | 100.1 | 3.38 | 8.34 | 4.07 | 39.3 | 0.91 |
| 24.0 | 9.507 | 99.6 | 2.64 | 6.49 | 3.31 | 38.1 | 0.91 |
| 25.5 | 9.227 | 100.4 | 2.90 | 8.12 | 3.95 | 38.8 | 0.97 |
| 27.0 | 8.800 | 99.7 | 3.23 | 9.78 | 3.80 | 38.5 | 0.97 |
| 28.5 | 8.734 | 99.8 | 3.46 | 9.09 | 3.87 | 38.6 | 0.94 |
| 30.0 | 8.694 | 99.3 | 3.09 | 8.65 | 4.19 | 39.6 | 0.94 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.02 | 3.09 |
| corteza · interneuronas | 6.81 | 6.75 |
| tálamo · relevo | 8.12 | 8.00 |
| tálamo · reticular | 10.47 | 10.00 |
| estriado · vía directa (D1) | 1.10 | 1.00 |
| estriado · vía indirecta (D2) | 1.04 | 1.00 |
| pálido externo | 39.93 | 40.00 |
| subtalámico | 20.14 | 20.00 |
| salida GB (GPi/SNr) | 59.92 | 60.00 |
| dopamina (SNc/ATV) | 4.21 | 4.00 |
| serotonina (rafe) | 1.50 | 1.50 |
| noradrenalina (LC) | 2.09 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.12 | 4.00 |
| histamina y orexina | 3.32 | 3.00 |
| hipocampo · principales | 2.86 | 1.64 |
| amígdala | 4.09 | 3.89 |
| hipotálamo | 5.53 | 5.00 |
| mesencéfalo | 5.76 | 5.74 |
| protuberancia y bulbo | 4.95 | 4.91 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 40.12 | 40.00 |
| cerebelo · núcleos profundos | 25.52 | 25.00 |
| oliva inferior | 1.21 | 1.00 |
| salida · motoneuronas | 3.13 | 3.00 |
| salida · autónoma | 3.01 | 3.00 |
| salida · neuroendocrina | 2.35 | 2.00 |
| entradas (receptoras) | 6.13 | — |

![raster](raster_0.05.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.36**.
- Pico del espectro: **0.1 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.38**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.08 |
| delta (1-4) | 0.17 |
| theta (4-8) | 0.34 |
| alfa (8-13) | 0.15 |
| beta (13-30) | 0.20 |
| gamma baja (30-50) | 0.06 |

![espectro](espectro_0.05.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 2.744.615 | 1.00 |
| stdp | 3.718.347 | 0.56 |
| dopamina_D1 | 21.534 | 0.41 |
| dopamina_D2 | 21.537 | 0.50 |
| cerebelo | 951.508 | 0.41 |
| inhibitoria | 1.174.999 | 0.87 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.99 | 0.94 | 1.03 | 0.98 | 1.08 | 1.05 | 0.87 | 1.14 | 1.26 | 0.98 | 1.02 | 1.10 | 0.99 |
