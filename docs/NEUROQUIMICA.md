# Neuroquímica y aprendizaje

Cómo reacciona la red a los químicos y cómo esos químicos gobiernan el aprendizaje. Las tablas completas (qué núcleo libera qué, sobre qué regiones, qué receptores tiene cada tipo celular, qué hace cada fármaco) se generan del genoma y están en [TABLAS_NEUROQUIMICA.md](TABLAS_NEUROQUIMICA.md). El código es `cerebro/neuroquimica.py`; los datos, `cerebro/genoma/quimica.py`.

## 1. Transmisión por volumen

Las sinapsis rápidas (glutamato y GABA) conectan una neurona con otra. Los neuromoduladores no: se vierten al espacio extracelular y bañan regiones enteras. Así está modelado:

- Cada par (región del atlas, hemisferio) es un **compartimento**: 172 en total.
- Cada compartimento tiene una **concentración** de cada una de las 13 sustancias.
- Las neuronas moduladoras no tienen sinapsis rápidas. Cuando disparan, **liberan** su transmisor en los compartimentos que inervan (con la densidad de inervación que indica el genoma) y este se **aclara** con una constante de tiempo propia:

```
dC/dt = liberación − C / τ        liberación ∝ tasa de disparo del núcleo
```

Las unidades se eligen de modo que, con el núcleo disparando a su tasa de reposo, la concentración sea 1 («nivel tónico»). En la red adulta de 8 millones, sin estímulos, los niveles medios quedan entre 0,98 y 1,26.

