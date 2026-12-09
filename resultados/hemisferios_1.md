# Equilibrio entre hemisferios · escala 1

Red de 8.000.000 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.04 | 0.09 | 10.4 / 11.9 | 2.79 / 3.59 | 1.21 / 1.21 | +0.02 |
| sin fibras callosas ni comisurales en la corteza | 0.05 | 0.10 | 10.8 / 11.5 | 2.78 / 3.37 | 1.23 / 1.23 | -0.05 |
| solo el locus coeruleus ipsilateral | 0.07 | 0.17 | 9.8 / 11.2 | 2.84 / 3.66 | 1.13 / 1.21 | +0.05 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.06 | 0.17 | 11.4 / 11.0 | 2.77 / 3.36 | 1.20 / 1.19 | +0.06 |
| los cuatro ipsilaterales y sin fibras callosas | 0.07 | 0.23 | 10.1 / 10.1 | 2.75 / 3.17 | 1.10 / 1.22 | -0.03 |

![hemisferios](hemisferios_1.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.04 a 0.06 (máxima 0.17) y la correlación entre cortezas de +0.02 a +0.06; con solo el locus coeruleus ipsilateral la asimetría es 0.07. En esta simulación el desequilibrio no llega a distinguirse del de la red sin tocar.
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (2.777.240 sinapsis) deja la asimetría en 0.05 (frente a 0.04) y la correlación entre cortezas en -0.05 (frente a +0.02). No son lo que mantiene equilibrados los hemisferios en esta red; sí aportan parte de su sincronía rápida.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
