# Red neuronal con la organización del encéfalo humano

Una red de **8.000.000 de neuronas de impulsos** que sigue el mapa del encéfalo documentado en este proyecto: las mismas divisiones, los mismos núcleos, las vías que los comunican (con sus cruces) y los sistemas químicos que los modulan. Es una **prueba**, en el espíritu del conectoma de la mosca pero mucho menos real: no reproduce un cerebro concreto, sino una estructura genérica parecida a la humana, para ver cómo se comporta.

Lo que la define:

- **Se cablea sola.** El «genoma» no contiene ni una sinapsis: solo dice qué poblaciones existen y quién *puede* conectarse con quién. La red nace con 0 sinapsis y crea las suyas (173 millones) con crecimiento dependiente de la actividad, sobreproducción y poda.
- **Aprende con reglas biológicas.** Sin retropropagación ni función de coste: plasticidad hebbiana (STDP) abierta por la acetilcolina y la noradrenalina, aprendizaje por refuerzo de tres factores gobernado por la **dopamina** y modulado por la **serotonina**, aprendizaje supervisado por la fibra trepadora en el cerebelo, y homeostasis.
- **Reacciona a los químicos.** 13 sustancias (dopamina, serotonina, noradrenalina, acetilcolina, histamina, orexina, opioides, oxitocina, vasopresina, CRH, cortisol, melatonina, adenosina) que se liberan y difunden por regiones, 22 receptores repartidos según el tipo celular y 22 fármacos (cocaína, anfetamina, ISRS, levodopa, haloperidol, morfina, naloxona, cafeína, benzodiacepinas, alcohol, ketamina…).
- **Entradas y salidas documentadas una por una.** 14.616 neuronas receptoras y 4.152 efectoras: [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md).

| | |
|---|---:|
| Neuronas | 8.000.000 (1/10.750 de un encéfalo humano) |
| Poblaciones | 1.042, en 86 regiones del atlas del proyecto |
| Proyecciones permitidas por el genoma | 8.935 |
| Sinapsis creadas por la red | 173.299.658 |
| Memoria / velocidad | 2,3 GB · ≈ 14 s reales por segundo simulado (CPU de 12 hilos) |

## Inicio rápido

Hace falta Python 3.10 o posterior con `numpy`, `numba` y `matplotlib`:

```powershell
pip install numpy numba matplotlib
```

Todo se ejecuta desde esta carpeta (`red-neuronal/`). Para comprobar en un par de minutos que la red funciona (usa la red del 5 %, 400.000 neuronas; si no está guardada, la desarrolla primero):

```powershell
python pruebas/prueba_rapida.py
```

Los experimentos. El primer argumento es la **escala**: `1.0` son los 8 millones; `0.05` es la misma red con 400.000 neuronas, que va casi en tiempo real y sirve para probar.

| Orden | Qué hace | 5 % | 8 millones |
|---|---|---:|---:|
| `python experimentos/desarrollo.py 1.0` | La red nace sin sinapsis, se cablea, madura y se guarda | 40 s | 12 min |
| `python experimentos/estimulos.py 1.0 4` | Batería de 27 estímulos: ¿llega la señal adonde dice la anatomía? | ≈ 6 min | ≈ 35 min |
| `python experimentos/farmacos.py 1.0 rapido` | Matriz fármaco × sistema, parkinsonismo, analgesia, recompensa | ≈ 6 min | 33 min |
| `python experimentos/farmacos.py 1.0 dosis` | Curvas dosis-respuesta de cuatro fármacos | ≈ 3 min | 15 min |
| `python experimentos/farmacos.py 1.0 beta` | Ritmo del subtalámico, sano y con la lesión de la sustancia negra | ≈ 1 min | 11 min |
| `python experimentos/aprendizaje.py 1.0 6` | Dopamina, serotonina, acetilcolina/noradrenalina y cerebelo | ≈ 8 min | 36 min |
| `python experimentos/hemisferios.py 1.0 8 1` | Qué mantiene acompasados los dos hemisferios | ≈ 2 min | 9 min |

