# Desarrollo de la red · escala 1

- Neuronas: **8.000.000** (14.616 receptoras, 1.613.064 dinámicas, 6.372.320 granulosas del cerebelo por eventos).
- Poblaciones: 1042 · proyecciones permitidas por el genoma: 8935.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **173.299.658** (corteza 105.752.827, cerebelo 64.430.235, resto 3.116.596).
- Máximo durante la sobreproducción: 208.495.946.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 429 s el desarrollo, 600 s hasta el adulto, 744 s en total (9 hilos, 2299 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_1.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 176.565 | 83.6 | 7.79 | 36.29 | 2.38 | 101.7 | 0.78 |
| 3.0 | 196.409 | 93.0 | 5.39 | 29.73 | 2.41 | 88.1 | 0.62 |
| 4.5 | 200.945 | 95.1 | 2.98 | 22.30 | 7.22 | 58.7 | 0.61 |
| 6.0 | 201.853 | 95.6 | 0.65 | 10.57 | 8.86 | 45.2 | 0.75 |
| 7.5 | 203.038 | 96.1 | 1.12 | 10.01 | 8.13 | 42.1 | 0.92 |
| 9.0 | 204.738 | 96.9 | 2.61 | 8.61 | 5.48 | 40.5 | 0.96 |
| 10.5 | 206.216 | 97.6 | 3.27 | 6.49 | 4.41 | 38.6 | 0.93 |
| 12.0 | 207.141 | 98.1 | 4.12 | 8.12 | 4.07 | 39.0 | 0.87 |
| 13.5 | 207.649 | 98.3 | 3.14 | 7.43 | 3.98 | 38.8 | 0.85 |
| 15.0 | 207.822 | 98.4 | 2.73 | 7.95 | 3.09 | 38.7 | 0.86 |
| 16.5 | 208.168 | 98.6 | 2.92 | 9.34 | 3.76 | 37.9 | 0.89 |
| 18.0 | 208.209 | 98.6 | 2.60 | 7.62 | 2.98 | 38.6 | 0.91 |
| 19.5 | 208.496 | 98.7 | 3.17 | 9.15 | 4.37 | 39.5 | 0.92 |
| 21.0 | 204.323 | 99.5 | 2.79 | 7.43 | 3.36 | 38.8 | 0.91 |
| 22.5 | 198.921 | 100.4 | 2.69 | 7.34 | 3.52 | 39.0 | 0.96 |
| 24.0 | 190.558 | 99.8 | 2.77 | 7.59 | 4.07 | 39.3 | 1.00 |
| 25.5 | 184.939 | 100.7 | 3.07 | 8.09 | 3.46 | 38.1 | 1.00 |
| 27.0 | 176.370 | 99.9 | 3.56 | 9.73 | 4.47 | 39.1 | 1.00 |
| 28.5 | 175.158 | 100.1 | 3.06 | 7.97 | 3.84 | 38.8 | 1.00 |
| 30.0 | 174.342 | 99.6 | 2.65 | 7.46 | 4.09 | 39.3 | 1.01 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.26 | 3.09 |
| corteza · interneuronas | 7.26 | 6.75 |
| tálamo · relevo | 9.17 | 8.00 |
| tálamo · reticular | 10.79 | 10.00 |
| estriado · vía directa (D1) | 1.10 | 1.00 |
| estriado · vía indirecta (D2) | 0.95 | 1.00 |
| pálido externo | 40.08 | 40.00 |
| subtalámico | 20.81 | 20.00 |
| salida GB (GPi/SNr) | 60.18 | 60.00 |
| dopamina (SNc/ATV) | 4.29 | 4.00 |
| serotonina (rafe) | 1.68 | 1.50 |
| noradrenalina (LC) | 2.19 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.22 | 4.00 |
| histamina y orexina | 3.16 | 3.00 |
| hipocampo · principales | 1.65 | 1.65 |
| amígdala | 4.08 | 3.87 |
| hipotálamo | 4.91 | 4.91 |
| mesencéfalo | 5.67 | 5.68 |
| protuberancia y bulbo | 4.95 | 4.87 |
| cerebelo · granulosas | 0.31 | 0.30 |
| cerebelo · Purkinje | 40.40 | 40.00 |
| cerebelo · núcleos profundos | 25.02 | 25.00 |
| oliva inferior | 1.16 | 1.00 |
| salida · motoneuronas | 3.37 | 3.00 |
| salida · autónoma | 2.99 | 3.00 |
| salida · neuroendocrina | 1.99 | 2.00 |
| entradas (receptoras) | 6.15 | — |

![raster](raster_1.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.51**.
- Pico del espectro: **8.2 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.22**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.07 |
| delta (1-4) | 0.15 |
| theta (4-8) | 0.28 |
| alfa (8-13) | 0.24 |
| beta (13-30) | 0.19 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_1.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 55.123.581 | 1.00 |
| stdp | 74.574.344 | 0.55 |
| dopamina_D1 | 434.156 | 0.40 |
| dopamina_D2 | 434.010 | 0.51 |
| cerebelo | 19.200.000 | 0.37 |
| inhibitoria | 23.533.567 | 0.84 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.12 | 1.19 | 1.13 | 1.05 | 1.15 | 1.03 | 1.00 | 0.98 | 1.02 | 0.98 | 1.00 | 0.98 | 1.00 |
