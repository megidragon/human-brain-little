# Auditoría de las trayectorias y los pares

Distancias en metros. Las fases previa y posterior duran un minuto cada una. R10 es la mediana de la rectitud en ventanas de diez segundos. La columna dirigidas cuenta ventanas según los umbrales de medidas_marcha.py.

## P105 · Tres minutos sin premios

| Ruido | Longitud | Frente | Atrás | Despl. | Eje | Vueltas | Rectitud | R10 | Dirigidas |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.702 | 39.154 | 33.548 | 2.965 | 0.048 | -4.340 | 0.041 | 0.093 | 0/18 |
| 2 | 74.425 | 39.748 | 34.677 | 2.670 | -0.342 | -4.677 | 0.036 | 0.124 | 0/18 |

## P106 · Cambio de avance en m/min y cosenos finales

| Ruido | Mensaje | Δ contingente | Δ acoplado | Diferencia | Mapa | Tono |
|---|---|---|---|---|---|---|
| 1 | original | -0.005 | +0.491 | -0.496 | 0.869 | 0.914 |
| 1 | centrado | +3.133 | +0.927 | +2.205 | 0.215 | 0.513 |
| 2 | original | +5.876 | -0.979 | +6.855 | 0.641 | 0.654 |
| 2 | centrado | +4.601 | -0.643 | +5.244 | -0.109 | -0.054 |

## Avance por minuto y geometría del minuto posterior

| Ensayo | Antes | Después | Cambio | Despl. | Eje | Atrás | Vueltas | Rectitud | R10 | Dirigidas |
|---|---|---|---|---|---|---|---|---|---|---|
| original_con1 | 1.097 | 1.092 | -0.005 | 0.355 | 0.131 | 7.147 | -1.041 | 0.023 | 0.078 | 0/6 |
| original_aco1 | 1.097 | 1.588 | +0.491 | 1.043 | 0.332 | 7.839 | -0.644 | 0.060 | 0.126 | 0/6 |
| centrado_con1 | 1.097 | 4.230 | +3.133 | 0.473 | -0.178 | 8.425 | -0.980 | 0.022 | 0.182 | 0/6 |
| centrado_aco1 | 1.097 | 2.025 | +0.927 | 0.771 | 0.770 | 8.011 | -1.011 | 0.043 | 0.114 | 0/6 |
| original_con2 | 3.357 | 9.233 | +5.876 | 2.298 | 0.571 | 6.585 | -1.533 | 0.103 | 0.366 | 0/6 |
| original_aco2 | 3.357 | 2.378 | -0.979 | 0.898 | 0.520 | 8.249 | -0.996 | 0.048 | 0.127 | 0/6 |
| centrado_con2 | 3.357 | 7.958 | +4.601 | 1.300 | -1.288 | 5.733 | -1.197 | 0.067 | 0.331 | 0/6 |
| centrado_aco2 | 3.357 | 2.715 | -0.643 | 0.848 | 0.848 | 8.034 | -1.389 | 0.045 | 0.135 | 0/6 |

## P107 · Un minuto desde el estado guardado y un mundo reiniciado

| Ensayo | Continuo | Recarga | Δ desde antes | Despl. | Rectitud | R10 | Dirigidas | Vigilia |
|---|---|---|---|---|---|---|---|---|
| original_con1 | 1.092 | 2.767 | +1.670 | 0.347 | 0.023 | 0.167 | 0/6 | 1.000–1.000 |
| original_aco1 | 1.588 | 2.283 | +1.186 | 1.138 | 0.065 | 0.126 | 0/6 | 1.000–1.000 |
| centrado_con1 | 4.230 | 3.861 | +2.764 | 2.134 | 0.106 | 0.158 | 0/6 | 1.000–1.000 |
| centrado_aco1 | 2.025 | 0.314 | -0.783 | 1.413 | 0.072 | 0.090 | 0/6 | 1.000–1.000 |
| original_con2 | 9.233 | 7.677 | +4.319 | 3.135 | 0.158 | 0.363 | 0/6 | 1.000–1.000 |
| original_aco2 | 2.378 | 1.891 | -1.466 | 1.032 | 0.056 | 0.189 | 0/6 | 1.000–1.000 |
| centrado_con2 | 7.958 | 7.003 | +3.646 | 0.834 | 0.042 | 0.270 | 0/6 | 1.000–1.000 |
| centrado_aco2 | 2.715 | 4.171 | +0.814 | 0.505 | 0.027 | 0.217 | 0/6 | 1.000–1.000 |

## P107 · Efecto conjunto de mapa y tono en un minuto desde las mismas copias

