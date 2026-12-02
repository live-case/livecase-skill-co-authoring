#!/usr/bin/env bash
# Tells the user when the shared repo has newer commits than this clone.
# Never pulls or changes the working tree. Usage: check_update.sh [--force]
# Always exits 0 except for a usage error.

force=0
for arg in "$@"; do
  case "$arg" in
    --force) force=1 ;;
    *) echo "Usage: check_update.sh [--force]" >&2; exit 2 ;;
  esac
done

unavailable() { echo "UPDATE_CHECK: unavailable ($1)"; exit 0; }

# Resolve this script's real path through symlinks, without readlink -f.
resolve() {
  if command -v python3 >/dev/null 2>&1; then
    python3 -c 'import os,sys;print(os.path.realpath(sys.argv[1]))' "$1" && return
  fi
  local p="$1" d l
  while [ -L "$p" ]; do
    d="$(cd "$(dirname "$p")" && pwd -P)"
    l="$(readlink "$p")"
    case "$l" in /*) p="$l" ;; *) p="$d/$l" ;; esac
  done
  echo "$(cd "$(dirname "$p")" && pwd -P)/$(basename "$p")"
}

real="$(resolve "${BASH_SOURCE[0]}")"
here="$(dirname "$real")"

command -v git >/dev/null 2>&1 || unavailable "git not installed"
top="$(git -C "$here" rev-parse --show-toplevel 2>/dev/null)" || unavailable "not inside a git checkout"
gitdir="$(git -C "$top" rev-parse --absolute-git-dir 2>/dev/null)" || unavailable "not inside a git checkout"
upstream="$(git -C "$top" rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>/dev/null)" || unavailable "no upstream branch configured"
remote="${upstream%%/*}"
[ -n "$remote" ] || unavailable "no upstream remote configured"

stamp="$gitdir/livecase-update-check"
behind_flag="$gitdir/livecase-update-check-behind"
now="$(date +%s)"

report() {
  local behind ahead dirty
  behind="$(git -C "$top" rev-list --count 'HEAD..@{u}' 2>/dev/null)" || { echo "UPDATE_CHECK: failed (cannot compare with $upstream)"; return; }
  ahead="$(git -C "$top" rev-list --count '@{u}..HEAD' 2>/dev/null || echo 0)"
  dirty="$(git -C "$top" status --porcelain 2>/dev/null)"
  if [ "$behind" -gt 0 ]; then
    : > "$behind_flag"
    echo "UPDATE_CHECK: behind by $behind commit(s)"
    git -C "$top" log -n 5 --format='- %ad %s' --date=short 'HEAD..@{u}'
    echo "To update: git -C \"$top\" pull --ff-only"
    if [ -n "$dirty" ] && [ "$ahead" -gt 0 ]; then
      echo "Note: this clone also has local uncommitted changes and $ahead local commit(s) ahead, so a plain pull may not apply."
    elif [ -n "$dirty" ]; then
      echo "Note: this clone has local uncommitted changes, so a plain pull may not apply."
    elif [ "$ahead" -gt 0 ]; then
      echo "Note: this clone has $ahead local commit(s) ahead, so a plain pull may not apply."
    fi
  else
    rm -f "$behind_flag"
    if [ "$ahead" -gt 0 ]; then
      echo "UPDATE_CHECK: local has $ahead unpushed commit(s)"
    else
      echo "UPDATE_CHECK: up to date ($(git -C "$top" rev-parse --short HEAD), $(git -C "$top" log -1 --format=%ad --date=short))"
    fi
  fi
}

if [ "$force" -eq 0 ] && [ -f "$stamp" ]; then
  last="$(cat "$stamp" 2>/dev/null)"
  case "$last" in ''|*[!0-9]*) last=0 ;; esac
  age=$((now - last))
  if [ "$last" -gt 0 ] && [ "$age" -ge 0 ] && [ "$age" -lt 86400 ]; then
    if [ -f "$behind_flag" ]; then
      report   # still behind: repeat the reminder from already fetched refs, no network
    else
      echo "UPDATE_CHECK: skipped (checked $((age / 3600))h ago)"
    fi
    exit 0
  fi
fi

# Fetch with a hard time limit (about 8 seconds), never prompting for credentials.
errfile="$(mktemp 2>/dev/null || echo "${TMPDIR:-/tmp}/livecase-update-$$")"
GIT_TERMINAL_PROMPT=0 GIT_SSH_COMMAND="${GIT_SSH_COMMAND:-ssh} -o BatchMode=yes" \
  git -C "$top" fetch --quiet "$remote" >/dev/null 2>"$errfile" &
pid=$!
timedout="$errfile.timeout"
( sleep 8; : > "$timedout"; kill "$pid" 2>/dev/null; sleep 1; kill -9 "$pid" 2>/dev/null ) >/dev/null 2>&1 &
watcher=$!
{ wait "$pid"; } 2>/dev/null
rc=$?
kill "$watcher" 2>/dev/null
wait "$watcher" 2>/dev/null

if [ "$rc" -ne 0 ]; then
  if [ -f "$timedout" ]; then
    reason="timed out after 8 seconds"
  else
    reason="$(grep -v '^[[:space:]]*$' "$errfile" | head -n 1 | cut -c1-120)"
    [ -n "$reason" ] || reason="git fetch exited with code $rc"
  fi
  rm -f "$errfile" "$timedout"
  echo "UPDATE_CHECK: failed ($reason)"
  exit 0
fi
rm -f "$errfile" "$timedout"

echo "$now" > "$stamp" 2>/dev/null
report
exit 0
