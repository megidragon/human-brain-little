# Equilibrio entre hemisferios · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.03 | 0.09 | 10.9 / 10.7 | 3.14 / 3.53 | 1.20 / 1.20 | +0.01 |
| sin fibras callosas ni comisurales en la corteza | 0.02 | 0.09 | 11.1 / 10.7 | 3.17 / 3.39 | 1.22 / 1.22 | -0.16 |
| solo el locus coeruleus ipsilateral | 0.06 | 0.18 | 11.6 / 10.2 | 3.30 / 3.54 | 1.37 / 1.16 | +0.03 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.07 | 0.22 | 12.6 / 11.4 | 3.57 / 3.91 | 1.28 / 1.19 | +0.09 |
| los cuatro ipsilaterales y sin fibras callosas | 0.07 | 0.22 | 11.5 / 10.2 | 3.47 / 3.72 | 1.33 / 1.15 | +0.03 |

![hemisferios](hemisferios_1.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.03 a 0.07 (máxima 0.22) y la correlación entre cortezas de +0.01 a +0.09; con solo el locus coeruleus ipsilateral la asimetría es 0.06. En esta simulación el desequilibrio no llega a distinguirse del de la red sin tocar.
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (2.770.841 sinapsis) deja la asimetría en 0.02 (frente a 0.03) y la correlación entre cortezas en -0.16 (frente a +0.01). No son lo que mantiene equilibrados los hemisferios en esta red; sí aportan parte de su sincronía rápida.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
