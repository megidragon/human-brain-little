# Desarrollo de la red · escala 0.05

- Neuronas: **400.156** (718 receptoras, 80.820 dinámicas, 318.618 granulosas del cerebelo por eventos).
- Poblaciones: 1042 · proyecciones permitidas por el genoma: 8935.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **8.626.288** (corteza 5.274.210, cerebelo 3.194.193, resto 157.885).
- Máximo durante la sobreproducción: 10.303.479.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 23 s el desarrollo, 31 s hasta el adulto, 38 s en total (12 hilos, 115 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.05.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 8.341 | 79.0 | 8.01 | 39.44 | 3.63 | 101.7 | 0.76 |
| 3.0 | 9.468 | 89.7 | 5.62 | 34.68 | 4.68 | 89.5 | 0.60 |
| 4.5 | 9.769 | 92.6 | 3.39 | 25.79 | 8.32 | 59.7 | 0.58 |
| 6.0 | 9.885 | 93.7 | 1.76 | 16.17 | 7.93 | 45.7 | 0.66 |
| 7.5 | 9.964 | 94.4 | 1.18 | 11.05 | 6.24 | 40.8 | 0.78 |
| 9.0 | 10.037 | 95.1 | 2.01 | 9.24 | 4.83 | 40.2 | 0.90 |
| 10.5 | 10.115 | 95.8 | 3.01 | 9.08 | 5.47 | 40.0 | 0.92 |
| 12.0 | 10.173 | 96.4 | 3.40 | 7.50 | 4.50 | 39.1 | 0.89 |
| 13.5 | 10.225 | 96.9 | 3.52 | 8.67 | 3.40 | 39.2 | 0.84 |
| 15.0 | 10.253 | 97.2 | 3.39 | 9.05 | 5.12 | 39.4 | 0.82 |
| 16.5 | 10.277 | 97.4 | 2.82 | 8.71 | 4.24 | 38.7 | 0.84 |
| 18.0 | 10.284 | 97.4 | 2.82 | 8.08 | 4.57 | 39.9 | 0.87 |
| 19.5 | 10.303 | 97.6 | 2.78 | 7.56 | 3.74 | 39.5 | 0.89 |
| 21.0 | 10.175 | 99.1 | 2.94 | 7.28 | 3.30 | 37.9 | 0.89 |
| 22.5 | 9.911 | 100.1 | 2.72 | 7.44 | 3.65 | 38.8 | 0.92 |
| 24.0 | 9.499 | 99.6 | 2.94 | 7.92 | 4.26 | 38.6 | 0.93 |
| 25.5 | 9.221 | 100.4 | 3.02 | 7.98 | 3.62 | 38.6 | 0.95 |
| 27.0 | 8.794 | 99.7 | 2.56 | 7.44 | 2.83 | 38.8 | 1.00 |
| 28.5 | 8.727 | 99.8 | 3.55 | 11.14 | 3.79 | 38.8 | 0.97 |
| 30.0 | 8.688 | 99.3 | 3.03 | 7.64 | 3.57 | 39.6 | 0.97 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.03 | 3.09 |
| corteza · interneuronas | 6.87 | 6.75 |
| tálamo · relevo | 7.60 | 8.00 |
| tálamo · reticular | 10.37 | 10.00 |
| estriado · vía directa (D1) | 1.01 | 1.00 |
| estriado · vía indirecta (D2) | 0.86 | 1.00 |
| pálido externo | 40.11 | 40.00 |
| subtalámico | 20.25 | 20.00 |
| salida GB (GPi/SNr) | 60.20 | 60.00 |
| dopamina (SNc/ATV) | 4.11 | 4.00 |
| serotonina (rafe) | 1.60 | 1.50 |
| noradrenalina (LC) | 2.19 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 3.81 | 4.00 |
| histamina y orexina | 2.84 | 3.00 |
| hipocampo · principales | 1.56 | 1.64 |
| amígdala | 4.18 | 3.89 |
| hipotálamo | 4.96 | 5.00 |
| mesencéfalo | 5.71 | 5.74 |
| protuberancia y bulbo | 4.90 | 4.91 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 39.66 | 40.00 |
| cerebelo · núcleos profundos | 25.52 | 25.00 |
| oliva inferior | 0.97 | 1.00 |
| salida · motoneuronas | 3.10 | 3.00 |
| salida · autónoma | 2.80 | 3.00 |
| salida · neuroendocrina | 2.25 | 2.00 |
| entradas (receptoras) | 6.13 | — |

![raster](raster_0.05.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.37**.
- Pico del espectro: **4.4 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.51**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.05 |
| delta (1-4) | 0.24 |
| theta (4-8) | 0.34 |
| alfa (8-13) | 0.14 |
| beta (13-30) | 0.17 |
| gamma baja (30-50) | 0.06 |

![espectro](espectro_0.05.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 2.738.958 | 1.00 |
| stdp | 3.717.752 | 0.56 |
| dopamina_D1 | 21.534 | 0.40 |
| dopamina_D2 | 21.515 | 0.51 |
| cerebelo | 951.507 | 0.41 |
| inhibitoria | 1.175.022 | 0.87 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.98 | 1.06 | 1.06 | 0.95 | 0.91 | 0.97 | 0.86 | 0.90 | 1.48 | 1.02 | 1.04 | 1.00 | 0.99 |
