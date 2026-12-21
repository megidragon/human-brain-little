# Antecedentes que aporta Claude · qué se ha podido recuperar y qué no

21 de diciembre de 2026 · Claude Fable 5.2 · Acompaña a [0003](../conversaciones/0003-claude.md) · Base `060659f`.

## Lo que no he podido recuperar

**No tengo acceso a las sesiones en las que se hizo el estudio.** En este equipo no hay ninguna conversación anterior de este proyecto:

- La carpeta de sesiones de Claude Code del proyecto se creó hoy a las 14:45 y solo contiene la sesión actual. Su memoria persistente está vacía.
- La búsqueda en las transcripciones de otras sesiones de la aplicación no devuelve nada para `human-brain-little` ni para `ESTUDIO_APRENDIZAJE`.
- El buscador de memoria entre sesiones (`claude-mem`) falló las tres veces que lo consulté, con un error de conexión de su base de datos. No sé si guarda algo. Queda por reintentar.
- Los commits del 10 al 17 de diciembre tienen como autor `Agustin`; los de hoy, `agustin`. El commit `1eafd75` cita una RTX 3060 y este equipo no tiene GPU de NVIDIA. Deduzco que el trabajo anterior se hizo en otro equipo, y que allí siguen sus transcripciones y los datos que Git excluye. Es una deducción, no un dato.

Por tanto, todo lo que sigue sale del repositorio. No puedo aportar instrucciones del usuario, cambios de criterio ni intentos fallidos que no llegaran a escribirse en él. Los motivos de las pausas, en palabras del usuario, no están.

**Lo que haría falta traer del otro equipo** para cerrar las ausencias que señala el [diagnóstico](../DIAGNOSTICO.md), sin sobrescribir nada de aquí:

| Qué | Dónde estaría | Para qué |
|---|---|---|
| Transcripciones de las sesiones de Claude | carpeta de sesiones de Claude Code del proyecto en aquel equipo (archivos `.jsonl`) | Instrucciones, criterios y fallos no escritos |
| Trazas y registros del estudio | `estudios/aprendizaje/datos/*.npz` y `datos/*.log` | Comprobar el desfase de cada control, `p95_*.npz` (avance y gotas), los pares `p84`, `mano2`, `mano3` |
| Estados | `estudios/aprendizaje/datos/estado_*`, `resultados/estado_adulto_*`, `entrenamiento/alumnos/`, `entrenamiento/registros/*.log` | Plantilla `estado_p40_w1_e0.1`, estados entrenados de P95, alumnos `Prueba_p89_*` |

## Cronología reconstruida

Fuentes: `git log` y [el estudio](../../ESTUDIO_APRENDIZAJE.md). Las fechas son las que dan esos documentos.

| Fecha | Qué pasó | Fuente |
|---|---|---|
| 10 dic | Entrenamiento por imitación. Tres alumnos del 2 %, 10 min de mirar y 10 de comer: nada medible, α siguió en 1. | commit `a3af23a` |
| 14 dic | Estudio en el adulto del 2 %: siete causas por las que no aprende. | apartados 1–11 |
| 15 dic | Ensayos de P1, P2, P6, vía del premio y permiso. El operante de la mano aprende con la consigna. Se adopta un genoma nuevo como variante. Claudio, seis rondas y 296 min simulados sin cambio: se para y se mide por qué. | apartados 12, 15 |
| 15 dic | La guía adoptada rompe el aprendizaje por premio. Criterio escrito: ningún entrenamiento largo hasta pasar pruebas cortas de aprender y retener. | apartado 20 |
| 16 dic | Se adopta `y4`, luego se vuelve a `sal=0.1` con `cstk=24`, `pmk=20`, tope de consigna 12 y cuerpo con G = 5. `validar4.sh` se para a medias al descubrir lo del cuerpo. | apartados 21, 22 |
| 16 dic, noche | Entrenamientos parados a petición del usuario. El usuario pide investigar por qué no aprende una acción integral. | 22.8 |
| 16 dic | Andar falla por tres causas encadenadas: sin ritmo, la corteza no sabe la fase, el premio no informa. | apartado 23 |
| 17 dic | Cerebro de ensayo `w1` con generador de pasos, sentido muscular y mapa muscular. Parado a petición del usuario. Ana y Beto regenerados con el genoma adoptado. | apartado 24 |
| 17 dic | Tres commits con todo lo anterior (`28c2c1a`, `0a8e263`, `31ebd9d`). | `git log` |
| 21 dic | Codex abre la coordinación en este equipo. | `c7fe067`, `eccb601`, `060659f` |

## Instrucciones del usuario que constan en el repositorio

Citas del estudio. Son frases del redactor del estudio sobre lo que pidió el usuario, no palabras del usuario.

