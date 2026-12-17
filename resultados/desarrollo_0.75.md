# Desarrollo de la red · escala 0.75

- Neuronas: **5.999.901** (11.748 receptoras, 1.213.115 dinámicas, 4.775.038 granulosas del cerebelo por eventos).
- Poblaciones: 1079 · proyecciones permitidas por el genoma: 9565.
- Sinapsis al nacer: **0**. Sinapsis del adulto: **136.590.080** (corteza 79.770.396, cerebelo 54.318.932, resto 2.500.752).
- Máximo durante la sobreproducción: 162.016.103.
- Tiempo simulado: 30 s de desarrollo + 12 s de maduración + 10 s de registro.
- Tiempo real: 146 s el desarrollo, 200 s hasta el adulto, 280 s en total (12 hilos, 1796 MB). Pasos con el anillo de espigas saturado: 0.

![desarrollo](desarrollo_0.75.png)

## Cronología

| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.000 | 0.0 | 0.00 | 0.00 | 0.00 | 0.0 | 1.00 |
| 1.5 | 137.725 | 83.9 | 7.61 | 38.58 | 3.55 | 117.1 | 0.78 |
| 3.0 | 152.619 | 93.0 | 5.28 | 31.35 | 2.86 | 100.2 | 0.62 |
| 4.5 | 156.158 | 95.2 | 3.02 | 22.75 | 7.58 | 71.6 | 0.61 |
| 6.0 | 157.004 | 95.7 | 0.80 | 11.87 | 8.90 | 58.8 | 0.74 |
| 7.5 | 157.784 | 96.2 | 0.94 | 9.91 | 6.20 | 46.0 | 0.92 |
| 9.0 | 159.225 | 97.0 | 3.06 | 10.23 | 6.21 | 43.7 | 0.95 |
| 10.5 | 160.306 | 97.7 | 3.69 | 6.62 | 3.10 | 38.8 | 0.91 |
| 12.0 | 160.852 | 98.0 | 3.42 | 6.63 | 3.91 | 40.3 | 0.89 |
| 13.5 | 161.344 | 98.3 | 3.36 | 7.93 | 3.78 | 42.7 | 0.87 |
| 15.0 | 161.536 | 98.5 | 2.95 | 7.95 | 3.32 | 40.5 | 0.87 |
| 16.5 | 161.802 | 98.6 | 3.13 | 10.42 | 5.69 | 40.3 | 0.88 |
| 18.0 | 161.860 | 98.7 | 3.15 | 9.11 | 7.71 | 40.2 | 0.88 |
| 19.5 | 162.016 | 98.7 | 2.43 | 6.79 | 2.95 | 37.3 | 0.91 |
| 21.0 | 158.930 | 99.5 | 2.33 | 6.58 | 2.21 | 35.8 | 0.96 |
| 22.5 | 154.872 | 100.3 | 2.99 | 9.01 | 3.31 | 40.5 | 0.98 |
| 24.0 | 148.637 | 99.8 | 2.53 | 7.47 | 2.33 | 36.5 | 1.00 |
| 25.5 | 144.474 | 100.6 | 3.45 | 10.40 | 4.66 | 38.6 | 1.00 |
| 27.0 | 138.056 | 99.9 | 2.28 | 5.43 | 3.00 | 39.6 | 1.03 |
| 28.5 | 137.159 | 100.1 | 3.18 | 8.87 | 3.18 | 39.4 | 1.05 |
| 30.0 | 136.580 | 99.6 | 3.65 | 9.03 | 6.20 | 42.1 | 1.00 |

## Actividad espontánea del adulto (10 s, sin estímulos)

| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |
|---|---:|---:|
| corteza · piramidales | 3.60 | 3.09 |
| corteza · interneuronas | 8.08 | 6.75 |
| tálamo · relevo | 10.24 | 8.00 |
| tálamo · reticular | 11.30 | 10.00 |
| estriado · vía directa (D1) | 1.37 | 1.00 |
| estriado · vía indirecta (D2) | 0.99 | 1.00 |
| pálido externo | 40.33 | 40.00 |
| subtalámico | 21.70 | 20.00 |
| salida GB (GPi/SNr) | 59.98 | 60.00 |
| dopamina (SNc/ATV) | 4.30 | 4.00 |
| serotonina (rafe) | 1.85 | 1.50 |
| noradrenalina (LC) | 2.40 | 2.00 |
| acetilcolina (Ch4/septum/PPN) | 4.61 | 4.00 |
| histamina y orexina | 3.55 | 3.00 |
| hipocampo · principales | 1.91 | 1.65 |
| amígdala | 4.73 | 3.87 |
| hipotálamo | 5.15 | 5.00 |
| mesencéfalo | 6.72 | 5.23 |
| protuberancia y bulbo | 4.94 | 4.64 |
| cerebelo · granulosas | 0.30 | 0.30 |
| cerebelo · Purkinje | 38.76 | 40.00 |
| cerebelo · núcleos profundos | 25.18 | 25.00 |
| oliva inferior | 1.05 | 1.00 |
| salida · motoneuronas | 5.17 | 3.37 |
| salida · autónoma | 2.87 | 3.00 |
| salida · neuroendocrina | 2.09 | 2.00 |
| entradas (receptoras) | 5.71 | — |

![raster](raster_0.75.png)

### Ritmos

- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **0.41**.
- Pico del espectro: **7.3 Hz**.
- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **-0.06**.

| Banda | Fracción de la potencia |
|---|---:|
| lenta (<1 Hz) | 0.01 |
| delta (1-4) | 0.12 |
| theta (4-8) | 0.38 |
| alfa (8-13) | 0.23 |
| beta (13-30) | 0.18 |
| gamma baja (30-50) | 0.07 |

![espectro](espectro_0.75.png)

## Pesos sinápticos del adulto

| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |
|---|---:|---:|
| fija | 41.571.359 | 1.00 |
| stdp | 56.340.363 | 0.55 |
| dopamina_D1 | 331.202 | 0.44 |
| dopamina_D2 | 331.140 | 0.51 |
| cerebelo | 20.395.103 | 0.40 |
| inhibitoria | 17.620.913 | 0.85 |

## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)

| DA | 5HT | NA | ACh | HIS | ORX | OPI | OXT | AVP | CRF | CORT | MEL | ADO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.10 | 1.28 | 1.20 | 1.17 | 1.29 | 1.03 | 0.97 | 1.08 | 1.11 | 0.99 | 1.01 | 1.03 | 1.01 |