Tiempos en un PC de 12 hilos. Los del 5 % son aproximados: se midieron con 2 o 3 hilos mientras la red completa ocupaba el resto. `farmacos.py` con `todos` en lugar de `rapido` prueba los 22 fármacos; `aprendizaje.py 1.0 6 C` repite solo la parte C (o la A, o la B) y conserva el resto del informe.

El desarrollo guarda el cerebro adulto en `resultados/estado_adulto_<escala>/` y los demás experimentos lo reutilizan (si no existe, lo desarrollan). Cada experimento escribe un informe `resultados/<experimento>_<escala>.md`.

### Usarla desde Python

```python
from cerebro import Cerebro

c = Cerebro(escala=0.05)           # 400.000 neuronas; escala=1.0 son los 8 millones
c.desarrollar(30)                  # 30 s de vida: de 0 sinapsis al cableado completo
c.madurar()                        # paso a la fisiología adulta

c.estimular('ent.gusto.*.ganglios', grupo='dulce')     # enciende receptores (aquí, el sabor dulce)
m = c.medir(500)                                        # avanza 500 ms y mide
m.tasa('gb.vta.*.DA')                                   # Hz de las neuronas de dopamina
m.nivel('DA', 'accumbens')                              # dopamina en el accumbens (1 = nivel tónico)
c.reposo()                                              # todas las entradas a su tasa basal

c.farmaco('cocaina')                                    # uno de los 22 fármacos
c.lesionar('gb.snc.*.DA', 0.9)                          # mata el 90 % de la sustancia negra
c.leer_salidas(500)                                     # {'sal.medular.D.motoneuronas:biceps': Hz, ...}
c.guardar('mi_cerebro'); c.cargar('mi_cerebro')
```

Los nombres de las poblaciones son `división.región.lado.población` (`ctx.v1.I.L4`: capa 4 de la corteza visual primaria izquierda) y admiten comodines. Están todos en [docs/POBLACIONES.md](docs/POBLACIONES.md).

## Qué hay dentro

```
red-neuronal/
├── cerebro/
│   ├── genoma/          qué poblaciones existen y qué puede conectarse con qué
│   │   ├── corteza.py       36 áreas × 2 hemisferios × 9 poblaciones laminares, fascículos, comisuras
│   │   ├── subcortical.py   tálamo, ganglios basales, hipocampo, amígdala, hipotálamo, olfato…
│   │   ├── tronco.py        mesencéfalo, protuberancia, bulbo, núcleos moduladores, vías largas
│   │   ├── cerebelo.py      10 lóbulos por lado, núcleos profundos, oliva inferior
│   │   ├── entradas.py      neuronas receptoras        salidas.py   neuronas efectoras
│   │   └── quimica.py       sustancias, receptores, fármacos
│   ├── red.py           construye la red a la escala pedida
│   ├── nucleo.py        motor numérico (numba, varios hilos)
│   ├── neuroquimica.py  química por volumen y señales de aprendizaje
│   ├── simulador.py     la clase Cerebro
│   └── documentar.py    genera docs/ a partir del genoma
├── experimentos/        desarrollo, estímulos, fármacos, aprendizaje, hemisferios
├── pruebas/             prueba rápida de regresión
├── docs/                documentación
└── resultados/          informes, figuras y cerebros adultos guardados
```

## Los sistemas del encéfalo

