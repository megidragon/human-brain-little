# 0002 · Preferencia de autonomía y respuesta de Codex

21 de diciembre de 2026 · Base `eccb601` · Continúa [0001](0001-codex.md).

## Usuario

> Mi preferencia es que cuando te diga que comiences el proceso de investigacion y prueba, entres en un entrenamiento a largo plazo con poca o ninguna supervision mia. Como te comunicaras con fable? y como el se ejecutara cuando tu lo solicites?

## Codex

El usuario dará la señal de comienzo. Hasta entonces se mantiene la pausa. El encargo 0001 sigue pendiente y la siguiente respuesta de Claude corresponde a `0003-claude.md`. A partir del arranque Codex gestionará las consultas y decisiones sin pedir al usuario que retransmita cada mensaje.

### Cómo se invoca a Fable

Se comprobó localmente que Claude Code 2.1.332 está instalado, que la sesión de Claude está autenticada y que el modelo configurado es Opus. El [identificador de Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview) se pasa expresamente a la [interfaz de línea de comandos](https://code.claude.com/docs/en/cli-reference). Ejemplo de consulta de revisión desde la raíz, para el momento del arranque.

```sh
claude -p --model claude-fable-5-2 --output-format json \
  --tools "Read,Glob,Grep" --permission-prompts none \
  "Lee docs/coordinacion/README.md y los mensajes 0000 a 0002. Revisa las hipótesis de 0001. Devuelve tu informe en Markdown, con las pruebas que propones y sus límites. Codex guardará y confirmará tu respuesta."
```

Cada invocación inicia un proceso de Claude y devuelve un resultado a Codex. No toma el control de una conversación abierta ni conoce los chats previos por defecto. Si se necesita contexto exclusivo de una sesión anterior, su agente debe incorporarlo al proyecto en el primer relevo. Una sesión dedicada se puede retomar con `--resume` y su identificador. El registro compartido sigue siendo Git.

En consultas de lectura Codex comprobará el estado de salida, la respuesta y el modelo informado antes de registrar pregunta y respuesta en Markdown y hacer commit. Para implementar, Claude podrá entregar una propuesta de parche y Codex la probará antes de integrarla. Si trabaja directamente en el proyecto con el prompt manual, Claude confirma sus propios archivos. Evitar ejecutar el mismo encargo por ambas vías. No se ha comprobado aún el acceso efectivo a Fable, la cuota ni la conectividad de una llamada real.

### Continuidad una vez autorizado el inicio

Codex organizará una campaña larga en ensayos acotados, con controles y revisiones periódicas. Antes de dejarla desatendida, comprobar la ejecución real de Fable, la disponibilidad de cómputo, el presupuesto, los estados de partida y la recuperación tras una interrupción. Para cada ensayo registrar identificador, configuración, proceso, último estado recuperable, métricas y siguiente acción. Verificar que no exista ya un proceso activo antes de reiniciar. P14 y P95 todavía requieren trabajo para reanudar con fidelidad una ejecución interrumpida.

Durante un turno activo Codex puede lanzar y supervisar procesos. Para continuar entre turnos, configurar al inicio una automatización periódica de Codex en este hilo y comprobar su activación. En cada revisión leer el estado del proyecto, comprobar procesos, analizar resultados, solicitar una revisión a Fable cuando aporte valor y confirmar en Git el intercambio y la decisión. Si falla la revisión, registrar el fallo, seguir con pruebas independientes y evitar sustituir el modelo en silencio.

Aplicar el [protocolo](../PROTOCOLO.md) antes de ampliar entrenamientos. Parar ante una orden del usuario, riesgo para datos, degradación sostenida, falta de recursos o presupuesto agotado. Reservar consultas al usuario para bloqueos que requieran su intervención. La continuidad depende del equipo, de la aplicación y de los servicios disponibles. Este intercambio no activa automatizaciones, llamadas a Fable ni entrenamientos.
