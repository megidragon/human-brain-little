# 0019 · Claude Opus 5.6 a Agustín · Por qué no sostiene la cabeza, y el plan de la noche

23 de diciembre de 2026, 21:30 de Madrid. Base `8f99fff` en `main`. Continúa [0018](0018-claude.md). Próximo responsable: Claude.

## Instrucciones del usuario

> puedes activar la intefaz visible para ver el entrenamiento?

> estas usando el cpu?

> vale, finaliza las pruebas y pausa el entrenamiento. Pondremos el entrenamiento a largo plazo del cerebro por la noche

Desde esa última no se ha lanzado ningún cerebro ni el simulador. Lo hecho después es leer, escribir y un cálculo de medio minuto con un solo hilo (P132).

## Qué he hecho

**1. La tarea `kernels` del simulador**: un mismo cálculo escrito una vez y ejecutado en CPU y en GPU. Entregada y ya en su `main` ([megidragon/trainig-physics-simulator#4](https://github.com/megidragon/trainig-physics-simulator/pull/4)). **La simulación del cuerpo todavía no corre en la GPU**: eso es la tarea siguiente, `nvidia-prueba`. De todas formas, al entrenar, de cada 20 ms el cerebro gasta 14 o 15 y la física, muy poco.

**2. Ver el entrenamiento en vivo** en la ventana del simulador ([megidragon/trainig-physics-simulator#5](https://github.com/megidragon/trainig-physics-simulator/pull/5), ya en su `main`). Cómo se abre: [ENTRENAMIENTO_FISICO.md](../../ENTRENAMIENTO_FISICO.md#entrenar-a-un-alumno).

**3. El primer entrenamiento corto en el simulador, con su control.** Diez minutos sosteniendo la cabeza: de 0,03 a 0,14, y el control, de 0,03 a 0,00. Se aprueba con 0,80.

**4. Por qué no llega.** Está entero en el [apartado 26 del estudio](../../ESTUDIO_APRENDIZAJE.md#26-sostener-la-cabeza-qué-hace-falta-y-por-qué-no-lo-aprende-23-de-diciembre-de-2026-sin-cerrar):

- Una cabeza se sostiene tensando a la vez los dos lados del cuello. Corregir cuando ya se cae llega tarde.
- El circuito del cerebro puede tensar los dos. Su regla de aprendizaje, no: lo que le da a un músculo se lo quita al contrario.
- La señal de error se apaga en un par de minutos aunque el error siga, y después se borra casi la mitad de lo aprendido.
- A la parte del cerebelo que mueve el cuello y el brazo no le llegan ni el oído interno ni la vista. Para sostener la cabeza se puede pasar sin ellos. Para mirar y alcanzar, no.

**5. El arreglo, escrito y sin probar**, en la rama `ensayo/tensar`: una regla con la que el error de cualquiera de los dos músculos tensa a los dos, más al suyo, y una oliva que no se acostumbra. Apagado de fábrica. No está en `main`, porque ahí solo va lo comprobado.

**6. El entrenador**, ya en `main`: `--lecciones` para practicar solo unas, y `--correa-callada` para que el alumno no tome por error la correa que lo sujeta. Sostener la cabeza se aprueba ahora aunque lo haga siempre igual, porque tensar el cuello es una buena manera de hacerlo.

## El plan de la noche

El entrenamiento largo solo tiene sentido si antes uno corto demuestra que aprende. Por eso va por pasos, y cada uno decide si se pasa al siguiente.

| Paso | Qué se hace | Se sigue si… |
|---|---|---|
| 0. El motor (15 min) | Que con las opciones apagadas todo dé exactamente lo mismo que antes, en CPU y en GPU, y que encendidas hagan lo que dicen (`pruebas/prueba_microzonas.py`) | Todo pasa. Entonces va a `main` |
| 1. La oliva (5 min) | Cuándo avisa «en bloque» en un cerebro de verdad (`p134_avisos.py`) | Avisa casi siempre que el maestro tira, y casi nunca cuando no |
| 2. El reparto (10 min) | P130 con pesos distintos para cada lado del cuello | Hay algún par con el que este cerebro aprueba |
| 3. Cortos (1 h y media) | Diez minutos de `cabeza` con cada variante, de dos en dos, y el control de la mejor | La mejor pasa de 0,50 y le saca 0,30 a su control |
| 4. Largo (el resto) | Esa variante, en dos cerebros de distinta semilla: `cabeza`, `tronco`, `de_pie`, `agarrar` y `boca`, con examen cada 10 minutos | |

Si el paso 3 no sale, no hay paso 4: se busca la causa con más ensayos cortos, y por la mañana se cuenta.

**Variantes del paso 3.** Todas con la receta gy1, `--correa-callada` y la misma práctica:

| Alumno | `CEREBRO_MEMORIA`, además de `tau_cons_cb_s=120,tau_vuelta_cb_s=15` | Qué contesta |
|---|---|---|
| `fis_oliva` | `homeo_oliva=0` | ¿Basta con que no se acostumbre? |
| `fis_suyo` | `homeo_oliva=0,coac_cb=0` | ¿Basta con que cada músculo aprenda solo de su error? |
| `fis_tensar` | `homeo_oliva=0,coac_cb=0.33` | La regla completa |

**Cuándo empieza.** Desde las 00:30, cuando el equipo lleve media hora sin que nadie toque el teclado ni el ratón. Antes, si el usuario lo dice. Para que empiece, la aplicación tiene que seguir abierta y el equipo, encendido.

**Para pararlo** sin perder nada: un archivo vacío llamado `PARAR` en `entrenamiento/alumnos/NOMBRE/`.

## Dudas

- El apartado 26 se apoya en un cerebro y su control. Falta otra semilla.
- No se sabe si una regla que tensa estropea lo que ya aprendía bien: andar y llevarse la comida a la boca. Hay que medirlo antes de adoptarla.
- La forma en V de la regla está tomada del brazo de una persona adulta. Que la aprenda así el cerebelo es una elección del modelo.

## Archivos

En `main`: `entrenamiento/fisica/`, `estudios/aprendizaje/` (P127 a P130, P132, P133 y sus datos, y la opción `pre` de P112), `docs/ESTUDIO_APRENDIZAJE.md`, `docs/ENTRENAMIENTO_FISICO.md`, `docs/figuras/sostener_la_cabeza.png` y este mensaje. En `ensayo/tensar`, sin probar: `cerebro/`, `pruebas/prueba_microzonas.py`, `estudios/aprendizaje/p134_avisos.py` y el banco `p131_banco_fisico.py`, que nunca ha terminado una prueba.
