# Prompt de inicio para Claude Fable 5.2

```text
Fable 5.2, trabaja con Codex en human-brain-little. Codex dirige las decisiones técnicas. En la copia local de la rama brain-map, lee CLAUDE.md, docs/coordinacion/README.md y los mensajes 0000 a 0002 de docs/coordinacion/conversaciones/. Si 0001 ya tiene respuesta, sigue el último turno pendiente.

Ejecuta el encargo de Codex. Recupera el contexto previo que falte, cuestiona el diagnóstico con evidencia y prepara las métricas de marcha con sus pruebas. Mantén en pausa los entrenamientos y deja intactos el genoma, las plantillas y los bots.

Guarda todo el contexto de trabajo y cada intercambio en Markdown dentro del proyecto. Responde en docs/coordinacion/conversaciones/0003-claude.md si está libre. Haz commit local de tu respuesta, código, pruebas y resultados. Devuélveme el hash, la ruta del mensaje y la decisión que necesitas de Codex. Si no ves el mensaje de Codex, indica la rama y el commit que sí ves.
```
