#!/usr/bin/env bash
# Build dist/<skill>.zip for each skill plus dist/livecase-authoring-all.zip.
# For manual upload to ChatGPT's Skills library. Zip root is the skill folder.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS="$ROOT/skills"
DIST="$ROOT/dist"

command -v zip >/dev/null || { echo "zip not found" >&2; exit 1; }

rm -rf "$DIST"
mkdir -p "$DIST"

names=()
for d in "$SKILLS"/*/; do
  [ -f "${d}SKILL.md" ] || continue
  names+=("$(basename "$d")")
done
[ "${#names[@]}" -gt 0 ] || { echo "no skills found in $SKILLS" >&2; exit 1; }

cd "$SKILLS"
for n in "${names[@]}"; do
  zip -rq "$DIST/$n.zip" "$n" -x '*/.DS_Store' '*/__pycache__/*' '*.pyc'
  echo "built dist/$n.zip"
done
zip -rq "$DIST/livecase-authoring-all.zip" "${names[@]}" -x '*/.DS_Store' '*/__pycache__/*' '*.pyc'
echo "built dist/livecase-authoring-all.zip (${#names[@]} skills)"