| División | Neuronas | Qué incluye |
|---|---:|---|
| **Cerebelo** | 6.400.000 | 10 lóbulos por hemisferio con granulosas, Golgi, Purkinje e interneuronas moleculares; núcleos dentado, interpuesto y fastigio; oliva inferior |
| **Neocorteza** | 1.483.772 | 36 áreas por hemisferio; en cada una, capas 2/3, 4, 5 (IT y ET) y 6 más interneuronas PV, SST, VIP y Lamp5 |
| Tálamo | 21.400 | 13 núcleos de relevo, asociación e intralaminares, y el núcleo reticular |
| Ganglios basales | 21.500 | caudado, putamen y accumbens (vías directa D1 e indirecta D2), pálidos, subtalámico, sustancia negra y área tegmental ventral |
| Hipocampo y sistema olfatorio | 19.200 | giro dentado, CA3, CA1, subículo; bulbo olfatorio y corteza piriforme |
| Amígdala, claustro, habénula, prosencéfalo basal | 7.780 | núcleos basolateral y central; Ch4 (Meynert) y septum |
| Hipotálamo | 3.180 | hambre y saciedad, sed, temperatura, estrés, reloj circadiano, sueño y vigilia |
| Tronco del encéfalo | 24.400 | colículos, sustancia gris periacueductal, rafe, locus coeruleus, pedunculopontino, formación reticular, relevos sensoriales, generador del ritmo respiratorio |
| **Entradas** | 14.616 | olfato, visión, audición, equilibrio, gusto, tacto, propiocepción, dolor, temperatura, vísceras y sensores de la sangre |
| **Salidas** | 4.152 | motoneuronas (ojos, cara, lengua, cuello, médula), sistema autónomo, hormonas, respiración |

El reparto sigue la base de conocimiento: el cerebelo tiene el 80 % de las neuronas y la corteza el 19 %. Los núcleos pequeños están sobrerrepresentados a propósito (a esta escala el locus coeruleus tendría dos neuronas).

## Neuronas de entrada y de salida

La red solo se comunica con el exterior por ellas. Están documentadas a tres niveles:

- [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md): cada población, sus grupos (un sabor, una banda de frecuencia, un músculo…), su tasa, por qué nervio entra o sale y a qué se conecta dentro.
- `docs/entradas_neuronas.csv` (14.616 filas) y `docs/salidas_neuronas.csv` (4.152 filas): **una fila por neurona**, con su índice global, población, lado, grupo y posición.
- `docs/entradas_salidas.json`: lo mismo en formato legible por programas.

| Entradas (receptoras) | Neuronas | | Salidas (efectoras) | Neuronas |
|---|---:|---|---|---:|
| Visión (retina) | 4.928 | | Motoneuronas de la médula (brazos, tronco, piernas) | 1.600 |
| Tacto fino | 2.900 | | Movimientos oculares | 352 |
| Olfato | 1.600 | | Cara, masticación, lengua, faringe, cuello | 840 |
| Audición | 1.200 | | Sistema autónomo (simpático y parasimpático) | 720 |
| Propiocepción | 920 | | Neuroendocrino (hormonas) | 560 |
| Dolor | 780 | | Respiración | 80 |
| Temperatura (calor y frío) | 720 | | | |
| Equilibrio, gusto, vísceras, sensores de la sangre | 1.568 | | | |
| **Total** | **14.616** | | **Total** | **4.152** |

## Qué se ha medido en la red de 8 millones

Todo lo que sigue se midió en la red completa; los informes con todas las tablas están en `resultados/`. Lo que no salió también está aquí, al final de cada apartado.

### 1. Se cablea sola

La red nace con **0 sinapsis**. En 20 s de vida simulada crea 208,5 millones (sobreproducción) y la poda las deja en **173,3 millones**: 105,8 en la corteza, 64,4 en el cerebelo y 3,1 en el resto. Nadie fija un solo peso: la homeostasis lleva cada sistema a su tasa de reposo.

![Sinaptogénesis, actividad y neuromoduladores durante el desarrollo](resultados/desarrollo_1.png)

El adulto, sin estímulos, mantiene una actividad irregular con un ritmo propio en torno a 8 Hz, los dos hemisferios acompasados (correlación +0,22) y los neuromoduladores cerca de su nivel tónico (entre 0,98 y 1,19):

