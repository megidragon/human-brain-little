# Desarrollo de la red · escala 0.5

- Neuronas: **4.000.128** (7.828 receptoras, 808.938 dinámicas, 3.183.362 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **91.015.042** (corteza 53.170.479, cerebelo 36.180.116, resto 1.664.447).
- Máximo durante la sobreproducción: 107.952.742.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 105 s el desarrollo, 143 s hasta el adulto, 195 s en total (12 hilos, 1197 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.5.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 91.449 | 83.6 | 7.61 | 38.65 | 3.72 | 117.8 | 0.78 |
| 3.0 | 101.568 | 92.9 | 5.36 | 31.21 | 3.39 | 100.1 | 0.62 |
| 4.5 | 104.013 | 95.1 | 3.06 | 22.66 | 7.39 | 70.2 | 0.61 |
| 6.0 | 104.585 | 95.6 | 0.76 | 11.92 | 8.27 | 57.2 | 0.74 |
| 7.5 | 105.114 | 96.1 | 0.95 | 10.14 | 5.77 | 46.8 | 0.92 |
| 9.0 | 106.158 | 97.0 | 3.52 | 11.63 | 6.42 | 45.5 | 0.93 |
| 10.5 | 106.774 | 97.6 | 3.35 | 5.81 | 3.20 | 39.6 | 0.93 |
| 12.0 | 107.155 | 98.0 | 3.65 | 7.04 | 4.30 | 39.5 | 0.91 |
| 13.5 | 107.513 | 98.3 | 3.58 | 8.20 | 3.12 | 40.6 | 0.86 |
| 15.0 | 107.613 | 98.4 | 2.99 | 7.45 | 3.11 | 41.9 | 0.87 |
| 16.5 | 107.786 | 98.5 | 2.95 | 9.64 | 4.23 | 39.5 | 0.88 |
| 18.0 | 107.838 | 98.6 | 3.12 | 9.55 | 8.25 | 38.8 | 0.88 |
| 19.5 | 107.953 | 98.7 | 2.75 | 7.17 | 3.46 | 39.4 | 0.90 |
| 21.0 | 105.946 | 99.5 | 2.39 | 6.45 | 2.53 | 36.8 | 0.94 |
| 22.5 | 103.210 | 100.3 | 2.52 | 7.75 | 2.57 | 39.0 | 0.99 |
| 24.0 | 99.057 | 99.7 | 2.63 | 7.69 | 2.43 | 37.6 | 1.00 |
| 25.5 | 96.294 | 100.6 | 3.47 | 10.06 | 3.83 | 38.5 | 1.00 |
| 27.0 | 92.037 | 99.9 | 2.90 | 6.72 | 2.90 | 42.8 | 1.00 |
| 28.5 | 91.423 | 100.0 | 2.84 | 7.43 | 2.94 | 40.8 | 1.02 |
| 30.0 | 91.023 | 99.6 | 3.45 | 10.14 | 7.14 | 40.3 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.15 | 3.09 |
| corteza · interneuronas | 7.12 | 6.75 |
| tálamo · relevo | 8.49 | 8.00 |
| tálamo · reticular | 10.74 | 10.00 |
| estriado · vía directa (D1) | 0.87 | 1.00 |
| estriado · vía indirecta (D2) | 1.10 | 1.00 |
| pálido externo | 39.96 | 40.00 |
| subtalámico | 20.71 | 20.00 |
| salida GB (GPi/SNr) | 60.59 | 60.00 |
| dopamina (SNc/ATV) | 3.73 | 4.00 |
| serotonina (rafe) | 1.47 | 1.50 |
| noradrenalina (LC) | 2.08 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.09 | 4.00 |
| histamina y orexina | 3.50 | 3.00 |
| hipocampo · principales | 2.26 | 1.65 |
| amígdala | 4.12 | 3.87 |
| hipotálamo | 5.11 | 5.00 |
| mesencéfalo | 5.80 | 5.22 |
| protuberancia y bulbo | 4.81 | 4.61 |
| cerebelo · granulosas | 0.31 | 0.30 |
| cerebelo · Purkinje | 40.33 | 40.00 |
| cerebelo · núcleos profundos | 24.83 | 25.00 |
| oliva inferior | 1.01 | 1.00 |
| salida · motoneuronas | 4.09 | 3.37 |
| salida · autónoma | 3.08 | 3.00 |
| salida · neuroendocrina | 1.89 | 2.00 |
| entradas (receptoras) | 5.70 | — |

![raster](raster_0.5.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.47**.
- Pico del espectro: **6.6 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.21**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.04 |
| delta (1-4) | 0.14 |
| theta (4-8) | 0.38 |
| alfa (8-13) | 0.23 |
| beta (13-30) | 0.15 |
| gamma baja (30-50) | 0.05 |

![espectro](espectro_0.5.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 27.682.436 | 1.00 |
| stdp | 37.548.700 | 0.56 |
| dopamina_D1 | 220.583 | 0.42 |
| dopamina_D2 | 220.652 | 0.53 |
| cerebelo | 13.596.715 | 0.40 |
| inhibitoria | 11.745.956 | 0.85 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.95 | 1.24 | 1.02 | 1.00 | 1.19 | 1.07 | 1.01 | 0.93 | 0.88 | 1.02 | 1.01 | 1.05 | 1.00 |
