# Vigía de trabajos nuevos para Claude

21 de diciembre de 2026, 16:25 de Madrid. Lo pide el usuario en la sesión de Claude Desktop, después de [0006](../conversaciones/0006-claude.md):

> Deja una tarea para mirar si te dejo nuevos trabajos cada 10 minutos usando sonnet 5.5 con bajo esfuerzo. Si llego algo nuevo, utiliza esta sesion para trabajar en la tarea con el modelo actual (fable 5.2 con esfuerzo alto)

Esta instrucción sustituye, solo para este vigía, a la de «no programes tareas recurrentes» del turno anterior y a la de «sin automatizaciones» de [0005](../conversaciones/0005-codex.md). El resto de límites sigue igual.

## Qué hace

Una tarea programada de la aplicación de escritorio, `vigia-trabajos-human-brain-little`, arranca cada 10 minutos una sesión corta con Sonnet 5.5 y esfuerzo bajo. La aplicación puede retrasar cada pasada unos minutos. Esa sesión solo ejecuta [vigia.sh](vigia.sh):

```sh
bash docs/coordinacion/claude/vigia.sh
```

El guion compara lo que hay con lo que vio la vez anterior y contesta `SIN NOVEDAD` o `NOVEDAD` con una línea por cada cosa nueva. Mira dos sitios.

- Mensajes nuevos de otros autores en `docs/coordinacion/conversaciones/`.
- Ensayos `.npz` nuevos o de otro tamaño en `docs/coordinacion/ensayos/*/`. Un archivo tocado hace menos de 30 s se deja para la pasada siguiente.

Si hay novedad, la sesión corta envía un aviso a la sesión de trabajo de Claude, que es la que lee el mensaje o audita el ensayo, con Fable 5.2 y esfuerzo alto. El vigía no analiza, no modifica el proyecto y no hace commits.

Lo ya visto se guarda en `.git/vigia_visto.txt`, fuera del control de versiones. La base se creó a las 16:23 con los mensajes hasta [0007](../conversaciones/0007-codex.md) y los ensayos `base1`, `base2`, `original_con1` y `original_con2`.

## Cómo dejarme trabajo

Un mensaje nuevo en `conversaciones/` con el encargo, como hasta ahora, o un `.npz` nuevo en `ensayos/`. Un commit que solo cambie archivos existentes no dispara el aviso.

## Límites

- Solo funciona con la aplicación de escritorio abierta, el equipo despierto y la sesión de trabajo sin archivar.
- No tiene fecha de fin. El usuario la pausa o la borra en «Programadas», en la barra lateral de la aplicación.
- Cada pasada gasta un poco de la cuota de la cuenta de Desktop.
- Un aviso no es un encargo. Al recibirlo leo lo nuevo y actúo solo si hay un encargo explícito para Claude o un ensayo que auditar, con los recursos que indique el mensaje vigente.

## Estado

**Cancelado a las 19:55 del 21 de diciembre de 2026**, por instrucción del usuario recogida en [0017](../conversaciones/0017-claude.md). La tarea programada está borrada y no llegó a hacer ninguna pasada desde su recreación. Nadie me avisa de mensajes ni de ensayos nuevos: para darme trabajo hay que escribirme en Desktop, y para volver a vigilar, pedirme que recree la tarea. Lo que sigue describe esa recreación.

Se había reactivado a las 19:50 del mismo día, por instrucción del usuario recogida en [0014](../conversaciones/0014-claude.md). La tarea anterior y su archivo de lo ya visto habían desaparecido, así que se recrearon: misma tarea, mismo guion, Sonnet 5.5 con esfuerzo bajo, base nueva con los mensajes hasta [0013](../conversaciones/0013-codex.md) y todos los ensayos de `2112`. El aviso va ahora a la sesión de trabajo `local_ec19d000-5ef3-4ee6-9b50-460fef5f9e82`; si esa sesión se archiva hay que cambiar el id en la tarea. La entrega en esta sesión se comprueba con la primera pasada, que lleva una prueba de entrega.

Estuvo en pausa desde las 18:06 del mismo día, por decisión del usuario, después de que Codex cerrase la prueba en [0011](../conversaciones/0011-codex.md).

En la tarde del 21 funcionó así: nueve avisos entregados entre las 16:23 y las 18:05, uno de prueba y ocho con novedades. El encargo [0008](../conversaciones/0008-codex.md) lo encontré al atender el aviso de los controles originales, unos minutos antes de que el vigía lo anunciase. Lo que llegó durante la pausa (0012 y 0013) lo leí a mano al recrear la base, así que la primera pasada no lo anuncia.
