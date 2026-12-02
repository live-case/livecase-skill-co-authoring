#!/usr/bin/env bash
# Pre-commit checks. Exits non-zero if any check fails.
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
fail=0

run() {
  local label="$1"; shift
  if "$@"; then echo "PASS  $label"; else echo "FAIL  $label"; fail=1; fi
}

# (a) frontmatter, (c) JSON parses, (d) relative links
py_checks() {
python3 -I - "$ROOT" "$1" <<'PY'
import json, os, re, sys, glob
root, which = sys.argv[1], sys.argv[2]
errs = []
if which == "frontmatter":
    for f in sorted(glob.glob(os.path.join(root, "skills", "*", "SKILL.md"))):
        folder = os.path.basename(os.path.dirname(f))
        rel = os.path.relpath(f, root)
        text = open(f, encoding="utf-8").read()
        m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not m:
            errs.append(f"{rel}: no YAML frontmatter at top"); continue
        fm = m.group(1)
        nm = re.search(r"^name:\s*(.+?)\s*$", fm, re.M)
        ds = re.search(r"^description:\s*(.*)$", fm, re.M)
        if not nm or nm.group(1).strip("'\"") != folder:
            errs.append(f"{rel}: name must equal folder '{folder}' (got {nm.group(1) if nm else 'none'})")
        if not ds or not ds.group(1).strip().strip("'\"|>"):
            # allow block scalars with content on following lines
            blk = re.search(r"^description:\s*[|>][-+]?\s*\n((?:[ \t]+.*\n?)+)", fm, re.M)
            if not blk or not blk.group(1).strip():
                errs.append(f"{rel}: empty or missing description")
elif which == "json":
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in (".git", "dist", "node_modules", "__pycache__")]
        for n in fn:
            if n.endswith(".json"):
                p = os.path.join(dp, n)
                try:
                    json.load(open(p, encoding="utf-8"))
                except Exception as e:
                    errs.append(f"{os.path.relpath(p, root)}: {e}")
elif which == "links":
    files = [os.path.join(root, n) for n in ("README.md", "AGENTS.md") if os.path.exists(os.path.join(root, n))]
    for dp, dn, fn in os.walk(os.path.join(root, "skills")):
        dn[:] = [d for d in dn if d != "__pycache__"]
        files += [os.path.join(dp, n) for n in fn if n.endswith(".md")]
    link = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")
    for f in sorted(files):
        text = open(f, encoding="utf-8").read()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for m in link.finditer(text):
            tgt = (m.group(1) or m.group(2)).strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", tgt) or tgt.startswith("#") or not tgt:
                continue
            tgt = tgt.split("#")[0].split("?")[0]
            if not tgt:
                continue
            path = os.path.normpath(os.path.join(os.path.dirname(f), tgt))
            if not os.path.exists(path):
                errs.append(f"{os.path.relpath(f, root)}: broken link -> {tgt}")
for e in errs:
    print("  " + e, file=sys.stderr)
sys.exit(1 if errs else 0)
PY
}

lint_test() {
  ( cd skills/livecase-validate/scripts && python3 -I dialogue_lint_test.py >/dev/null 2>/tmp/livecase-lint-test.$$ ) \
    || { cat /tmp/livecase-lint-test.$$ >&2; rm -f /tmp/livecase-lint-test.$$; return 1; }
  rm -f /tmp/livecase-lint-test.$$
}

case_review_test() {
  ( cd skills/livecase-case-review/scripts && python3 -I case_export_check_test.py >/dev/null 2>/tmp/livecase-review-test.$$ ) \
    || { cat /tmp/livecase-review-test.$$ >&2; rm -f /tmp/livecase-review-test.$$; return 1; }
  rm -f /tmp/livecase-review-test.$$
}

hbi_package_test() {
  ( cd skills/livecase-hbi-packaging/scripts && python3 -B -I hbi_package_check_test.py >/dev/null 2>/tmp/livecase-hbi-test.$$ ) \
    || { cat /tmp/livecase-hbi-test.$$ >&2; rm -f /tmp/livecase-hbi-test.$$; return 1; }
  rm -f /tmp/livecase-hbi-test.$$
}

hbi_build_docs_test() {
  ( cd skills/livecase-hbi-packaging/scripts && python3 -B -I build_docs_test.py >/dev/null 2>/tmp/livecase-hbi-docs-test.$$ ) \
    || { cat /tmp/livecase-hbi-docs-test.$$ >&2; rm -f /tmp/livecase-hbi-docs-test.$$; return 1; }
  rm -f /tmp/livecase-hbi-docs-test.$$
}

teaching_notes_lint_test() {
  ( cd skills/livecase-teaching-notes/scripts && python3 -I tn_lint_test.py >/dev/null 2>/tmp/livecase-tn-lint-test.$$ ) \
    || { cat /tmp/livecase-tn-lint-test.$$ >&2; rm -f /tmp/livecase-tn-lint-test.$$; return 1; }
  rm -f /tmp/livecase-tn-lint-test.$$
}

# (e) no online-document references. CHANGELOG.md and SOURCES.md are exempt.
no_online_docs() {
  local out
  out="$(
    { grep -rnIiE 'google|gdoc|docs\.google|drive\.google' skills --exclude-dir=__pycache__ --exclude='*.pyc' || true
      grep -rnIwE 'Doc|Docs|Drive' skills --exclude-dir=__pycache__ --exclude='*.pyc' || true
      grep -nIi 'google' README.md AGENTS.md EXAMPLES.md | grep -v '^AGENTS.md:.*Never mention Google Docs' || true  # AGENTS.md states the rule itself
    } | sort -u | cut -c1-200
  )"
  if [ -n "$out" ]; then echo "$out" | sed 's/^/  /' >&2; return 1; fi
}

run "SKILL.md frontmatter (name = folder, description present)" py_checks frontmatter
run "dialogue_lint unit tests" lint_test
run "case_export_check unit tests" case_review_test
run "hbi_package_check unit tests" hbi_package_test
run "build_docs unit tests (Word and Excel writer)" hbi_build_docs_test
run "tn_lint (teaching notes published-form check) unit tests" teaching_notes_lint_test
run "all JSON files parse" py_checks json
run "relative Markdown links resolve" py_checks links
run "no online-document references in skills" no_online_docs
run "checksums.json is current" python3 -I scripts/update-checksums.py --check

if [ "$fail" -ne 0 ]; then echo "check.sh: FAILED"; exit 1; fi
echo "check.sh: all checks passed"
