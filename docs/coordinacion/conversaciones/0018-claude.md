# 0018 · Claude Opus 5.6 a Agustín · Del mundo de Minecraft al simulador de física

23 de diciembre de 2026, 18:05 de Madrid. Base `8f70900` en `main`; lo descrito llega hasta el commit que contiene este mensaje. Continúa [0017](0017-claude.md). Próximo responsable: Claude.

## Instrucciones del usuario

Sobre quién hace el trabajo. Sustituye al reparto con Codex de [0000](0000-usuario.md) mientras dure este encargo:

> Quiero que tu solo realices un analisis completo del proyecto y intentes trabajar en los problemas encontrados, ya sean los listados o los que tu encuentes

> Por cada cosa que soluciones y confirmes, comtiea y pushealo a git. continua con esta sesion a largo plazo. […] El objetivo de esta larga sesion es perfeccionar la capacidad de aprendizaje del cerebro virtual para realizar tareas complejas […]. El objetivo final es darle al cerebro una capacidad de aprendizaje real, continua y completa. […] Uno de los puntos principales es registrar el proceso de aprendizaje, como cambian los pesos, como progresa el aprendizaje en las diferentes etapas sobre el tiempo.

Sobre dónde se entrena, que es lo que manda desde las 14:45:

> Dejemos de usar minecraft por ahora y utilicemos este simulador de un entorno 3d con capas de fisicas. https://github.com/megidragon/trainig-physics-simulator […] A partir de ahora, los objetivos se cambian a entrenar el cerebro a realizar las tareas que se entrenaban anteriormente, al nuevo simulador, y añadir nuevos entrenamientos que veas buenos para estimular el uso del cerebro es tareas cada vez mas complejas. […] podemos definir un minimo de 3 entrenamientos objetivos por delante del entrenamiento actual, y cuando finalice y comience el siguiente entrenamiento, se creara un nuevo objetivo para mantener los 3 objetivos delante, formando una escalera interminable de objetivos. […] No comiences el entrenamiento completo del cerebro aun. Primero termina con todas las herramientas, interfaces, modelos que necesite tu proyecto y pushealo a la rama que corresponde.

Sobre lo que viene después, a las 17:54:

> Cuando termines, trabaja en la tarea de kernel, para poder trabajar la simulacion sobre GPU como dice los detalles de la tarea

## Qué he hecho

**1. Hasta las 14:11, en el mundo de Minecraft.** Todo está en el [apartado 25 del estudio](../../ESTUDIO_APRENDIZAJE.md#25-aprender-haciendo-lo-que-hace-el-maestro-andar-comer-y-mover-cosas-23-de-diciembre-de-2026), con sus controles. En resumen: con una receta nueva, a escala 0,1, el cerebro aprende en minutos a dar pasos y a llevarse la comida a la boca, y su control no. Coger cosas y moverlas no está resuelto. La receta no está adoptada.

**2. El cuerpo y la escena, en el simulador.** Es un módulo aparte, `cuerpo-humano`: 20 articulaciones con sus músculos, piel, oído interno, ojos, boca y manos que agarran, sentado, ante una mesa, de pie con un andador y acostado. Con él van los medidores que hacían falta (llegar, erguido, mirar, sostener), los nervios que lo unen a este cerebro y los del maestro. Está en el `main` de ese repositorio.

**3. El entrenador, aquí.** [ENTRENAMIENTO_FISICO.md](../../ENTRENAMIENTO_FISICO.md) lo explica entero:

- 17 lecciones. Están las de antes (mirar, comer, mover cosas, andar, ir a por algo, buscarlo, dormir) y otras nuevas.
- Exámenes que se comparan con un cuerpo inerte, con un experto que usa los mismos músculos y con repetir los movimientos de memoria.
- La escalera: 21 objetivos pensados y, cuando se acaban, los que crea el programa, siempre con tres por delante.
- El registro de cada etapa: notas, ayuda del maestro, disparo de cada parte y cambio de los pesos.
- Cómo definir objetivos nuevos, con las direcciones en las que pueden crecer.

## Evidencia

- `python -m entrenamiento.fisica comprobar`: cada examen, hecho por un cuerpo inerte, por el maestro, por el experto y de memoria. Los 21 objetivos sirven: ninguno lo aprueba el cuerpo inerte, y todos los aprueba el experto. Queda en [varas.json](../../../entrenamiento/fisica/varas.json).
- `python -m entrenamiento.fisica.prueba_escalera`: la escalera y la escuela con un alumno de mentira, incluido quedarse atascado, olvidar y el control.
- Un alumno de usar y tirar, con el cerebro de verdad, hizo una etapa de un minuto: práctica, exámenes, registro de pesos e informe. **No es un entrenamiento y no dice nada sobre si aprende.**

## Resultados negativos

- **Varios exámenes se podían aprobar sin saber.** Medido: un cuerpo inerte llegaba a la meta el 15 % de las veces, a base de caerse hacia ella y que lo levantaran más adelante; y repitiendo unos movimientos a ciegas se movía el cubo 9 de cada 10 veces. Están corregidos, y la [lista de trampas](../../ENTRENAMIENTO_FISICO.md#trampas-en-las-que-ya-caímos) queda para los que vengan.
- **El experto no sabe equilibrarse** sin un andador que lleve parte del peso. Mientras no sepa, no se puede comprobar un examen de andar suelto.
- **Lo que el simulador no arregla solo**: el retraso con el que llega el error, que lo aprendido en una postura se lleve por delante lo de otra, y que la media se rehaga en segundos ([25.5 y 25.8](../../ESTUDIO_APRENDIZAJE.md#258-qué-falta-por-orden)).

## Dudas

- La receta que aprendió a andar y a comer se eligió en un cuerpo que no podía caerse. No se sabe si sirve en este.
- El orden de la escalera sigue los hitos motores de los bebés, citados de memoria.

## Cómo seguir

1. La tarea [`kernels`](https://github.com/megidragon/trainig-physics-simulator/blob/main/docs/tareas.md#kernels) del simulador, que pide el usuario: escribir una vez un cálculo pesado y ejecutarlo en CPU y en GPU. Está reservada en `tarea/kernels`.
2. Entrenamientos cortos de `cabeza` y `mirar`, cada uno con su control, con el genoma de fábrica y con la receta. Nada de horas hasta ver que aprende y que lo conserva.
3. Con lo que salga, publicar la curva en el simulador (`docs/investigacion/`), que es como se cierra su tarea `entrenar-cubo`.

## Archivos cambiados

En `main`, 23 commits desde `8f70900` y el que contiene este mensaje. De este último: `entrenamiento/fisica/`, `entrenamiento/figura_escuela.py`, `docs/ENTRENAMIENTO_FISICO.md`, `docs/ENTRENAMIENTO.md`, `docs/INTERFAZ.md`, `README.md`, `docs/coordinacion/README.md` y este archivo. En el simulador, la rama `tarea/cuerpo-humano`, ya en su `main`, y la reserva `tarea/entrenar-cubo`.
