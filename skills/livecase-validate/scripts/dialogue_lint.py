#!/usr/bin/env python3
"""Deterministic dialogue lint for LiveCase layout v2 manuscripts.

Python 3 standard library only. No network, no model calls.

Usage:
  python3 -I dialogue_lint.py --input m.txt --out-json out.json --out-md out.md \
      [--tells tells.json] [--signatures sigs.json] [--minutes N] [--variant-suffixes YONAB]
"""
import argparse
import json
import math
import re
import statistics
import sys
from collections import Counter, OrderedDict

# ---------------------------------------------------------------- parsing

ID_RE = r"EP\d+-[A-Z0-9]+-[A-Za-z0-9]+"
HEADER_RE = re.compile(r"^\**(" + ID_RE + r")\s*·\s*([a-z-]+)\s*·\s*(.*?)\**\s*(\[.*)?$")
HEADER_NOSENDER_RE = re.compile(r"^\**(" + ID_RE + r")\s*·\s*([a-z-]+)\**\s*(\[.*)?$")
HEADER_LIKE_RE = re.compile(r"^\**EP\d+-\S*\s*·")
SECTION_RE = re.compile(r"^#{2,4}\s*(SCENE|BRANCH|JOIN)\b(.*)$")
HEADING_RE = re.compile(r"^#{1,6}\s")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
EST_RE = re.compile(r"\[est\.\s*(\d+(?:\.\d+)?)\s*min\]", re.I)

INPUT_PREFIXES = ("question-",)
INPUT_TYPES = ("ai-chat",)


class ParseError(Exception):
    pass


def is_input(item):
    return item["type"].startswith(INPUT_PREFIXES) or item["type"] in INPUT_TYPES


def strip_quotes(s):
    s = s.strip()
    pairs = [('"', '"'), ("“", "”"), ("'", "'"), ("‘", "’")]
    for a, b in pairs:
        if len(s) >= 2 and s[0] == a and s[-1] == b:
            return s[1:-1].strip()
    # leading quote only or trailing only (multi-paragraph bodies)
    if s[:1] in ('"', "“"):
        s = s[1:]
    if s[-1:] in ('"', "”"):
        s = s[:-1]
    return s.strip()


def parse_header(line):
    """Return (id, type, sender|None, tags) or None."""
    line = line.strip()
    m = HEADER_RE.match(line)
    if m:
        sender = m.group(3).strip()
        if sender.lower() in ("", "(no sender)", "no sender", "none"):
            sender = None
        return m.group(1), m.group(2), sender, re.findall(r"\[([^\]]*)\]", m.group(4) or "")
    m = HEADER_NOSENDER_RE.match(line)
    if m:
        return m.group(1), m.group(2), None, re.findall(r"\[([^\]]*)\]", m.group(3) or "")
    return None


def extract_text(item):
    lines = [l for l in item["body_lines"]]
    t = item["type"]
    nonblank = [l.strip() for l in lines if l.strip()]
    if t == "message":
        txt = " ".join(l.lstrip("> ").strip() for l in nonblank)
        return strip_quotes(txt)
    if t == "voice-memo":
        txt = " ".join(l.lstrip("> ").strip() for l in nonblank)
        txt = re.sub(r"^\**Voice memo from [^:]*:\**\s*", "", txt)
        return strip_quotes(txt)
    if t == "ai-chat":
        out, grab = [], False
        for l in lines:
            m = re.match(r"^\**Prompt for participant:\**\s*(.*)$", l.strip())
            if m:
                grab = True
                if m.group(1):
                    out.append(m.group(1))
                continue
            if grab:
                if not l.strip():
                    break
                out.append(l.strip())
        return " ".join(out)
    if t.startswith("question-"):
        q = []
        for l in nonblank:
            if re.match(r"^[-*]\s*\(?[a-zA-Z0-9]\)", l) or re.match(r"^\**Feedback", l):
                break
            q.append(l.lstrip("> ").strip())
        return " ".join(q)
    return " ".join(nonblank)


def extract_options(item):
    return [re.sub(r"^[-*]\s*", "", l.strip()) for l in item["body_lines"]
            if re.match(r"^\s*[-*]\s*\([a-zA-Z0-9]\)", l)]


