#!/usr/bin/env python3
"""Deterministic dialogue lint for LiveCase manuscripts (layout v2 and platform export).

Python 3 standard library only. No network, no model calls.

Usage:
  python3 -I dialogue_lint.py --input m.txt --out-json out.json --out-md out.md \
      [--tells tells.json] [--signatures sigs.json] [--minutes N] [--variant-suffixes A-Z letters] \
      [--non-character-senders "LiveCase Bot,Narrator,Bot"]
"""
import argparse
import json
import math
import re
import statistics
import sys
from collections import Counter, OrderedDict

# ---------------------------------------------------------------- parsing

ID_RE = r"EP\d+-(?:[A-Z0-9]+-)?[A-Za-z0-9]+"
HEADER_RE = re.compile(r"^\**(" + ID_RE + r")\s*·\s*([a-z-]+)\s*·\s*(.*?)\**\s*(\[.*)?$")
HEADER_NOSENDER_RE = re.compile(r"^\**(" + ID_RE + r")\s*·\s*([a-z-]+)\**\s*(\[.*)?$")
HEADER_LIKE_RE = re.compile(r"^\**EP\d+-\S*\s*·")
SECTION_RE = re.compile(r"^#{2,4}\s*(SCENE|BRANCH|JOIN)\b(.*)$")
COMMENT_RE = re.compile(r"^<!--.*?-->$")
LEFTOVER_RE = re.compile(r"^_Leftover question data")
CAST_HEAD_RE = re.compile(r"^##\s+Cast\s*$", re.I)
H3_RE = re.compile(r"^###\s+(.+?)\s*$")
EP_RE = re.compile(r"^(EP\d+)-")
HEADING_RE = re.compile(r"^#{1,6}\s")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
EST_RE = re.compile(r"\[est\.\s*(\d+(?:\.\d+)?)\s*min\]", re.I)

INPUT_PREFIXES = ("question-",)
INPUT_TYPES = ("ai-chat",)
DEFAULT_NON_CHARACTERS = ["LiveCase Bot", "Narrator", "Bot", "CaseBot"]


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


META_LABEL_RE = re.compile(r"^\**(?:Grading|Feedback(?: instructions)?|Instructor note|Scoring)\b[^:\n]*:\**", re.I)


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
                if not l.strip() or META_LABEL_RE.match(l.strip()):
                    break  # grading / feedback / instructor blocks are not the visible prompt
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


def _qualify_scenes(events):
    """Scene ids like S1 repeat per episode in layout v2. When a scene id occurs in more than one
    episode, qualify it ('EP1/S1') in scene events and items so per-scene counters never span episodes."""
    ep_of_scene = {}
    for idx, ev in enumerate(events):
        if ev[0] == "scene":
            nxt = next((e[1] for e in events[idx + 1:] if e[0] == "item"), None)
            m = EP_RE.match(nxt["id"]) if nxt else None
            ep_of_scene[idx] = m.group(1) if m else None
    seen = {}
    for idx, ev in enumerate(events):
        if ev[0] == "scene":
            seen.setdefault(ev[1], set()).add(ep_of_scene[idx])
    dup = {sid for sid, eps in seen.items() if len(eps) > 1}
    if not dup:
        return
    cur = None
    for idx, ev in enumerate(events):
        if ev[0] == "scene":
            cur = ev[1] if ev[1] not in dup or not ep_of_scene[idx] else "%s/%s" % (ep_of_scene[idx], ev[1])
            events[idx] = ("scene", cur) + tuple(ev[2:])
        elif ev[0] == "item":
            ev[1]["scene"] = cur


