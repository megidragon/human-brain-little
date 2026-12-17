# Desarrollo de la red · escala 1

- Neuronas: **8.000.000** (15.656 receptoras, 1.617.624 dinámicas, 6.366.720 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **182.119.659** (corteza 106.351.451, cerebelo 72.437.575, resto 3.330.633).
- Máximo durante la sobreproducción: 216.075.969.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 190 s el desarrollo, 260 s hasta el adulto, 343 s en total (12 hilos, 2394 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_1.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 183.763 | 84.0 | 7.73 | 38.19 | 3.35 | 117.3 | 0.78 |
| 3.0 | 203.735 | 93.1 | 5.42 | 30.68 | 2.61 | 100.6 | 0.62 |
| 4.5 | 208.270 | 95.2 | 3.02 | 22.34 | 7.34 | 71.5 | 0.61 |
| 6.0 | 209.259 | 95.7 | 0.74 | 11.26 | 8.69 | 57.2 | 0.74 |
| 7.5 | 210.343 | 96.1 | 0.97 | 9.72 | 6.23 | 47.0 | 0.92 |
| 9.0 | 212.368 | 97.1 | 3.37 | 10.85 | 6.25 | 45.9 | 0.93 |
| 10.5 | 213.600 | 97.6 | 3.04 | 5.87 | 3.25 | 36.5 | 0.93 |
| 12.0 | 214.410 | 98.0 | 3.48 | 6.69 | 4.05 | 41.5 | 0.92 |
| 13.5 | 215.163 | 98.4 | 3.76 | 8.21 | 3.36 | 44.3 | 0.87 |
| 15.0 | 215.384 | 98.5 | 2.91 | 7.53 | 3.01 | 36.8 | 0.86 |
| 16.5 | 215.714 | 98.6 | 2.90 | 9.16 | 4.51 | 40.5 | 0.88 |
| 18.0 | 215.796 | 98.6 | 3.17 | 9.25 | 6.46 | 40.8 | 0.87 |
| 19.5 | 216.076 | 98.8 | 2.77 | 7.57 | 2.98 | 38.1 | 0.88 |
| 21.0 | 211.912 | 99.5 | 1.94 | 5.95 | 2.70 | 35.6 | 0.96 |
| 22.5 | 206.458 | 100.3 | 2.85 | 8.90 | 3.14 | 38.7 | 1.00 |
| 24.0 | 198.163 | 99.8 | 2.49 | 7.03 | 2.79 | 37.1 | 1.00 |
| 25.5 | 192.603 | 100.6 | 3.51 | 10.04 | 4.81 | 37.1 | 1.00 |
| 27.0 | 184.072 | 99.9 | 2.08 | 5.48 | 3.09 | 38.4 | 1.00 |
| 28.5 | 182.904 | 100.1 | 3.32 | 8.71 | 3.59 | 39.8 | 1.02 |
| 30.0 | 182.109 | 99.6 | 3.74 | 10.30 | 6.23 | 42.2 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.07 | 3.09 |
| corteza · interneuronas | 6.92 | 6.75 |
| tálamo · relevo | 8.65 | 8.00 |
| tálamo · reticular | 10.38 | 10.00 |
| estriado · vía directa (D1) | 0.90 | 1.00 |
| estriado · vía indirecta (D2) | 0.85 | 1.00 |
| pálido externo | 40.21 | 40.00 |
| subtalámico | 19.60 | 20.00 |
| salida GB (GPi/SNr) | 59.75 | 60.00 |
| dopamina (SNc/ATV) | 3.89 | 4.00 |
| serotonina (rafe) | 1.64 | 1.50 |
| noradrenalina (LC) | 2.02 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 3.95 | 4.00 |
| histamina y orexina | 2.99 | 3.00 |
| hipocampo · principales | 1.59 | 1.65 |
| amígdala | 3.96 | 3.87 |
| hipotálamo | 4.91 | 5.00 |
| mesencéfalo | 4.70 | 5.22 |
| protuberancia y bulbo | 4.54 | 4.64 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 40.21 | 40.00 |
| cerebelo · núcleos profundos | 25.01 | 25.00 |
| oliva inferior | 0.93 | 1.00 |
| salida · motoneuronas | 1.96 | 3.37 |
| salida · autónoma | 2.83 | 3.00 |
| salida · neuroendocrina | 1.88 | 2.00 |
| entradas (receptoras) | 5.70 | — |

![raster](raster_1.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.44**.
- Pico del espectro: **6.5 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.12**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.08 |
| delta (1-4) | 0.17 |
| theta (4-8) | 0.31 |
| alfa (8-13) | 0.19 |
| beta (13-30) | 0.18 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_1.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 55.440.999 | 1.00 |
| stdp | 75.109.283 | 0.55 |
| dopamina_D1 | 441.176 | 0.43 |
| dopamina_D2 | 441.111 | 0.50 |
| cerebelo | 27.193.457 | 0.41 |
| inhibitoria | 23.493.633 | 0.84 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.97 | 1.09 | 1.05 | 1.00 | 1.08 | 0.97 | 0.98 | 0.97 | 0.93 | 0.97 | 0.99 | 0.98 | 0.98 |
