# Desarrollo de la red · escala 1

- Neuronas: **8.000.000** (14.616 receptoras, 1.613.064 dinámicas, 6.372.320 granulosas del cerebelo por eventos).
- Poblaciones: 1042 · proyecciones permitidas por el genoma: 8947.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **173.397.699** (corteza 105.849.941, cerebelo 64.431.195, resto 3.116.563).
- Máximo durante la sobreproducción: 208.666.347.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 426 s el desarrollo, 587 s hasta el adulto, 725 s en total (12 hilos, 2300 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_1.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 176.773 | 83.6 | 7.73 | 37.72 | 2.44 | 101.6 | 0.78 |
| 3.0 | 196.647 | 93.1 | 5.43 | 30.59 | 2.18 | 88.1 | 0.62 |
| 4.5 | 201.028 | 95.1 | 2.94 | 22.13 | 7.53 | 58.8 | 0.61 |
| 6.0 | 201.929 | 95.6 | 0.64 | 10.43 | 8.69 | 44.9 | 0.75 |
| 7.5 | 203.102 | 96.1 | 1.16 | 9.81 | 7.79 | 42.1 | 0.92 |
| 9.0 | 204.888 | 97.0 | 2.75 | 9.60 | 5.81 | 40.3 | 0.95 |
| 10.5 | 206.273 | 97.6 | 3.22 | 6.05 | 4.08 | 39.2 | 0.93 |
| 12.0 | 207.200 | 98.0 | 4.03 | 7.56 | 3.91 | 38.8 | 0.87 |
| 13.5 | 207.789 | 98.3 | 3.38 | 7.82 | 4.20 | 39.1 | 0.85 |
| 15.0 | 207.990 | 98.4 | 2.79 | 8.03 | 3.31 | 38.4 | 0.85 |
| 16.5 | 208.346 | 98.6 | 2.95 | 9.36 | 3.64 | 38.8 | 0.87 |
| 18.0 | 208.397 | 98.6 | 2.88 | 8.90 | 3.34 | 39.0 | 0.89 |
| 19.5 | 208.666 | 98.7 | 3.14 | 9.38 | 4.38 | 39.9 | 0.91 |
| 21.0 | 204.453 | 99.5 | 2.25 | 5.96 | 3.16 | 38.2 | 0.94 |
| 22.5 | 199.027 | 100.4 | 3.11 | 8.24 | 3.65 | 39.8 | 0.98 |
| 24.0 | 190.684 | 99.8 | 3.18 | 8.57 | 4.72 | 38.7 | 0.99 |
| 25.5 | 185.110 | 100.7 | 3.21 | 7.68 | 3.46 | 38.8 | 0.97 |
| 27.0 | 176.540 | 100.0 | 3.07 | 9.35 | 4.22 | 38.8 | 1.00 |
| 28.5 | 175.312 | 100.1 | 3.34 | 8.99 | 4.00 | 39.9 | 1.00 |
| 30.0 | 174.439 | 99.6 | 2.27 | 6.49 | 4.37 | 38.3 | 1.01 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.26 | 3.09 |
| corteza · interneuronas | 7.24 | 6.75 |
| tálamo · relevo | 8.97 | 8.00 |
| tálamo · reticular | 10.39 | 10.00 |
| estriado · vía directa (D1) | 1.08 | 1.00 |
| estriado · vía indirecta (D2) | 0.99 | 1.00 |
| pálido externo | 40.00 | 40.00 |
| subtalámico | 20.45 | 20.00 |
| salida GB (GPi/SNr) | 60.02 | 60.00 |
| dopamina (SNc/ATV) | 4.24 | 4.00 |
| serotonina (rafe) | 1.60 | 1.50 |
| noradrenalina (LC) | 2.15 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.21 | 4.00 |
| histamina y orexina | 3.24 | 3.00 |
| hipocampo · principales | 1.79 | 1.65 |
| amígdala | 4.04 | 3.87 |
| hipotálamo | 4.90 | 4.91 |
| mesencéfalo | 5.72 | 5.68 |
| protuberancia y bulbo | 4.97 | 4.87 |
| cerebelo · granulosas | 0.28 | 0.30 |
| cerebelo · Purkinje | 39.87 | 40.00 |
| cerebelo · núcleos profundos | 25.67 | 25.00 |
| oliva inferior | 1.02 | 1.00 |
| salida · motoneuronas | 3.17 | 3.00 |
| salida · autónoma | 3.04 | 3.00 |
| salida · neuroendocrina | 1.97 | 2.00 |
| entradas (receptoras) | 6.15 | — |

![raster](raster_1.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.47**.
- Pico del espectro: **3.7 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.18**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.10 |
| delta (1-4) | 0.13 |
| theta (4-8) | 0.27 |
| alfa (8-13) | 0.24 |
| beta (13-30) | 0.18 |
| gamma baja (30-50) | 0.08 |

![espectro](espectro_1.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 55.242.142 | 1.00 |
| stdp | 74.553.848 | 0.55 |
| dopamina_D1 | 434.222 | 0.41 |
| dopamina_D2 | 434.006 | 0.50 |
| cerebelo | 19.200.000 | 0.37 |
| inhibitoria | 23.533.481 | 0.84 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.06 | 1.10 | 1.05 | 1.05 | 1.14 | 1.06 | 1.00 | 0.96 | 1.02 | 0.99 | 1.01 | 0.98 | 1.02 |
