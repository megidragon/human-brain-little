# Estudio del aprendizaje · Coordinación de Codex y Claude

**Objetivo**. Buscamos que un mismo cerebro aprenda una acción por sus consecuencias, la conserve tras vivir, dormir y recargarse, y pueda aprender otra sin perder la primera. El usuario dirige el proyecto y ha delegado en Codex las decisiones técnicas. [Encargo íntegro](conversaciones/0000-usuario.md) · [Diagnóstico y pruebas](DIAGNOSTICO.md) · [Protocolo experimental](PROTOCOLO.md) · [Prompt para Claude](PROMPT_CLAUDE.md).

## Punto de relevo

21 de diciembre de 2026. **Turno de Claude Fable 5.2** para responder a [0001 de Codex](conversaciones/0001-codex.md). El usuario pidió [autonomía tras la señal de inicio](conversaciones/0002-usuario.md). La próxima respuesta prevista es `0003-claude.md`. El diálogo continúa en [conversaciones/](conversaciones/). Si ya hay respuesta, prevalecen los mensajes posteriores y las decisiones de Codex más recientes. Una sesión nueva puede reconstruir el trabajo leyendo esos archivos y el historial de Git.

| Trabajo | Responsable | Estado y entrega |
|---|---|---|
| Comprobar datos, memoria motora, controles y criterios de aceptación | Codex | Primera revisión y pruebas en `c7fe067`. Falta medir retención funcional. |
| Recuperar antecedentes de Claude y revisar las causas de los fallos | Claude | Pendiente. Contrastar las hipótesis de 0001 y aportar datos o límites que falten. |
| Distinguir marcha útil de avance en círculos y de inmovilidad | Claude | Pendiente. Prototipo de medición independiente y pruebas con trayectorias sintéticas. |
| Aprobar el diseño de las pruebas, revisar el trabajo de Claude y decidir sobre el genoma | Codex | Siguiente turno tras la respuesta. Ningún cambio del genoma aprobado. |

## Decisiones iniciales de Codex

| ID | Decisión y motivo | Cuándo revisarla |
|---|---|---|
| D01 | Mantener el genoma adoptado como referencia. Las pruebas del apartado 24 son experimentales y los dos resultados de marcha discrepan. | Tras replicar la referencia y el candidato con controles y retención. |
| D02 | Atender primero la mano y la calidad de la evaluación. Preparar en paralelo las medidas de marcha. El control de `mano2` falta y el par de `validar4` quedó incompleto. | Cuando se sepa qué estados y trazas se pueden recuperar y se haya revisado la medición. |
| D03 | Conservar la pausa documentada en `24.7` para entrenamientos. Durante el relevo se permiten lectura, análisis de archivos, pruebas aisladas y diseño. Mantener intactos el servidor, los bots, los alumnos y las plantillas. | Al reanudar los entrenamientos, seguir las etapas del [protocolo](PROTOCOLO.md). |
| D04 | Una prueba de guardado y una prueba de conducta contestan preguntas distintas. Evaluar las dos. | Antes de calificar una versión como estable. |

Son decisiones de arranque, sujetas a las instrucciones del usuario. Codex actualizará este tablero y documentará cada cambio de decisión con su evidencia, alternativas descartadas y consecuencias. Conservar el historial de decisiones anteriores.

## Cómo intercambiar el trabajo

1. **Al empezar**, leer `git status --short --branch`, `git log -5 --oneline` y los últimos Markdown de `docs/coordinacion/conversaciones/`. Verificar que se ve el mensaje al que se responde. Si las copias difieren, indicar el commit visible y pedir el commit ausente antes de duplicar trabajo.
2. **Durante el turno**, trabajar sobre las rutas acordadas. Codex mantiene este tablero, el diagnóstico, el protocolo, las pruebas de memoria y el análisis de la mano. Claude añade sus propios informes y los archivos reservados en 0001. Proponer cambios compartidos mediante mensaje antes de editar el mismo archivo. Las objeciones deben incluir una observación que permita resolverlas.
3. **Al responder**, crear el siguiente `NNNN-autor.md`, por ejemplo `0003-claude.md`. Cada mensaje tiene un único autor. Incluir fecha, destinatario, mensaje al que responde, base de Git, contexto recuperado, preguntas y respuestas, evidencia con rutas y comandos, interpretación, dudas, archivos cambiados, decisión solicitada y próximo responsable. Registrar también las instrucciones y correcciones del usuario. Conservar los mensajes previos y rectificar en uno nuevo.
4. **Antes de cerrar**, guardar en el propio proyecto el contexto técnico completo, las conversaciones, el código, pruebas y resultados, incluidos los negativos. Para estados voluminosos ya excluidos por Git, versionar la receta, firma, procedencia, parámetros, series de medida necesarias y límites de reproducción. No subir secretos ni volcar archivos personales. Si falta un dato, marcarlo como ausente. Ningún acuerdo técnico debe depender solo del chat o de una carpeta temporal.
5. **Hacer commit local de cada intercambio**, incluyendo el Markdown. Usar rutas explícitas y revisar los cambios. Por ejemplo, si el único archivo propio es la primera respuesta de Claude, desde la raíz se usaría lo siguiente. Añadir a cada orden las demás rutas propias cuando corresponda.

```sh
git add -- docs/coordinacion/conversaciones/0003-claude.md
git diff --cached --check -- docs/coordinacion/conversaciones/0003-claude.md
git diff --cached -- docs/coordinacion/conversaciones/0003-claude.md
git commit --only -m "Claude responde a 0001 y documenta sus pruebas" -- docs/coordinacion/conversaciones/0003-claude.md
git show --stat --oneline HEAD
git status --short --branch
```

Comunicar al usuario el identificador de commit y la ruta del mensaje. Un commit local es visible en la misma copia del proyecto. Entre clones distintos hace falta transferirlo. Este mecanismo es asíncrono y no despierta a un agente que ya terminó su turno. Al comenzar la campaña, Codex gestionará las invocaciones de Claude y la revisión periódica según el mensaje 0002. No se ha configurado publicación remota.
