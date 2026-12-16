#!/usr/bin/env bash
# Instalador da skill lgpd-brasil — Linux, macOS, WSL e Git Bash (Windows)
#
# Uso:
#   ./install.sh                        # pergunta nada: instala em todos os agentes detectados (nível usuário)
#   ./install.sh --target claude        # só Claude Code
#   ./install.sh --target codex,cursor  # lista separada por vírgula
#   ./install.sh --target all           # todos os destinos conhecidos, mesmo sem detectar o agente
#   ./install.sh --project              # instala no projeto atual (.claude/skills, .agents/skills, ...)
#   ./install.sh --dest /caminho/skills # destino personalizado
#   ./install.sh --link                 # symlink em vez de cópia (atualiza com git pull)
#   ./install.sh --uninstall            # remove dos destinos selecionados
#
# Remoto (sem clonar):
#   curl -fsSL https://raw.githubusercontent.com/uaisystems/LGPDBRASIL/main/install.sh | bash -s -- --target claude

set -euo pipefail

SKILL="lgpd-brasil"
REPO_URL="https://github.com/uaisystems/LGPDBRASIL.git"
TARGETS=""
PROJECT=0
DEST=""
LINK=0
UNINSTALL=0

while [ $# -gt 0 ]; do
  case "$1" in
    --target)    TARGETS="$2"; shift 2 ;;
    --target=*)  TARGETS="${1#*=}"; shift ;;
    --project)   PROJECT=1; shift ;;
    --dest)      DEST="$2"; shift 2 ;;
    --dest=*)    DEST="${1#*=}"; shift ;;
    --link)      LINK=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    -h|--help)   sed -n '2,16p' "$0" 2>/dev/null || true; exit 0 ;;
    *) echo "Opção desconhecida: $1" >&2; exit 1 ;;
  esac
done

# 1) Localiza a pasta da skill (repo local ou clone temporário)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || pwd)"
SRC="$SCRIPT_DIR/skills/$SKILL"
TMP=""
if [ ! -f "$SRC/SKILL.md" ] && [ "$UNINSTALL" -eq 0 ]; then
  command -v git >/dev/null 2>&1 || { echo "git não encontrado. Clone o repositório manualmente: $REPO_URL" >&2; exit 1; }
  TMP="$(mktemp -d)"
  echo "→ Baixando $REPO_URL ..."
  git clone --depth 1 -q "$REPO_URL" "$TMP/repo"
  SRC="$TMP/repo/skills/$SKILL"
  [ "$LINK" -eq 1 ] && { echo "--link exige clone local; usando cópia."; LINK=0; }
fi
cleanup() { if [ -n "$TMP" ]; then rm -rf "$TMP"; fi; return 0; }
trap cleanup EXIT

# 2) Mapa de destinos
H="$HOME"
CODEX_HOME_DIR="${CODEX_HOME:-$H/.codex}"
user_dirs() {
  case "$1" in
    claude)   echo "$H/.claude/skills" ;;
    codex)    echo "$CODEX_HOME_DIR/skills"; echo "$H/.agents/skills" ;;
    gemini)   echo "$H/.gemini/skills" ;;
    cursor)   echo "$H/.cursor/skills" ;;
    copilot)  echo "$H/.copilot/skills" ;;
    opencode) echo "${XDG_CONFIG_HOME:-$H/.config}/opencode/skills" ;;
  esac
}
project_dirs() {
  case "$1" in
    claude)   echo "$PWD/.claude/skills" ;;
    codex)    echo "$PWD/.agents/skills" ;;
    gemini)   echo "$PWD/.gemini/skills" ;;
    cursor)   echo "$PWD/.cursor/skills" ;;
    copilot)  echo "$PWD/.github/skills" ;;
    opencode) echo "$PWD/.opencode/skills" ;;
  esac
}
detected() {
  case "$1" in
    claude)   [ -d "$H/.claude" ] || command -v claude >/dev/null 2>&1 ;;
    codex)    [ -d "$CODEX_HOME_DIR" ] || command -v codex >/dev/null 2>&1 ;;
    gemini)   [ -d "$H/.gemini" ] || command -v gemini >/dev/null 2>&1 ;;
    cursor)   [ -d "$H/.cursor" ] ;;
    copilot)  [ -d "$H/.copilot" ] ;;
    opencode) [ -d "${XDG_CONFIG_HOME:-$H/.config}/opencode" ] || command -v opencode >/dev/null 2>&1 ;;
  esac
}

ALL="claude codex gemini cursor copilot opencode"
if [ -z "$TARGETS" ]; then
  if [ "$PROJECT" -eq 1 ]; then TARGETS="claude,codex"; else
    TARGETS=""
    for t in $ALL; do detected "$t" && TARGETS="$TARGETS,$t"; done
    TARGETS="${TARGETS#,}"
    [ -z "$TARGETS" ] && TARGETS="claude"
  fi
elif [ "$TARGETS" = "all" ]; then
  TARGETS="$(echo $ALL | tr ' ' ',')"
fi

DIRS=()
if [ -n "$DEST" ]; then
  DIRS+=("$DEST")
else
  IFS=',' read -r -a TLIST <<< "$TARGETS"
  for t in "${TLIST[@]}"; do
    t="$(echo "$t" | tr '[:upper:]' '[:lower:]' | xargs)"
    case " $ALL " in *" $t "*) ;; *) echo "Destino desconhecido: $t (use: $ALL, all)" >&2; exit 1 ;; esac
    if [ "$PROJECT" -eq 1 ]; then
      while IFS= read -r d; do DIRS+=("$d"); done < <(project_dirs "$t")
    else
      while IFS= read -r d; do DIRS+=("$d"); done < <(user_dirs "$t")
    fi
  done
fi

# 3) Instala/remove
for base in "${DIRS[@]}"; do
  target="$base/$SKILL"
  if [ "$UNINSTALL" -eq 1 ]; then
    if [ -e "$target" ] || [ -L "$target" ]; then rm -rf "$target"; echo "✓ removido: $target"; fi
    continue
  fi
  mkdir -p "$base"
  if [ -e "$target" ] || [ -L "$target" ]; then rm -rf "$target"; fi
  if [ "$LINK" -eq 1 ]; then
    ln -s "$SRC" "$target"
  else
    cp -R "$SRC" "$target"
  fi
  echo "✓ instalado: $target"
done

if [ "$UNINSTALL" -eq 0 ]; then
  echo
  echo "Pronto. Reinicie o agente e peça, por exemplo:"
  echo '  "Faça uma auditoria LGPD deste projeto"'
  echo "Claude Code: /lgpd-brasil · Codex: \$lgpd-brasil · outros: cite \"skill lgpd-brasil\"."
  command -v python3 >/dev/null 2>&1 || command -v python >/dev/null 2>&1 || \
    echo "Aviso: Python 3.8+ não encontrado — o scanner automático (scripts/lgpd_scan.py) não vai rodar; a skill funciona sem ele."
fi