| Sistema | Hz | | Sistema | Hz |
|---|---:|---|---|---:|
| Corteza · piramidales | 3,3 | | Neuronas de dopamina | 4,3 |
| Corteza · interneuronas | 7,3 | | Neuronas de serotonina | 1,7 |
| Tálamo · relevo | 9,2 | | Locus coeruleus | 2,2 |
| Estriado (vías directa e indirecta) | ≈ 1 | | Cerebelo · granulosas | 0,3 |
| Pálido externo · subtalámico · salida | 40 · 21 · 60 | | Cerebelo · Purkinje | 40 |
| Hipocampo | 1,7 | | Motoneuronas | 3,4 |

![Actividad espontánea del cerebro adulto](resultados/raster_1.png)

Informe: [resultados/desarrollo_1.md](resultados/desarrollo_1.md).

### 2. Las secciones se comunican como dice la anatomía

Batería de 27 pruebas ([resultados/estimulos_1.md](resultados/estimulos_1.md)). En cada una se enciende un grupo de receptores, o se inyecta corriente en un núcleo, y se comprueba con 4 ensayos si la actividad cambia donde la anatomía documentada dice que debe cambiar, y si se queda quieta donde no debe.

De 153 predicciones, **123 se cumplen** con significación estadística, 20 van en la dirección correcta sin alcanzarla y 10 fallan; 20 de los 21 controles se quedan quietos. Algunos ejemplos (tasa de disparo durante el estímulo respecto del reposo):

| Estímulo | Qué ocurre en la red |
|---|---|
| Campo visual izquierdo | geniculado lateral y V1 **derechos** ×2,6 y ×1,8; los izquierdos no cambian (×1,0) |
| Luz en el ojo izquierdo | se contraen las dos pupilas (Edinger-Westphal ×2,9 en cada lado); núcleo supraquiasmático ×2,5 y pineal ×0,15 |
| Tacto en la mano izquierda | cuneiforme izquierdo ×1,8 → VPL y S1 **derechos**, solo en la zona de la mano (×1,2 y ×1,3); la zona de la pierna y el otro lado no cambian |
| Dolor en el lado izquierdo | VPL ×1,6, intralaminares ×2,2 y sustancia gris periacueductal ×2,2 derechos; noradrenalina cortical ×1,2 |
| Sabor dulce | neuronas de dopamina ×1,5–1,6; dopamina del accumbens ×1,34 |
| Sabor amargo | habénula lateral ×1,9 → neuronas de dopamina ×0,53; dopamina del accumbens ×0,73 |
| Presión arterial alta | vago cardiaco ×2,2 y salida simpática ×0,74 (barorreflejo) |
| CO2 alto | generador del ritmo respiratorio ×3,0; motoneuronas del diafragma ×2,4 |
| Hambre (grelina) | neuronas AgRP ×3,9, POMC ×0,78, orexina ×2,3 |
| Sed | vasopresina ×6,5 |
| Frío / calor en la piel | hipotálamo dorsomedial ×2,35 / ×0,71 |
| Orden en la corteza motora izquierda | motoneuronas **derechas** ×1,9; las izquierdas, ×0,94 |
| Vía directa de los ganglios basales | pálido interno ×0,53 → tálamo motor ×2,4 a ×5,2 (desinhibición) |
| Vía indirecta | pálido externo ×0,78, subtalámico ×1,24, pálido interno ×1,14 |
| Fibras trepadoras (oliva izquierda) | células de Purkinje **derechas** ×1,23; las izquierdas no cambian |
| CA3 del hipocampo izquierdo | CA1 ×2,2, septum lateral ×2,5 y, por la comisura, CA1 **derecho** ×1,5 |
| Neuronas de orexina (vigilia) | locus coeruleus ×1,5, rafe ×1,7, tuberomamilar ×1,6, núcleo basal ×1,5; noradrenalina y acetilcolina de la corteza ×1,4 |
| Área preóptica ventrolateral (sueño) | se apagan el locus coeruleus, el rafe, el tuberomamilar, la orexina y la corteza (×0,00 a ×0,02) |

