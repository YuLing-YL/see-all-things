#!/usr/bin/env bash
set -euo pipefail

# Auto-detect installed coding agents and symlink see-all-things accordingly.
# Usage:
#   ./install.sh              # auto-detect installed agents
#   ./install.sh --dry-run    # preview actions without making changes
#   ./install.sh --agent antigravity|claude|codex|workbuddy

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$REPO_DIR/skills/see-all"
DRY_RUN=0
TARGET_AGENT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --agent)
      TARGET_AGENT="${2:-}"
      shift 2
      ;;
    -h|--help)
      echo "Usage: ./install.sh [--dry-run] [--agent antigravity|claude|codex|workbuddy]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

link_item() {
  local label="$1"
  local src="$2"
  local dest="$3"
  local parent
  parent="$(dirname "$dest")"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] $label: mkdir -p $parent && ln -sfn $src $dest"
  else
    mkdir -p "$parent"
    ln -sfn "$src" "$dest"
    echo "[installed] $label -> $dest"
  fi
}

found=0
should_install() {
  local name="$1"
  local detect_dir="$2"
  if [[ -n "$TARGET_AGENT" ]]; then
    [[ "$TARGET_AGENT" == "$name" ]]
  else
    [[ -d "$detect_dir" ]]
  fi
}

if should_install "antigravity" "$HOME/.gemini/config"; then
  link_item "Antigravity" "$REPO_DIR" "$HOME/.gemini/config/plugins/see-all-things"
  found=1
fi
if should_install "claude" "$HOME/.claude"; then
  link_item "Claude Code" "$SKILL_DIR" "$HOME/.claude/skills/see-all"
  found=1
fi
if should_install "codex" "$HOME/.codex"; then
  link_item "OpenAI Codex CLI" "$SKILL_DIR" "$HOME/.codex/skills/see-all"
  found=1
fi
if should_install "workbuddy" "$HOME/.workbuddy"; then
  link_item "WorkBuddy" "$SKILL_DIR" "$HOME/.workbuddy/skills/see-all"
  found=1
fi

if [[ "$found" -eq 0 ]]; then
  echo "No supported agent directory detected."
  echo "Run with --agent antigravity|claude|codex|workbuddy to install explicitly."
  exit 1
fi
