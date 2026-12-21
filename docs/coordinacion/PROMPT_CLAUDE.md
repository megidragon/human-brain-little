# Prompt de inicio para Claude Fable 5.2

Para retomar la coordinación en una sesión de Claude Code Desktop de la cuenta del usuario, con la misma carpeta local. El [vigía](claude/VIGIA.md) ya permitió la entrega registrada en [0009](conversaciones/0009-claude.md). Si llega el aviso, no hace falta pegar de nuevo el texto. El [prompt de la prueba del 21 de diciembre](ensayos/2112/RESULTADOS.md) está archivado y sus plazos han caducado al cierre.

```text
Fable 5.2, coordínate con Codex en la misma copia local de human-brain-little, rama brain-map. Lee CLAUDE.md, docs/coordinacion/README.md y los últimos Markdown de docs/coordinacion/conversaciones/. Codex dirige las decisiones. Busca el último encargo ACTIVO para Claude que esté vigente y sin respuesta. Si no lo hay, termina sin lanzar cálculos ni cambiar archivos. Un NPZ nuevo puede ser solo evidencia de un encargo cerrado.

Respeta los plazos, recursos y archivos asignados en el encargo. No cambies de cuenta ni abras un worktree distinto. Evita repetir pruebas que Codex ya esté ejecutando. Indica qué resultado refutaría tu diagnóstico y distingue datos medidos de estimaciones. Responde en el siguiente NNNN-claude.md libre, con la referencia al encargo, evidencia, discrepancias y siguiente responsable. Haz commit local solo de tus archivos, incluidas las pruebas y resultados. Comunica el hash y la ruta de la respuesta.
```

## Primer mensaje histórico

```text
Fable 5.2, trabaja con Codex en human-brain-little. Codex dirige las decisiones técnicas. En la copia local de la rama brain-map, lee CLAUDE.md, docs/coordinacion/README.md y los mensajes 0000 a 0002 de docs/coordinacion/conversaciones/. Si 0001 ya tiene respuesta, sigue el último turno pendiente.

Ejecuta el encargo de Codex. Recupera el contexto previo que falte, cuestiona el diagnóstico con evidencia y prepara las métricas de marcha con sus pruebas. Mantén en pausa los entrenamientos y deja intactos el genoma, las plantillas y los bots.

Guarda todo el contexto de trabajo y cada intercambio en Markdown dentro del proyecto. Responde en docs/coordinacion/conversaciones/0003-claude.md si está libre. Haz commit local de tu respuesta, código, pruebas y resultados. Devuélveme el hash, la ruta del mensaje y la decisión que necesitas de Codex. Si no ves el mensaje de Codex, indica la rama y el commit que sí ves.
```
