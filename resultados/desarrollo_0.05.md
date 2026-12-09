# Desarrollo de la red · escala 0.05

- Neuronas: **400.148** (718 receptoras, 80.812 dinámicas, 318.618 granulosas del cerebelo por eventos).
- Poblaciones: 1059 · proyecciones permitidas por el genoma: 9033.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **8.628.373** (corteza 5.272.901, cerebelo 3.194.325, resto 161.147).
- Máximo durante la sobreproducción: 10.299.272.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 65 s el desarrollo, 88 s hasta el adulto, 110 s en total (3 hilos, 115 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.05.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 8.342 | 79.1 | 8.10 | 40.46 | 4.49 | 104.0 | 0.76 |
| 3.0 | 9.469 | 89.8 | 5.61 | 35.06 | 5.55 | 91.1 | 0.59 |
| 4.5 | 9.755 | 92.5 | 3.19 | 24.52 | 8.00 | 59.2 | 0.58 |
| 6.0 | 9.867 | 93.5 | 1.61 | 15.83 | 6.95 | 44.9 | 0.67 |
| 7.5 | 9.957 | 94.4 | 1.59 | 11.69 | 5.70 | 40.7 | 0.79 |
| 9.0 | 10.039 | 95.2 | 2.21 | 9.52 | 4.51 | 39.7 | 0.86 |
| 10.5 | 10.107 | 95.8 | 2.76 | 8.55 | 5.91 | 39.3 | 0.90 |
| 12.0 | 10.167 | 96.4 | 3.11 | 7.08 | 3.98 | 39.8 | 0.88 |
| 13.5 | 10.216 | 96.8 | 3.34 | 8.17 | 3.33 | 39.1 | 0.85 |
| 15.0 | 10.241 | 97.1 | 3.24 | 8.63 | 4.20 | 38.8 | 0.85 |
| 16.5 | 10.268 | 97.3 | 2.99 | 8.78 | 3.99 | 39.0 | 0.85 |
| 18.0 | 10.278 | 97.4 | 2.54 | 7.16 | 4.58 | 38.6 | 0.87 |
| 19.5 | 10.299 | 97.6 | 3.04 | 8.61 | 4.34 | 38.7 | 0.88 |
| 21.0 | 10.172 | 99.1 | 2.85 | 6.60 | 3.42 | 38.2 | 0.89 |
| 22.5 | 9.909 | 100.1 | 3.16 | 9.03 | 3.53 | 39.7 | 0.90 |
| 24.0 | 9.499 | 99.6 | 2.62 | 6.59 | 3.82 | 37.9 | 0.91 |
| 25.5 | 9.220 | 100.5 | 2.86 | 8.92 | 3.29 | 39.2 | 0.94 |
| 27.0 | 8.793 | 99.7 | 2.47 | 6.54 | 3.28 | 38.9 | 0.98 |
| 28.5 | 8.727 | 99.8 | 3.24 | 11.08 | 4.19 | 38.7 | 0.99 |
| 30.0 | 8.687 | 99.3 | 3.23 | 8.02 | 3.12 | 39.4 | 0.99 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.31 | 3.09 |
| corteza · interneuronas | 7.34 | 6.75 |
| tálamo · relevo | 8.82 | 8.00 |
| tálamo · reticular | 10.71 | 10.00 |
| estriado · vía directa (D1) | 0.93 | 1.00 |
| estriado · vía indirecta (D2) | 1.07 | 1.00 |
| pálido externo | 40.09 | 40.00 |
| subtalámico | 20.12 | 20.00 |
| salida GB (GPi/SNr) | 60.06 | 60.00 |
| dopamina (SNc/ATV) | 4.08 | 4.00 |
| serotonina (rafe) | 1.98 | 1.50 |
| noradrenalina (LC) | 2.40 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.35 | 4.00 |
| histamina y orexina | 3.36 | 3.00 |
| hipocampo · principales | 2.08 | 1.64 |
| amígdala | 4.14 | 3.89 |
| hipotálamo | 5.41 | 5.29 |
| mesencéfalo | 5.78 | 5.74 |
| protuberancia y bulbo | 4.90 | 4.84 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 40.00 | 40.00 |
| cerebelo · núcleos profundos | 25.16 | 25.00 |
| oliva inferior | 1.05 | 1.00 |
| salida · motoneuronas | 3.94 | 3.64 |
| salida · autónoma | 2.69 | 3.00 |
| salida · neuroendocrina | 2.19 | 2.00 |
| entradas (receptoras) | 6.13 | — |

![raster](raster_0.05.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.34**.
- Pico del espectro: **6.4 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.29**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.03 |
| delta (1-4) | 0.15 |
| theta (4-8) | 0.37 |
| alfa (8-13) | 0.18 |
| beta (13-30) | 0.21 |
| gamma baja (30-50) | 0.06 |

![espectro](espectro_0.05.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 2.747.737 | 1.00 |
| stdp | 3.713.500 | 0.56 |
| dopamina_D1 | 21.492 | 0.39 |
| dopamina_D2 | 21.515 | 0.51 |
| cerebelo | 951.449 | 0.41 |
| inhibitoria | 1.172.680 | 0.87 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.96 | 1.05 | 1.20 | 1.02 | 1.04 | 1.15 | 0.89 | 0.95 | 1.28 | 1.07 | 1.03 | 1.04 | 1.02 |
