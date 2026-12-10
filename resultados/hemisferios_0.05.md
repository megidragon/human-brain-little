# Equilibrio entre hemisferios · escala 0.05

Red de 400.176 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.02 | 0.09 | 11.8 / 11.2 | 3.50 / 3.22 | 1.27 / 1.27 | +0.33 |
| sin fibras callosas ni comisurales en la corteza | 0.03 | 0.10 | 12.9 / 12.2 | 3.65 / 3.33 | 1.41 / 1.41 | +0.29 |
| solo el locus coeruleus ipsilateral | 0.05 | 0.19 | 11.2 / 12.9 | 3.32 / 3.53 | 1.03 / 1.63 | +0.31 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.11 | 0.35 | 10.1 / 11.8 | 3.36 / 3.49 | 1.18 / 1.45 | +0.02 |
| los cuatro ipsilaterales y sin fibras callosas | 0.13 | 0.32 | 11.1 / 12.9 | 3.14 / 3.37 | 1.13 / 1.47 | -0.00 |

![hemisferios](hemisferios_0.05.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.02 a 0.11 (máxima 0.35) y la correlación entre cortezas de +0.33 a +0.02; con solo el locus coeruleus ipsilateral la asimetría es 0.05. En este cerebro, que maduró con la liberación bilateral, el desequilibrio es parcial; en la red que maduró con la liberación ipsilateral llegaba a apagar un hemisferio (`docs/NEUROQUIMICA.md`).
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (138.406 sinapsis) deja la asimetría en 0.03 (frente a 0.02) y la correlación entre cortezas en +0.29 (frente a +0.33). No son lo que mantiene equilibrados los hemisferios en esta red, y tampoco cambian de forma apreciable su sincronía.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