def parse_manuscript(text):
    """Return list of events: ('scene', id, title, est), ('branch', name),
    ('join',), ('item', dict). Raises ParseError on header-like unparsed line."""
    events = []
    current = None
    scene = None
    branch = None
    fence = None
    in_comment = False
    skip_leftover = False
    in_cast = False
    cast = []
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
        if in_comment:  # multi-line <!-- ... --> comment
            if "-->" in s:
                in_comment = False
            continue
        if s.startswith("<!--"):
            if "-->" not in s:
                in_comment = True
            continue
        if LEFTOVER_RE.match(s):  # platform leftover data: not learner-visible
            skip_leftover = True
            continue
        if skip_leftover:
            if not s:
                skip_leftover = False
                continue
            if not (HEADING_RE.match(s) or parse_header(s) or HEADER_LIKE_RE.match(s)):
                continue
            skip_leftover = False
        if CAST_HEAD_RE.match(s):
            in_cast = True
            continue
        if in_cast:
            hm = H3_RE.match(s)
            if hm:
                cast.append(hm.group(1))
                continue
            if re.match(r"^#{1,2}\s", s):
                in_cast = False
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
    _qualify_scenes(events)
    for ev in events:
        if ev[0] == "item":
            it = ev[1]
            it["text"] = extract_text(it)
            it["options"] = extract_options(it)
    if not any(e[0] == "item" for e in events):
        raise ParseError("No item headers parsed (expected lines like '**EP1-S1-02 · message · Name**').")
    if cast:
        events.insert(0, ("cast", cast))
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
    "multi_exclamation": False,  # house style often uses "!"; opt in with --tells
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
    cur_ep = None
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
        elif k == "item":
            ep = episode_of(ev[1])
            if cur_ep is not None and ep != cur_ep and ep != "(none)":
                if in_group:
                    close_group()
                for st in frontier:
                    close(st)
                frontier = {INIT_STATE}  # runs never span episodes
            if ep != "(none)":
                cur_ep = ep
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
    eps = [episode_of({"id": x}) for x in ids]
    while i < len(wc):
        j = i + 1
        base = wc[i]
        while j < len(wc) and eps[j] == eps[i] and abs(wc[j] - base) <= tol * base:
            j += 1
        runs.append((i, j - i))
        i = j
    return runs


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
        "note": "Reported data only. Cadence and short-bubble figures are craft signals, never a pass/fail verdict.",
    }


def _by_char_cv(msgs):
    d = OrderedDict()
    for m in msgs:
        d.setdefault(m["sender"] or "(no sender)", []).append(words(m["text"]))
    return OrderedDict((c, {"words_cv": cv(w)}) for c, w in d.items())


# ---------------------------------------------------------------- main analysis

def line_flags(t):
    return {"q": "?" in t, "x": "!" in t, "e": ("..." in t or "…" in t)}


def analyse(events, tells_cfg, signatures=None, minutes=None, suffixes="ABCDEFGHIJKLMNOPQRSTUVWXYZ", fillers=None, non_characters=None, flashback_ids=None):
    non_characters = list(non_characters) if non_characters is not None else list(DEFAULT_NON_CHARACTERS)
    cast = next((e[1] for e in events if e[0] == "cast"), [])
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
        "hook": hook_block(seq, non_characters),
        "hygiene": hygiene_block(items, cast, non_characters),
        "timeline": timeline_block(events, flashback_ids),
    }
    return result


# ---------------------------------------------------------------- hook block

def base_name(sender):
    """'Vijay Chowdhury, VP Engineering' -> 'Vijay Chowdhury'; drops parentheticals."""
    if not sender:
        return ""
    n = re.sub(r"\s*\(.*?\)", "", sender.split(",")[0])
    return n.strip()


def is_non_character(sender, non_chars):
    n = base_name(sender).lower()
    return n == "" or n in {c.strip().lower() for c in non_chars}


def episode_of(it):
    m = EP_RE.match(it["id"])
    return m.group(1) if m else "(none)"


def hook_block(seq, non_chars):
    """Indexes are 1-based positions in document order among visible items (author-notes excluded).
    Items in BRANCH sections are counted in document order, so alternative branches inflate the count."""
    def first(pred, items):
        for i, it in enumerate(items, 1):
            if pred(it):
                return {"index": i, "items_before": i - 1, "id": it["id"], "type": it["type"],
                        "sender": it["sender"]}
        return None

    def char_speaks(it):
        return it["type"] in ("message", "voice-memo") and not is_non_character(it["sender"], non_chars)

    eps = OrderedDict()
    for it in seq:
        eps.setdefault(episode_of(it), []).append(it)
    per_ep = OrderedDict()
    for ep, its in eps.items():
        per_ep[ep] = {"items": len(its),
                      "first_item_type": its[0]["type"], "last_item_type": its[-1]["type"],
                      "last_item_id": its[-1]["id"],
                      "first_character_message": first(char_speaks, its),
                      "first_learner_input": first(is_input, its),
                      "voice_memos": sum(i["type"] == "voice-memo" for i in its),
                      "meetings": sum(i["type"] == "meeting" for i in its),
                      "ai_chats": sum(i["type"] == "ai-chat" for i in its),
                      "images": sum(i["type"] in ("image", "context-image") for i in its),
                      "gifs": sum(i["type"] == "gif" for i in its),
                      "videos": sum(i["type"] == "video" for i in its)}
    return {
        "non_character_senders": list(non_chars),
        "counting": "1-based position in document order among visible items (author-notes excluded)",
        "first_character_message": first(char_speaks, seq),
        "first_learner_input": first(is_input, seq),
        "per_episode": per_ep,
    }


