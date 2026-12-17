# Desarrollo de la red · escala 0.01

- Neuronas: **83.706** (476 receptoras, 19.566 dinámicas, 63.664 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **2.935.445** (corteza 1.064.928, cerebelo 1.805.322, resto 65.195).
- Máximo durante la sobreproducción: 3.263.976.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 15 s el desarrollo, 20 s hasta el adulto, 27 s en total (12 hilos, 41 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.01.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 2.885 | 86.9 | 8.69 | 45.18 | 6.02 | 129.0 | 0.77 |
| 3.0 | 3.124 | 94.1 | 7.16 | 39.37 | 8.28 | 90.1 | 0.57 |
| 4.5 | 3.177 | 95.7 | 4.56 | 25.80 | 7.72 | 86.5 | 0.52 |
| 6.0 | 3.196 | 96.2 | 2.69 | 17.08 | 9.01 | 53.8 | 0.55 |
| 7.5 | 3.205 | 96.5 | 1.32 | 10.90 | 4.12 | 51.9 | 0.66 |
| 9.0 | 3.218 | 96.9 | 2.45 | 12.94 | 4.38 | 46.4 | 0.73 |
| 10.5 | 3.229 | 97.2 | 2.53 | 9.84 | 4.33 | 46.5 | 0.78 |
| 12.0 | 3.237 | 97.5 | 2.67 | 7.81 | 3.26 | 41.2 | 0.77 |
| 13.5 | 3.246 | 97.8 | 3.06 | 7.21 | 4.71 | 32.3 | 0.79 |
| 15.0 | 3.252 | 97.9 | 3.19 | 8.36 | 4.57 | 49.4 | 0.79 |
| 16.5 | 3.257 | 98.1 | 3.10 | 7.86 | 3.30 | 33.1 | 0.78 |
| 18.0 | 3.260 | 98.2 | 3.48 | 8.19 | 5.75 | 46.0 | 0.77 |
| 19.5 | 3.264 | 98.3 | 3.35 | 9.22 | 5.63 | 38.9 | 0.75 |
| 21.0 | 3.238 | 99.3 | 2.67 | 7.01 | 2.82 | 46.9 | 0.76 |
| 22.5 | 3.189 | 100.0 | 3.16 | 9.23 | 4.63 | 36.8 | 0.79 |
| 24.0 | 3.105 | 99.7 | 2.77 | 6.85 | 3.55 | 40.3 | 0.81 |
| 25.5 | 3.049 | 100.3 | 2.82 | 7.73 | 3.52 | 32.9 | 0.83 |
| 27.0 | 2.962 | 99.8 | 3.09 | 8.74 | 3.84 | 38.4 | 0.82 |
| 28.5 | 2.945 | 99.7 | 2.37 | 6.45 | 2.66 | 33.8 | 0.87 |
| 30.0 | 2.935 | 99.4 | 3.16 | 9.38 | 2.67 | 33.1 | 0.86 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 2.52 | 3.09 |
| corteza · interneuronas | 5.13 | 6.72 |
| tálamo · relevo | 5.28 | 8.00 |
| tálamo · reticular | 6.33 | 10.00 |
| estriado · vía directa (D1) | 0.76 | 1.00 |
| estriado · vía indirecta (D2) | 0.79 | 1.00 |
| pálido externo | 40.58 | 40.00 |
| subtalámico | 19.07 | 20.00 |
| salida GB (GPi/SNr) | 60.41 | 60.00 |
| dopamina (SNc/ATV) | 4.47 | 4.00 |
| serotonina (rafe) | 0.86 | 1.50 |
| noradrenalina (LC) | 1.06 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 3.76 | 4.00 |
| histamina y orexina | 2.02 | 3.00 |
| hipocampo · principales | 0.99 | 1.63 |
| amígdala | 3.86 | 4.71 |
| hipotálamo | 5.43 | 5.00 |
| mesencéfalo | 5.40 | 3.64 |
| protuberancia y bulbo | 2.48 | 2.67 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 40.01 | 40.00 |
| cerebelo · núcleos profundos | 24.16 | 25.00 |
| oliva inferior | 0.73 | 1.00 |
| salida · motoneuronas | 4.11 | 3.66 |
| salida · autónoma | 3.33 | 3.00 |
| salida · neuroendocrina | 1.93 | 2.00 |
| entradas (receptoras) | 4.99 | — |

![raster](raster_0.01.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.47**.
- Pico del espectro: **0.1 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.46**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.17 |
| delta (1-4) | 0.17 |
| theta (4-8) | 0.22 |
| alfa (8-13) | 0.15 |
| beta (13-30) | 0.20 |
| gamma baja (30-50) | 0.09 |

![espectro](espectro_0.01.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 615.136 | 1.00 |
| stdp | 755.225 | 0.57 |
| dopamina_D1 | 4.293 | 0.43 |
| dopamina_D2 | 4.318 | 0.51 |
| cerebelo | 1.319.982 | 0.46 |
| inhibitoria | 236.491 | 0.91 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.87 | 0.46 | 0.60 | 0.91 | 0.60 | 0.83 | 1.09 | 1.03 | 1.04 | 0.92 | 0.90 | 1.01 | 0.97 |