| Ensayo | Intacta | Sin ambos | Intacta − sin ambos | Despl. sin ambos | R10 sin ambos | Dirigidas sin ambos |
|---|---|---|---|---|---|---|
| original_con1 | 2.767 | 3.619 | -0.852 | 1.773 | 0.176 | 0/6 |
| original_aco1 | 2.283 | 3.174 | -0.891 | 0.768 | 0.178 | 0/6 |
| centrado_con1 | 3.861 | 1.428 | +2.433 | 1.076 | 0.127 | 0/6 |
| centrado_aco1 | 0.314 | 3.384 | -3.070 | 0.616 | 0.207 | 0/6 |
| original_con2 | 7.677 | 2.950 | +4.726 | 1.229 | 0.159 | 0/6 |
| original_aco2 | 1.891 | 5.433 | -3.542 | 1.329 | 0.290 | 0/6 |
| centrado_con2 | 7.003 | 3.122 | +3.882 | 1.721 | 0.196 | 0/6 |
| centrado_aco2 | 4.171 | 4.963 | -0.792 | 0.238 | 0.237 | 0/6 |

Las coincidencias se calculan sobre la trayectoria del acoplado observado, sin refractario y con su criterio local. Se comparan las mismas fechas de origen a 7,3 y 30 s con los percentiles para todos los desplazamientos circulares. No son pruebas de significación.

## Gotas y coincidencias con la acción del acoplado

| Ruido | Mensaje | Gotas | 7,3 s | 30 s real | P5 | P50 | P95 | % tics elegibles |
|---|---|---|---|---|---|---|---|---|
| 1 | original | 41 | 5 | 8 | 4.00 | 7.00 | 10.00 | 16.6 |
| 1 | centrado | 40 | 6 | 10 | 4.00 | 7.00 | 10.00 | 16.9 |
| 2 | original | 33 | 7 | 6 | 2.00 | 5.00 | 9.00 | 15.6 |
| 2 | centrado | 31 | 3 | 4 | 2.00 | 5.00 | 8.00 | 16.1 |

## Pesos en los límites al final y recursos

| Ensayo | Mapa de 160 | Tono de 58 | Vigilia global | Pico RSS MiB |
|---|---|---|---|---|
| original_con1 | 1 | 0 | 1.0000–1.0000 | 529.7 |
| original_aco1 | 0 | 0 | 1.0000–1.0000 | 530.5 |
| centrado_con1 | 0 | 0 | 1.0000–1.0000 | 530.6 |
| centrado_aco1 | 0 | 0 | 1.0000–1.0000 | 529.8 |
| original_con2 | 1 | 0 | 1.0000–1.0000 | 530.0 |
| original_aco2 | 0 | 0 | 1.0000–1.0000 | 530.6 |
| centrado_con2 | 0 | 0 | 1.0000–1.0000 | 530.5 |
| centrado_aco2 | 0 | 0 | 1.0000–1.0000 | 530.3 |

## Entrenamiento por minuto y medias absolutas de los pesos al cierre de cada minuto