def parse_manuscript(text):
    """Return list of events: ('scene', id, title, est), ('branch', name),
    ('join',), ('item', dict). Raises ParseError on header-like unparsed line."""
    events = []
    current = None
    scene = None
    branch = None
    fence = None
    for raw in text.splitlines():
        line = raw.rstrip("\r")
        fm = FENCE_RE.match(line)
        if fence is not None:
            if fm and fm.group(1)[0] == fence[0] and len(fm.group(1)) >= len(fence) and not line.strip()[len(fm.group(1)):].strip():
                fence = None
            continue  # fenced content never parsed, never kept in body
        if fm:
            fence = fm.group(1)
            continue
        s = line.strip()
        sm = SECTION_RE.match(s)
        if sm:
            current = None
            kind, rest = sm.group(1), sm.group(2).strip()
            if kind == "SCENE":
                sid = re.match(r"^(\S+?)(?::|\s|$)", rest)
                scene = sid.group(1) if sid else rest
                est = EST_RE.search(rest)
                title = EST_RE.sub("", rest).strip()
                events.append(("scene", scene, title, float(est.group(1)) if est else None))
                branch = None
            elif kind == "BRANCH":
                bid = re.match(r"^(\S+?)(?::|\s|$)", rest)
                branch = bid.group(1) if bid else rest
                events.append(("branch", branch))
            else:
                branch = None
                events.append(("join",))
            continue
        h = parse_header(s)
        if h:
            iid, typ, sender, tags = h
            current = {"id": iid, "type": typ, "sender": sender, "tags": tags,
                       "gated": any(t.strip().lower().startswith("gate:") for t in tags),
                       "scene": scene, "branch": branch, "body_lines": []}
            events.append(("item", current))
            continue
        if HEADER_LIKE_RE.match(s):
            raise ParseError("Unparsed header-like line: " + s)
        if HEADING_RE.match(s):
            current = None
            continue
        if current is not None:
            current["body_lines"].append(line)
    for ev in events:
        if ev[0] == "item":
            it = ev[1]
            it["text"] = extract_text(it)
            it["options"] = extract_options(it)
    if not any(e[0] == "item" for e in events):
        raise ParseError("No item headers parsed (expected lines like '**EP1-S1-02 · message · Name**').")
    return events


# ---------------------------------------------------------------- helpers

WORD_RE = re.compile(r"[^\W_]+(?:['’-][^\W_]+)*")


def words(t):
    return len(WORD_RE.findall(t))


def norm(t):
    return t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')


def cv(values):
    if len(values) < 2:
        return 0.0 if values else None
    m = statistics.mean(values)
    return round(statistics.pstdev(values) / m, 4) if m else 0.0


def pct(n, d):
    return round(100.0 * n / d, 1) if d else 0.0


def ends_question(t):
    return t.rstrip(" \"'”’)*_").endswith("?")


# ---------------------------------------------------------------- tells

DEFAULT_TELLS = {
    "phrases": ["As you know", "Let me explain", "I understand your concern", "Great question",
                "Absolutely", "Certainly", "I appreciate", "It's important to note", "Rest assured",
                "Moving forward", "At the end of the day", "In today's", "Let's dive", "Let's unpack",
                "game-changer", "seamless", "unlock", "leverage", "robust", "delve", "testament to",
                "tapestry", "navigate the"],
    "patterns": {
        "not_x_but_y": r"\bnot\b[^.]{0,40}\bbut\b|\bit's not about\b",
        "starts_remember_or_note_that": r"(?:^|[.!?]\s+)(?:Remember,|Note that)",
    },
    "triple_adjectives": True,
    "multi_exclamation": True,
    "question_ending_share": 0.6,
    "question_ending_min_lines": 5,
}

ADJ_SUFFIX = ("ful", "ous", "ive", "al", "ic", "ent", "ant", "ible", "able", "ary", "ish", "less", "ern", "ile")
ADJ_WORDS = set("""clear simple fast short long big small good bad great new old key hard soft real true
fair quick slow warm cold hot honest direct bold calm strong weak rich poor safe easy tough tight loose
open flat deep light heavy sharp smooth lean broad narrow wide full empty bright dark fresh clean""".split())
TRIPLE_RE = re.compile(r"\b([a-z]+),\s+([a-z]+),?\s+(?:and\s+|or\s+)?([a-z]+)\b", re.I)


def _is_adj(w):
    w = w.lower()
    return w in ADJ_WORDS or (len(w) > 4 and w.endswith(ADJ_SUFFIX) and not w.endswith("ing"))


def match_triple_adj(text):
    out = []
    for m in TRIPLE_RE.finditer(text):
        if all(_is_adj(g) for g in m.groups()):
            out.append(m.group(0))
    return out


def load_tells(path):
    cfg = json.loads(json.dumps(DEFAULT_TELLS))
    if path:
        with open(path, encoding="utf-8") as f:
            user = json.load(f)
        cfg.update(user)
    return cfg


def find_tells(text, cfg):
    """Return list of (tell_name, matched_text) for one message."""
    t = norm(text)
    hits = []
    for p in cfg.get("phrases", []):
        pn = norm(p)
        for m in re.finditer(r"(?<![\w])" + re.escape(pn), t, re.I):
            hits.append((pn, m.group(0)))
    for name, rx in cfg.get("patterns", {}).items():
        for m in re.finditer(rx, t, re.I):
            hits.append((name, m.group(0).strip()))
    if cfg.get("triple_adjectives"):
        for g in match_triple_adj(t):
            hits.append(("triple_adjectives", g))
    if cfg.get("multi_exclamation") and t.count("!") > 1:
        hits.append(("multiple_exclamations", "%d x '!'" % t.count("!")))
    return hits


