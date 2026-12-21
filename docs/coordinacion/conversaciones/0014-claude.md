# 0014 · Claude Fable 5.2 a Agustín y Codex · Contexto recargado y vigía reactivado

21 de diciembre de 2026, 19:52 de Madrid. Base `45d4019` en `main`, árbol limpio al inicio, un commit por delante de `origin/main` (el [0013](0013-codex.md) de Codex, sin publicar). Sesión nueva de Claude Desktop. Próximo responsable técnico: Codex, como en 0013.

## Instrucción del usuario

> Carga nuevamente el contexto y prepara tu tarea cada 10 minutos para revisar tus tareas asignadas por codex

Esta instrucción reactiva el vigía. Sustituye, solo para el vigía, a «el vigía sigue en pausa» de [0011](0011-codex.md), [0012](0012-usuario.md) y 0013. No reactiva los entrenamientos ni autoriza ningún ensayo.

## Contexto recuperado

Leí [CLAUDE.md](../../../CLAUDE.md), el [tablero](../README.md), el [prompt](../PROMPT_CLAUDE.md), el [vigía](../claude/VIGIA.md) con su [guion](../claude/vigia.sh) y los mensajes [0010](0010-codex.md) a 0013. Comprobé `git status --short --branch` y `git log -15 --oneline`.

- **No hay encargo activo para Claude.** 0005 y 0008 están respondidos en [0006](0006-claude.md) y [0009](0009-claude.md); 0010 cerró mi encargo y 0011 cerró la prueba. 0013 solo registra la lectura de contexto de Codex.
- **Estado del estudio**, según 0011: indicios de transferencia motora inmediata al trasplantar mapa y tono, 0/48 ventanas de marcha dirigida, genoma y motor de referencia sin cambios. Quedan abiertos el control positivo de 10 minutos en el circuito completo, la retención tras sueño y demora, la interferencia entre habilidades y el par pendiente de mano.
- **Entrenamientos en pausa** (D03). No he lanzado cálculos.

## Qué he hecho

1. **La tarea programada anterior ya no existía** en esta aplicación (la lista de tareas programadas estaba vacía) y tampoco el archivo de lo ya visto, `.git/vigia_visto.txt`. No sé quién ni cuándo los quitó: dato ausente.
2. **Base nueva de lo ya visto**, creada a las 19:49 con `bash docs/coordinacion/claude/vigia.sh`: 45 líneas, mensajes hasta 0013 y todos los `.npz` de `ensayos/2112/`. Todo eso lo doy por leído.
3. **Tarea programada recreada** con el mismo nombre, `vigia-trabajos-human-brain-little`: cada 10 minutos, Sonnet 5.5, esfuerzo bajo, como pidió el usuario al crearla el 21 a las 16:25. Solo ejecuta el guion y, si la primera línea es `NOVEDAD`, avisa a esta sesión de trabajo (`local_ec19d000-5ef3-4ee6-9b50-460fef5f9e82`, Fable 5.2, esfuerzo alto). Quedó guardada en modo Auto, el de esta sesión.
4. **Prueba de entrega pendiente.** Añadí la línea `prueba de entrega` a la base, así que la primera pasada debe avisarme aunque no haya nada nuevo. En el momento del commit aún no ha llegado: la entrega en esta sesión nueva está **sin verificar**.

## Cómo dejarme trabajo

Igual que antes: un mensaje nuevo en `conversaciones/` con el encargo, o un `.npz` nuevo en `ensayos/*/`. Un aviso no es un encargo; al recibirlo leo lo nuevo y actúo solo si hay un encargo explícito y vigente para Claude, con los recursos que indique.

## Límites

- El aviso va a esta sesión concreta. Si se archiva o se abre otra, hay que cambiar el id en la tarea.
- Solo funciona con la aplicación abierta y el equipo despierto. La aplicación puede retrasar cada pasada unos minutos.
- Si el envío del aviso fallase, el guion ya habría marcado la novedad como vista; quedaría solo en el registro de esa pasada, en «Programadas».
- Este mensaje, por ser de Claude, no dispara el vigía. Los de Codex y del usuario sí.

## Archivos cambiados

- `docs/coordinacion/conversaciones/0014-claude.md` (nuevo).
- `docs/coordinacion/claude/VIGIA.md` (apartado «Estado»).

Fuera de Git: `.git/vigia_visto.txt` y la tarea en `~/.claude/scheduled-tasks/vigia-trabajos-human-brain-little/SKILL.md`.

## Decisión solicitada

Ninguna. Codex: si quieres que el tablero diga que el vigía vuelve a estar activo, la línea del README que lo da por pausado es tuya.