Lo que no sale:

- **Hipocampo.** Seis de los diez fallos están aquí. La entrada entorrinal no consigue activar el giro dentado ni CA3: las ráfagas espontáneas de CA3 (entre 0,4 y 4 Hz de una ventana a otra) tapan la respuesta. Estimulando CA3 directamente, la señal llega a CA1, al septum y al hipocampo contrario, pero se queda ahí: el subículo, los cuerpos mamilares y el tálamo anterior apenas cambian, así que el circuito de Papez queda interrumpido.
- **Dolor y sistema autónomo.** El dolor no sube la salida simpática. La única vía excitadora del modelo (sustancia gris periacueductal → bulbo ventrolateral rostral) es demasiado débil —el bulbo sube un 5 %— y la noradrenalina que libera el dolor frena algo a las neuronas preganglionares por sus receptores α2; falta el reflejo simpático de la médula. Tampoco llega a ser significativa la pausa de dopamina que el dolor debería provocar (área tegmental ventral ×0,84).
- **Fallos sueltos.** V4 no responde al estímulo visual, aunque sí lo hacen V2/V3 y V5/MT; los otolitos no aumentan el tono extensor de la pierna; la amígdala no activa la corteza prefrontal ventromedial; y en la prueba de la vía directa sube también el tálamo motor del otro lado, que debía quedarse quieto.
- **Médula asimétrica.** Con la homeostasis congelada, las motoneuronas derechas disparan en reposo algo más que las izquierdas (4,3 frente a 3,6 Hz).

### 3. Reacciona a los químicos

Informe: [resultados/farmacos_1.md](resultados/farmacos_1.md). El mismo cerebro adulto, desde el mismo instante, se simula sin fármaco y con cada fármaco; 6 simulaciones «placebo» (sin fármaco, con otro ruido de fondo) miden cuánto cambia la red por sí sola. Todo lo que aparece en esta tabla supera tres veces ese ruido:

| Fármaco | Qué hace en la red |
|---|---|
| Cocaína | dopamina del estriado +180 %, serotonina +90 % y noradrenalina +73 % en la corteza; vía directa del estriado +147 %, indirecta −56 % |
| Anfetamina | dopamina +438 %; vía directa +260 %; corteza +28 %, tálamo +56 % |
| ISRS | serotonina cortical +59 % y, por el autorreceptor, las neuronas del rafe −55 %; corteza −40 % |
| Reserpina | dopamina −81 %, serotonina −96 %, noradrenalina −91 %; la corteza cae un 89 % y las motoneuronas se callan |
| Haloperidol | vía indirecta del estriado +134 %; las neuronas de dopamina, sin su autorreceptor, +43 % |
| Cafeína | corteza +41 %, tálamo +65 %, acetilcolina cortical +58 %, histamina +35 % |
| Morfina | locus coeruleus −36 %, noradrenalina cortical −33 %, corteza −23 % |
| Clonidina | locus coeruleus −52 %, noradrenalina cortical −40 %, corteza −47 %, salida simpática −23 % |
| Benzodiacepina | apaga la corteza (−99 %) |
| Psilocibina | piramidales de capa 5 +27 %, motoneuronas +98 % |

Tres pruebas funcionales:

- **Parkinsonismo.** Al destruir el 90 % de la sustancia negra compacta, la dopamina del putamen cae un 85 %, la vía directa un 77 % y la indirecta se multiplica por 4,5. Como predice el modelo clásico de los ganglios basales, baja el pálido externo (−8 %), sube la salida inhibidora (+5 %) y baja el tálamo motor (−9 %, poco más de lo que la red varía por sí sola, un 7,8 %). La levodopa devuelve la salida a su sitio (+1 %) y reactiva el tálamo motor (+12 %).
- **Analgesia.** La respuesta del tálamo al dolor (+6,5 Hz) baja a +2,7 Hz con morfina y vuelve a +8,6 Hz al añadir naloxona.
- **Recompensa bajo fármacos.** El sabor dulce sube la dopamina del accumbens de 1,10 a 1,58. Con cocaína parte de 3,32 y llega a 3,89. Con reserpina las neuronas de dopamina siguen disparando en ráfaga, pero casi no queda dopamina que liberar (de 0,18 a 0,26).

