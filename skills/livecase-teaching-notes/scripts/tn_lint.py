#!/usr/bin/env python3
"""Published-form check for LiveCase teaching notes.

Python 3 standard library only. Reads a Markdown file and reports every hit of an internal
authoring identifier, label, skill word, undefined acronym or unfilled placeholder. Published
teaching notes are educator-facing documents; any hit is a blocker.

Usage:
  python3 -I tn_lint.py teaching-notes.md [--allow WORD ...]

--allow WORD   accept WORD (a jargon word such as "stage" or an acronym) when it is ordinary
               vocabulary of this case. Use sparingly and record why in the case file.
Exit code 0: clean. 1: at least one hit. 2: the file cannot be read.
"""
import argparse
import re
import sys

ID_RULES = [
    ("item id", re.compile(r"\bEP\d+(?:-S\d+(?:-\d+)?)?\b")),
    ("scene or item code", re.compile(r"\bS\d+-\d+(?:-\d+)?\b")),
    ("objective code", re.compile(r"\bLOs?\d+\b")),
    ("quality code", re.compile(r"\bQ\d{1,3}\b")),
    ("evidence code", re.compile(r"\bE\d+\b")),
    ("framework code", re.compile(r"\bF\d+\b")),
    ("beat or asset code", re.compile(r"\b[BA]\d{3}\b")),
    ("answer label", re.compile(r"\b(?:BEST|REASONABLE|POOR)\b")),
]
JARGON = ["case file", "manuscript", "beat", "beats", "gate", "gates", "hygiene", "lint",
          "stage", "stages", "scorecard", "evidence atom", "evidence atoms",
          "item-to-objective", "needs verification", "iscorrect"]
JARGON_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(j) for j in sorted(JARGON, key=len, reverse=True)) + r")(?![\w-])", re.I)
PLACEHOLDER_RE = re.compile(r"\[[A-Za-z][^\[\]\n]{3,}\](?!\()")
ACRONYM_RE = re.compile(r"\b[A-Z][A-Z&]{1,5}\b")
# Acronyms the published notes use without spelling them out.
KNOWN_ACRONYMS = {"CEO", "CFO", "CMO", "COO", "CIO", "CTO", "VP", "SVP", "HR", "IT", "AI", "MBA",
                  "EMBA", "PDF", "US", "UK", "EU", "UN", "FAQ", "OK", "TV", "PM"}


def strip_noise(line):
    """Remove URLs, inline code and link targets so they are not scanned."""
    line = re.sub(r"`[^`]*`", " ", line)
    line = re.sub(r"\]\([^)]*\)", "](#)", line)
    return re.sub(r"https?://\S+", " ", line)


def defined_acronyms(text):
    """Acronyms introduced as 'Long form (ABC)' or 'ABC (Long form)'."""
    out = set()
    for m in re.finditer(r"\(([A-Z][A-Za-z&]{1,6})\)", text):
        out.add(m.group(1))
    for m in re.finditer(r"\b([A-Z][A-Z&]{1,5})\s*\(([A-Za-z][^()]{4,})\)", text):
        out.add(m.group(1))
    return out


def lint(text, allow=()):
    allow_l = {a.lower() for a in allow}
    hits = []
    defined = defined_acronyms(text)
    for n, raw in enumerate(text.splitlines(), 1):
        if "<!--" in raw or "-->" in raw:
            hits.append((n, "leftover author prompt", "<!--"))
        line = strip_noise(raw)
        for rule, rx in ID_RULES:
            for m in rx.finditer(line):
                if m.group(0).lower() not in allow_l:
                    hits.append((n, rule, m.group(0)))
        for m in JARGON_RE.finditer(line):
            if m.group(0).lower() not in allow_l:
                hits.append((n, "skill jargon", m.group(0)))
        for m in PLACEHOLDER_RE.finditer(line):
            hits.append((n, "unfilled placeholder", m.group(0)))
        for m in ACRONYM_RE.finditer(line):
            tok = m.group(0)
            if tok in KNOWN_ACRONYMS or tok in defined or tok.lower() in allow_l:
                continue
            if any(rx.fullmatch(tok) for _, rx in ID_RULES):
                continue
            if line.isupper():  # an all-capital heading is styling, not an acronym
                continue
            hits.append((n, "acronym not spelled out", tok))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--allow", nargs="*", default=[])
    args = ap.parse_args(argv)
    try:
        text = open(args.file, encoding="utf-8").read()
    except OSError as e:
        print(f"cannot read {args.file}: {e}", file=sys.stderr)
        return 2
    hits = lint(text, args.allow)
    for n, rule, tok in hits:
        print(f"{args.file}:{n}: {rule}: {tok}")
    print(f"tn_lint: {len(hits)} blocker(s)" if hits else "tn_lint: clean")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
