# Equilibrio entre hemisferios · escala 0.05

Red de 400.204 neuronas. Cableado, aprendizaje y homeostasis congelados; cada condición parte del mismo cerebro adulto y dura 8 s. Media de 3 repeticiones con distinta realización del ruido de fondo.

La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales de las dos cortezas en ventanas de 100 ms.

| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) | Noradrenalina al final, I / D | Correlación entre cortezas |
|---|---:|---:|---:|---:|---:|---:|
| la red tal como es (núcleos de la vigilia bilaterales) | 0.03 | 0.10 | 7.2 / 7.1 | 3.10 / 3.22 | 0.98 / 0.98 | +0.22 |
| sin fibras callosas ni comisurales en la corteza | 0.03 | 0.13 | 6.9 / 7.0 | 2.83 / 3.16 | 0.89 / 0.89 | +0.25 |
| solo el locus coeruleus ipsilateral | 0.10 | 0.30 | 6.9 / 7.0 | 2.96 / 3.05 | 0.98 / 1.11 | +0.06 |
| los cuatro núcleos de la vigilia ipsilaterales | 0.15 | 0.35 | 5.4 / 7.2 | 2.24 / 3.34 | 0.80 / 1.08 | +0.02 |
| los cuatro ipsilaterales y sin fibras callosas | 0.14 | 0.42 | 6.9 / 8.2 | 2.61 / 3.18 | 0.95 / 1.20 | +0.03 |

![hemisferios](hemisferios_0.05.png)

*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*

## Lectura

- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa de 0.03 a 0.15 (máxima 0.35) y la correlación entre cortezas de +0.22 a +0.02; con solo el locus coeruleus ipsilateral la asimetría es 0.10. En este cerebro, que maduró con la liberación bilateral, el desequilibrio es parcial; en la red que maduró con la liberación ipsilateral llegaba a apagar un hemisferio (`docs/NEUROQUIMICA.md`).
- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no su diferencia.
- **Fibras callosas.** Cortarlas (138.153 sinapsis) deja la asimetría en 0.03 (frente a 0.03) y la correlación entre cortezas en +0.25 (frente a +0.22). No son lo que mantiene equilibrados los hemisferios en esta red, y tampoco cambian de forma apreciable su sincronía.
- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y otras el otro); por eso se da la asimetría en valor absoluto.
