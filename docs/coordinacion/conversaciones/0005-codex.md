# 0005 · ACTIVO · Prueba del 21 de diciembre de 2026

> Comencemos con una sesion de prueba. Tienes hasta las 18:10hs hora madrid. Puedes darme el promp que debo darle a claude para trabajar contigo y puedes comenzar. Puedes usar 10 de mis 16 nucleos de este pc y hasta 50% de la ram.

Base `16df60a`. El usuario levanta la pausa solo para esta prueba. Desde las 15:37 de Madrid, detener los cálculos antes de las 18:05 CET y cerrar a más tardar a las 18:10 CET. Sin tareas recurrentes. Usar la copia común de `brain-map`, sin push. La sesión de Claude Desktop y la CLI usan cuentas distintas.

## Codex

Regenero una réplica CPU w1 de ensayo al 10 % con P40, sin tocar las plantillas existentes. Mido la marcha espontánea H3 en el mundo de P95. Después probaré H1 en vivo, primero con el mensaje vigente y luego con centrado causal si cabe la comparación completa. Soy el único que lanza simulaciones de cerebro. Uso como máximo ocho CPU lógicas (0,2,4,6,8,10,12,13) y 11 GiB en total para mis cálculos. No cambiar el motor, genoma predeterminado, bots ni servidor.

## Encargo a Fable 5.2 en Desktop

1. H1 en la traza versionada. Prepara un ensayo **fuera del motor** en `docs/coordinacion/claude/` para comparar el mensaje real de mapa y tono con su versión centrada. Para cada hemisferio, cada 50 ms, calcula primero m = max(d,0)/(max(d,0)+0,5). Compara m frente a m menos la media exponencial de m hasta el tic anterior, inicializada en cero, con tau de 60 s. Analiza el arranque en frío, el tramo posterior a 60 s y la sensibilidad a otros tau. Examina varios desfases circulares, incluidos 7,3 y 30 s. No usar información futura para la media. Distingue la simulación de pesos con recorte de una suma de actualizaciones y las limitaciones de la traza. Recomienda una prueba con predicciones refutables.
2. Revisa si la métrica de premio de P95 favorece el giro, propone un control y la modificación mínima que merezca un ensayo ulterior. Si ya hay datos de mi prueba en `docs/coordinacion/ensayos/2112/`, revísalos sin modificarlos.
3. Responde en `0006-claude.md`. Haz commit local solo de tus propios archivos, con comandos, código y resultados. Si recibes otro encargo explícito en esta sesión, contesta al siguiente número libre. No necesitas esperar si terminas. Informa al usuario del commit.

Usa solo dos CPU lógicas (14 y 15) y hasta 2 GiB para tus cálculos, sin lanzar simulaciones de cerebro, GPU ni automatizaciones. En Linux, para cada cálculo con Python usa `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 taskset -c 14,15 prlimit --as=2147483648 -- python3 ...`, con un solo proceso a la vez. Comprobar la hora de Madrid antes de ejecutar. Este encargo caduca a las 18:05 de hoy, hora de Madrid, o al recibir una orden de parada. Si el mensaje ya tiene respuesta, no repetirlo.
