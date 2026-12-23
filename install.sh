#!/usr/bin/env sh
# Instala as skills no Claude Code (macOS, Linux, WSL, Git Bash).
#
#   ./install.sh                         # todas, em ~/.claude/skills (pessoal)
#   ./install.sh --project               # todas, em ./.claude/skills (projeto atual)
#   ./install.sh design-tokens dry-principle   # só as indicadas
#
# Sem clonar:
#   curl -fsSL https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.sh | sh
#   curl -fsSL https://raw.githubusercontent.com/alessandroisdev/ai-skills/main/install.sh | sh -s -- --project
set -eu

REPO="https://github.com/alessandroisdev/ai-skills.git"
DEST="$HOME/.claude/skills"
SELECTED=""

for arg in "$@"; do
  case "$arg" in
    --project) DEST="$(pwd)/.claude/skills" ;;
    --dest=*)  DEST="${arg#--dest=}" ;;
    -h|--help) sed -n '2,11p' "$0" 2>/dev/null || true; exit 0 ;;
    *)         SELECTED="$SELECTED $arg" ;;
  esac
done

# Usa o repositório local quando o script roda de dentro dele; senão, clona.
SCRIPT_DIR="$(cd "$(dirname "$0")" 2>/dev/null && pwd || echo "")"
if [ -n "$SCRIPT_DIR" ] && [ -f "$SCRIPT_DIR/.claude-plugin/plugin.json" ]; then
  SRC="$SCRIPT_DIR/skills"
else
  command -v git >/dev/null 2>&1 || { echo "git é necessário." >&2; exit 1; }
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  git clone --depth 1 --quiet "$REPO" "$TMP/ai-skills"
  SRC="$TMP/ai-skills/skills"
fi

mkdir -p "$DEST"
[ -n "$SELECTED" ] || SELECTED="$(cd "$SRC" && for d in */; do [ -f "$d/SKILL.md" ] && printf '%s ' "${d%/}"; done)"

count=0
for name in $SELECTED; do
  if [ ! -f "$SRC/$name/SKILL.md" ]; then
    echo "aviso: skill '$name' não existe, ignorada." >&2
    continue
  fi
  rm -rf "${DEST:?}/$name"
  cp -R "$SRC/$name" "$DEST/$name"
  echo "ok  $name"
  count=$((count + 1))
done

echo "$count skill(s) instalada(s) em $DEST"
echo "Reinicie o Claude Code (ou abra uma nova sessão) para carregá-las."
