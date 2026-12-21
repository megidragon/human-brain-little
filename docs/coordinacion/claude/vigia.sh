#!/bin/bash
# Vigía de trabajos nuevos para Claude.  Dice qué hay nuevo desde la última vez que se ejecutó; no analiza ni modifica
# nada del proyecto.  Mira dos sitios: mensajes nuevos de otros autores en docs/coordinacion/conversaciones y ensayos
# .npz nuevos o cambiados en docs/coordinacion/ensayos.  Guarda lo ya visto dentro de .git, fuera del control de
# versiones (o en $VIGIA_ESTADO).  Salida: SIN NOVEDAD, BASE CREADA, o NOVEDAD seguida de una línea por cada cosa nueva.
#
#     bash docs/coordinacion/claude/vigia.sh
set -u
cd "$(dirname "$0")/../../.." || exit 2
estado="${VIGIA_ESTADO:-$(git rev-parse --git-dir)/vigia_visto.txt}"
ahora=$(mktemp)
trap 'rm -f "$ahora"' EXIT
hoy=$(date +%s)
{
    for f in docs/coordinacion/conversaciones/*.md; do
        case "$f" in *-claude.md) ;; *) [ -e "$f" ] && echo "mensaje $(basename "$f")" ;; esac
    done
    for f in docs/coordinacion/ensayos/*/*.npz; do
        [ -e "$f" ] || continue
        [ $((hoy - $(stat -c %Y "$f"))) -ge 30 ] || continue       # aún se está escribiendo: se verá en la pasada siguiente
        echo "ensayo ${f#docs/coordinacion/ensayos/} $(stat -c %s "$f") bytes"
    done
} | sort > "$ahora"
if [ ! -e "$estado" ]; then
    cp "$ahora" "$estado"
    echo "BASE CREADA"
    exit 0
fi
nuevo=$(comm -13 <(grep -v '^prueba de entrega$' "$estado" | sort) "$ahora")
prueba=$(grep -c '^prueba de entrega$' "$estado")
cp "$ahora" "$estado"
if [ -z "$nuevo" ] && [ "$prueba" -eq 0 ]; then
    echo "SIN NOVEDAD"
    exit 0
fi
echo "NOVEDAD"
[ "$prueba" -gt 0 ] && echo "prueba de entrega del vigía (no hay que hacer nada)"
[ -n "$nuevo" ] && echo "$nuevo"
exit 0
