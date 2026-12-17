# Desarrollo de la red · escala 0.04

- Neuronas: **322.272** (714 receptoras, 66.892 dinámicas, 254.666 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **7.899.709** (corteza 4.252.173, cerebelo 3.499.813, resto 147.723).
- Máximo durante la sobreproducción: 9.177.755.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 28 s el desarrollo, 38 s hasta el adulto, 49 s en total (12 hilos, 105 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.04.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 7.590 | 80.4 | 7.92 | 41.70 | 6.55 | 128.0 | 0.77 |
| 3.0 | 8.520 | 90.3 | 5.77 | 36.18 | 6.81 | 96.1 | 0.60 |
| 4.5 | 8.759 | 92.8 | 3.54 | 25.25 | 9.06 | 77.9 | 0.57 |
| 6.0 | 8.843 | 93.7 | 1.49 | 15.25 | 7.32 | 59.2 | 0.66 |
| 7.5 | 8.909 | 94.4 | 1.61 | 12.21 | 6.15 | 45.9 | 0.79 |
| 9.0 | 8.971 | 95.0 | 2.32 | 9.99 | 4.40 | 44.8 | 0.89 |
| 10.5 | 9.019 | 95.5 | 2.18 | 7.84 | 4.45 | 36.7 | 0.93 |
| 12.0 | 9.069 | 96.1 | 3.30 | 8.32 | 4.23 | 43.2 | 0.92 |
| 13.5 | 9.105 | 96.5 | 2.97 | 6.93 | 1.33 | 38.1 | 0.93 |
| 15.0 | 9.133 | 96.8 | 3.88 | 11.25 | 3.68 | 49.9 | 0.89 |
| 16.5 | 9.159 | 97.0 | 3.46 | 8.73 | 6.18 | 33.6 | 0.83 |
| 18.0 | 9.165 | 97.1 | 2.63 | 6.40 | 5.16 | 35.2 | 0.86 |
| 19.5 | 9.178 | 97.2 | 2.70 | 7.45 | 4.66 | 35.3 | 0.91 |
| 21.0 | 9.084 | 98.6 | 2.89 | 7.95 | 2.66 | 40.2 | 0.92 |
| 22.5 | 8.879 | 99.5 | 3.29 | 8.68 | 4.54 | 45.7 | 0.93 |
| 24.0 | 8.551 | 99.1 | 3.23 | 9.20 | 2.70 | 31.3 | 0.91 |
| 25.5 | 8.328 | 99.8 | 2.62 | 5.87 | 4.43 | 46.7 | 0.95 |
| 27.0 | 7.988 | 99.2 | 2.94 | 9.14 | 4.24 | 36.3 | 0.98 |
| 28.5 | 7.933 | 99.2 | 3.32 | 9.05 | 6.36 | 33.2 | 0.96 |
| 30.0 | 7.898 | 98.8 | 1.99 | 4.77 | 2.99 | 39.7 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.07 | 3.09 |
| corteza · interneuronas | 6.57 | 6.75 |
| tálamo · relevo | 7.13 | 8.00 |
| tálamo · reticular | 8.89 | 10.00 |
| estriado · vía directa (D1) | 0.83 | 1.00 |
| estriado · vía indirecta (D2) | 1.10 | 1.00 |
| pálido externo | 40.36 | 40.00 |
| subtalámico | 19.67 | 20.00 |
| salida GB (GPi/SNr) | 60.25 | 60.00 |
| dopamina (SNc/ATV) | 4.39 | 4.00 |
| serotonina (rafe) | 1.44 | 1.50 |
| noradrenalina (LC) | 1.72 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.10 | 4.00 |
| histamina y orexina | 2.70 | 3.00 |
| hipocampo · principales | 1.84 | 1.65 |
| amígdala | 3.83 | 3.91 |
| hipotálamo | 5.27 | 5.00 |
| mesencéfalo | 3.79 | 3.96 |
| protuberancia y bulbo | 3.36 | 3.38 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 40.03 | 40.00 |
| cerebelo · núcleos profundos | 24.60 | 25.00 |
| oliva inferior | 0.91 | 1.00 |
| salida · motoneuronas | 3.20 | 3.66 |
| salida · autónoma | 2.93 | 3.00 |
| salida · neuroendocrina | 2.05 | 2.00 |
| entradas (receptoras) | 5.33 | — |

![raster](raster_0.04.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.40**.
- Pico del espectro: **4.5 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.49**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.07 |
| delta (1-4) | 0.17 |
| theta (4-8) | 0.35 |
| alfa (8-13) | 0.17 |
| beta (13-30) | 0.18 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.04.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 2.182.781 | 1.00 |
| stdp | 3.003.040 | 0.56 |
| dopamina_D1 | 17.546 | 0.44 |
| dopamina_D2 | 17.578 | 0.51 |
| cerebelo | 1.738.314 | 0.44 |
| inhibitoria | 940.450 | 0.88 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.76 | 0.74 | 0.89 | 0.94 | 0.89 | 0.98 | 0.90 | 1.03 | 1.12 | 1.00 | 1.01 | 1.00 | 1.02 |