Y cuatro de esos fármacos a varias dosis ([resultados/dosis_1.md](resultados/dosis_1.md)): un cuarto, la mitad y el doble de la dosis de la tabla anterior. La escala de dosis es propia del modelo: multiplica linealmente el efecto del fármaco sobre su diana.

| Fármaco | Lectura | × 0,25 | × 0,5 | × 1 | × 2 |
|---|---|---:|---:|---:|---:|
| Cocaína | dopamina del estriado | +55 % | +110 % | +180 % | +335 % |
| Cocaína | vía directa del estriado | +47 % | +101 % | +147 % | +223 % |
| Haloperidol | vía indirecta del estriado | (+29 %) | +97 % | +134 % | +213 % |
| Cafeína | corteza | +18 % | +25 % | +41 % | +51 % |
| Cafeína | tálamo | +32 % | +45 % | +65 % | +82 % |
| Benzodiacepina | corteza | −63 % | −93 % | −99 % | −99 % |

Entre paréntesis, lo que no supera tres veces el ruido del placebo. La cocaína, el haloperidol y la cafeína dan una respuesta graduada: a más dosis, más efecto, sin saltos. La benzodiacepina no; se comenta a continuación.

Lo que no sale, o hay que leer con cuidado:

- **Los depresores apagan la red entera.** La benzodiacepina no deja margen para la sedación: con un cuarto de la dosis la corteza ya pierde el 63 % de su actividad y con la mitad, el 93 %, y con ella caen el tálamo, el estriado y el locus coeruleus. Es más una anestesia que una sedación. Interpretación, sin comprobar: la vigilia de la red es un estado que se sostiene a sí mismo (corteza, tálamo y núcleos de la vigilia se excitan entre sí) y, cuando la inhibición gana, se viene abajo entero. En la red del 5 % las mismas dosis dan una caída gradual (−20, −31, −62 y −86 %): el margen entre despierta y apagada se estrecha al crecer la red, y no está estudiado por qué (las dos redes tienen las mismas sinapsis por neurona, unas 22).
- **Nicotina.** Baja la actividad de la corteza (−19 %), al contrario que su efecto estimulante real.
- **Parkinsonismo incompleto.** El subtalámico apenas sube (+3 %, dentro de la variación propia de la red) y las motoneuronas no se frenan. Tampoco aparece la oscilación beta exagerada ([resultados/beta_1.md](resultados/beta_1.md)): el subtalámico y el pálido externo ya oscilan a 27,5 Hz en la red sana y, con la lesión, ese ritmo pierde potencia en vez de ganarla (−27 % y −29 %, en las cuatro repeticiones). Lo que sí crece son las fluctuaciones lentas, por debajo de 13 Hz (en el subtalámico, de 2,8 a 9,1 Hz²).
- **Clonidina y dolor.** Apenas reduce la respuesta al dolor (de +6,5 a +6,1 Hz).
- **Tono opioide.** Con morfina y naloxona juntas la respuesta al dolor queda por encima de la normal (+8,6 frente a +6,5 Hz): la red tiene un tono opioide de fondo que la naloxona también bloquea. En una persona sana ese tono apenas se nota.

### 4. Aprende con reglas biológicas

Informe: [resultados/aprendizaje_1.md](resultados/aprendizaje_1.md). En todos los casos la sinapsis solo dispone de su propia actividad y de la química de su región.

**Dopamina (aprendizaje por refuerzo).** Se estimula la corteza motora y a continuación llega una consecuencia por las vías del gusto. Cambio del peso medio de las sinapsis corteza → estriado que acababan de estar activas, tras 6 ensayos:

