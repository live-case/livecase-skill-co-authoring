#!/usr/bin/env python3
"""Deterministic facts for a LiveCase platform JSON export.

Python 3 standard library only. No network, no model calls. It reports FACTS and
CANDIDATES for a human reviewer to confirm. It never gives a verdict, a grade or a score.

Usage:
  python3 -I case_export_check.py --input case.json [--out-md facts.md] [--out-json facts.json]

Exit code 0 on success, 2 if the input cannot be read or is not a JSON object.
Every field of the export may be missing; nothing here assumes it is present.
"""
import argparse
import json
import re
import sys
from collections import Counter, OrderedDict

TITLE_RE = re.compile(r"^\S.*\S\s\|\s\S.*$")
TITLES = ("Dr", "Mr", "Ms", "Mrs", "Prof", "Mx")
TITLED_RE = re.compile(r"\b(?:Dr|Mr|Ms|Mrs|Prof|Mx)\.?\s+([A-Z][a-z]+)")
BRACKET_RE = re.compile(r"\[([^\[\]\n]{1,120})\](?!\()")
MENTION_RE = re.compile(r"(?<![\w.])@[A-Za-z][\w]*")
TODO_RE = re.compile(r"\b(TODO|TBD|YADA)\b")
COUNT_CLAIM_RE = re.compile(r"\b(\d+)\s+(?:saved\s+)?(chats|items)\b", re.I)
SECTION_PREFIX_RE = re.compile(r"^\s*(?:EP|Episode|E|Part)\s*\d+\b|^\s*\d+\s*[.)]", re.I)
SENDER_REQUIRED = ("message", "browser", "voice-memo", "ai-chat")
NON_SPEECH_TYPES = ("context", "author-note", "alert", "context-image")
TOP_LEVEL_TEXT_FIELDS = ("title", "description", "avatar", "teacherNotes", "hero", "learn")


# ---------------------------------------------------------------- helpers

def as_list(x):
    return x if isinstance(x, list) else []


def as_dict(x):
    return x if isinstance(x, dict) else {}


def text(x):
    return x if isinstance(x, str) else ""


def empty(x):
    if x is None:
        return True
    if isinstance(x, str):
        return not x.strip()
    if isinstance(x, (list, dict)):
        return len(x) == 0
    return False


def is_input(chat):
    t = text(chat.get("type"))
    return t.startswith("question") or t == "ai-chat"


def clip(s, n=60):
    s = re.sub(r"\s+", " ", text(s)).strip()
    return s if len(s) <= n else s[:n]


def first_name(display):
    for tok in text(display).split():
        tok = tok.strip(".,")
        if tok and tok not in TITLES:
            return tok
    return ""


def ordered_chats(data):
    chats = [c for c in as_list(data.get("chats")) if isinstance(c, dict)]
    indexed = list(enumerate(chats))

    def key(pair):
        i, c = pair
        o = c.get("order")
        return (0, o, i) if isinstance(o, (int, float)) and not isinstance(o, bool) else (1, 0, i)

    return [c for _, c in sorted(indexed, key=key)]


def item_label(chat):
    d = as_dict(chat.get("data"))
    t = text(chat.get("type"))
    if t.startswith("question"):
        body = d.get("question") or chat.get("message")
    elif t == "ai-chat":
        body = d.get("interactionName") or d.get("userPrompt") or chat.get("message")
    elif t == "video":
        body = d.get("title") or chat.get("message")
    elif t == "file":
        body = d.get("name") or chat.get("message")
    elif t == "browser":
        body = d.get("title") or d.get("content") or chat.get("message")
    else:
        body = chat.get("message") or d.get("title") or d.get("alt")
    return clip(body)


