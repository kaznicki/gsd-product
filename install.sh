#!/usr/bin/env sh
# Installs gsdProduct skills into ~/.claude/skills (macOS / Linux / Git Bash)
set -e
here=$(cd "$(dirname "$0")" && pwd)
dest="$HOME/.claude/skills"
mkdir -p "$dest"
for d in "$here"/skills/*/; do
  n=$(basename "$d"); rm -rf "$dest/$n"; cp -R "$d" "$dest/$n"; echo "installed $n"
done
command -v python3 >/dev/null || echo "WARNING: python3 not found; the skills call 'python3' (need 3.9+)."
echo "Done. Restart Claude Code, then run /gsd-product in a project folder."
