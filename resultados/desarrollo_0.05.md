# Desarrollo de la red · escala 0.05

- Neuronas: **402.034** (814 receptoras, 82.882 dinámicas, 318.338 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **9.664.884** (corteza 5.320.358, cerebelo 4.167.330, resto 177.196).
- Máximo durante la sobreproducción: 11.275.247.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 31 s el desarrollo, 42 s hasta el adulto, 55 s en total (12 hilos, 128 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.05.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 9.293 | 80.6 | 8.13 | 41.54 | 6.05 | 124.7 | 0.76 |
| 3.0 | 10.451 | 90.7 | 5.61 | 34.59 | 6.11 | 100.1 | 0.59 |
| 4.5 | 10.740 | 93.2 | 3.24 | 23.45 | 6.91 | 75.5 | 0.58 |
| 6.0 | 10.854 | 94.2 | 1.71 | 15.86 | 7.42 | 58.2 | 0.67 |
| 7.5 | 10.935 | 94.9 | 1.37 | 10.96 | 4.84 | 48.4 | 0.80 |
| 9.0 | 11.012 | 95.5 | 2.03 | 10.11 | 6.69 | 44.4 | 0.89 |
| 10.5 | 11.096 | 96.3 | 3.31 | 8.55 | 5.20 | 40.8 | 0.89 |
| 12.0 | 11.147 | 96.7 | 3.08 | 7.69 | 4.84 | 43.9 | 0.87 |
| 13.5 | 11.187 | 97.1 | 3.13 | 8.33 | 4.37 | 41.1 | 0.88 |
| 15.0 | 11.213 | 97.3 | 3.14 | 8.11 | 2.78 | 44.7 | 0.88 |
| 16.5 | 11.242 | 97.5 | 3.12 | 8.53 | 3.18 | 40.5 | 0.88 |
| 18.0 | 11.258 | 97.7 | 3.28 | 9.33 | 3.17 | 40.1 | 0.86 |
| 19.5 | 11.275 | 97.8 | 2.78 | 7.26 | 3.62 | 36.5 | 0.87 |
| 21.0 | 11.145 | 99.2 | 2.39 | 5.90 | 3.80 | 38.6 | 0.92 |
| 22.5 | 10.882 | 100.0 | 3.02 | 8.14 | 4.93 | 37.6 | 0.94 |
| 24.0 | 10.473 | 99.6 | 2.91 | 7.50 | 4.20 | 38.6 | 0.93 |
| 25.5 | 10.195 | 100.4 | 2.73 | 7.54 | 3.67 | 38.2 | 0.97 |
| 27.0 | 9.769 | 99.7 | 3.17 | 9.50 | 4.52 | 39.1 | 0.98 |
| 28.5 | 9.702 | 99.8 | 2.95 | 8.04 | 2.86 | 41.9 | 1.00 |
| 30.0 | 9.663 | 99.4 | 3.16 | 9.11 | 3.84 | 39.0 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.07 | 3.09 |
| corteza · interneuronas | 7.03 | 6.75 |
| tálamo · relevo | 8.74 | 8.00 |
| tálamo · reticular | 10.52 | 10.00 |
| estriado · vía directa (D1) | 1.19 | 1.00 |
| estriado · vía indirecta (D2) | 0.95 | 1.00 |
| pálido externo | 40.27 | 40.00 |
| subtalámico | 20.42 | 20.00 |
| salida GB (GPi/SNr) | 59.43 | 60.00 |
| dopamina (SNc/ATV) | 4.04 | 4.00 |
| serotonina (rafe) | 1.97 | 1.50 |
| noradrenalina (LC) | 2.01 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.09 | 4.00 |
| histamina y orexina | 3.35 | 3.00 |
| hipocampo · principales | 2.27 | 1.64 |
| amígdala | 4.38 | 3.89 |
| hipotálamo | 5.24 | 5.00 |
| mesencéfalo | 4.59 | 4.05 |
| protuberancia y bulbo | 3.51 | 3.54 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 39.28 | 40.00 |
| cerebelo · núcleos profundos | 26.28 | 25.00 |
| oliva inferior | 1.00 | 1.00 |
| salida · motoneuronas | 3.71 | 3.64 |
| salida · autónoma | 3.07 | 3.00 |
| salida · neuroendocrina | 2.17 | 2.00 |
| entradas (receptoras) | 5.38 | — |

![raster](raster_0.05.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.37**.
- Pico del espectro: **6.0 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.42**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.09 |
| delta (1-4) | 0.15 |
| theta (4-8) | 0.34 |
| alfa (8-13) | 0.17 |
| beta (13-30) | 0.18 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.05.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 2.776.674 | 1.00 |
| stdp | 3.757.353 | 0.56 |
| dopamina_D1 | 21.878 | 0.41 |
| dopamina_D2 | 21.880 | 0.51 |
| cerebelo | 1.911.362 | 0.44 |
| inhibitoria | 1.175.737 | 0.87 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.92 | 1.19 | 0.97 | 0.99 | 1.16 | 1.11 | 0.98 | 0.83 | 1.20 | 1.02 | 1.02 | 0.85 | 1.00 |