def visible_texts(chat):
    """(field, text) pairs a learner can read."""
    d = as_dict(chat.get("data"))
    out = [("message", chat.get("message"))]
    for key in ("question", "userPrompt", "title", "content", "alt", "caption", "screenReaderSummary"):
        out.append((key, d.get(key)))
    for i, a in enumerate(as_list(d.get("answers"))):
        a = as_dict(a)
        out.append((f"answers[{i}].text", a.get("text")))
        out.append((f"answers[{i}].feedback", a.get("feedback")))
    return [(f, text(v)) for f, v in out if isinstance(v, str) and v.strip()]


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]")


def runs(items, same):
    """Maximal runs of consecutive items for which same(prev, cur) holds. items is a list."""
    out, cur = [], []
    for it in items:
        if cur and same(cur[-1], it):
            cur.append(it)
        else:
            if cur:
                out.append(cur)
            cur = [it]
    if cur:
        out.append(cur)
    return out


# ---------------------------------------------------------------- analysis

def analyse(data):
    data = as_dict(data)
    chats = ordered_chats(data)
    chars = [c for c in as_list(data.get("characters")) if isinstance(c, dict)]
    char_by_id = {text(c.get("_id")): c for c in chars if c.get("_id")}

    def sender_name(chat):
        fid = text(chat.get("fromId"))
        if not fid:
            return ""
        c = char_by_id.get(fid)
        return text(c.get("displayName")) or fid if c else f"(unknown id {fid})"

    facts = OrderedDict()

    # title and cover
    title = text(data.get("title"))
    facts["title"] = {
        "title": title,
        "matches_story_pipe_topic": bool(TITLE_RE.match(title)),
        "cover_present": not empty(data.get("avatar")),
        "type": data.get("type"),
        "expected_duration_minutes": as_dict(data.get("metadata")).get("expectedDurationInMinutes"),
    }

    # counts and item table
    facts["chat_count"] = len(chats)
    facts["counts_by_type"] = dict(sorted(Counter(text(c.get("type")) or "(none)" for c in chats).items()))
    facts["items"] = [
        {"position": i + 1, "order": c.get("order"), "id": c.get("_id"), "type": c.get("type"),
         "sender": sender_name(c), "badge_gated": not empty(c.get("badgeId")), "text": item_label(c)}
        for i, c in enumerate(chats)
    ]

    # order
    orders = [c.get("order") for c in chats]
    ints = [o for o in orders if isinstance(o, int) and not isinstance(o, bool)]
    dup = sorted(o for o, n in Counter(ints).items() if n > 1)
    gaps = []
    if ints:
        present = set(ints)
        gaps = [o for o in range(min(ints), max(ints) + 1) if o not in present]
    facts["order"] = {
        "first": min(ints) if ints else None,
        "last": max(ints) if ints else None,
        "gaps": gaps,
        "duplicates": dup,
        "non_integer_or_missing": sum(1 for o in orders if not (isinstance(o, int) and not isinstance(o, bool))),
    }

    # senders
    no_sender, unknown_sender = Counter(), Counter()
    no_sender_orders, unknown_sender_orders = {}, {}
    for c in chats:
        t = text(c.get("type")) or "(none)"
        fid = text(c.get("fromId"))
        if not fid:
            no_sender[t] += 1
            no_sender_orders.setdefault(t, []).append(c.get("order"))
        elif fid not in char_by_id:
            unknown_sender[t] += 1
            unknown_sender_orders.setdefault(t, []).append(c.get("order"))
    required_missing = [
        {"order": c.get("order"), "type": c.get("type"), "reason": "no fromId" if not text(c.get("fromId")) else "fromId not in characters"}
        for c in chats
        if (text(c.get("type")) in SENDER_REQUIRED or text(c.get("type")).startswith("question"))
        and (not text(c.get("fromId")) or text(c.get("fromId")) not in char_by_id)
    ]
    facts["senders"] = {
        "no_fromId_by_type": dict(no_sender),
        "no_fromId_orders_by_type": no_sender_orders,
        "fromId_not_in_characters_by_type": dict(unknown_sender),
        "fromId_not_in_characters_orders_by_type": unknown_sender_orders,
        "sender_expected_types_missing_or_unknown": required_missing,
    }

    # hook
    def first_where(pred):
        for i, c in enumerate(chats):
            if pred(c):
                return {"position": i + 1, "items_before": i, "order": c.get("order"), "id": c.get("_id"),
                        "type": c.get("type"), "sender": sender_name(c)}
        return None

    facts["hook"] = {
        "first_character_item": first_where(
            lambda c: text(c.get("fromId")) in char_by_id and text(c.get("type")) not in NON_SPEECH_TYPES),
        "first_learner_input_any": first_where(is_input),
        "first_ai_chat": first_where(lambda c: c.get("type") == "ai-chat"),
        "first_question": first_where(lambda c: text(c.get("type")).startswith("question")),
    }

    # media
    mc = Counter(text(c.get("type")) for c in chats)
    image_types = ("image", "context-image")
    facts["media"] = {
        "image": sum(mc[t] for t in image_types),
        "gif": mc["gif"],
        "video": mc["video"],
        "file": mc["file"],
        "voice_memo": mc["voice-memo"],
        "meeting": mc["meeting"],
        "images_without_alt_orders": [c.get("order") for c in chats
                                      if c.get("type") in image_types and empty(as_dict(c.get("data")).get("alt"))],
        "videos_without_transcript_orders": [c.get("order") for c in chats
                                             if c.get("type") == "video" and empty(as_dict(c.get("data")).get("transcript"))],
    }

    # runs (batch of same fromId; a badge-gated alternative can inflate a run, the reviewer confirms)
    def run_info(r, who=False):
        info = {"length": len(r), "start_order": r[0].get("order"), "end_order": r[-1].get("order")}
        if who:
            info["sender"] = sender_name(r[0])
        return info

    passive = [r for r in runs(chats, lambda a, b: not is_input(a) and not is_input(b)) if not is_input(r[0])]
    same = [r for r in runs(chats, lambda a, b: bool(text(a.get("fromId"))) and a.get("fromId") == b.get("fromId"))
            if text(r[0].get("fromId"))]
    longest_passive = max(passive, key=len) if passive else None
    longest_same = max(same, key=len) if same else None
    facts["runs"] = {
        "longest_non_input_run": run_info(longest_passive) if longest_passive else None,
        "non_input_runs_over_8": [run_info(r) for r in passive if len(r) > 8][:20],
        "longest_same_sender_run": run_info(longest_same, True) if longest_same else None,
        "same_sender_runs_over_3": [run_info(r, True) for r in same if len(r) > 3][:20],
        "note": "Badge-gated alternatives sit next to each other in the export and can inflate a run. Confirm by reading.",
    }

    # characters
    sent = Counter(text(c.get("fromId")) for c in chats if c.get("fromId"))
    cast = []
    for c in chars:
        cid = text(c.get("_id"))
        cast.append({
            "id": cid,
            "name": text(c.get("displayName")),
            "avatar_present": not empty(c.get("avatar")),
            "voice_present": not empty(as_dict(c.get("aiVoice")).get("voiceId")),
            "general_knowledge_empty": empty(c.get("generalKnowledge")),
            "chats_sent": sent.get(cid, 0),
        })
    facts["characters"] = {
        "count": len(cast),
        "cast": cast,
        "send_nothing": [c["name"] for c in cast if c["chats_sent"] == 0],
        "without_avatar": [c["name"] for c in cast if not c["avatar_present"]],
        "without_voice": [c["name"] for c in cast if not c["voice_present"]],
    }

    # ai chats
    ai = []
    for c in chats:
        if c.get("type") != "ai-chat":
            continue
        d = as_dict(c.get("data"))
        gc = [g for g in as_list(d.get("gradingCriteria")) if isinstance(g, dict)]
        ai.append({
            "order": c.get("order"), "id": c.get("_id"),
            "interaction_name": text(d.get("interactionName")),
            "sender": sender_name(c),
            "knowledge_base_chars": len(text(d.get("knowledgeBase"))),
            "user_prompt_chars": len(text(d.get("userPrompt"))),
            "grading_criteria_count": len(gc),
            "has_grading_criteria": bool(gc),
            "has_feedback_instructions": not empty(d.get("feedbackInstructions")),
            "voice_enabled": bool(d.get("voiceEnabled")),
        })
    facts["ai_chats"] = ai

    # characteristics and badges
    chr_list = [c for c in as_list(data.get("characteristics")) if isinstance(c, dict)]
    chr_refs = Counter()
    scale_candidates = []
    deprecated = []
    badge_given, badge_used = {}, {}
    n_answers = 0
    for c in chats:
        d = as_dict(c.get("data"))
        for g in as_list(d.get("gradingCriteria")):
            cid = text(as_dict(g).get("characteristicId"))
            if cid:
                chr_refs[cid] += 1
        if not empty(c.get("badgeId")):
            badge_used.setdefault(text(c.get("badgeId")), []).append(c.get("order"))
        for a in as_list(d.get("answers")):
            a = as_dict(a)
            n_answers += 1
            if not empty(a.get("givesBadgeId")):
                badge_given.setdefault(text(a.get("givesBadgeId")), []).append(c.get("order"))
            for cv in as_list(a.get("characteristics")):
                cv = as_dict(cv)
                cid = text(cv.get("characteristicId"))
                if cid:
                    chr_refs[cid] += 1
                scale = as_dict(next((x for x in chr_list if x.get("_id") == cid), {}).get("data")).get("averageOutOf")
                val = cv.get("value")
                if isinstance(val, (int, float)) and isinstance(scale, (int, float)) and val > scale:
                    scale_candidates.append({"order": c.get("order"), "value": val, "averageOutOf": scale})
            if a.get("isCorrect") is True or a.get("shouldScore") is True or a.get("correct") is True:
                deprecated.append(c.get("order"))
    facts["characteristics"] = {
        "count": len(chr_list),
        "items": [{"id": text(c.get("_id")), "name": text(c.get("name")), "name_words": len(text(c.get("name")).split()),
                   "type": c.get("type"), "averageOutOf": as_dict(c.get("data")).get("averageOutOf"),
                   "references": chr_refs.get(text(c.get("_id")), 0)} for c in chr_list],
        "unreferenced": [text(c.get("name")) for c in chr_list if chr_refs.get(text(c.get("_id")), 0) == 0],
        "grading_references_unknown_characteristic": sorted(
            k for k in chr_refs if k not in {text(c.get("_id")) for c in chr_list}),
        "answer_values_above_scale": scale_candidates,
        "deprecated_correct_flag_orders": sorted(set(deprecated), key=lambda x: (x is None, x)),
    }
    badges = [b for b in as_list(data.get("badges")) if isinstance(b, dict)]
    facts["badges"] = {
        "count": len(badges),
        "items": [{"id": text(b.get("_id")), "name": text(b.get("name")),
                   "given_at_orders": badge_given.get(text(b.get("_id")), []),
                   "gates_orders": badge_used.get(text(b.get("_id")), [])} for b in badges],
        "unused": [text(b.get("name")) for b in badges
                   if text(b.get("_id")) not in badge_given and text(b.get("_id")) not in badge_used],
        "given_never_used": [text(b.get("name")) for b in badges
                             if text(b.get("_id")) in badge_given and text(b.get("_id")) not in badge_used],
        "used_never_given": [text(b.get("name")) for b in badges
                             if text(b.get("_id")) in badge_used and text(b.get("_id")) not in badge_given],
    }
    facts["questions"] = {
        "count": sum(1 for c in chats if text(c.get("type")).startswith("question")),
        "answer_count": n_answers,
        "multiple_choice_with_one_answer_orders": [
            c.get("order") for c in chats
            if c.get("type") == "question-multiple-choice" and len(as_list(as_dict(c.get("data")).get("answers"))) < 2],
    }

    # sections
    secs = as_list(data.get("sections"))
    sec_titles = [text(s.get("title")) if isinstance(s, dict) else "" for s in secs]
    facts["sections"] = {
        "count": len(secs),
        "titles": sec_titles,
        "titles_with_number_or_episode_prefix": [t for t in sec_titles if SECTION_PREFIX_RE.match(t)],
    }

    # empty fields
    meta = as_dict(data.get("metadata"))
    guide = as_dict(data.get("authoringGuide"))
    extra = [x for x in as_list(meta.get("teachingNotesAdditionalSections")) if isinstance(x, dict)]
    facts["empty_fields"] = {
        "top_level": [k for k in TOP_LEVEL_TEXT_FIELDS if empty(data.get(k))],
        "metadata": sorted(k for k, v in meta.items() if empty(v)),
        "authoringGuide": sorted(k for k, v in guide.items() if empty(v)),
        "teachingNotesAdditionalSections_count": len(extra),
        "teachingNotesAdditionalSections_empty_content": [text(x.get("title")) for x in extra if empty(x.get("content"))],
    }

    # hygiene candidates in learner-visible text
    brackets, mentions, todos, fences_visible, alt_missing = [], [], [], [], facts["media"]["images_without_alt_orders"]
    words = 0
    for c in chats:
        for field, s in visible_texts(c):
            words += len(s.split())
            where = {"order": c.get("order"), "field": field}
            for m in BRACKET_RE.finditer(s):
                brackets.append({**where, "text": clip(m.group(0), 80)})
            for m in MENTION_RE.finditer(s):
                mentions.append({**where, "text": m.group(0)})
            for m in TODO_RE.finditer(s):
                todos.append({**where, "text": m.group(1)})
            if "```" in s:
                fences_visible.append(where)
    unbalanced = []
    for c in chats:
        for path, s in walk_strings(c):
            if s.count("```") % 2 == 1:
                unbalanced.append({"order": c.get("order"), "field": path})
    for key, val in data.items():
        if key == "chats":
            continue
        for path, s in walk_strings(val, key):
            if s.count("```") % 2 == 1:
                unbalanced.append({"order": None, "field": path})
    facts["hygiene_candidates"] = {
        "bracket_notes": brackets,
        "at_mentions": mentions,
        "todo_markers": todos,
        "code_fence_in_learner_text": fences_visible,
        "unbalanced_code_fences_any_field": unbalanced,
        "images_without_alt_orders": alt_missing,
        "visible_word_count": words,
        "reading_time_minutes_at_200wpm_estimate": round(words / 200.0, 1),
    }

    # notes consistency candidates
    notes = OrderedDict()
    if not empty(data.get("teacherNotes")):
        notes["teacherNotes"] = text(data.get("teacherNotes"))
    for k in ("description", "hero", "learn"):
        if not empty(data.get(k)) and isinstance(data.get(k), str):
            notes[k] = data[k]
    for k, v in guide.items():
        if isinstance(v, str) and v.strip():
            notes[f"authoringGuide.{k}"] = v
    for k, v in meta.items():
        if isinstance(v, str) and v.strip() and k not in ("simulationLanguage",):
            notes[f"metadata.{k}"] = v
    for i, x in enumerate(extra):
        if not empty(x.get("content")):
            notes[f"teachingNotesAdditionalSections[{i}] ({clip(x.get('title'), 40)})"] = text(x.get("content"))
    firsts = OrderedDict()
    for c in cast:
        fn = first_name(c["name"])
        if fn:
            firsts[c["name"]] = fn
    cast_tokens = {t.strip(".,") for c in cast for t in c["name"].split()}
    per_field = OrderedDict()
    claims = []
    titled_unknown = []
    for label, s in notes.items():
        counts = {fn: len(re.findall(r"\b" + re.escape(fn) + r"\b", s)) for fn in dict.fromkeys(firsts.values())}
        per_field[label] = {"chars": len(s), "cast_first_name_counts": counts}
        for m in COUNT_CLAIM_RE.finditer(s):
            claims.append({"field": label, "claim": m.group(0), "number": int(m.group(1)), "noun": m.group(2).lower(),
                           "matches_chat_count": int(m.group(1)) == len(chats)})
        for m in TITLED_RE.finditer(s):
            if m.group(1) not in cast_tokens:
                titled_unknown.append({"field": label, "text": m.group(0)})
    all_text = " ".join(notes.values())
    facts["notes_consistency_candidates"] = {
        "fields_checked": list(notes.keys()),
        "per_field": per_field,
        "cast_not_named_in_any_notes_field": [name for name, fn in firsts.items()
                                              if not re.search(r"\b" + re.escape(fn) + r"\b", all_text)],
        "titled_names_not_in_cast": titled_unknown,
        "chat_count_claims": claims,
        "note": "Candidates only. A stale notes field shows up as a different cast, count or scoring model than the case as built.",
    }
    return facts