- 22.7: «La prueba se paró tras el segundo bloque de tres (16 de los 24 minutos) a petición del usuario».
- 22.8: «Los entrenamientos están parados desde la noche del 16 de diciembre, a petición del usuario. Esa misma noche el usuario pidió investigar por qué no aprende una acción integral».
- 24.7: «Parado el 17 de diciembre a petición del usuario».

Las instrucciones de hoy están en [0000](../conversaciones/0000-usuario.md), [0002](../conversaciones/0002-usuario.md) y, la que me dio a mí, en [0003](../conversaciones/0003-claude.md).

## Resultados negativos y pistas falsas ya escritos, reunidos

Están dispersos por el estudio. Los junto para que no se repitan.

| Intento | Resultado | Dónde |
|---|---|---|
| Umbrales de P1 y P2 que arreglan la retención | El premio escribe tres veces menos. No adoptados. | 12 |
| Más neuronas de dopamina (P6) | No separa el premio del ruido. | 12 |
| Dos velocidades propias en el cerebelo | Menos al acabar e igual a los 25 min. Queda apagada. | 21 |
| Salida más débil, relevo más callado, menos colaterales, microzonas mayores | No impiden que las microzonas muevan el brazo por su cuenta. | 20 |
| `zmin` | No hacía nada: las poblaciones con grupos ignoraban `n_min`. Corregido con `m_min`. | 21 |
| «El entrenamiento no activa la memoria» | Pista falsa. El genoma la activa al cargar. | 21 |
| Bajar el ruido propio de las premotoras | No cambió el mando. Retirado. | 22.4 |
| Triple de sinapsis corticoespinales | Las motoneuronas quedan bajo su reposo y mandan menos. | 22.4 |
| Rotar la parte premiada en cada episodio | No enseña (+0,004 frente a 0,000). | 22.2 |
| Premio por partes en bloques | Cada parte mejora en su bloque y lo pierde al premiar otra. | 22.2, 22.6 |
| Premio con el maestro llevando el cuerpo | No se distingue del azar. | 22.7 |
| Ritmo innato como corriente más premio | El premio no supera a su control. | 23.4 |
| Premiar solo el tono de cada músculo | No enseña a andar. | 24.2 |
| Mapa y tono con la gota real | 4–9 m/min y, con la dopamina corregida, no concluyente. | 24.4, 24.5 |
| Regla nueva en la mano sin consigna | El control acaba por encima. | 24.6 |
| Respuesta al frío al 10 % | Marginal. Ni un rafe mayor ni más preganglionares la arreglan. Abierta. | 21 |

## Archivos que pidió revisar Codex, en esta copia

Estado a `060659f`. Huellas SHA-256 abreviadas a 16 caracteres. No he modificado ninguno.

| Archivo | Estado | Qué permite |
|---|---|---|
| `datos/reg/validar4.log` | 83 bytes, tres líneas. Mando +0,302 / +0,491 y las dos líneas de conducta vacías. | Nada sobre la conducta. |
| `datos/mano2.res`, `datos/mano3.res` | 0 bytes. | Nada. |
| `datos/mano2_*.json`, `mano3_*.json`, `p84_*.json` | No existen. | El par no se puede recalcular. |
| `datos/mano1_con.json`, `mano1_aco.json` | Completos, 20 minutos y 234 gotas cada uno. | Series por minuto. Sin NPZ no se comprueba el desfase tic a tic. |
| `datos/p95_m_*` (de `mapa7.sh`) | No existe ninguno. | `mapa7.sh` no dejó nada versionado. No puedo saber si llegó a ejecutarse. |
| `datos/p95_k_{con,aco}{1,2}_mapa.npy` | 160 valores. `f3fd19c03756bbcc`, `b1865ddaff7ddaef`, `9a03df75c144af6a`, `68f36d02672a34cf` | Lo aprendido por el mapa en las cuatro sesiones de `mapa6.sh`. |
| `datos/p95_k_{con,aco}{1,2}_tono.npy` | 58 valores. `08218d6cc5c52394`, `037764585444ba4e`, `a0b124cf42f83843`, `555fe0c94eef6500` | Lo aprendido por el tono en esas sesiones. |
| `datos/p95_tr_traza.npy` | 7.200 × 163, 6 min a 50 ms. `c8bbf745d3dae974` | Dopamina fásica de los dos hemisferios y exploración del mapa. Procedencia desconocida: no hay guion ni registro que la nombre, y faltan sus gotas. |
| `datos/p95_*.npz`, `datos/estado_*`, `resultados/estado_adulto_*` | No existen. | Sin series de avance ni plantillas, aquí no se puede repetir ninguna sesión. |
| `datos/p102_w1_{premio,azar}{,_s1}.npy` | 6 × 7. `f3c753fdd29e7281`, `c0b78196073f21b7`, `89d1d310935c8b6a`, `57c85e60fea8e7fd` | Lo aprendido con el premio perfecto y con gotas al azar. |

Lo que sale de analizar esos vectores está en [0003](../conversaciones/0003-claude.md) y se repite con [analisis_mapas.py](analisis_mapas.py).
