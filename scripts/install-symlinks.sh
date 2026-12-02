#!/usr/bin/env bash
# Link every skills/livecase-* folder of this clone into an agent skills folder.
# Usage: scripts/install-symlinks.sh [--remove] <target-skills-folder>
set -u

usage() {
  cat <<'USAGE'
Usage: scripts/install-symlinks.sh [--remove] <target-skills-folder>

Links each skills/livecase-* folder of this clone into the target folder.
Common target folders:
  ~/.claude/skills   Claude Code
  ~/.codex/skills    Codex
  ~/.agents/skills   tools that read the shared agent folder

  --remove           remove only links in the target that point into this clone
USAGE
}

remove=0
target=""
for arg in "$@"; do
  case "$arg" in
    --remove) remove=1 ;;
    -h|--help) usage; exit 0 ;;
    -*) echo "Unknown option: $arg" >&2; usage >&2; exit 1 ;;
    *) if [ -n "$target" ]; then usage >&2; exit 1; fi; target="$arg" ;;
  esac
done
if [ -z "$target" ]; then usage; exit 1; fi

# Absolute path of this clone (resolves symlinks in the script's own location).
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
clone="$(cd "$script_dir/.." && pwd -P)"
skills_dir="$clone/skills"

# Expand a leading ~ in case the shell did not.
# shellcheck disable=SC2088
case "$target" in
  "~") target="$HOME" ;;
  "~/"*) target="$HOME/${target#\~/}" ;;
esac

ok=0; created=0; replaced=0; removed=0; warned=0

if [ "$remove" -eq 1 ]; then
  if [ ! -d "$target" ]; then
    echo "Target folder does not exist: $target"
    echo "Summary: 0 removed (nothing to do)"
    exit 0
  fi
  for link in "$target"/*; do
    [ -L "$link" ] || continue
    dest="$(readlink "$link")"
    case "$dest" in
      "$skills_dir"/*)
        rm "$link" && { echo "removed: $link"; removed=$((removed + 1)); } ;;
    esac
  done
  echo "Summary: $removed link(s) removed from $target"
  exit 0
fi

mkdir -p "$target" || { echo "Cannot create $target" >&2; exit 1; }

for dir in "$skills_dir"/livecase-*/; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"
  src="$skills_dir/$name"
  dest="$target/$name"
  if [ -L "$dest" ]; then
    current="$(readlink "$dest")"
    if [ "$current" = "$src" ]; then
      echo "ok: $name"
      ok=$((ok + 1))
    else
      rm "$dest" && ln -s "$src" "$dest"
      echo "replaced: $name (was -> $current, now -> $src)"
      replaced=$((replaced + 1))
    fi
  elif [ -e "$dest" ]; then
    echo "WARNING: $dest exists and is not a symlink. Left untouched. Move or delete it, then rerun." >&2
    warned=$((warned + 1))
  else
    ln -s "$src" "$dest"
    echo "linked: $name"
    created=$((created + 1))
  fi
done

echo "Summary: $created linked, $ok already ok, $replaced replaced, $warned warning(s) in $target"
[ "$warned" -eq 0 ]
