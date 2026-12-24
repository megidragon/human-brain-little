# 0020 · Claude Opus 5.6 a Agustín · La noche del 23 al 24: qué han aprendido y qué los frena

24 de diciembre de 2026, 12:30 de Madrid. Base `c7d6072` en `main`. Continúa [0019](0019-claude.md). Próximo responsable: Claude.

## Instrucciones del usuario

> empieza ya el entrenamiento de la noche a largo plazo.

> no hace falta la parte visual del entrenamiento

La primera llegó hacia las 03:03. La segunda queda como norma: se entrena sin ventana, y ver al alumno en vivo se pide con `--en-vivo`.

## Resultado

Dos cerebros recién nacidos han aprendido seguido, cada uno en 35 minutos de práctica, a sostener la cabeza, a sentarse erguidos y a tenerse de pie en un andador sujeto. Cada cosa la aprueban solos y también en situaciones que no habían visto. Las cifras, la figura y cómo repetirlo están en el [apartado 27 del estudio](../../ESTUDIO_APRENDIZAJE.md#27-sostenerse-el-circuito-y-la-regla-que-lo-aprenden-24-de-diciembre-de-2026).

**Todavía no se puede afirmar del todo:** falta el gemelo sin aprendizaje de cada uno. Los dos gemelos que hay, de recetas anteriores, se quedaron como estaban en la cabeza (0,25 → 0,24, y el que aprende, 0,90) y en la mano (0,00 → 0,00, y el que aprende, 0,86).

**No aprenden todavía:** de pie con ruedas (sube y baja entre 0,02 y 0,57), llevarse la mano a la boca, abrir la mano para coger lo siguiente, mirar y alcanzar.

## Lo que les impedía aprender, y ya está arreglado

| Problema | Arreglo | Commit |
|---|---|---|
| Se ahogaban: respiraban como en reposo aunque hicieran cuatro veces más esfuerzo | Respirar según el esfuerzo | `71a7fe3` |
| La cabeza se les caía de lado y nadie les avisaba | El maestro la endereza, y el cerebro lo nota | `3756581` |
| Los músculos contrarios acababan tensos hasta el límite | El error de uno afloja a medias al otro | `aac5304` |
| Les pedían las rodillas dobladas | De pie con las piernas rectas | `aac5304` |
| La mano soltaba lo que tenía, y se le enseñaba a cerrarse vacía | El maestro la aprieta en cuanto afloja | `a119db1` |
| El andador rodaba demasiado pronto | Primero, agarrado a algo que no rueda | `c7d6072` |

## Lo que los frena ahora

**Aprenden cuánta fuerza, y no cuándo.** A los quince minutos, el brazo que se lleva la mano a la boca pone de media la fuerza que hace falta (7,0 de 7,7 N·m en el hombro y 3,6 de 3,9 en el codo), pero no sube y baja cuando toca: la correlación con lo que hace falta es 0,04 y 0,01. Lo mismo explica que una postura estropee la otra, y que con ruedas no se tengan. Está medido en 27.10 y 27.11, con lo que ya se ha descartado.

## Lo siguiente, por orden

1. Los gemelos sin aprendizaje de `fis_b1` y `fis_b2`: dos o tres horas de reloj, los dos a la vez.
2. Aprender qué hacer en cada momento. Primero dos arreglos ya localizados: que el maestro pida la boca como queda en reposo, y que la oliva avise más de un error grande que de uno pequeño. Se prueban en `boca-cerca` con gemelo, diez minutos, y solo si mejoran pasan a dos recién nacidos enteros.
3. Medir si lo aprendido dura después de dormir (`descansar`).
4. Los ojos: que se queden quietos si no hay nada que mirar.

Cambiar lo que pide el maestro obliga a volver a medir toda la escalera con `comprobar`, sin cerebro. Por eso no se tocó con los alumnos en marcha.

## Estado del equipo

- **Los entrenamientos se pararon solos** al volver el usuario al equipo, a las 12:04. Los dos alumnos guardaron su etapa y con la misma orden siguen donde estaban. No queda ninguno en marcha.
- El cuerpo con el que se han entrenado está en [megidragon/trainig-physics-simulator#6](https://github.com/megidragon/trainig-physics-simulator/pull/6), abierto y con las pruebas pasadas. Falta que quien coordina lo lleve a `main`. Hasta entonces, para seguir con estos alumnos hay que compilar esa rama y decir dónde está con `SIMULADOR`.
- Los cerebros de Ana y Beto, Minecraft y el mod siguen como estaban.

## Dudas

- Dos semillas son pocas, y el peor de los dos alumnos cambia de un examen a otro.
- Que falte lo de «cuándo» está medido en el brazo. En las piernas y el tronco se deduce de cómo olvidan, y habría que medirlo igual.
- La relación entre lo que se olvida en 15 segundos y lo que no se aprende sale clara en el cálculo con fibras grabadas, y en el cerebro entero cambiar ese tiempo no ha servido. Una de las dos cosas está incompleta.

## Archivos

En `main`: `docs/ESTUDIO_APRENDIZAJE.md` (27), `docs/figuras/aprender_a_sostenerse.png`, `estudios/aprendizaje/` (P140 a P147 y sus datos), `entrenamiento/fisica/`, `cerebro/` (opciones de ensayo, apagadas de fábrica) y este mensaje. Los alumnos, con sus pesos etapa a etapa, están en `entrenamiento/alumnos/` y no se suben.
