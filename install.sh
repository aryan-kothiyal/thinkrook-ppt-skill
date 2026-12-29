#!/usr/bin/env bash
# Install the thinkrook-ppt skill for the agents on this machine.
# Usage:
#   ./install.sh              install for this user, all projects
#   ./install.sh --project    install into the current folder only
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
SRC="$ROOT/skills/thinkrook-ppt"
SCOPE="user"

if [[ "${1:-}" == "--project" ]]; then
  SCOPE="project"
elif [[ "${1:-}" != "" ]]; then
  echo "Usage: ./install.sh [--project]"
  exit 1
fi

if [[ ! -f "$SRC/SKILL.md" ]]; then
  echo "Skill folder is missing: $SRC/SKILL.md"
  exit 1
fi

PYTHON=""
if command -v python3 >/dev/null 2>&1; then
  PYTHON="python3"
elif command -v python >/dev/null 2>&1; then
  PYTHON="python"
else
  echo "Python 3.10+ is required."
  exit 1
fi

"$PYTHON" -m pip install -r "$ROOT/requirements.txt"

install_skill() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  cp -R "$SRC" "$dest"
  echo "Installed $dest"
}

if [[ "$SCOPE" == "project" ]]; then
  install_skill "$PWD/.agents/skills/thinkrook-ppt"
  install_skill "$PWD/.claude/skills/thinkrook-ppt"
  install_skill "$PWD/.grok/skills/thinkrook-ppt"
  install_skill "$PWD/.cursor/skills/thinkrook-ppt"
else
  install_skill "$HOME/.agents/skills/thinkrook-ppt"
  install_skill "$HOME/.claude/skills/thinkrook-ppt"
  install_skill "$HOME/.grok/skills/thinkrook-ppt"
  install_skill "$HOME/.gemini/config/skills/thinkrook-ppt"
  install_skill "$HOME/.cursor/skills/thinkrook-ppt"
fi

echo
echo "Done. Restart the agent, then ask it to build a lecture with the thinkrook-ppt skill."
echo "Put course scripts in the folder where you want outputs/ written."