# ---------------------------------------------------------------- hygiene block

AT_RE = re.compile(r"(?<![\w.])@[A-Za-z][\w.-]*")
BRACKET_RE = re.compile(r"\[[^\]\n]{1,200}\](?!\()")
MARKER_RE = re.compile(r"\b(TODO|TBD|YADA)\b")
MEDIA_LINE_RE = re.compile(r"^\[(?:Image|GIF|Video|Audio|Link|File|Document)\b", re.I)
BADGE_TAIL_RE = re.compile(r"\s*(?:→|->)\s*\[.*\]\s*$")
# Manuscript layout v2 notation (not author notes): option outcome, score/badge/gate/voice/limit/est tags.
LAYOUT_TAG_RE = re.compile(
    r"\[(?:scores?|gate|voice|limit|est\.?|grants badge|unscored|scored)\b[^\]\n]*\]"
    r"|\[[A-Z][\w ]{0,40}:\s*-?\d+(?:\.\d+)?\]"
    r"|\[[A-Z][\w ]{0,40}\s+max\s+\d+\]", re.I)
OUTCOME_RE = re.compile(r"(?:→|->)\s*(?:BEST|REASONABLE|POOR)\b|\(correct\)")
# Deprecated scoring flag: "(correct)" on an option, or isCorrect/correct/shouldScore set true in platform data.
DEPRECATED_CORRECT_RE = re.compile(r"\(correct\)|\b(?:isCorrect|shouldScore|correct)\b[\"']?\s*[:=]\s*(?:true|yes)\b", re.I)
LABEL_LINE_RE = re.compile(r"^\**(?:Feedback|Instructor note|Grading|Feedback instructions|Scoring)\b[^:\n]*:\**\s*", re.I)


def strip_layout(t):
    t = LAYOUT_TAG_RE.sub("", t)
    t = OUTCOME_RE.sub("", t)
    return t.strip()


def visible_text_lines(it):
    """(label, text) chunks of learner-visible text for hygiene checks."""
    if it["type"] == "author-note":
        return []
    out = []
    if it["type"] in ("message", "voice-memo", "ai-chat") or it["type"].startswith("question-"):
        out.append(it["text"])
        out.extend(BADGE_TAIL_RE.sub("", o) for o in it["options"])
    else:
        in_instr = False
        for l in it["body_lines"]:
            t = l.strip()
            if not t:
                in_instr = False
                continue
            if re.match(r"^\**Instructor note\b", t, re.I):
                in_instr = True  # instructor notes are not learner-visible
            if in_instr or MEDIA_LINE_RE.match(t) or t.startswith("_data:"):
                continue
            out.append(LABEL_LINE_RE.sub("", t))
    return [c for c in (strip_layout(x) for x in out) if c]


def edit_distance(a, b, cap=3):
    if abs(len(a) - len(b)) > cap:
        return cap + 1
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def _close(a, b):
    """Near-duplicate test for two different name strings."""
    a, b = a.lower(), b.lower()
    if a == b:
        return False
    m = min(len(a), len(b))
    if m < 5:
        return False
    d = edit_distance(a, b)
    return d <= (2 if m >= 6 else 1)


NAME_TOKEN_RE = re.compile(r"(?<![\w'’])([A-ZÀ-Ý][a-zà-ÿ'’-]{3,})")
SENT_START_RE = re.compile(r"(?:^|[.!?…]\s+|[\"“‘(]\s*)$")


UNSUPPORTED_QUESTION_TYPES = ("question-allocated-balance",)


