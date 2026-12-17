# Desarrollo de la red · escala 0.03

- Neuronas: **242.637** (624 receptoras, 51.013 dinámicas, 191.000 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **6.193.842** (corteza 3.189.959, cerebelo 2.885.128, resto 118.755).
- Máximo durante la sobreproducción: 7.155.038.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 24 s el desarrollo, 32 s hasta el adulto, 41 s en total (12 hilos, 82 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.03.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 5.973 | 81.3 | 8.01 | 40.05 | 6.54 | 131.7 | 0.77 |
| 3.0 | 6.671 | 90.7 | 5.93 | 35.64 | 6.39 | 90.4 | 0.59 |
| 4.5 | 6.848 | 93.2 | 3.74 | 24.49 | 8.49 | 74.7 | 0.56 |
| 6.0 | 6.909 | 94.0 | 1.64 | 14.62 | 6.50 | 65.5 | 0.64 |
| 7.5 | 6.953 | 94.6 | 1.46 | 11.87 | 5.02 | 44.5 | 0.76 |
| 9.0 | 6.999 | 95.2 | 2.50 | 11.87 | 5.12 | 41.3 | 0.85 |
| 10.5 | 7.043 | 95.8 | 2.70 | 8.04 | 5.12 | 38.4 | 0.86 |
| 12.0 | 7.071 | 96.2 | 2.91 | 7.00 | 4.40 | 43.4 | 0.90 |
| 13.5 | 7.097 | 96.6 | 3.27 | 8.51 | 1.94 | 31.1 | 0.89 |
| 15.0 | 7.119 | 96.8 | 3.74 | 10.98 | 3.27 | 46.2 | 0.86 |
| 16.5 | 7.137 | 97.1 | 3.15 | 7.78 | 4.84 | 37.4 | 0.83 |
| 18.0 | 7.145 | 97.2 | 3.16 | 8.46 | 3.85 | 39.7 | 0.84 |
| 19.5 | 7.155 | 97.3 | 2.52 | 6.92 | 3.13 | 39.4 | 0.87 |
| 21.0 | 7.081 | 98.7 | 2.67 | 6.84 | 3.39 | 37.4 | 0.90 |
| 22.5 | 6.931 | 99.6 | 3.47 | 10.08 | 6.41 | 41.3 | 0.91 |
| 24.0 | 6.684 | 99.1 | 2.82 | 7.26 | 2.75 | 29.3 | 0.90 |
| 25.5 | 6.517 | 99.9 | 3.10 | 7.81 | 3.99 | 42.2 | 0.90 |
| 27.0 | 6.260 | 99.2 | 2.57 | 6.73 | 4.19 | 39.8 | 0.94 |
| 28.5 | 6.218 | 99.2 | 3.19 | 9.28 | 5.63 | 39.3 | 0.96 |
| 30.0 | 6.193 | 98.8 | 2.92 | 7.61 | 4.10 | 42.4 | 0.95 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 2.83 | 3.09 |
| corteza · interneuronas | 5.93 | 6.75 |
| tálamo · relevo | 7.45 | 8.00 |
| tálamo · reticular | 9.63 | 10.00 |
| estriado · vía directa (D1) | 0.71 | 1.00 |
| estriado · vía indirecta (D2) | 1.03 | 1.00 |
| pálido externo | 40.23 | 40.00 |
| subtalámico | 18.91 | 20.00 |
| salida GB (GPi/SNr) | 59.58 | 60.00 |
| dopamina (SNc/ATV) | 3.82 | 4.00 |
| serotonina (rafe) | 1.78 | 1.50 |
| noradrenalina (LC) | 1.90 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 3.69 | 4.00 |
| histamina y orexina | 2.90 | 3.00 |
| hipocampo · principales | 1.63 | 1.65 |
| amígdala | 3.62 | 3.96 |
| hipotálamo | 4.96 | 5.00 |
| mesencéfalo | 3.78 | 3.85 |
| protuberancia y bulbo | 3.04 | 3.17 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 39.66 | 40.00 |
| cerebelo · núcleos profundos | 25.17 | 25.00 |
| oliva inferior | 0.91 | 1.00 |
| salida · motoneuronas | 3.32 | 3.66 |
| salida · autónoma | 3.06 | 3.00 |
| salida · neuroendocrina | 2.08 | 2.00 |
| entradas (receptoras) | 5.23 | — |

![raster](raster_0.03.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.44**.
- Pico del espectro: **5.1 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.55**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.11 |
| delta (1-4) | 0.16 |
| theta (4-8) | 0.35 |
| alfa (8-13) | 0.12 |
| beta (13-30) | 0.19 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.03.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 1.649.273 | 1.00 |
| stdp | 2.253.342 | 0.56 |
| dopamina_D1 | 13.229 | 0.44 |
| dopamina_D2 | 13.239 | 0.52 |
| cerebelo | 1.558.947 | 0.45 |
| inhibitoria | 705.812 | 0.88 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.69 | 0.97 | 1.00 | 0.80 | 0.92 | 1.01 | 0.92 | 0.92 | 1.15 | 0.99 | 1.02 | 0.97 | 0.99 |