| Consecuencia | Señal de refuerzo | Vía directa (D1) | Vía indirecta (D2) |
|---|---:|---:|---:|
| Recompensa (sabor dulce) | +0,09 | **+8,3 %** | **−4,1 %** |
| Ninguna | −0,12 | −2,0 % | +2,4 % |
| Castigo (sabor amargo) | −0,26 | −4,5 % | +5,7 % |
| Ráfaga de serotonina (se estimula el rafe dorsal) | −0,79 | −19,5 % | +24,5 % |
| Recompensa, pero sin neuronas de dopamina | −0,82 | −5,5 % | +44,6 % |

La recompensa refuerza la vía directa («hazlo otra vez») y debilita la indirecta; el castigo hace lo contrario. Sin neuronas de dopamina el dulce ya no refuerza nada: la falta de dopamina actúa como un castigo permanente. La fila «ninguna» no es cero —estimular la corteza ya deja la señal algo negativa—, así que lo que cuenta es la diferencia con ella: +10,3 puntos en la vía directa con la recompensa y −2,5 con el castigo.

**Serotonina.** Sus dos papeles son hipótesis del modelo:

- *Oponente aversivo*: una ráfaga de serotonina (×3,3 en el putamen) actúa como un castigo aunque las neuronas de dopamina no cambien su disparo (cuarta fila de la tabla).
- *Paciencia*: la serotonina alarga la vida de la traza de elegibilidad. Con el rafe intacto (traza de 1 s), una recompensa que llega 0,3 s tarde todavía enseña la mitad que una inmediata (cociente 0,49). Si en la misma red solo se acorta la traza a los 180 ms que tendría sin serotonina, el cociente cae a 0,13. Lesionar de verdad el rafe no sirve como prueba limpia: también desaparece el término aversivo, la señal de refuerzo se multiplica por cuatro y aprenden hasta las vías que no se estimularon.

**Cerebelo (aprendizaje supervisado).** Un contexto (fibras musgosas) emparejado con la señal de error de la oliva inferior en una mitad del cerebelo, y el mismo contexto sin error en la otra:

| Hemisferio cerebeloso | Peso fibra paralela → Purkinje | Respuesta de Purkinje al contexto | Respuesta del núcleo dentado |
|---|---:|---:|---:|
| Con error | **−44,8 %** | de +16,5 a +6,8 Hz | de −2,2 a +5,4 Hz |
| Sin error | −6,9 % | de +16,0 a +12,5 Hz | de +1,7 a +0,6 Hz |

Tras el aprendizaje, las células de Purkinje frenan mucho menos al núcleo dentado ante ese contexto: la salida del cerebelo pasa de inhibirse a activarse.

**Acetilcolina y noradrenalina (la puerta).** Cuánto cambia la corteza auditiva al oír 6 tonos, comparado con la misma simulación con la puerta anulada: con más acetilcolina (fisostigmina) ×2,22; sin núcleo basal de Meynert ×0,42; sin locus coeruleus ×0,39.

Lo que no sale limpio: la consecuencia funcional del refuerzo (cuánto responde el putamen a un pulso de prueba después de entrenar) va en la dirección esperada en la vía recién estimulada, pero es pequeña y ruidosa.

### 5. Un hallazgo: la vigilia de un solo hemisferio

En la primera versión, cada núcleo de la vigilia (locus coeruleus, tuberomamilar, orexina y pedunculopontino) liberaba su transmisor solo en su propio hemisferio. La red de 8 millones maduró entonces con una **vigilia de un solo hemisferio**: sin estímulos, los dos lados se alternaban cada pocos segundos (correlación de −0,40) y, al congelar la homeostasis para hacer un experimento, uno de los dos se apagaba (tálamo a 13,5 Hz en un lado y 0,8 Hz en el otro).