def hygiene_block(items, cast, non_chars):
    notes, seen_notes = [], set()
    for it in items:
        for chunk in visible_text_lines(it):
            for rx, kind in ((AT_RE, "@mention"), (BRACKET_RE, "[bracketed note]"), (MARKER_RE, "marker")):
                for m in rx.finditer(chunk):
                    if kind == "[bracketed note]" and re.match(r"\[(?:Emoji|Image|GIF)\b", m.group(0), re.I):
                        continue  # platform renderings of emoji/media, not notes
                    key = (it["id"], kind, m.group(0))
                    if key in seen_notes:
                        continue
                    seen_notes.add(key)
                    notes.append({"id": it["id"], "type": it["type"], "kind": kind, "matched": m.group(0)})
    deprecated = []
    for it in items:
        if it["type"] == "author-note":
            continue
        raw = [it.get("text") or ""] + list(it.get("options") or []) + list(it.get("body_lines") or [])
        hit = next((m.group(0) for r in raw for m in [DEPRECATED_CORRECT_RE.search(r)] if m), None)
        if hit:
            deprecated.append({"id": it["id"], "type": it["type"], "matched": hit})
    unsupported = [{"id": it["id"], "type": it["type"]} for it in items if it["type"] in UNSUPPORTED_QUESTION_TYPES]
    senders = OrderedDict()
    for it in items:
        if it["type"] != "author-note" and not is_non_character(it["sender"], non_chars):
            senders.setdefault(base_name(it["sender"]), []).append(it["id"])
    cast_names = [base_name(c) for c in cast if not is_non_character(c, non_chars)]
    known = list(OrderedDict.fromkeys(cast_names + list(senders)))
    dup = []
    names = list(senders)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if _close(a, b):
                dup.append({"kind": "sender vs sender", "a": a, "b": b,
                            "ids": senders[a][:3] + senders[b][:3]})
    if cast_names:
        for sname, ids in senders.items():
            if sname in cast_names:
                continue
            for c in cast_names:
                if _close(sname, c):
                    dup.append({"kind": "sender vs cast", "a": sname, "b": c, "ids": ids[:3]})
    tokens = {}
    for n in known:
        for tkn in n.split():
            if len(tkn) >= 5:
                tokens.setdefault(tkn.lower(), tkn)
    seen = set()
    for it in items:
        for chunk in visible_text_lines(it):
            for m in NAME_TOKEN_RE.finditer(chunk):
                tkn = re.sub(r"['’]s?$", "", m.group(1))
                if SENT_START_RE.search(chunk[:m.start()]) or tkn.lower() in tokens:
                    continue
                for low, orig in tokens.items():
                    if _close(tkn, low) and (it["id"], tkn) not in seen:
                        seen.add((it["id"], tkn))
                        dup.append({"kind": "mentioned name vs cast", "a": tkn, "b": orig, "ids": [it["id"]]})
    return {
        "author_note_markers": notes,
        "author_note_marker_count": len(notes),
        "unsupported_question_types": unsupported,
        "unsupported_question_type_count": len(unsupported),
        "deprecated_correct_flags": deprecated,
        "deprecated_correct_flag_count": len(deprecated),
        "near_duplicate_names": dup,
        "near_duplicate_name_count": len(dup),
        "cast_names_used": known,
        "note": "Candidates for a human check, not verdicts: confirm each hit is a real leak or misspelling.",
    }


# ---------------------------------------------------------------- timeline block

NUM_WORDS = ("one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|"
             "sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|a|an|a couple of|several")
CLOCK_RE = re.compile(r"(?<![\d:.])([01]?\d|2[0-3]):([0-5]\d)(?![\d:])")
DURATION_RE = re.compile(r"\b(?:\d+|(?:%s))[\s-]+(?:years?|months?|weeks?|days?)\b" % NUM_WORDS, re.I)
WEEKDAY_RE = re.compile(r"\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)s?\b")
RELDAY_RE = re.compile(r"\b(?:yesterday|tomorrow|tonight|last (?:night|week|month|year)|next (?:week|month|year))\b", re.I)
TIME_KINDS = ((CLOCK_RE, "clock time"), (DURATION_RE, "duration"), (WEEKDAY_RE, "weekday"), (RELDAY_RE, "relative day"))


REF_BEFORE_RE = re.compile(r"(?:\b(?:before|until|till|by|after|from|since|around|at the|for the|"
                           r"(?:call|meeting|deadline|appointment|session|sync|standup|slot|due)\s+(?:at|is at|by)|"
                           r"(?:call|meeting|deadline|appointment)s?\s+(?:is|are)?)\s+(?:the\s+)?)$", re.I)
REF_AFTER_RE = re.compile(r"^\s*(?:am|pm)?\s*(?:call|meeting|deadline|appointment|slot|sync|standup|session|cut-?off)\b", re.I)