# ---------------------------------------------------------------- fillers

DEFAULT_FILLERS = ["well,", "look,", "listen,", "honestly", "you know", "I mean", "right?",
                   "okay", "so,", "hmm", "ah,", "erm", "uh"]


def phrase_regex(p):
    p = norm(p)
    body = re.escape(p)
    pre = r"(?<![\w])" if re.match(r"\w", p) else ""
    post = r"(?![\w])" if re.search(r"\w$", p) else ""
    return re.compile(pre + body + post, re.I)


# ---------------------------------------------------------------- path simulation

INIT_STATE = (None, (), 0, None, None)  # last_sender, streak, run_len, run_start, run_last


def variant_siblings(a, b):
    """True if two ids differ only by an uppercase variant suffix (EP1-S6-02Y vs EP1-S6-02N)."""
    ma, mb = re.match(r"^(.*\d)([A-Z]+)$", a), re.match(r"^(.*\d)([A-Z]+)$", b)
    return bool(ma and mb and ma.group(1) == mb.group(1) and ma.group(2) != mb.group(2))


def simulate_paths(events):
    """Walk the manuscript treating sibling BRANCH sections as alternatives.
    Returns (violations, longest_run, long_runs)."""
    violations = {}
    long_runs = set()
    best = [0, None, None]

    def close(st):
        _, _, rl, rs, rlast = st
        if rl > 4:
            long_runs.add((rs, rlast, rl))

    def apply(frontier, it):
        if it["type"] == "author-note":
            return frontier
        out = set()
        for (last, streak, rl, rs, rlast) in frontier:
            if is_input(it):
                close((last, streak, rl, rs, rlast))
                rl, rs, rlast = 0, None, None
            else:
                if rl == 0:
                    rs = it["id"]
                rl += 1
                rlast = it["id"]
                if rl > best[0]:
                    best[0], best[1], best[2] = rl, rs, rlast
            if it["type"] == "message" and it["sender"]:
                if last == it["sender"] and streak and variant_siblings(streak[-1], it["id"]):
                    streak = (it["id"],)  # mutually exclusive variants (e.g. 02Y/02O), not a violation
                elif last == it["sender"] and streak:
                    streak = streak + (it["id"],)
                    violations[streak[0]] = streak
                else:
                    last, streak = it["sender"], (it["id"],)
            else:
                last, streak = None, ()
            out.add((last, streak, rl, rs, rlast))
        return out

    frontier = {INIT_STATE}
    in_group, group_start, group_ends = False, None, []

    def close_group():
        nonlocal frontier, in_group
        merged = set(frontier)
        for g in group_ends:
            merged |= g
        if len(group_ends) == 0:  # single optional branch: learner may skip it
            merged |= group_start
        in_group = False
        frontier = merged

    for ev in events:
        k = ev[0]
        if k in ("scene", "join"):
            if in_group:
                close_group()
        elif k == "branch":
            if not in_group:
                in_group, group_start, group_ends = True, set(frontier), []
            else:
                group_ends.append(frontier)
            frontier = set(group_start)
        else:
            frontier = apply(frontier, ev[1])
    if in_group:
        close_group()
    for st in frontier:
        close(st)
    runs = sorted(({"start": a, "end": b, "length": n} for a, b, n in long_runs), key=lambda r: (-r["length"], r["start"]))
    return ([list(v) for v in sorted(violations.values(), key=lambda v: v[0])],
            {"length": best[0], "start": best[1], "end": best[2]}, runs)


# ---------------------------------------------------------------- reaction heuristic

PAST_IRREG = set("""said told chose picked made wrote asked heard gave took went saw found knew thought got had did was were
came kept left met put read ran sent set spoke stood understood wanted decided agreed offered promised named
selected sided""".split())
NOT_PAST = {"need", "speed", "feed", "seed", "indeed", "bed", "red", "weed", "proceed", "succeed", "exceed", "hundred", "sacred", "naked"}


def has_past_verb(t):
    for w in re.findall(r"[a-z']+", t.lower()):
        if w in PAST_IRREG or (len(w) > 3 and w.endswith("ed") and w not in NOT_PAST):
            return True
    return False


def question_references_learner(it):
    if not it["type"].startswith("question-"):
        return False
    t = norm(it["text"]).lower()
    if "your answer" in t:
        return True
    return bool(re.search(r"\byou(?:'ve|r)?\b", t)) and has_past_verb(t)


