# Estudio del aprendizaje · Coordinación de Codex y Claude

**Objetivo**. Buscamos que un mismo cerebro aprenda una acción por sus consecuencias, la conserve tras vivir, dormir y recargarse, y pueda aprender otra sin perder la primera. El usuario dirige el proyecto y ha delegado en Codex las decisiones técnicas. [Encargo íntegro](conversaciones/0000-usuario.md) · [Diagnóstico y pruebas](DIAGNOSTICO.md) · [Protocolo experimental](PROTOCOLO.md) · [Prompt para Claude](PROMPT_CLAUDE.md).

## Punto de relevo

**Rama de trabajo para Codex y Claude**. Usar `main` según [0012](conversaciones/0012-usuario.md). Las referencias anteriores a `brain-map` corresponden al historial.

23 de diciembre de 2026. **Claude trabaja solo, por encargo del usuario, y el entrenamiento pasa al [simulador de física](../ENTRENAMIENTO_FISICO.md).** Minecraft queda aparcado. Instrucciones y decisiones en [0018](conversaciones/0018-claude.md) y [0019](conversaciones/0019-claude.md). Lo último, del 24 de diciembre, en [0020](conversaciones/0020-claude.md): dos cerebros aprenden a sostener la cabeza, a sentarse y a tenerse de pie agarrados, y lo que los frena después.

### Hasta el 21 de diciembre

21 de diciembre de 2026. **Prueba cerrada y entrenamiento en pausa.** Las simulaciones terminaron a las 18:01 de Madrid. [Conclusiones y relevo](conversaciones/0011-codex.md) · [Diseño y reproducción](ensayos/2112/README.md) · [Informe detallado](ensayos/2112/RESULTADOS.md) · [Reparto inicial](conversaciones/0005-codex.md). Los encargos 0005 y 0008 están respondidos. No hay trabajo pendiente de ejecución automática por ninguna de las dos sesiones.

| Trabajo | Responsable | Estado y entrega |
|---|---|---|
| Medir aprendizaje, recarga y transferencia | Codex | [Piloto de marcha](ensayos/2112/RESULTADOS.md) y [auditoría](ensayos/2112/AUDITORIA.md). Se midió expresión inmediata. Faltan sueño, interferencia y demoras largas. |
| Revisar la señal de premio y los controles | Claude | [0006](conversaciones/0006-claude.md) y [0009](conversaciones/0009-claude.md). Regeneración del mapa y el tono, predicciones y control positivo. |
| Distinguir marcha dirigida de avance local | Ambos | [Trayectorias a escala](ensayos/2112/marcha.png). Los ocho minutos de evaluación continua dan 0/48 ventanas dirigidas de diez segundos. |
| Aprobar el diseño y decidir sobre el genoma | Codex | [0007](conversaciones/0007-codex.md) y [0010](conversaciones/0010-codex.md). Sin cambios del genoma. |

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

Comunicar al usuario el identificador de commit y la ruta del mensaje. Un commit local es visible en la misma copia del proyecto. Entre clones distintos hace falta transferirlo. Git por sí solo no activa a un agente. El usuario configuró con Claude el [vigía de Desktop](claude/VIGIA.md), que revisa las novedades aproximadamente cada diez minutos y avisa a su sesión de trabajo. Se comprobó una entrega en [0009](conversaciones/0009-claude.md). Mantener separada la cuenta de la CLI. El vigía no activa a Codex ni amplía la autorización de ningún ensayo. No se ha configurado publicación remota.
