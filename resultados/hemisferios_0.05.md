# Equilibrio entre hemisferios · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.02 | 0.08 | 10.2 / 10.4 | 3.13 / 3.09 | 1.16 / 1.16 | +0.29 |
| sin fibras callosas ni comisurales en la corteza | 0.02 | 0.07 | 9.7 / 9.9 | 2.82 / 3.01 | 1.08 / 1.08 | +0.46 |
| solo el locus coeruleus ipsilateral | 0.11 | 0.38 | 10.7 / 8.1 | 3.23 / 2.62 | 1.42 / 0.81 | +0.15 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.20 | 0.53 | 12.4 / 7.6 | 3.20 / 2.76 | 1.46 / 0.79 | +0.08 |
| los cuatro ipsilaterales y sin fibras callosas | 0.22 | 0.61 | 13.1 / 5.4 | 3.54 / 2.20 | 1.53 / 0.74 | -0.04 |

![hemisferios](hemisferios_0.05.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.02 a 0.20 (máxima 0.53) y la correlación entre cortezas de +0.29 a +0.08; con solo el locus coeruleus ipsilateral la asimetría es 0.11. En este cerebro, que maduró con la liberación bilateral, el desequilibrio es parcial; en la red que maduró con la liberación ipsilateral llegaba a apagar un hemisferio (`docs/NEUROQUIMICA.md`).
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (138.679 sinapsis) deja la asimetría en 0.02 (frente a 0.02) y la correlación entre cortezas en +0.46 (frente a +0.29). No son lo que mantiene equilibrados los hemisferios en esta red, y tampoco cambian de forma apreciable su sincronía.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
