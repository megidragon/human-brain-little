# Señal de premio y cambios de pesos en P106

Solo se evalúan los 300 s de entrenamiento. R4 y R8 son las autocorrelaciones del avance en ventanas de 4 s a los retardos de 4 y 8 s. R giro es la correlación con el valor absoluto del giro neto en esa ventana. Los giros son grados medios en valor absoluto para todos los tics, los que superan el listón y los que reciben gota. Inicio indica el porcentaje de tics que superan el listón de P95 y también el que mide avance proyectado en el rumbo inicial de la ventana.

## Qué mide el criterio de marcha

| Ensayo | R4 | R8 | R giro | Giro global | Superan | Gotas | Inicio % |
|---|---|---|---|---|---|---|---|
| original_aco1 | +0.19 | +0.16 | -0.11 | 32.2 | 27.1 | 26.5 | 92.5 |
| original_aco2 | -0.11 | +0.01 | -0.00 | 47.6 | 47.6 | 55.3 | 76.0 |
| original_con1 | -0.05 | -0.06 | +0.06 | 34.7 | 32.7 | 34.4 | 84.7 |
| original_con2 | +0.06 | +0.21 | -0.14 | 39.0 | 34.2 | 36.7 | 87.2 |
| centrado_aco1 | -0.00 | -0.05 | +0.13 | 35.3 | 40.5 | 38.0 | 84.6 |
| centrado_aco2 | +0.19 | +0.09 | -0.16 | 38.1 | 32.7 | 36.1 | 90.0 |
| centrado_con1 | -0.10 | -0.01 | +0.06 | 33.6 | 34.8 | 27.6 | 85.2 |
| centrado_con2 | +0.02 | +0.04 | -0.09 | 42.7 | 38.5 | 35.5 | 83.9 |

Mensaje original promedio de los dos hemisferios un segundo antes y un segundo desde la entrada de la gota en la observación. Se excluyen eventos con ventanas truncadas. Las tres últimas columnas usan todos los tics del tramo indicado.

## Respuesta alrededor de la gota

| Ensayo | Gotas válidas | Antes | Después | Cambio | Original 300 s | Aplicado 0–60 s | Aplicado 60–300 s |
|---|---|---|---|---|---|---|---|
| original_aco1 | 40 | 0.0016 | 0.2910 | +0.2895 | 0.0435 | +0.0445 | +0.0432 |
| original_aco2 | 33 | 0.0023 | 0.2427 | +0.2405 | 0.0307 | +0.0353 | +0.0296 |
| original_con1 | 40 | 0.0023 | 0.2934 | +0.2912 | 0.0456 | +0.0463 | +0.0454 |
| original_con2 | 32 | 0.0017 | 0.2552 | +0.2534 | 0.0326 | +0.0237 | +0.0348 |
| centrado_aco1 | 40 | 0.0054 | 0.2523 | +0.2469 | 0.0375 | +0.0343 | -0.0005 |
| centrado_aco2 | 31 | 0.0034 | 0.2845 | +0.2811 | 0.0338 | +0.0264 | +0.0034 |
| centrado_con1 | 39 | 0.0019 | 0.2557 | +0.2538 | 0.0399 | +0.0301 | +0.0057 |
| centrado_con2 | 30 | 0.0021 | 0.2729 | +0.2707 | 0.0320 | +0.0121 | +0.0055 |

Coseno frente a la suma de la exploración regenerada. Para cada serie se recalculan las escrituras con recorte sobre la misma señal y las mismas marcas. En la última columna se divide la media previa por la masa observada desde el arranque. La simulación fuera del motor ignora cambios de conducta y de dopamina inducidos por un cambio de regla.

## Efecto del arranque en frío sobre los pesos

| Ensayo | Vector | Observado | Original | Centrado | Centrado corregido |
|---|---|---|---|---|---|
| original_aco1 | mapa | +0.917 | +0.917 | +0.224 | -0.163 |
| original_aco1 | tono | +0.962 | +0.962 | +0.625 | +0.064 |
| original_aco2 | mapa | +0.857 | +0.857 | +0.083 | -0.242 |
| original_aco2 | tono | +0.908 | +0.908 | +0.343 | -0.072 |
| original_con1 | mapa | +0.935 | +0.935 | +0.450 | +0.014 |
| original_con1 | tono | +0.945 | +0.945 | +0.538 | -0.038 |
| original_con2 | mapa | +0.818 | +0.818 | +0.115 | -0.157 |
| original_con2 | tono | +0.835 | +0.835 | +0.207 | -0.126 |
| centrado_aco1 | mapa | +0.311 | +0.903 | +0.311 | -0.151 |
| centrado_aco1 | tono | +0.426 | +0.925 | +0.426 | -0.280 |
| centrado_aco2 | mapa | +0.340 | +0.859 | +0.340 | +0.038 |
| centrado_aco2 | tono | +0.359 | +0.853 | +0.359 | +0.008 |
| centrado_con1 | mapa | +0.352 | +0.866 | +0.352 | -0.050 |
| centrado_con1 | tono | +0.460 | +0.874 | +0.460 | -0.043 |
| centrado_con2 | mapa | +0.138 | +0.852 | +0.138 | -0.196 |
| centrado_con2 | tono | +0.423 | +0.900 | +0.423 | -0.050 |
