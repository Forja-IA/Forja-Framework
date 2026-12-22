#!/usr/bin/env bash
# Instala o actualiza las skills compartidas de Forja en la herramienta indicada.
#
#   ./instalar_skills.sh estandar
#   ./instalar_skills.sh codex
#   ./instalar_skills.sh claude
#   ./instalar_skills.sh <ruta>
#   ./instalar_skills.sh <destino> --limpiar-residuales
#
# Puede ejecutarse las veces que haga falta: sobrescribe las skills vigentes.

set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ORIGEN="$DIR/../compartidas"
METADATOS="$DIR/../adaptadores/codex"

uso() {
    cat <<'FIN'
Uso: instalar_skills.sh <destino> [--comprobar | --limpiar-residuales]

Destinos con nombre:
  estandar  $HOME/.agents/skills
  codex     $HOME/.codex/skills   (añade el adaptador de Codex)
  claude    $HOME/.claude/skills

Cualquier otro valor se toma como una ruta, para herramientas que lean las
skills desde otro sitio:

  ./instalar_skills.sh ~/.config/mi-agente/skills

El instalador avisa si encuentra carpetas forja-* que ya no existen en la
fuente. Las conserva incluso con --limpiar-residuales (opcion heredada).
--comprobar compara copias y metadatos sin escribir. Devuelve 1 si faltan o difieren.

Si tu herramienta no tiene un concepto de skills, no necesitas este script.
Carga AGENTS.md con el mecanismo de instrucciones de la herramienta o pide al
agente que lo lea antes de trabajar.
FIN
}

if [ $# -lt 1 ] || [ $# -gt 2 ]; then
    uso
    exit 1
fi

case "$1" in
    -h|--help|ayuda)
        uso
        exit 0
        ;;
esac

limpiar=no
comprobar=no
if [ $# -eq 2 ]; then
    case "$2" in
        --limpiar-residuales) limpiar=si ;;
        --comprobar) comprobar=si ;;
        *) uso; exit 1 ;;
    esac
fi

metadatos_codex=no
otro_destino=""
case "$1" in
    estandar)
        DESTINO="$HOME/.agents/skills"
        otro_destino="$HOME/.codex/skills"
        ;;
    claude)
        DESTINO="$HOME/.claude/skills"
        ;;
    codex)
        DESTINO="$HOME/.codex/skills"
        metadatos_codex=si
        otro_destino="$HOME/.agents/skills"
        ;;
    *)
        DESTINO="$1"
        ;;
esac

echo "Origen:  $ORIGEN"
echo "Destino: $DESTINO"
echo "Revision Git de origen (puede incluir cambios locales):"
git -C "$DIR/../.." describe --always --dirty 2>/dev/null || echo "No disponible; se comparan los archivos actuales."
echo

if [ ! -d "$ORIGEN" ]; then
    echo "Error: no se encuentra la carpeta de skills compartidas." >&2
    exit 1
fi

if [ -n "$otro_destino" ] && [ -d "$otro_destino" ]; then
    for ruta in "$ORIGEN"/*/; do
        skill="$(basename "$ruta")"
        if [ -f "$otro_destino/$skill/SKILL.md" ]; then
            echo "Aviso: posible copia duplicada de $skill en $otro_destino"
        fi
    done
    echo
fi

if [ "$limpiar" = si ]; then
    echo "Aviso: --limpiar-residuales ya no borra carpetas; requiere revision manual."
fi
rechazar_enlace() {
    if [ -L "$1" ]; then
        echo "Error: ruta enlazada no permitida en destino: $1" >&2
        exit 1
    fi
}

if [ "$comprobar" = no ]; then
    rechazar_enlace "$DESTINO"
    mkdir -p "$DESTINO"
fi

instaladas=0
for ruta in "$ORIGEN"/*/; do
    skill="$(basename "$ruta")"
    [ -f "$ruta/SKILL.md" ] || continue

    echo "Comprobando $skill ..."
    if [ "$comprobar" = no ]; then
        rechazar_enlace "$DESTINO/$skill"
        mkdir -p "$DESTINO/$skill"
        rechazar_enlace "$DESTINO/$skill/SKILL.md"
        [ ! -d "$DESTINO/$skill/SKILL.md" ] || { echo "Error: SKILL.md es un directorio." >&2; exit 1; }
        cp -f "$ruta/SKILL.md" "$DESTINO/$skill/SKILL.md"
    fi
    cmp -s "$ruta/SKILL.md" "$DESTINO/$skill/SKILL.md" || { echo "Error: falta o difiere $skill/SKILL.md" >&2; exit 1; }

    if [ "$metadatos_codex" = si ]; then
        if [ "$comprobar" = no ]; then
            rechazar_enlace "$DESTINO/$skill/agents"
            mkdir -p "$DESTINO/$skill/agents"
            rechazar_enlace "$DESTINO/$skill/agents/openai.yaml"
            [ ! -d "$DESTINO/$skill/agents/openai.yaml" ] || { echo "Error: openai.yaml es un directorio." >&2; exit 1; }
            cp -f "$METADATOS/$skill/agents/openai.yaml" "$DESTINO/$skill/agents/openai.yaml"
        fi
        cmp -s "$METADATOS/$skill/agents/openai.yaml" "$DESTINO/$skill/agents/openai.yaml" || { echo "Error: faltan o difieren metadatos de $skill" >&2; exit 1; }
    fi

    instaladas=$((instaladas + 1))
done

if [ "$instaladas" -eq 0 ]; then
    echo "Error: no se ha encontrado ninguna skill con SKILL.md en el origen." >&2
    exit 1
fi

residuales=0
for ruta in "$DESTINO"/forja-*/; do
    [ -d "$ruta" ] || continue
    skill="$(basename "$ruta")"
    [ -f "$ORIGEN/$skill/SKILL.md" ] && continue

    residuales=$((residuales + 1))
    echo "Aviso: posible skill residual o propia, conservada: $skill"
done

echo
echo "Listo: $instaladas skills verificadas contra la fuente canonica."
if [ "$residuales" -gt 0 ]; then
    echo "Revisar manualmente $residuales carpetas desconocidas; no se ha eliminado ninguna."
fi
echo "Las skills se recargan al abrir una nueva sesion de la herramienta."
