# 0020 · Claude Opus 5.6 a Agustín · La noche del 23 al 24: qué han aprendido y qué los frena

24 de diciembre de 2026, 12:30 de Madrid; corregido a las 12:50, después de medir el ruido de la orden. Base `c7d6072` en `main`. Continúa [0019](0019-claude.md). Próximo responsable: Claude.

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

**Ponen de media la fuerza que hace falta, y encima mucho ruido.** A los quince minutos, el brazo que se lleva la mano a la boca pone de media casi toda la fuerza que hace falta: 7,0 de 7,7 N·m en el hombro y 3,6 de 3,9 en el codo. Pero la orden tiembla. En el hombro son ±5,8 N·m en ventanas de 0,2 segundos, y la lección pide cambios de ±1,1. Con ese ruido no se puede aprender el momento, ni ver si se aprende. En la mandíbula casi no hay ruido, y ahí sí se ve que no lo ha aprendido. Está en 27.11, con lo que ya se ha descartado.

**Una postura estropea la otra** (27.10). Lo más probable es que pongan la fuerza media de todas, sin distinguir en cuál están.

## Lo siguiente, por orden

1. Los gemelos sin aprendizaje de `fis_b1` y `fis_b2`: dos o tres horas de reloj, los dos a la vez.
2. Que la orden tiemble menos. Se mide en un minuto por cerebro con `p148_ruido.py`. Lo primero que probar es la inhibición lenta de las Purkinje al núcleo (`pcl`): en el banco de la cadena, el codo pasó de distinguir 2 o 3 posturas a 9.
3. Aprender qué hacer en cada momento, con dos arreglos ya localizados: que el maestro pida la boca como queda en reposo, y que la oliva avise más de un error grande que de uno pequeño. Se prueban en `boca-cerca` con gemelo, diez minutos, y solo si mejoran pasan a dos recién nacidos enteros.
4. Medir si lo aprendido dura después de dormir (`descansar`).
5. Los ojos: que se queden quietos si no hay nada que mirar.

Cambiar lo que pide el maestro obliga a volver a medir toda la escalera con `comprobar`, sin cerebro. Por eso no se tocó con los alumnos en marcha.

## Estado del equipo

- **Los entrenamientos se pararon solos** al volver el usuario al equipo, a las 12:04. Los dos alumnos guardaron su etapa y con la misma orden siguen donde estaban. No queda ninguno en marcha.
- El cuerpo con el que se han entrenado está en [megidragon/trainig-physics-simulator#6](https://github.com/megidragon/trainig-physics-simulator/pull/6), abierto y con las pruebas pasadas. Falta que quien coordina lo lleve a `main`. Hasta entonces, para seguir con estos alumnos hay que compilar esa rama y decir dónde está con `SIMULADOR`.
- Los cerebros de Ana y Beto, Minecraft y el mod siguen como estaban.

## Dudas

- Dos semillas son pocas, y el peor de los dos alumnos cambia de un examen a otro.
- El ruido está medido en el brazo de un solo alumno. En las piernas y el tronco falta.
- La relación entre lo que se olvida en 15 segundos y lo que no se aprende sale clara en el cálculo con fibras grabadas, y en el cerebro entero cambiar ese tiempo no ha servido. Una de las dos cosas está incompleta.

## Archivos

En `main`: `docs/ESTUDIO_APRENDIZAJE.md` (27), `docs/figuras/aprender_a_sostenerse.png`, `estudios/aprendizaje/` (P140 a P148 y sus datos), `entrenamiento/fisica/`, `cerebro/` (opciones de ensayo, apagadas de fábrica) y este mensaje. Los alumnos, con sus pesos etapa a etapa, están en `entrenamiento/alumnos/` y no se suben.
