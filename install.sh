#!/usr/bin/env sh
# Installs gsdProduct skills into ~/.claude/skills (macOS / Linux / Git Bash)
set -e
here=$(cd "$(dirname "$0")" && pwd)
dest="$HOME/.claude/skills"
mkdir -p "$dest"
for d in "$here"/skills/*/; do
  n=$(basename "$d"); rm -rf "$dest/$n"; cp -R "$d" "$dest/$n"; echo "installed $n"
done
command -v python3 >/dev/null || command -v python >/dev/null || echo "WARNING: Python 3.9+ not found on PATH."
echo "Done. Restart Claude Code, then run /gsd-product in a project folder."