| Sustancia | La liberan | τ de aclaramiento |
|---|---|---:|
| Dopamina | sustancia negra compacta (→ estriado dorsal), área tegmental ventral (→ accumbens, amígdala, corteza frontal) | 0,3 s |
| Serotonina | rafe dorsal (→ prosencéfalo), mediano (→ hipocampo), magno (→ médula) | 0,8 s |
| Noradrenalina | locus coeruleus (→ casi todo) | 0,6 s |
| Acetilcolina | núcleo basal de Meynert (→ corteza), septum (→ hipocampo), pedunculopontino (→ tálamo), interneuronas del estriado | 0,15 s |
| Histamina | núcleo tuberomamilar | 1,5 s |
| Orexina | hipotálamo lateral (→ núcleos de la vigilia) | 3 s |
| Opioides endógenos | núcleo arqueado, sustancia gris periacueductal (→ médula) | 2 s |
| Oxitocina, vasopresina | neuronas magnocelulares (liberación central) | 4 s |
| CRH central | amígdala central (→ locus coeruleus, rafe) | 3 s |
| Cortisol | bucle hipotálamo–hipófisis–suprarrenal (lo dispara la neurona de CRH; llega a todo el encéfalo) | 15 s |
| Melatonina | pineal | 10 s |
| Adenosina | la propia actividad cortical; con cuerpo, la presión de sueño ([ARQUITECTURA.md](ARQUITECTURA.md#sueño-y-vigilia)) | 20 s |

## 2. Receptores

Lo que hace una sustancia depende de **quién la escucha**. Cada tipo celular tiene un perfil de receptores (43 perfiles; 22 receptores), y cada receptor convierte la concentración en un efecto:

```
activación = (C + agonista·K) / (C + agonista·K + K·antagonista)
corriente  = densidad · I · (activación − activación tónica)
ganancia   = 1 + densidad · g · (activación − activación tónica)
```

`K` es la afinidad (D2 es de alta afinidad y siente las pausas; D1 es de baja afinidad y siente las ráfagas), `I` el signo y tamaño del efecto (los receptores acoplados a Gs o Gq excitan; los acoplados a Gi inhiben) y `g` el cambio de la ganancia sináptica.

Dos consecuencias importantes:

- **En reposo el efecto es exactamente cero.** Lo que actúa son las desviaciones respecto del nivel tónico: ráfagas, pausas, fármacos y lesiones.
- **La misma sustancia hace cosas opuestas en células distintas.** La dopamina excita a las neuronas espinosas de la vía directa (D1) e inhibe a las de la indirecta (D2); la serotonina inhibe por 5-HT1A y excita por 5-HT2A; la acetilcolina excita a las piramidales (M1) y frena al núcleo reticular del tálamo (M2).

Circuitos químicos que salen de ahí sin programarlos aparte:

- **Autorreceptores**: 5-HT1A en el rafe, α2 en el locus coeruleus, D2 en las neuronas de dopamina, H3 en las de histamina. Por eso un inhibidor de la recaptación de serotonina sube la serotonina y a la vez **frena el rafe**.
- **Vigilia y sueño**: la orexina excita a los núcleos de la vigilia (locus coeruleus, rafe, tuberomamilar, prosencéfalo basal); el área preóptica ventrolateral los inhibe; la adenosina, que sin cuerpo sigue a la actividad cortical y con cuerpo a la presión de sueño, frena por receptores A1 al prosencéfalo basal, el tuberomamilar, la orexina, el locus coeruleus y el pedunculopontino, y excita por A2A al área preóptica ventrolateral.
- **Estrés**: amígdala central → CRH → locus coeruleus; neurona de CRH del hipotálamo → cortisol → receptores de glucocorticoides del hipocampo y de la propia neurona de CRH (retroalimentación negativa).
- **Dolor**: los opioides, la serotonina y la noradrenalina descendentes cierran una **compuerta presináptica** sobre los nociceptores.

### Lateralidad: un solo estado de vigilia

Cada núcleo libera en su propio hemisferio (dopamina nigroestriada y mesolímbica, acetilcolina del núcleo basal y del septum, interneuronas del estriado, péptidos) o en los dos (rafe, **locus coeruleus, tuberomamilar, orexina y pedunculopontino**, cortisol, melatonina, adenosina). La tabla está en [TABLAS_NEUROQUIMICA.md](TABLAS_NEUROQUIMICA.md).

Que el sistema activador sea bilateral no es un detalle. En la primera versión cada uno de esos cuatro núcleos liberaba solo en su lado, y la red de 8 millones desarrolló una **vigilia de un solo hemisferio**:

- sin estímulos, los dos hemisferios se alternaban cada pocos segundos (pico del espectro en 0,1 Hz; correlación entre hemisferios de −0,40);
- al congelar la homeostasis para hacer un experimento, uno de los dos se apagaba en dos segundos (tálamo a 13,5 Hz en un lado y 0,8 Hz en el otro).

La causa es un bucle de realimentación positiva —corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables → más corteza— cerrado **por separado en cada hemisferio**, mientras que el freno lento (la adenosina, que se acumula con la actividad cortical) era común a los dos: la suma de los dos hemisferios quedaba estabilizada y su diferencia no. Se comprobó en la red al 5 %:

| Intervención (todo lo demás congelado, 8 s; media de 3 repeticiones con distinto ruido) | Asimetría media del tálamo, \|I − D\| / (I + D) |
|---|---:|
| ninguna | 0,43 |
| cortar todas las fibras callosas y comisurales de la corteza (1 repetición) | 0,42 |
| liberación bilateral solo del locus coeruleus | 0,17 |
| solo del tuberomamilar, de la orexina o del pedunculopontino | 0,35 – 0,37 |
| liberación bilateral de los cuatro | **0,03** |

Con la liberación bilateral, la red de 8 millones deja de alternar y ningún hemisferio se apaga al congelarla. En el cerebro actual los dos hemisferios comparten un vaivén lento, con el pico del espectro en 0,3 Hz (correlación entre hemisferios de +0,21 en vez de −0,40); en el anterior a la presión de sueño no había vaivén lento: la correlación era de +0,02 y la potencia se repartía entre 4 y 13 Hz. El experimento `experimentos/hemisferios.py` repite la prueba al revés sobre esa red: devuelve a los cuatro núcleos su liberación ipsilateral, o corta los 2,8 millones de sinapsis callosas y comisurales (`resultados/hemisferios_1.md`). Cortar las fibras nunca ha cambiado la asimetría del tálamo (en el cerebro actual sí baja la correlación entre las dos cortezas, de +0,21 a −0,01: aportan parte de su sincronía rápida). Devolver la liberación ipsilateral sube la asimetría de 0,02 a 0,09 en 8 s en el cerebro actual (máxima 0,26): queda por encima de la red sin tocar en las tres repeticiones y por más de los 0,05 a partir de los que el experimento lo da por desequilibrio (el informe lo llama parcial), aunque ningún hemisferio se apaga; en el anterior a la presión de sueño, de 0,03 a 0,07 (máxima 0,22), por debajo de ese umbral; en el primero con los reflejos del tronco y la médula, de 0,04 a 0,19 (tálamo a 6,4 Hz en un lado y 11,8 en el otro), sin que ningún hemisferio se apagara; en los dos cerebros adultos anteriores, de 0,02 a 0,15 y de 0,04 a 0,06.

En el cerebro adulto anterior la diferencia se atribuyó al componente lento (NMDA) que se añadió a las vías de avance del hipocampo. Se comprobó al 25 % de escala con seis cerebros (el original, el de entonces y cuatro variantes del hipocampo ensayadas durante el diseño): la asimetría provocada quedaba entre 0,11 y 0,18 en los tres desarrollados sin ese componente y entre 0,05 y 0,09 en los tres desarrollados con él. No era un freno que actuara en el momento: con los cuatro núcleos ipsilaterales, anular las salidas del septum lateral, la comisura del hipocampo, la proyección del subículo a los cuerpos mamilares o las propias proyecciones lentas dejaba la asimetría donde estaba (entre 0,04 y 0,07), y tampoco era el interruptor del sueño. El primer cerebro con los reflejos del tronco y la médula, que llevaba también el componente lento, volvió a desequilibrarse: 0,19 a escala completa y de 0,03 a 0,19 al 25 %. El componente lento no basta, pues, para explicarlo, y no está identificado qué parte del genoma de los reflejos lo cambia. Tampoco aquí es una vía que actúe en el momento. En el cerebro del 25 %, cortar la vía del dorsomedial a la orexina (el dorsomedial cambió con la termorregulación) sube la asimetría a 0,30, cortar la del colículo superior al pedunculopontino y al tálamo intralaminar (el colículo cambió con la mirada) la deja en 0,20, y callar el colículo profundo la sube a 0,28; dejar bilateral la orexina la baja a 0,12. En todas estas pruebas, lo que quita excitación a los sistemas de la vigilia agranda el desequilibrio. La diferencia está en cómo madura la red, y sigue sin explicar. En la red del 5 % el desequilibrio aparece también con el genoma actual (de 0,02 a 0,11).

Es una **aproximación**: en el encéfalo real la proyección cortical del locus coeruleus y la talámica del pedunculopontino predominan en su propio lado, y lo que mantiene unidos los hemisferios es que los núcleos de ambos lados descargan en sincronía porque reciben las mismas aferencias. El modelo funde las dos cosas en una.

## 3. Fármacos

`c.farmaco('nombre', dosis)` aplica uno de los 22 fármacos de la tabla; `c.retirar_farmacos()` los quita. Cada uno actúa por uno o varios de estos mecanismos:

| Mecanismo | Ejemplos |
|---|---|
| Bloquear la recaptación (alarga el aclaramiento) | cocaína (dopamina, noradrenalina, serotonina), ISRS, fisostigmina (acetilcolinesterasa) |
| Cambiar la liberación | anfetamina y levodopa (más), reserpina (vacía las vesículas) |
| Agonista de un receptor | morfina (μ), nicotina, clonidina (α2), psilocibina (5-HT2A), agonista D2, melatonina |
| Antagonista de un receptor | haloperidol (D2), naloxona (μ), cafeína (adenosina), escopolamina (muscarínicos), propranolol (β), antihistamínico (H1), suvorexant (orexina) |
| Canal iónico (efecto global) | benzodiacepina y alcohol (potencian GABA_A), ketamina y alcohol (frenan NMDA: la parte NMDA de cada sinapsis excitadora y las proyecciones lentas propias del hipocampo) |

También se puede **lesionar** un núcleo (`c.lesionar('gb.snc.*.DA', 0.9)`) o **inyectar** una sustancia en una región (`c.q.inyectar('DA', 2.0, 'putamen')`).

## 4. La química gobierna el aprendizaje

Aquí está la parte «biológica» del aprendizaje. Hay cuatro señales, todas locales a la región de la sinapsis:

### Dopamina: el tercer factor

En las sinapsis sobre el estriado (unas 870.000), la coincidencia entre la espiga presináptica y la postsináptica **no cambia el peso**: solo deja una **traza de elegibilidad** que se apaga sola. Cada 50 ms, cada sinapsis elegible cambia en proporción a su traza y a la **señal de dopamina** de su región:

```
señal = (dopamina − dopamina esperada) / nivel tónico
```

La «dopamina esperada» es una media lenta (8 s) de la propia concentración: lo que cuenta es que haya **más o menos de lo habitual** (error de predicción de la recompensa). El signo depende del receptor:

- vía directa (D1): más dopamina de la esperada **refuerza** las sinapsis elegibles;
- vía indirecta (D2): las **debilita**. Con menos dopamina de la esperada, al revés.

La dopamina no la pone el experimentador: la liberan las neuronas de la sustancia negra y del área tegmental ventral cuando les llega, por las vías de la red, un sabor dulce (ráfaga) o uno amargo o un dolor (pausa, a través de la habénula lateral y el núcleo rostromedial tegmental).

### Serotonina: paciencia y aversión

Dos papeles, ambos **hipótesis del modelo** inspiradas en la literatura (no hay consenso sobre la función de la serotonina):

- **Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad: `vida = 600 ms × serotonina relativa` (entre 180 ms y 1,8 s). Con más serotonina, una recompensa que llega tarde todavía encuentra viva la traza de lo que la causó.
- **Oponente aversivo.** Un aumento fásico de serotonina se resta de la señal de dopamina (la mitad de su tamaño).

### Acetilcolina y noradrenalina: la puerta

La plasticidad hebbiana de la corteza, el hipocampo y la amígdala (STDP, 75 millones de sinapsis) va más deprisa o más despacio según la química de la región:

```
puerta = 1 + 0,6 · (acetilcolina − 1) + 0,4 · (noradrenalina − 1)        (entre 0,25 y 3)
```

Atención (acetilcolina) y alerta o novedad (noradrenalina) abren la puerta; sin ellas la corteza casi no aprende.

### Cerebelo: el error llega por un cable

La cuarta señal no es química: es la **fibra trepadora** de la oliva inferior. Una sinapsis de fibra paralela que estuvo activa poco antes de que llegue la trepadora se deprime; si no hay error se recupera despacio.

## 5. Qué se ha medido

Los informes están en `resultados/`:

- `farmacos_1.md`: matriz fármaco × sistema (tasa de disparo de 21 sistemas y nivel de 9 lecturas químicas), con simulaciones placebo para separar el efecto del fármaco de la variabilidad propia de la red; lesión de la sustancia negra con y sin levodopa; analgesia con morfina y naloxona; recompensa bajo fármacos.
- `dosis_1.md`: curvas dosis-respuesta de cuatro fármacos (benzodiacepina, cafeína, cocaína y haloperidol), para ver si el efecto crece poco a poco o la red cambia de estado de golpe.
- `beta_1.md`: ritmo del núcleo subtalámico y del pálido externo, medido espiga a espiga, en la red sana y con la lesión de la sustancia negra, para comprobar si aparece la oscilación beta exagerada del parkinsonismo.
- `aprendizaje_1.md`: emparejamiento corteza–recompensa, castigo, ráfaga de serotonina, red sin dopamina y sin rafe, y un contrafactual que acorta solo la vida de la traza de elegibilidad; aprendizaje del cerebelo; puerta colinérgica y noradrenérgica.
- `hemisferios_1.md`: qué ocurre si los núcleos de la vigilia vuelven a liberar solo en su hemisferio, y si se corta el cuerpo calloso.

El resumen de lo que salió está en el [README](../README.md).

## 6. Qué viene de la base de conocimiento y qué es del modelo

**De la base de conocimiento** (`02-celular/04`, `01-anatomia/05`): qué núcleo libera cada sustancia y hacia dónde proyecta; las familias de receptores y su signo (D1 excitador, D2 inhibidor; α2, 5-HT1A y H3 como autorreceptores inhibidores; M1 excitador, M2 inhibidor…); el mecanismo de cada fármaco; la regla de Marr–Albus–Ito del cerebelo; la dopamina como error de predicción.

**Del modelo** (parámetros elegidos, no medidos): todas las magnitudes numéricas —densidades de inervación y de receptores, afinidades, tamaño de cada efecto, constantes de aclaramiento— y las reglas concretas de la sección 4 (la vida de la traza, el peso del término aversivo, los coeficientes de la puerta).

Limitaciones que conviene conocer al leer los resultados:

- **Tono opioide.** Los opioides endógenos tienen un nivel tónico apreciable: con morfina y naloxona juntas la respuesta del tálamo al dolor queda por encima de la normal (+7,4 frente a +6,7 Hz), porque la naloxona bloquea también ese tono. En una persona sana la naloxona sola apenas se nota.
- **Los fármacos no se «esperan».** La dopamina esperada solo puede adaptarse hasta 1,6 veces el nivel tónico. Bajo cocaína o anfetamina la dopamina queda por encima de ese tope y la señal de refuerzo es positiva de forma permanente; con un ISRS ocurre lo mismo con el término aversivo de la serotonina. Es una propiedad del modelo, parecida a algunas teorías de la adicción, pero no está validada.
- **La dosis no son miligramos.** La dosis multiplica linealmente el efecto del fármaco sobre su diana; la dosis 1 es un valor elegido, no calibrado contra ninguna dosis clínica. La cocaína, la cafeína y el haloperidol dan una respuesta graduada entre un cuarto y el doble de esa dosis (`dosis_1.md`).
- **Depresores de margen estrecho.** La benzodiacepina pasa deprisa de sedar a apagar la red: en la red completa, un cuarto de la dosis ya quita el 31 % de la actividad de la corteza, la mitad el 50 % y la dosis entera el 90 %. En la red del 5 % la caída es más gradual (−19, −29, −65 y −88 % con las mismas cuatro dosis); no está estudiado por qué la red grande se apaga en un margen más estrecho.
- **Nicotina.** Baja la actividad de las piramidales de capa 5 (−17 %) y la del conjunto de la corteza (−16 %) en lugar de subirla.
- **Morfina y clonidina en reposo.** Frenan el locus coeruleus (−15 y −30 %) y la noradrenalina de la corteza (−20 y −25 %), pero sin llegar a tres veces lo que la red varía por sí sola, que en los núcleos moduladores es mayor que en el cerebro anterior a la presión de sueño (el locus coeruleus, un 10 % frente a un 7 %). La clonidina hace casi lo mismo que en ese cerebro (−32 y −36 %); la morfina, menos que en él (−34 y −34 %), y no está estudiado por qué. Contra el dolor las dos actúan como antes (`farmacos_1.md`, apartado B2).
- **Parkinsonismo incompleto.** Sin dopamina la vía indirecta se dispara, la salida inhibidora de los ganglios basales sube y el tálamo motor se frena (−20 %, cuando la red varía por sí sola un 5 %), pero el subtalámico no sube (−1 %) y no aparece la oscilación beta exagerada: el ritmo de unos 28 Hz que comparten el subtalámico y el pálido externo existe ya en la red sana y, con la lesión, no gana potencia (−8 % y −9 %, sin separarse de lo que varía de una repetición a otra; 4 repeticiones de cada condición; `beta_1.md`). Lo que sí crece con claridad es la potencia por debajo de 13 Hz (en el subtalámico, un 219 %).
- **Efectos agudos.** Las simulaciones duran segundos: no hay tolerancia, ni adaptación de receptores, ni los efectos de semanas de un antidepresivo.
- **Núcleos pequeños.** Con pocas neuronas el nivel de una sustancia es ruidoso. En la red completa el locus coeruleus tiene 200 neuronas y la sustancia negra 500; a escala reducida ese ruido es mucho mayor y empuja los pesos dopaminérgicos hacia la mitad de su rango.
- **No modelado**: endocannabinoides, óxido nítrico, glicina, cotransmisión y receptores presinápticos fuera de la vía del dolor.