| Ensayo | Min | Gotas | Avance | Vigilia | Mensaje original | Aplicado | Mapa | Tono |
|---|---|---|---|---|---|---|---|---|
| original_con1 | 1 | 10 | 0.729 | 1.000–1.000 | 0.04628 | 0.04628 | 0.2452 | 0.3530 |
| original_con1 | 2 | 6 | -2.655 | 1.000–1.000 | 0.03607 | 0.03607 | 0.3314 | 0.4934 |
| original_con1 | 3 | 10 | -0.001 | 1.000–1.000 | 0.05507 | 0.05507 | 0.5245 | 0.8804 |
| original_con1 | 4 | 7 | 1.443 | 1.000–1.000 | 0.04564 | 0.04564 | 0.6538 | 1.0333 |
| original_con1 | 5 | 8 | 2.640 | 1.000–1.000 | 0.04470 | 0.04470 | 0.7248 | 1.1005 |
| original_aco1 | 1 | 9 | 2.531 | 1.000–1.000 | 0.04453 | 0.04453 | 0.2611 | 0.3831 |
| original_aco1 | 2 | 9 | -5.014 | 1.000–1.000 | 0.04705 | 0.04705 | 0.3812 | 0.5960 |
| original_aco1 | 3 | 6 | -2.069 | 1.000–1.000 | 0.03758 | 0.03758 | 0.4963 | 0.8494 |
| original_aco1 | 4 | 11 | -0.680 | 1.000–1.000 | 0.05465 | 0.05465 | 0.6280 | 0.9897 |
| original_aco1 | 5 | 6 | 1.457 | 1.000–1.000 | 0.03365 | 0.03365 | 0.6450 | 1.1026 |
| centrado_con1 | 1 | 10 | 2.653 | 1.000–1.000 | 0.04821 | 0.03011 | 0.1573 | 0.2147 |
| centrado_con1 | 2 | 4 | 1.510 | 1.000–1.000 | 0.02599 | -0.00056 | 0.1735 | 0.2653 |
| centrado_con1 | 3 | 5 | 2.661 | 1.000–1.000 | 0.02155 | -0.00537 | 0.1905 | 0.3167 |
| centrado_con1 | 4 | 10 | 1.971 | 1.000–1.000 | 0.04374 | 0.01196 | 0.2379 | 0.3284 |
| centrado_con1 | 5 | 11 | 4.252 | 1.000–1.000 | 0.06017 | 0.01696 | 0.2751 | 0.4632 |
| centrado_aco1 | 1 | 13 | -3.005 | 1.000–1.000 | 0.05384 | 0.03426 | 0.1783 | 0.2428 |
| centrado_aco1 | 2 | 6 | -1.374 | 1.000–1.000 | 0.03757 | 0.00194 | 0.2180 | 0.2701 |
| centrado_aco1 | 3 | 5 | 3.047 | 1.000–1.000 | 0.03152 | 0.00060 | 0.2636 | 0.3518 |
| centrado_aco1 | 4 | 4 | 1.784 | 1.000–1.000 | 0.02425 | -0.00782 | 0.2723 | 0.3253 |
| centrado_aco1 | 5 | 12 | 3.026 | 1.000–1.000 | 0.04010 | 0.00336 | 0.3081 | 0.3745 |
| original_con2 | 1 | 7 | 3.199 | 1.000–1.000 | 0.02375 | 0.02375 | 0.1170 | 0.1924 |
| original_con2 | 2 | 9 | 3.534 | 1.000–1.000 | 0.05552 | 0.05552 | 0.4673 | 0.6293 |
| original_con2 | 3 | 4 | 1.129 | 1.000–1.000 | 0.02218 | 0.02218 | 0.5341 | 0.6541 |
| original_con2 | 4 | 9 | 5.427 | 1.000–1.000 | 0.03710 | 0.03710 | 0.5510 | 0.8332 |
| original_con2 | 5 | 4 | 4.182 | 1.000–1.000 | 0.02442 | 0.02442 | 0.5760 | 0.8538 |
| original_aco2 | 1 | 8 | 3.669 | 1.000–1.000 | 0.03532 | 0.03532 | 0.2195 | 0.3525 |
| original_aco2 | 2 | 5 | 3.983 | 1.000–1.000 | 0.02829 | 0.02829 | 0.3353 | 0.4869 |
| original_aco2 | 3 | 9 | 2.764 | 1.000–1.000 | 0.03978 | 0.03978 | 0.4353 | 0.6256 |
| original_aco2 | 4 | 4 | 2.336 | 1.000–1.000 | 0.01835 | 0.01835 | 0.4575 | 0.6501 |
| original_aco2 | 5 | 7 | 1.259 | 1.000–1.000 | 0.03179 | 0.03179 | 0.4621 | 0.7580 |
| centrado_con2 | 1 | 6 | 5.776 | 1.000–1.000 | 0.02533 | 0.01212 | 0.1064 | 0.1941 |
| centrado_con2 | 2 | 6 | 6.736 | 1.000–1.000 | 0.03199 | 0.01127 | 0.1858 | 0.2645 |
| centrado_con2 | 3 | 7 | 6.530 | 1.000–1.000 | 0.04085 | 0.01115 | 0.2081 | 0.3434 |
| centrado_con2 | 4 | 6 | 4.720 | 1.000–1.000 | 0.02562 | -0.00287 | 0.2524 | 0.3824 |
| centrado_con2 | 5 | 6 | 3.197 | 1.000–1.000 | 0.03623 | 0.00246 | 0.2728 | 0.3808 |
| centrado_aco2 | 1 | 9 | 3.499 | 1.000–1.000 | 0.04142 | 0.02640 | 0.1716 | 0.2378 |
| centrado_aco2 | 2 | 4 | 4.521 | 1.000–1.000 | 0.02251 | -0.00121 | 0.1934 | 0.2901 |
| centrado_aco2 | 3 | 6 | 1.149 | 1.000–1.000 | 0.03277 | 0.00642 | 0.2099 | 0.3361 |
| centrado_aco2 | 4 | 3 | 4.908 | 1.000–1.000 | 0.02022 | -0.00954 | 0.2460 | 0.3817 |
| centrado_aco2 | 5 | 9 | 0.589 | 1.000–1.000 | 0.05196 | 0.01778 | 0.2791 | 0.4695 |
