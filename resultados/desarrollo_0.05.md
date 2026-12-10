# Desarrollo de la red · escala 0.05

- Neuronas: **400.176** (734 receptoras, 80.824 dinámicas, 318.618 granulosas del cerebelo por eventos).
- Poblaciones: 1065 · proyecciones permitidas por el genoma: 9055.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **8.688.279** (corteza 5.330.525, cerebelo 3.194.502, resto 163.252).
- Máximo durante la sobreproducción: 10.296.452.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 72 s el desarrollo, 97 s hasta el adulto, 118 s en total (2 hilos, 115 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.05.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 8.332 | 79.0 | 7.98 | 40.90 | 5.14 | 103.9 | 0.76 |
| 3.0 | 9.468 | 89.7 | 5.63 | 35.45 | 5.38 | 90.7 | 0.59 |
| 4.5 | 9.757 | 92.5 | 3.18 | 24.65 | 8.05 | 59.6 | 0.58 |
| 6.0 | 9.864 | 93.5 | 1.46 | 15.39 | 7.30 | 44.9 | 0.68 |
| 7.5 | 9.954 | 94.4 | 1.67 | 11.43 | 5.79 | 41.0 | 0.81 |
| 9.0 | 10.036 | 95.1 | 2.27 | 9.61 | 7.34 | 39.3 | 0.87 |
| 10.5 | 10.120 | 95.9 | 3.27 | 9.33 | 5.30 | 39.9 | 0.87 |
| 12.0 | 10.171 | 96.4 | 3.29 | 7.68 | 4.56 | 38.8 | 0.85 |
| 13.5 | 10.211 | 96.8 | 3.14 | 8.45 | 4.21 | 39.3 | 0.86 |
| 15.0 | 10.237 | 97.0 | 3.17 | 8.77 | 3.81 | 39.2 | 0.86 |
| 16.5 | 10.268 | 97.3 | 3.36 | 9.85 | 4.67 | 39.1 | 0.85 |
| 18.0 | 10.281 | 97.5 | 3.24 | 9.37 | 5.03 | 38.8 | 0.84 |
| 19.5 | 10.296 | 97.6 | 2.52 | 5.55 | 4.11 | 37.8 | 0.87 |
| 21.0 | 10.170 | 99.1 | 2.46 | 7.73 | 2.75 | 38.5 | 0.92 |
| 22.5 | 9.907 | 100.1 | 3.11 | 9.32 | 3.59 | 38.8 | 0.95 |
| 24.0 | 9.496 | 99.6 | 3.35 | 8.18 | 4.01 | 39.2 | 0.92 |
| 25.5 | 9.219 | 100.5 | 2.98 | 7.53 | 4.25 | 38.3 | 0.93 |
| 27.0 | 8.792 | 99.7 | 2.75 | 7.22 | 3.86 | 38.7 | 0.94 |
| 28.5 | 8.725 | 99.8 | 2.40 | 6.89 | 3.42 | 39.4 | 0.99 |
| 30.0 | 8.687 | 99.3 | 3.52 | 11.16 | 3.69 | 39.6 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.52 | 3.09 |
| corteza · interneuronas | 7.95 | 6.75 |
| tálamo · relevo | 9.50 | 8.00 |
| tálamo · reticular | 10.88 | 10.00 |
| estriado · vía directa (D1) | 1.19 | 1.00 |
| estriado · vía indirecta (D2) | 1.36 | 1.00 |
| pálido externo | 39.82 | 40.00 |
| subtalámico | 20.67 | 20.00 |
| salida GB (GPi/SNr) | 60.02 | 60.00 |
| dopamina (SNc/ATV) | 4.15 | 4.00 |
| serotonina (rafe) | 1.86 | 1.50 |
| noradrenalina (LC) | 2.18 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.59 | 4.00 |
| histamina y orexina | 3.38 | 3.00 |
| hipocampo · principales | 2.44 | 1.64 |
| amígdala | 4.81 | 3.89 |
| hipotálamo | 5.31 | 5.00 |
| mesencéfalo | 5.91 | 5.74 |
| protuberancia y bulbo | 4.97 | 4.84 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 39.79 | 40.00 |
| cerebelo · núcleos profundos | 26.15 | 25.00 |
| oliva inferior | 1.28 | 1.00 |
| salida · motoneuronas | 4.22 | 3.64 |
| salida · autónoma | 3.06 | 3.00 |
| salida · neuroendocrina | 2.42 | 2.00 |
| entradas (receptoras) | 6.02 | — |

![raster](raster_0.05.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.33**.
- Pico del espectro: **4.2 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.24**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.02 |
| delta (1-4) | 0.10 |
| theta (4-8) | 0.43 |
| alfa (8-13) | 0.15 |
| beta (13-30) | 0.23 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.05.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 2.748.270 | 1.00 |
| stdp | 3.766.176 | 0.56 |
| dopamina_D1 | 21.904 | 0.40 |
| dopamina_D2 | 21.920 | 0.51 |
| cerebelo | 951.549 | 0.41 |
| inhibitoria | 1.178.460 | 0.88 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.98 | 1.09 | 1.15 | 1.12 | 1.13 | 1.15 | 1.01 | 1.08 | 1.39 | 1.00 | 1.01 | 1.12 | 1.04 |