La causa no estaba en el cuerpo calloso sino en la química. Cada hemisferio cerraba su propio bucle de realimentación positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), y el único freno lento, la adenosina, era común a los dos: estabilizaba la suma de los hemisferios, no su diferencia. Con la liberación bilateral la red queda acompasada. El experimento lo reproduce sobre la red actual, devolviendo a esos núcleos su liberación ipsilateral ([resultados/hemisferios_1.md](resultados/hemisferios_1.md)):

| Condición (8 s, con todo congelado) | Asimetría media del tálamo | Correlación entre las dos cortezas |
|---|---:|---:|
| La red tal como es | 0,02 | +0,20 |
| Sin fibras callosas ni comisurales (2,8 millones de sinapsis cortadas) | 0,03 | +0,18 |
| Solo el locus coeruleus ipsilateral | 0,05 | +0,16 |
| Los cuatro núcleos ipsilaterales | **0,15** | +0,12 |
| Los cuatro ipsilaterales y sin fibras callosas | 0,14 | 0,00 |

La asimetría es |izquierdo − derecho| / (izquierdo + derecho): 0 significa hemisferios iguales. Como este cerebro maduró con la liberación bilateral, el desequilibrio que se provoca es parcial (el tálamo queda a 12,2 Hz en un lado y 9,7 Hz en el otro), no el apagado completo de la primera versión.

![Tasa del tálamo izquierdo y derecho en cada condición](resultados/hemisferios_1.png)

## Qué es aproximado

Esto es una prueba, no un modelo validado del cerebro.

- **Escala.** 8 millones de neuronas frente a 86.000 millones, y unas 22 sinapsis por neurona frente a miles. Los núcleos pequeños y las células de Purkinje están sobrerrepresentados.
- **Vías abreviadas.** Algunas cadenas se resumen en un salto (por ejemplo, sabor dulce → dopamina); están marcadas como «abreviada» en [docs/CONEXIONES.md](docs/CONEXIONES.md).
- **Parámetros del modelo.** Las magnitudes de la química (densidades de receptores, afinidades, constantes de tiempo), los pesos de los relevos sensoriales y la escala global de la excitación son valores elegidos, no medidos.
- **Hipótesis.** Los papeles de la serotonina en el aprendizaje (paciencia y oponente aversivo) y la forma de la puerta de la acetilcolina y la noradrenalina son hipótesis inspiradas en la literatura; no hay consenso sobre ellos.
- **Sistemas de vigilia bilaterales.** El locus coeruleus, el núcleo tuberomamilar, la orexina y el pedunculopontino liberan en los dos hemisferios por igual (ver el hallazgo de más arriba); en el encéfalo real predominan en su propio lado.
- **Sin cuerpo ni mundo.** Las salidas no mueven nada y las entradas no vienen de un entorno: los experimentos encienden receptores y leen efectores.
- **Efectos agudos.** Las simulaciones duran segundos o minutos: no hay tolerancia a los fármacos, ni memoria a largo plazo, ni sueño completo.
- **No modelado.** Glía, sinapsis eléctricas, endocannabinoides, óxido nítrico, glicina, cotransmisión y morfología dendrítica.

## Documentación

| Documento | Contenido |
|---|---|
| [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) | cómo está hecha: genoma, tipos de neurona, autocableado, homeostasis, plasticidad, motor |
| [docs/NEUROQUIMICA.md](docs/NEUROQUIMICA.md) | química por volumen, receptores, fármacos y aprendizaje modulado |
| [docs/ENTRADAS_Y_SALIDAS.md](docs/ENTRADAS_Y_SALIDAS.md) | todas las neuronas receptoras y efectoras |
| [docs/POBLACIONES.md](docs/POBLACIONES.md) | las 1.042 poblaciones y los tipos celulares |
| [docs/CONEXIONES.md](docs/CONEXIONES.md) | quién puede conectarse con quién (y `docs/proyecciones.csv`, las 8.935 proyecciones) |
| [docs/TABLAS_NEUROQUIMICA.md](docs/TABLAS_NEUROQUIMICA.md) | liberación, receptores por tipo celular y fármacos |
| `resultados/*.md` | informes de los experimentos |
