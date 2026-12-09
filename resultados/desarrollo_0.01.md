# Desarrollo de la red · escala 0.01

- Neuronas: **81.466** (380 receptoras, 17.364 dinámicas, 63.722 granulosas del cerebelo por eventos).
- Poblaciones: 1059 · proyecciones permitidas por el genoma: 9033.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **1.934.758** (corteza 1.054.561, cerebelo 829.526, resto 50.671).
- Máximo durante la sobreproducción: 2.273.149.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 15 s el desarrollo, 20 s hasta el adulto, 25 s en total (3 hilos, 29 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.01.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 1.912 | 82.1 | 8.66 | 44.31 | 4.83 | 104.4 | 0.76 |
| 3.0 | 2.136 | 91.8 | 7.18 | 40.17 | 6.05 | 89.1 | 0.55 |
| 4.5 | 2.189 | 94.0 | 4.85 | 27.13 | 8.97 | 58.0 | 0.49 |
| 6.0 | 2.205 | 94.7 | 2.30 | 16.60 | 6.81 | 45.2 | 0.53 |
| 7.5 | 2.217 | 95.2 | 1.58 | 11.74 | 5.53 | 40.6 | 0.61 |
| 9.0 | 2.228 | 95.7 | 2.35 | 10.77 | 5.96 | 40.7 | 0.70 |
| 10.5 | 2.241 | 96.3 | 2.44 | 9.25 | 5.41 | 39.0 | 0.70 |
| 12.0 | 2.247 | 96.6 | 2.57 | 6.95 | 4.43 | 38.9 | 0.75 |
| 13.5 | 2.256 | 97.0 | 3.28 | 8.37 | 5.16 | 38.9 | 0.74 |
| 15.0 | 2.263 | 97.2 | 3.86 | 10.10 | 4.79 | 40.1 | 0.69 |
| 16.5 | 2.267 | 97.4 | 2.52 | 6.43 | 3.33 | 38.3 | 0.69 |
| 18.0 | 2.269 | 97.5 | 3.26 | 9.01 | 5.16 | 39.1 | 0.71 |
| 19.5 | 2.273 | 97.7 | 3.05 | 8.34 | 3.53 | 39.0 | 0.71 |
| 21.0 | 2.247 | 99.0 | 3.41 | 9.05 | 4.63 | 38.7 | 0.70 |
| 22.5 | 2.198 | 100.1 | 2.82 | 7.46 | 3.81 | 37.7 | 0.70 |
| 24.0 | 2.114 | 99.6 | 2.94 | 7.57 | 4.24 | 39.4 | 0.71 |
| 25.5 | 2.059 | 100.4 | 3.17 | 9.45 | 4.98 | 38.5 | 0.72 |
| 27.0 | 1.972 | 99.8 | 2.54 | 6.94 | 4.46 | 39.1 | 0.75 |
| 28.5 | 1.956 | 99.7 | 2.92 | 8.71 | 3.03 | 39.3 | 0.78 |
| 30.0 | 1.946 | 99.1 | 2.87 | 7.60 | 2.54 | 39.1 | 0.79 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 2.79 | 3.09 |
| corteza · interneuronas | 5.95 | 6.72 |
| tálamo · relevo | 6.20 | 8.00 |
| tálamo · reticular | 7.80 | 10.00 |
| estriado · vía directa (D1) | 0.98 | 1.00 |
| estriado · vía indirecta (D2) | 0.74 | 1.00 |
| pálido externo | 40.65 | 40.00 |
| subtalámico | 19.25 | 20.00 |
| salida GB (GPi/SNr) | 59.91 | 60.00 |
| dopamina (SNc/ATV) | 3.97 | 4.00 |
| serotonina (rafe) | 1.26 | 1.50 |
| noradrenalina (LC) | 1.53 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 3.72 | 4.00 |
| histamina y orexina | 2.69 | 3.00 |
| hipocampo · principales | 1.52 | 1.63 |
| amígdala | 4.09 | 4.71 |
| hipotálamo | 5.65 | 5.33 |
| mesencéfalo | 6.42 | 6.42 |
| protuberancia y bulbo | 4.67 | 4.88 |
| cerebelo · granulosas | 0.31 | 0.30 |
| cerebelo · Purkinje | 39.73 | 40.00 |
| cerebelo · núcleos profundos | 24.89 | 25.00 |
| oliva inferior | 1.25 | 1.00 |
| salida · motoneuronas | 3.30 | 3.66 |
| salida · autónoma | 3.14 | 3.00 |
| salida · neuroendocrina | 2.04 | 2.00 |
| entradas (receptoras) | 6.32 | — |

![raster](raster_0.01.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.44**.
- Pico del espectro: **0.2 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.57**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.23 |
| delta (1-4) | 0.09 |
| theta (4-8) | 0.26 |
| alfa (8-13) | 0.12 |
| beta (13-30) | 0.22 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.01.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 583.943 | 1.00 |
| stdp | 746.511 | 0.57 |
| dopamina_D1 | 4.211 | 0.40 |
| dopamina_D2 | 4.223 | 0.51 |
| cerebelo | 359.972 | 0.41 |
| inhibitoria | 235.898 | 0.91 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.96 | 0.63 | 0.73 | 0.95 | 0.75 | 0.94 | 0.96 | 0.89 | 1.10 | 0.91 | 0.96 | 1.00 | 0.97 |
