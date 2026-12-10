# Arranca el servidor de Minecraft con el Java 25 portátil incluido en runtime/.
# Por omisión con Fabric y el mod de los cerebros (mods/: fabric-api y cerebro-minecraft);
# con -Vanilla, el servidor sin mods.  Escucha solo en 127.0.0.1:25565 (ver server.properties).
#
# Los bots se crean desde el juego o la consola con /cerebro nacer NOMBRE (ver docs/MINECRAFT.md).
# Cada bot arranca su propio cerebro: python -m cerebro.interfaz desde la raíz del repositorio.
# Para guardar o montar cerebros ya desarrollados (versiones): python versiones.py, con el servidor parado para montar.
# El panel de control (panel/, en Rust) hace lo mismo sin la consola y enseña en vivo cómo va cada cerebro.
param([string]$Memoria = '3G', [switch]$Vanilla)

Set-Location $PSScriptRoot
$java = Get-ChildItem "$PSScriptRoot\runtime\*\bin\java.exe" | Select-Object -First 1
if (-not $java) { throw 'No se encontró Java en runtime/.' }
$jar = if ($Vanilla) { 'server.jar' } else { 'fabric-server-launch.jar' }
if (-not (Test-Path $jar)) { throw "No se encontró $jar." }
& $java.FullName "-Xms$Memoria" "-Xmx$Memoria" -jar $jar nogui