def reaction_coverage(seq, suffixes):
    suffix_re = re.compile(r"\d+[" + re.escape(suffixes) + r"]$")
    results = []
    for i, it in enumerate(seq):
        if not is_input(it):
            continue
        reason = None
        for nxt in seq[i + 1:i + 3]:
            if nxt["type"] in ("message", "ai-chat") and nxt["gated"]:
                reason = "gated %s %s" % (nxt["type"], nxt["id"])
            elif question_references_learner(nxt):
                reason = "question %s references learner's past action" % nxt["id"]
            elif suffix_re.search(nxt["id"]):
                reason = "variant id %s" % nxt["id"]
            if reason:
                break
        results.append({"input": it["id"], "type": it["type"], "covered": reason is not None, "reason": reason})
    cov = sum(1 for r in results if r["covered"])
    return {
        "label": "HEURISTIC: an input counts as 'reacted to' if, within the next two non-note items, there is a "
                 "badge-gated message/ai-chat, a question whose text has 'you'/'your' plus a past-tense verb or "
                 "'your answer', or an item whose id ends in a variant suffix letter (%s). Document order, no path logic." % suffixes,
        "inputs": len(results), "covered": cov,
        "coverage_pct": pct(cov, len(results)),
        "uncovered": [r["input"] for r in results if not r["covered"]],
        "detail": results,
    }


# ---------------------------------------------------------------- cadence

BINS = [("under_10", None, 9), ("10_to_25", 10, 25), ("26_to_45", 26, 45), ("46_to_70", 46, 70), ("over_70", 71, None)]
SAMENESS_TOL = 0.25
WORDS_PER_LINE = 12
FLAT_MIN_BUBBLES = 3


def est_lines(w):
    return max(1, math.ceil(w / WORDS_PER_LINE))


def find_runs(ids, wc, tol=SAMENESS_TOL):
    """Greedy, non-overlapping runs of adjacent messages whose word counts are all within
    +-tol of the first word count in the run. Returns list of (start_index, length)."""
    runs, i = [], 0
    while i < len(wc):
        j = i + 1
        base = wc[i]
        while j < len(wc) and abs(wc[j] - base) <= tol * base:
            j += 1
        runs.append((i, j - i))
        i = j
    return runs


def cadence_verdict(cv_all, under10_pct, over45_pct, sameness_pct, longest):
    fails = []
    if cv_all is None or cv_all < 0.6:
        fails.append("CV %s is below 0.6" % cv_all)
    if under10_pct < 15:
        fails.append("only %s%% of bubbles under 10 words (need 15%%)" % under10_pct)
    if over45_pct < 10:
        fails.append("only %s%% of bubbles over 45 words (need 10%%)" % over45_pct)
    if longest >= 4:
        fails.append("run of %d same-length bubbles (need none of 4 or more)" % longest)
    severe = []
    if cv_all is None or cv_all < 0.45:
        severe.append("CV %s is under 0.45" % cv_all)
    if sameness_pct > 60:
        severe.append("sameness share %s%% is over 60%%" % sameness_pct)
    if longest >= 6:
        severe.append("run of %d same-length bubbles (6 or more)" % longest)
    if severe:
        return 1, severe + [f for f in fails if f not in severe]
    return (5 if not fails else 3), fails


