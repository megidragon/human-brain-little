# Desarrollo de la red · escala 1

- Neuronas: **8.000.000** (14.616 receptoras, 1.613.064 dinámicas, 6.372.320 granulosas del cerebelo por eventos).
- Poblaciones: 1059 · proyecciones permitidas por el genoma: 9033.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **173.344.183** (corteza 105.743.043, cerebelo 64.430.172, resto 3.170.968).
- Máximo durante la sobreproducción: 208.465.886.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 377 s el desarrollo, 520 s hasta el adulto, 644 s en total (9 hilos, 2300 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_1.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 176.554 | 83.6 | 7.65 | 38.25 | 2.87 | 102.6 | 0.78 |
| 3.0 | 196.461 | 93.0 | 5.40 | 30.16 | 2.49 | 88.5 | 0.62 |
| 4.5 | 200.855 | 95.1 | 2.90 | 21.52 | 7.16 | 59.1 | 0.61 |
| 6.0 | 201.760 | 95.5 | 0.64 | 10.48 | 8.36 | 44.6 | 0.75 |
| 7.5 | 202.960 | 96.1 | 1.19 | 10.17 | 8.15 | 41.9 | 0.92 |
| 9.0 | 204.742 | 97.0 | 2.85 | 9.17 | 5.61 | 40.1 | 0.94 |
| 10.5 | 206.209 | 97.6 | 3.84 | 6.99 | 4.25 | 39.3 | 0.91 |
| 12.0 | 207.017 | 98.0 | 3.85 | 8.08 | 4.42 | 38.8 | 0.86 |
| 13.5 | 207.523 | 98.3 | 3.14 | 7.39 | 3.89 | 39.7 | 0.85 |
| 15.0 | 207.771 | 98.4 | 3.03 | 8.34 | 3.31 | 39.5 | 0.86 |
| 16.5 | 208.108 | 98.5 | 3.04 | 10.55 | 4.67 | 38.0 | 0.87 |
| 18.0 | 208.118 | 98.5 | 2.31 | 7.77 | 2.91 | 38.1 | 0.91 |
| 19.5 | 208.466 | 98.7 | 3.28 | 9.92 | 4.67 | 40.0 | 0.91 |
| 21.0 | 204.332 | 99.5 | 2.20 | 5.74 | 2.65 | 38.0 | 0.94 |
| 22.5 | 198.913 | 100.4 | 3.02 | 8.79 | 4.02 | 39.4 | 0.99 |
| 24.0 | 190.563 | 99.8 | 3.18 | 8.13 | 4.32 | 38.2 | 0.98 |
| 25.5 | 185.004 | 100.7 | 3.22 | 8.58 | 3.86 | 38.1 | 0.97 |
| 27.0 | 176.467 | 100.0 | 3.06 | 8.19 | 3.87 | 38.4 | 0.99 |
| 28.5 | 175.219 | 100.1 | 3.17 | 8.81 | 4.11 | 38.6 | 0.99 |
| 30.0 | 174.379 | 99.6 | 2.98 | 7.97 | 4.07 | 39.5 | 1.01 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.31 | 3.09 |
| corteza · interneuronas | 7.25 | 6.75 |
| tálamo · relevo | 8.88 | 8.00 |
| tálamo · reticular | 10.50 | 10.00 |
| estriado · vía directa (D1) | 0.99 | 1.00 |
| estriado · vía indirecta (D2) | 0.91 | 1.00 |
| pálido externo | 40.32 | 40.00 |
| subtalámico | 20.34 | 20.00 |
| salida GB (GPi/SNr) | 60.01 | 60.00 |
| dopamina (SNc/ATV) | 4.25 | 4.00 |
| serotonina (rafe) | 1.69 | 1.50 |
| noradrenalina (LC) | 2.18 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.07 | 4.00 |
| histamina y orexina | 3.27 | 3.00 |
| hipocampo · principales | 1.71 | 1.65 |
| amígdala | 4.05 | 3.87 |
| hipotálamo | 4.99 | 5.12 |
| mesencéfalo | 5.68 | 5.68 |
| protuberancia y bulbo | 4.88 | 4.81 |
| cerebelo · granulosas | 0.29 | 0.30 |
| cerebelo · Purkinje | 39.56 | 40.00 |
| cerebelo · núcleos profundos | 25.90 | 25.00 |
| oliva inferior | 0.86 | 1.00 |
| salida · motoneuronas | 3.42 | 3.37 |
| salida · autónoma | 2.96 | 3.00 |
| salida · neuroendocrina | 2.02 | 2.00 |
| entradas (receptoras) | 6.15 | — |

![raster](raster_1.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.48**.
- Pico del espectro: **7.1 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **0.25**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.09 |
| delta (1-4) | 0.17 |
| theta (4-8) | 0.34 |
| alfa (8-13) | 0.19 |
| beta (13-30) | 0.15 |
| gamma baja (30-50) | 0.06 |

![espectro](espectro_1.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 55.290.003 | 1.00 |
| stdp | 74.484.817 | 0.55 |
| dopamina_D1 | 434.416 | 0.41 |
| dopamina_D2 | 434.229 | 0.50 |
| cerebelo | 19.200.000 | 0.37 |
| inhibitoria | 23.500.718 | 0.84 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.07 | 1.14 | 1.07 | 1.02 | 1.15 | 1.04 | 0.99 | 1.01 | 1.08 | 1.05 | 1.02 | 0.97 | 1.02 |