PRESENT_LEAD_RE = re.compile(r"(?:\bit(?:'s|\s+is)|\bthe\s+time\s+is|\bnow\s+(?:is\s+)?|\btime:)\s*$", re.I)
SPOKEN_TYPES = ("message", "voice-memo", "ai-chat")


def is_present_stamp(chunk, m, typ="context"):
    """True only if the clock time at match m states the current moment: 'It is 21:47', "It's 08:44", or a
    time that opens a context/setting item or a scene header ('21:47 on Wednesday'). Deadlines and references
    (preceded by before/until/by/at the/for the/after/from/call at/meeting at, or followed by
    call/meeting/deadline) and times inside characters' messages or answer options are not present stamps."""
    before = chunk[max(0, m.start() - 30):m.start()]
    if REF_BEFORE_RE.search(before) or REF_AFTER_RE.match(chunk[m.end():m.end() + 20]):
        return False
    if PRESENT_LEAD_RE.search(before):
        return True
    opens = not chunk[:m.start()].strip()
    return opens and not (typ in SPOKEN_TYPES or typ.startswith("question-"))


def timeline_block(events, flashback_ids=None):
    """Learner-visible time expressions per item and scene header (all listed as claims), plus present-time
    stamps that go backwards inside an episode along one path (a hit). Only a clock time that states the
    current moment counts as a present-time stamp (see is_present_stamp); deadlines and references are listed
    as 'other time references'. A stamp is forward if later than the previous one, or at most 12 hours behind
    it numerically-wrapped (22:00 then 08:30 is the next morning); a smaller drop (08:44 then 08:30) is
    flagged. Sibling BRANCH sections are alternatives: each starts from the state before the group, and after
    the group the state is the one from before it. Items in flashback_ids are reported but not ordered."""
    flash = set(flashback_ids or [])
    claims, backwards = [], []
    last = {}
    in_group, group_start = False, None

    def visit(iid, typ, ep, chunks):
        for chunk in chunks:
            found = []
            for rx, kind in TIME_KINDS:
                for m in rx.finditer(chunk):
                    found.append((m.start(), kind, m))
            for _, kind, m in sorted(found, key=lambda f: f[0]):
                text = m.group(0)
                present = kind == "clock time" and is_present_stamp(chunk, m, typ)
                claims.append({"id": iid, "episode": ep, "type": typ, "kind": kind, "matched": text,
                               "present_stamp": present,
                               "context": chunk[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")})
                if not present or iid in flash:
                    continue
                h, mi = text.split(":")
                mins = int(h) * 60 + int(mi)
                prev = last.get(ep)
                if prev is not None and (mins - prev[0]) % 1440 > 720:
                    backwards.append({"episode": ep, "from": prev[1], "from_id": prev[2], "to": text, "id": iid})
                last[ep] = (mins, text, iid)

    for ev in events:
        k = ev[0]
        if k in ("scene", "join"):
            if in_group:
                last, in_group = group_start, False
            if k == "scene":
                m = EP_RE.match(ev[1] or "")
                visit(ev[1], "scene-header", m.group(1) if m else "?", [ev[2] or ""])
        elif k == "branch":
            if not in_group:
                in_group, group_start = True, dict(last)
            last = dict(group_start)
        elif k == "item":
            it = ev[1]
            m = EP_RE.match(it["id"])
            visit(it["id"], it["type"], m.group(1) if m else "?", visible_text_lines(it))
    return {
        "claims": claims,
        "claim_count": len(claims),
        "present_stamp_count": sum(c["present_stamp"] for c in claims),
        "backwards_clock_times": backwards,
        "backwards_clock_count": len(backwards),
        "flashback_ids": sorted(flash),
        "note": ("Reported data for the reviewer's timeline: build it from these learner-visible claims and flag "
                 "contradictions, impossible sequences and claims whose anchor the learner never sees. Only clock "
                 "times that state the present moment are ordered; deadlines and references (before/until/by/at the/"
                 "call at, or followed by call/meeting/deadline) are listed as other time references. Sibling BRANCH "
                 "sections are alternatives, not a sequence. A backwards present-time stamp is a hygiene hit unless "
                 "the item is a flashback (--flashback-ids); the reviewer confirms."),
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
    a("\n_Cadence, short-bubble and tell figures are reported data and craft signals, not pass/fail verdicts._")
    hk = r["hook"]
    a("\n## 10. Hook (opening)\n")
    a("_%s. Non-character senders: %s._\n" % (hk["counting"], ", ".join(hk["non_character_senders"]) or "none"))
    for label, key in (("First character message", "first_character_message"), ("First learner input", "first_learner_input")):
        v = hk[key]
        a("- %s: %s" % (label, "none found" if not v else "item #%d (%s, %s, sender %s), %d items before" % (v["index"], v["id"], v["type"], v["sender"] or "none", v["items_before"])))
    a("\n| Episode | Items | First type | Last type | First character msg # | First input # | Voice memos | Meetings | AI chats | Images | Gifs | Videos |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    for ep, v in hk["per_episode"].items():
        fc, fi = v["first_character_message"], v["first_learner_input"]
        a("| %s | %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d |" % (ep, v["items"], v["first_item_type"], v["last_item_type"], fc["index"] if fc else "-", fi["index"] if fi else "-", v["voice_memos"], v["meetings"], v["ai_chats"], v["images"], v["gifs"], v["videos"]))
    hy = r["hygiene"]
    a("\n## 11. Hygiene\n")
    a("_%s_\n" % hy["note"])
    a("Author-note markers in learner-visible text: %d" % hy["author_note_marker_count"])
    for n in hy["author_note_markers"]:
        a("- %s (%s): %s `%s`" % (n["id"], n["type"], n["kind"], n["matched"].replace("`", "'")))
    a("\nUnsupported question type (blocker): %d" % hy["unsupported_question_type_count"])
    for n in hy["unsupported_question_types"]:
        a("- HIT %s: unsupported question type `%s`" % (n["id"], n["type"]))
    a("\nDeprecated correct flag (blocker; scoring is by characteristic values only): %d" % hy["deprecated_correct_flag_count"])
    for n in hy["deprecated_correct_flags"]:
        a("- HIT %s (%s): deprecated correct flag `%s`" % (n["id"], n["type"], n["matched"]))
    a("\nNear-duplicate names: %d" % hy["near_duplicate_name_count"])
    for n in hy["near_duplicate_names"]:
        a("- %s: `%s` vs `%s` (%s)" % (n["kind"], n["a"], n["b"], ", ".join(n["ids"])))
    tl = r["timeline"]
    a("\n## 12. Timeline claims (learner-visible)\n")
    a("_%s_\n" % tl["note"])
    a("Time claims: %d (present-time stamps: %d). Present-time stamps going backwards (hits): %d" % (
        tl["claim_count"], tl["present_stamp_count"], tl["backwards_clock_count"]))
    for b in tl["backwards_clock_times"]:
        a("- HIT %s: %s (%s) then %s (%s)" % (b["episode"], b["from"], b["from_id"], b["to"], b["id"]))
    a("\nOther time references (for review): all table rows with Present stamp = no.")
    if tl["claims"]:
        a("\n| Episode | Item | Type | Kind | Claim | Present stamp | Context |\n|---|---|---|---|---|---|---|")
        for c in tl["claims"]:
            a("| %s | %s | %s | %s | %s | %s | %s |" % (c["episode"], c["id"], c["type"], c["kind"], c["matched"],
                                                    "yes" if c["present_stamp"] else "no", c["context"].replace("|", "/")))
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic dialogue lint for LiveCase manuscripts (layout v2 and platform export).")
    ap.add_argument("--input", required=True)
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--tells")
    ap.add_argument("--signatures")
    ap.add_argument("--minutes", type=float)
    ap.add_argument("--non-character-senders", default=",".join(DEFAULT_NON_CHARACTERS),
                    help="comma-separated sender names treated as non-characters (bot, narrator); empty sender always is")
    ap.add_argument("--variant-suffixes", default="ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                    help="uppercase id suffix letters that mark a learner-specific variant (default A-Z)")
    ap.add_argument("--flashback-ids", default="",
                    help="comma-separated item ids that are flashbacks; their clock times are not checked for going backwards")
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
    res = analyse(events, cfg, sigs, args.minutes, args.variant_suffixes,
                  non_characters=[x.strip() for x in args.non_character_senders.split(",") if x.strip()],
                  flashback_ids=[x.strip() for x in args.flashback_ids.split(",") if x.strip()])
    with open(args.out_json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2, ensure_ascii=False)
    with open(args.out_md, "w", encoding="utf-8") as f:
        f.write(render_md(res, args.input, args.minutes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
