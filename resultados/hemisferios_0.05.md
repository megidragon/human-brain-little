# Equilibrio entre hemisferios · escala 0.05

Red de 400.156 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.02 | 0.07 | 7.8 / 7.5 | 3.08 / 2.84 | 1.09 / 1.09 | +0.28 |
| sin fibras callosas ni comisurales en la corteza | 0.02 | 0.07 | 8.1 / 7.8 | 3.00 / 2.95 | 1.11 / 1.11 | +0.15 |
| solo el locus coeruleus ipsilateral | 0.06 | 0.19 | 8.1 / 8.0 | 3.03 / 2.95 | 1.02 / 1.03 | +0.25 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.16 | 0.39 | 6.7 / 8.5 | 2.80 / 2.94 | 1.13 / 1.23 | +0.08 |
| los cuatro ipsilaterales y sin fibras callosas | 0.16 | 0.37 | 7.4 / 8.5 | 2.85 / 2.77 | 1.10 / 0.91 | -0.08 |

![hemisferios](hemisferios_0.05.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.02 a 0.16 (máxima 0.39) y la correlación entre cortezas de +0.28 a +0.08; con solo el locus coeruleus ipsilateral la asimetría es 0.06. En este cerebro, que maduró con la liberación bilateral, el desequilibrio es parcial; en la red que maduró con la liberación ipsilateral llegaba a apagar un hemisferio (`docs/NEUROQUIMICA.md`).
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (138.705 sinapsis) deja la asimetría en 0.02 (frente a 0.02) y la correlación entre cortezas en +0.15 (frente a +0.28). No son lo que mantiene equilibrados los hemisferios en esta red; sí aportan parte de su sincronía rápida.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