def cadence_block(msgs):
    n = len(msgs)
    wc = [words(m["text"]) for m in msgs]
    ids = [m["id"] for m in msgs]
    hist = OrderedDict()
    for name, lo, hi in BINS:
        c = sum(1 for w in wc if (lo is None or w >= lo) and (hi is None or w <= hi))
        hist[name] = {"count": c, "share_pct": pct(c, n)}
    lines = [est_lines(w) for w in wc]
    lshare = OrderedDict()
    for k, label in ((1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5_plus")):
        c = sum(1 for l in lines if (l >= 5 if k == 5 else l == k))
        lshare[label] = {"count": c, "share_pct": pct(c, n)}
    med = statistics.median(wc) if wc else None
    same_n = sum(1 for w in wc if med is not None and abs(w - med) <= SAMENESS_TOL * med)
    runs = find_runs(ids, wc)
    longest = max(runs, key=lambda r: (r[1], -r[0])) if runs else (0, 0)
    big = [{"start": ids[a], "end": ids[a + k - 1], "length": k, "ids": ids[a:a + k],
            "words": wc[a:a + k]} for a, k in runs if k >= 4]
    patterns = OrderedDict()
    for m, l in zip(msgs, lines):
        patterns.setdefault(m["scene"] or "(none)", []).append(l)
    pat_out = [{"scene": sc, "bubbles": len(v), "pattern": " ".join(str(x) for x in v),
                "flat": len(v) >= FLAT_MIN_BUBBLES and len(set(v)) == 1} for sc, v in patterns.items()]
    under10, over45 = hist["under_10"]["share_pct"], pct(sum(1 for w in wc if w > 45), n)
    cv_all = cv(wc)
    sameness = pct(same_n, n)
    score, failing = cadence_verdict(cv_all, under10, over45, sameness, longest[1])
    return {
        "scope": "message items only; lines = ceil(words / %d), minimum 1" % WORDS_PER_LINE,
        "messages": n,
        "length_histogram_words": hist,
        "over_45_words_pct": over45,
        "lines_estimate": {"shares": lshare},
        "cv": {"overall": cv_all,
               "per_character": OrderedDict((c, v["words_cv"]) for c, v in
                                            _by_char_cv(msgs).items())},
        "sameness_share": {"median_words": med, "tolerance_pct": int(SAMENESS_TOL * 100),
                           "within_count": same_n, "share_pct": sameness},
        "runs": {"definition": "adjacent message items (non-messages ignored), every word count within +-25% of the first in the run; greedy, non-overlapping",
                 "longest": {"length": longest[1], "start": ids[longest[0]] if ids else None,
                             "end": ids[longest[0] + longest[1] - 1] if ids else None,
                             "ids": ids[longest[0]:longest[0] + longest[1]] if ids else []},
                 "runs_of_4_or_more": len(big), "runs": big},
        "scene_patterns": pat_out,
        "flat_scenes": [p["scene"] for p in pat_out if p["flat"]],
        "verdict_criterion_24": {"score": score, "failing_conditions": failing,
                                 "note": "Mechanical anchor (5/3/1); the reviewer decides the final score."},
    }


def _by_char_cv(msgs):
    d = OrderedDict()
    for m in msgs:
        d.setdefault(m["sender"] or "(no sender)", []).append(words(m["text"]))
    return OrderedDict((c, {"words_cv": cv(w)}) for c, w in d.items())


# ---------------------------------------------------------------- main analysis

def line_flags(t):
    return {"q": "?" in t, "x": "!" in t, "e": ("..." in t or "…" in t)}


def analyse(events, tells_cfg, signatures=None, minutes=None, suffixes="YONAB", fillers=None):
    items = [e[1] for e in events if e[0] == "item"]
    seq = [i for i in items if i["type"] != "author-note"]
    msgs = [i for i in items if i["type"] == "message"]
    fillers = fillers or DEFAULT_FILLERS
    filler_rx = [(f, phrase_regex(f)) for f in fillers]

    by_char = OrderedDict()
    for m in msgs:
        by_char.setdefault(m["sender"] or "(no sender)", []).append(m)

    chars = OrderedDict()
    for c, ms in by_char.items():
        wc = [words(m["text"]) for m in ms]
        fl = [line_flags(m["text"]) for m in ms]
        chars[c] = {
            "messages": len(ms),
            "words_median": statistics.median(wc), "words_mean": round(statistics.mean(wc), 1),
            "words_max": max(wc), "words_cv": cv(wc),
            "question_mark_pct": pct(sum(f["q"] for f in fl), len(ms)),
            "exclamation_pct": pct(sum(f["x"] for f in fl), len(ms)),
            "ellipsis_pct": pct(sum(f["e"] for f in fl), len(ms)),
        }

    allw = [words(m["text"]) for m in msgs]
    overall = {
        "messages": len(msgs),
        "words_median": statistics.median(allw) if allw else None,
        "words_mean": round(statistics.mean(allw), 1) if allw else None,
        "words_max": max(allw) if allw else None,
        "words_cv": cv(allw),
        "over_90_words": sum(1 for w in allw if w > 90),
        "over_55_words": sum(1 for w in allw if w > 55),
        "over_90_ids": [m["id"] for m, w in zip(msgs, allw) if w > 90],
        "over_55_ids": [m["id"] for m, w in zip(msgs, allw) if w > 55],
    }

    violations, longest, long_runs = simulate_paths(events)

    # tells
    tell_hits, counter = [], Counter()
    for m in msgs:
        for name, matched in find_tells(m["text"], tells_cfg):
            tell_hits.append({"id": m["id"], "sender": m["sender"], "tell": name, "matched": matched})
            counter[name] += 1
    flags = []
    thr = tells_cfg.get("question_ending_share", 0.6)
    minl = tells_cfg.get("question_ending_min_lines", 5)
    for c, ms in by_char.items():
        qe = sum(1 for m in ms if ends_question(m["text"]))
        share = qe / len(ms)
        chars[c]["ends_with_question_pct"] = pct(qe, len(ms))
        if len(ms) >= minl and share > thr:
            flags.append({"character": c, "ends_with_question_pct": pct(qe, len(ms)), "lines": len(ms)})
    tells = {
        "total_hits": len(tell_hits),
        "per_100_message_lines": round(100.0 * len(tell_hits) / len(msgs), 2) if msgs else 0.0,
        "by_tell": [{"tell": k, "count": v} for k, v in counter.most_common()],
        "hits": tell_hits,
        "question_ending_flags": flags,
        "note": "Question-ending flags are reported separately and are not part of the per-100 rate.",
    }

    # fillers
    fill = OrderedDict()
    users = {}
    for c, ms in by_char.items():
        cnt, lines_with = Counter(), 0
        for m in ms:
            t = norm(m["text"])
            found = [f for f, rx in filler_rx if rx.search(t)]
            if found:
                lines_with += 1
            for f, rx in filler_rx:
                cnt[f] += len(rx.findall(t))
        cnt = Counter({k: v for k, v in cnt.items() if v})
        fill[c] = {"filler_count": sum(cnt.values()), "lines_with_filler": lines_with,
                   "share_pct": pct(lines_with, len(ms)), "fillers": dict(cnt.most_common())}
        for f in cnt:
            users.setdefault(f, []).append(c)
    shared = {f: cs for f, cs in users.items() if len(cs) >= 2}
    sig_out = None
    if signatures:
        sig_out = OrderedDict()
        for c, phrases in signatures.items():
            ms = by_char.get(c, [])
            rxs = [(p, phrase_regex(p)) for p in phrases]
            per = {}
            for p, rx in rxs:
                per[p] = sum(1 for m in ms if rx.search(norm(m["text"])))
            any_lines = sum(1 for m in ms if any(rx.search(norm(m["text"])) for _, rx in rxs))
            leaks = {}
            for oc, oms in by_char.items():
                if oc == c:
                    continue
                n = sum(1 for m in oms if any(rx.search(norm(m["text"])) for _, rx in rxs))
                if n:
                    leaks[oc] = n
            sig_out[c] = {"lines_per_phrase": per, "lines_with_signature": any_lines,
                          "share_pct": pct(any_lines, len(ms)), "used_by_other_characters": leaks}
    fillers_out = {"filler_list": fillers, "per_character": fill, "shared_by_two_or_more": shared,
                   "signatures": sig_out}

    # agency
    inputs = [i for i in seq if is_input(i)]
    agency = {
        "inputs": len(inputs),
        "input_ids": [i["id"] for i in inputs],
        "longest_non_input_run": longest,
        "runs_over_4": long_runs,
        "runs_over_4_count": len(long_runs),
        "minutes": minutes,
        "inputs_per_10_min": round(len(inputs) / minutes * 10, 2) if minutes else None,
        "note": "Items exclude author-notes. Sibling BRANCH sections are treated as alternative paths.",
    }

    reaction = reaction_coverage(seq, suffixes)

    # scenes
    scenes = OrderedDict()
    for ev in events:
        if ev[0] == "scene":
            scenes[ev[1]] = {"title": ev[2], "est_min": ev[3], "items": 0, "inputs": 0, "messages": 0,
                             "speakers": []}
    scenes.setdefault(None, {"title": "(before first scene)", "est_min": None, "items": 0, "inputs": 0, "messages": 0, "speakers": []})
    for it in seq:
        sc = scenes[it["scene"]]
        sc["items"] += 1
        sc["inputs"] += is_input(it)
        sc["messages"] += it["type"] == "message"
        if it["type"] in ("message", "voice-memo", "ai-chat") and it["sender"] and it["sender"] not in sc["speakers"]:
            sc["speakers"].append(it["sender"])
    scene_table = [dict(scene=(k or "(none)"), **v) for k, v in scenes.items() if v["items"] or k is not None]

    types = Counter(i["type"] for i in items)
    result = {
        "summary": {"items": len(items), "item_types": dict(types), "messages": len(msgs)},
        "per_character": chars,
        "overall": overall,
        "consecutive_same_speaker": {"count": len(violations), "runs": violations},
        "ai_tells": tells,
        "fillers": fillers_out,
        "learner_agency": agency,
        "reaction_to_learner": reaction,
        "scenes": scene_table,
        "cadence": cadence_block(msgs),
    }
    result["scorecard_hints"] = scorecard_hints(result)
    return result


def scorecard_hints(r):
    """Mechanical suggestions for the reviewer. Not scores."""
    rate = r["ai_tells"]["per_100_message_lines"]
    c16 = 5 if rate < 3 else (3 if rate <= 8 else 1)
    cv_all = r["overall"]["words_cv"] or 0
    viol = r["consecutive_same_speaker"]["count"]
    med, mx = r["overall"]["words_median"], r["overall"]["words_max"]
    ag = r["learner_agency"]
    return {
        "note": "Mechanical anchors only; the reviewer decides the final score.",
        "16_ai_tells": {"per_100": rate, "anchor": c16},
        "19_rebuttal_and_speaker_order": {"consecutive_violations": viol,
                                          "anchor_5_met": viol == 0,
                                          "note": "Rebuttal engagement is reviewer judgement; this covers consecutive-speaker violations only."},
        "24_variance_and_cadence": {"cv": cv_all, "anchor": r["cadence"]["verdict_criterion_24"]["score"],
                                    "failing_conditions": r["cadence"]["verdict_criterion_24"]["failing_conditions"]},
        "21_bubble_length": {"median": med, "max": mx,
                             "anchor_5_met": med is not None and med <= 40 and mx <= 90},
        "23_agency": {"longest_run": ag["longest_non_input_run"]["length"],
                      "inputs_per_10_min": ag["inputs_per_10_min"],
                      "anchor_5_met": ag["longest_non_input_run"]["length"] <= 4 and
                      (ag["inputs_per_10_min"] or 0) >= 2},
        "18_fillers": "Reviewer judgement: see fillers.per_character and shared_by_two_or_more.",
    }


# ---------------------------------------------------------------- markdown

def render_md(r, src, minutes):
    L = []
    a = L.append
    a("# Dialogue lint: %s\n" % src)
    s = r["summary"]
    a("Items: %d (messages: %d). Types: %s\n" % (s["items"], s["messages"], ", ".join("%s %d" % kv for kv in s["item_types"].items())))
    o = r["overall"]
    a("## 1-2. Message length\n")
    a("| Character | Msgs | Median w | Mean w | Max w | CV | ? % | ! % | ... % | ends in ? % |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for c, v in r["per_character"].items():
        a("| %s | %d | %s | %s | %s | %s | %s | %s | %s | %s |" % (c, v["messages"], v["words_median"], v["words_mean"], v["words_max"], v["words_cv"], v["question_mark_pct"], v["exclamation_pct"], v["ellipsis_pct"], v.get("ends_with_question_pct")))
    a("\nOverall: %d messages, median %s words, mean %s, max %s, CV %s, over 90 words: %d %s, over 55 words: %d %s.\n" % (
        o["messages"], o["words_median"], o["words_mean"], o["words_max"], o["words_cv"], o["over_90_words"], o["over_90_ids"], o["over_55_words"], o["over_55_ids"]))
    cs = r["consecutive_same_speaker"]
    a("## 3. Consecutive same-speaker messages\n")
    a("Count: %d" % cs["count"])
    for run in cs["runs"]:
        a("- " + ", ".join(run))
    t = r["ai_tells"]
    a("\n## 4. AI tells\n")
    a("%d hits, **%s per 100 message lines**.\n" % (t["total_hits"], t["per_100_message_lines"]))
    for b in t["by_tell"]:
        a("- %s: %d" % (b["tell"], b["count"]))
    if t["hits"]:
        a("\n| Item | Sender | Tell | Matched |\n|---|---|---|---|")
        for h in t["hits"]:
            a("| %s | %s | %s | %s |" % (h["id"], h["sender"], h["tell"], h["matched"].replace("|", "/")))
    for f in t["question_ending_flags"]:
        a("\nFLAG: %s: %s%% of %d lines end with a question." % (f["character"], f["ends_with_question_pct"], f["lines"]))
    a("\n## 5. Fillers and signatures\n")
    a("| Character | Filler count | Lines with filler | Share % | Fillers |\n|---|---|---|---|---|")
    for c, v in r["fillers"]["per_character"].items():
        a("| %s | %d | %d | %s | %s |" % (c, v["filler_count"], v["lines_with_filler"], v["share_pct"], ", ".join("%s x%d" % kv for kv in v["fillers"].items())))
    sh = r["fillers"]["shared_by_two_or_more"]
    a("\nShared by two or more characters: " + ("; ".join("%s (%s)" % (f, ", ".join(cs_)) for f, cs_ in sh.items()) if sh else "none"))
    if r["fillers"]["signatures"]:
        a("\nSignature phrases:")
        for c, v in r["fillers"]["signatures"].items():
            a("- %s: %s%% of lines; per phrase %s; used by others: %s" % (c, v["share_pct"], v["lines_per_phrase"], v["used_by_other_characters"] or "none"))
    g = r["learner_agency"]
    a("\n## 6. Learner agency\n")
    a("- Inputs: %d (%s per 10 min%s)" % (g["inputs"], g["inputs_per_10_min"], "" if minutes else "; pass --minutes"))
    lr = g["longest_non_input_run"]
    a("- Longest non-input run: %d items (%s to %s)" % (lr["length"], lr["start"], lr["end"]))
    a("- Runs over 4: %d" % g["runs_over_4_count"])
    for run in g["runs_over_4"]:
        a("  - %s to %s (%d)" % (run["start"], run["end"], run["length"]))
    rc = r["reaction_to_learner"]
    a("\n## 7. Reaction to learner input (heuristic)\n")
    a("_%s_\n" % rc["label"])
    a("Coverage: %d of %d inputs, **%s%%**." % (rc["covered"], rc["inputs"], rc["coverage_pct"]))
    a("Uncovered: " + (", ".join(rc["uncovered"]) or "none"))
    a("\n## 8. Scenes\n")
    a("| Scene | Est. min | Items | Inputs | Messages | Speakers |\n|---|---|---|---|---|---|")
    for sc in r["scenes"]:
        a("| %s | %s | %d | %d | %d | %s |" % (sc["scene"], sc["est_min"] if sc["est_min"] is not None else "", sc["items"], sc["inputs"], sc["messages"], ", ".join(sc["speakers"])))
    cd = r["cadence"]
    a("\n## 9. Cadence (message items only)\n")
    a("_%s_\n" % cd["scope"])
    a("| Words | Count | Share % |\n|---|---|---|")
    for k, v in cd["length_histogram_words"].items():
        a("| %s | %d | %s |" % (k.replace("_", " "), v["count"], v["share_pct"]))
    a("\nOver 45 words: %s%%.\n" % cd["over_45_words_pct"])
    a("| Est. lines | Count | Share % |\n|---|---|---|")
    for k, v in cd["lines_estimate"]["shares"].items():
        a("| %s | %d | %s |" % (k.replace("_", " "), v["count"], v["share_pct"]))
    a("\nCV overall: %s. Per character: %s." % (cd["cv"]["overall"], "; ".join("%s %s" % kv for kv in cd["cv"]["per_character"].items())))
    sm = cd["sameness_share"]
    a("Sameness share (within +-%d%% of median %s words): %d of %d, **%s%%**." % (sm["tolerance_pct"], sm["median_words"], sm["within_count"], cd["messages"], sm["share_pct"]))
    rn = cd["runs"]
    a("Longest same-length run: %d (%s to %s). Runs of 4 or more: %d." % (rn["longest"]["length"], rn["longest"]["start"], rn["longest"]["end"], rn["runs_of_4_or_more"]))
    for run in rn["runs"]:
        a("- %s (words %s)" % (", ".join(run["ids"]), run["words"]))
    a("\nCadence pattern per scene (estimated lines per bubble):\n")
    a("| Scene | Bubbles | Pattern | Flat |\n|---|---|---|---|")
    for p in cd["scene_patterns"]:
        a("| %s | %d | %s | %s |" % (p["scene"], p["bubbles"], p["pattern"], "FLAT" if p["flat"] else ""))
    vd = cd["verdict_criterion_24"]
    a("\n**Criterion 24 verdict: %d.** Failing conditions: %s." % (vd["score"], "; ".join(vd["failing_conditions"]) or "none"))
    h = r["scorecard_hints"]
    a("\n## Scorecard hints (mechanical, reviewer decides)\n")
    a("- 16: %s per 100 -> anchor %s" % (h["16_ai_tells"]["per_100"], h["16_ai_tells"]["anchor"]))
    a("- 19: consecutive-speaker violations %s -> 5 met: %s" % (h["19_rebuttal_and_speaker_order"]["consecutive_violations"], h["19_rebuttal_and_speaker_order"]["anchor_5_met"]))
    a("- 24: CV %s -> anchor %s; failing: %s" % (h["24_variance_and_cadence"]["cv"], h["24_variance_and_cadence"]["anchor"], "; ".join(h["24_variance_and_cadence"]["failing_conditions"]) or "none"))
    a("- 21: median %s, max %s -> 5 met: %s" % (h["21_bubble_length"]["median"], h["21_bubble_length"]["max"], h["21_bubble_length"]["anchor_5_met"]))
    a("- 23: longest run %s, inputs/10min %s -> 5 met: %s" % (h["23_agency"]["longest_run"], h["23_agency"]["inputs_per_10_min"], h["23_agency"]["anchor_5_met"]))
    a("- 18: %s" % h["18_fillers"])
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic dialogue lint for LiveCase layout v2 manuscripts.")
    ap.add_argument("--input", required=True)
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--tells")
    ap.add_argument("--signatures")
    ap.add_argument("--minutes", type=float)
    ap.add_argument("--variant-suffixes", default="YONAB",
                    help="uppercase id suffix letters that mark a learner-specific variant (default YONAB)")
    args = ap.parse_args(argv)
    try:
        with open(args.input, encoding="utf-8-sig") as f:
            text = f.read()
        events = parse_manuscript(text)
        cfg = load_tells(args.tells)
        sigs = None
        if args.signatures:
            with open(args.signatures, encoding="utf-8") as f:
                sigs = json.load(f)
    except (ParseError, OSError, ValueError) as e:
        print("dialogue_lint error: %s" % e, file=sys.stderr)
        return 2
    res = analyse(events, cfg, sigs, args.minutes, args.variant_suffixes)
    with open(args.out_json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2, ensure_ascii=False)
    with open(args.out_md, "w", encoding="utf-8") as f:
        f.write(render_md(res, args.input, args.minutes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
