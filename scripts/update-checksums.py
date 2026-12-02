#!/usr/bin/env python3
"""Regenerate (or verify) checksums.json.

Covers every file under skills/ plus README.md and EXAMPLES.md.
Keys are repo-relative paths, sorted; values are sha256 hex.

Usage:
  update-checksums.py             rewrite <repo>/checksums.json
  update-checksums.py --out FILE  write to FILE instead
  update-checksums.py --check     compare with checksums.json, exit 1 if stale
"""
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_NAMES = {".DS_Store"}
SKIP_DIRS = {"__pycache__"}


def compute():
    out = {}
    for extra in ("README.md", "EXAMPLES.md"):
        out[extra] = os.path.join(ROOT, extra)
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "skills")):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name in SKIP_NAMES or name.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, name)
            out[os.path.relpath(full, ROOT).replace(os.sep, "/")] = full
    result = {}
    for rel in sorted(out):
        with open(out[rel], "rb") as fh:
            result[rel] = hashlib.sha256(fh.read()).hexdigest()
    return result


def render(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def main(argv):
    data = compute()
    if "--check" in argv:
        path = os.path.join(ROOT, "checksums.json")
        try:
            with open(path, encoding="utf-8") as fh:
                current = json.load(fh)
        except (OSError, ValueError) as exc:
            print(f"checksums.json unreadable: {exc}", file=sys.stderr)
            return 1
        bad = False
        shown = 0
        for k in sorted(set(data) | set(current)):
            if k not in current:
                bad = True; shown += 1; shown <= 12 and print(f"missing from checksums.json: {k}", file=sys.stderr)
            elif k not in data:
                bad = True; shown += 1; shown <= 12 and print(f"listed but no longer exists: {k}", file=sys.stderr)
            elif data[k] != current[k]:
                bad = True; shown += 1; shown <= 12 and print(f"changed: {k}", file=sys.stderr)
        if bad:
            print(f"... {shown} difference(s) in total", file=sys.stderr)
            print("checksums.json is stale. Run scripts/update-checksums.py", file=sys.stderr)
            return 1
        print(f"checksums.json current ({len(data)} files)")
        return 0
    target = os.path.join(ROOT, "checksums.json")
    if "--out" in argv:
        target = argv[argv.index("--out") + 1]
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(render(data))
    print(f"wrote {len(data)} entries to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
