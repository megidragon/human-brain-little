# Equilibrio entre hemisferios · escala 0.05

Red de 400.148 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.03 | 0.07 | 9.2 / 9.1 | 2.98 / 3.18 | 1.01 / 1.01 | +0.31 |
| sin fibras callosas ni comisurales en la corteza | 0.03 | 0.08 | 9.6 / 9.1 | 3.26 / 3.17 | 1.20 / 1.20 | +0.21 |
| solo el locus coeruleus ipsilateral | 0.07 | 0.19 | 10.3 / 9.1 | 3.18 / 3.18 | 1.21 / 1.14 | +0.12 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.13 | 0.33 | 9.2 / 6.9 | 3.28 / 2.70 | 1.27 / 0.99 | +0.10 |
| los cuatro ipsilaterales y sin fibras callosas | 0.12 | 0.35 | 10.9 / 7.0 | 3.30 / 2.51 | 1.37 / 0.89 | -0.04 |

![hemisferios](hemisferios_0.05.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.03 a 0.13 (máxima 0.33) y la correlación entre cortezas de +0.31 a +0.10; con solo el locus coeruleus ipsilateral la asimetría es 0.07. En este cerebro, que maduró con la liberación bilateral, el desequilibrio es parcial; en la red que maduró con la liberación ipsilateral llegaba a apagar un hemisferio (`docs/NEUROQUIMICA.md`).
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (138.493 sinapsis) deja la asimetría en 0.03 (frente a 0.03) y la correlación entre cortezas en +0.21 (frente a +0.31). No son lo que mantiene equilibrados los hemisferios en esta red; sí aportan parte de su sincronía rápida.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