# ---------------------------------------------------------------- rendering

def md_escape(s):
    return text(str(s)).replace("|", "\\|").replace("\n", " ")


def render_md(f):
    L = []
    t = f["title"]
    L.append("# Case export facts")
    L.append("")
    L.append("Facts and candidates only. The reviewer confirms each against the text; nothing here is a verdict.")
    L.append("")
    L.append("## Title and basics")
    L.append(f"- Title: {t['title']!r}; matches `<Story> | <Topic>`: {t['matches_story_pipe_topic']}")
    L.append(f"- Cover present: {t['cover_present']}; type: {t['type']}; stated duration (min): {t['expected_duration_minutes']}")
    L.append(f"- Chats: {f['chat_count']}; by type: {f['counts_by_type']}")
    o = f["order"]
    L.append(f"- Order: first {o['first']}, last {o['last']}; gaps {o['gaps']}; duplicates {o['duplicates']}; non-integer or missing {o['non_integer_or_missing']}")
    s = f["sections"]
    L.append(f"- Sections: {s['count']}; with number or episode prefix: {s['titles_with_number_or_episode_prefix']}")
    L.append("")
    L.append("## Hook")
    for k, v in f["hook"].items():
        L.append(f"- {k}: {v if v else 'none'}")
    L.append("")
    L.append("## Pacing runs")
    r = f["runs"]
    L.append(f"- Longest non-input run: {r['longest_non_input_run']}")
    L.append(f"- Non-input runs over 8: {r['non_input_runs_over_8']}")
    L.append(f"- Longest same-sender run: {r['longest_same_sender_run']}")
    L.append(f"- Same-sender runs over 3: {r['same_sender_runs_over_3']}")
    L.append(f"- Note: {r['note']}")
    L.append("")
    L.append("## Senders")
    sn = f["senders"]
    L.append(f"- No fromId by type: {sn['no_fromId_by_type']}")
    L.append(f"- fromId not in characters by type: {sn['fromId_not_in_characters_by_type']}")
    L.append(f"- Types that expect a sender but lack a valid one: {sn['sender_expected_types_missing_or_unknown']}")
    L.append("")
    L.append("## Media")
    L.append(f"- {f['media']}")
    L.append("")
    L.append("## Characters")
    c = f["characters"]
    L.append("| Name | Avatar | Voice | generalKnowledge empty | Chats sent |")
    L.append("| --- | --- | --- | --- | --- |")
    for x in c["cast"]:
        L.append(f"| {md_escape(x['name'])} | {x['avatar_present']} | {x['voice_present']} | {x['general_knowledge_empty']} | {x['chats_sent']} |")
    L.append(f"- Send nothing: {c['send_nothing']}")
    L.append("")
    L.append("## AI chats")
    L.append("| Order | Interaction | Sender | KB chars | Grading criteria | Feedback instructions | Voice |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for x in f["ai_chats"]:
        L.append(f"| {x['order']} | {md_escape(x['interaction_name'])} | {md_escape(x['sender'])} | {x['knowledge_base_chars']} | "
                 f"{x['grading_criteria_count']} | {x['has_feedback_instructions']} | {x['voice_enabled']} |")
    L.append("")
    L.append("## Characteristics, badges, questions")
    ch = f["characteristics"]
    L.append(f"- Characteristics: {ch['count']}")
    for x in ch["items"]:
        L.append(f"  - {md_escape(x['name'])} ({x['name_words']} words), type {x['type']}, out of {x['averageOutOf']}, referenced {x['references']} times")
    L.append(f"- Unreferenced: {ch['unreferenced']}; answer values above scale: {ch['answer_values_above_scale']}; deprecated correct flag at orders: {ch['deprecated_correct_flag_orders']}")
    b = f["badges"]
    L.append(f"- Badges: {b['count']}; unused: {b['unused']}; given never used: {b['given_never_used']}; used never given: {b['used_never_given']}")
    for x in b["items"]:
        L.append(f"  - {md_escape(x['name'])}: given at {x['given_at_orders']}, gates {x['gates_orders']}")
    q = f["questions"]
    L.append(f"- Questions: {q['count']}; answers: {q['answer_count']}; multiple choice with fewer than 2 answers: {q['multiple_choice_with_one_answer_orders']}")
    L.append("")
    L.append("## Empty fields")
    L.append(f"- {f['empty_fields']}")
    L.append("")
    L.append("## Hygiene candidates (confirm each)")
    h = f["hygiene_candidates"]
    for k in ("bracket_notes", "at_mentions", "todo_markers", "code_fence_in_learner_text",
              "unbalanced_code_fences_any_field", "images_without_alt_orders"):
        L.append(f"- {k}: {h[k]}")
    L.append(f"- Visible words: {h['visible_word_count']}; reading time estimate at 200 wpm: {h['reading_time_minutes_at_200wpm_estimate']} min (estimate, excludes decisions and AI chats)")
    L.append("")
    L.append("## Notes consistency candidates")
    n = f["notes_consistency_candidates"]
    L.append(f"- Fields checked: {n['fields_checked']}")
    L.append(f"- Cast not named in any notes field: {n['cast_not_named_in_any_notes_field']}")
    L.append(f"- Titled names not in cast: {n['titled_names_not_in_cast']}")
    L.append(f"- Chat-count claims (real count {f['chat_count']}): {n['chat_count_claims']}")
    L.append("")
    L.append("| Notes field | Chars | Cast first-name counts (non-zero only) |")
    L.append("| --- | --- | --- |")
    for label, v in n["per_field"].items():
        shown = {k: n for k, n in v["cast_first_name_counts"].items() if n}
        L.append(f"| {md_escape(label)} | {v['chars']} | {md_escape(shown) if shown else 'none'} |")
    L.append("")
    L.append(f"- {n['note']}")
    L.append("")
    L.append("## Ordered items")
    L.append("| Pos | Order | Type | Sender | Gated | First 60 characters |")
    L.append("| --- | --- | --- | --- | --- | --- |")
    for it in f["items"]:
        L.append(f"| {it['position']} | {it['order']} | {md_escape(it['type'])} | {md_escape(it['sender'])} | "
                 f"{'yes' if it['badge_gated'] else ''} | {md_escape(it['text'])} |")
    L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic facts for a LiveCase JSON export.")
    ap.add_argument("--input", required=True)
    ap.add_argument("--out-md")
    ap.add_argument("--out-json")
    args = ap.parse_args(argv)
    try:
        with open(args.input, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as e:
        print(f"Cannot read {args.input}: {e}", file=sys.stderr)
        return 2
    if not isinstance(data, dict):
        print("Input is not a JSON object (expected a LiveCase export).", file=sys.stderr)
        return 2
    facts = analyse(data)
    md = render_md(facts)
    if args.out_md:
        with open(args.out_md, "w", encoding="utf-8") as fh:
            fh.write(md)
    if args.out_json:
        with open(args.out_json, "w", encoding="utf-8") as fh:
            json.dump(facts, fh, indent=2, ensure_ascii=False)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
