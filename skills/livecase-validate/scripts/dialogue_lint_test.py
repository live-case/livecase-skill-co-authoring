"""Unit tests for dialogue_lint.py. Run: python3 -I dialogue_lint_test.py"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dialogue_lint as dl  # noqa: E402

FIXTURE = '''Manuscript

## EPISODE EP1: Test

### SCENE S1: Open [est. 2 min]

**EP1-S1-01 · author-note**
Invisible note.

**EP1-S1-02 · context** [unscored]
> Setting: a hotel.

**EP1-S1-03 · message · Ana Silva** [unscored]
"Well, honestly, it is not about the money but the time. Great question!"

EP1-S1-04 · message · Ana Silva
"Second bubble from Ana. Really?"

**EP1-S1-05 · message · Bruno Costa** [unscored]
"Short."

**EP1-S1-06 · question-multiple-choice · (no sender)** [unscored]
What do you pick?

- (a) One.
- (b) Two.

**Feedback:** Fine.

**EP1-S1-07 · browser · Ana Silva**
title: Memo
```markdown
**EP1-S9-99 · message · Fake**
```

**EP1-S1-08 · browser · Ana Silva**
body

**EP1-S1-09 · context**
body

**EP1-S1-10 · context**
body

**EP1-S1-11 · context**
body

**EP1-S1-12 · ai-chat · Bruno Costa** [limit: 6 exchanges]

**Prompt for participant:** Talk with Bruno about the plan.

````knowledge-base
EP1-S1-99 · message · Hidden
````

### BRANCH S1-A: entered when learner chose (a), gate: badge X

**EP1-S1-13A · message · Ana Silva** [gate: badge X]
"You chose option a, so here is what I think."

### BRANCH S1-B: entered when learner chose (b), gate: badge Y

**EP1-S1-13B · message · Ana Silva** [gate: badge Y]
"You chose option b."

### JOIN

**EP1-S1-14 · message · Bruno Costa**
"Closing line, honestly."
'''


def put(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def parse(text=FIXTURE):
    return dl.parse_manuscript(text)


def items(events):
    return {e[1]["id"]: e[1] for e in events if e[0] == "item"}


class HeaderParsing(unittest.TestCase):
    def test_bold_header_with_tags(self):
        h = dl.parse_header("**EP1-S1-03 · message · Ana Silva** [unscored] [gate: badge X]")
        self.assertEqual(h[:3], ("EP1-S1-03", "message", "Ana Silva"))
        self.assertEqual(h[3], ["unscored", "gate: badge X"])

    def test_plain_header_no_asterisks(self):
        h = dl.parse_header("EP1-S1-04 · message · Bruno Costa")
        self.assertEqual(h[:3], ("EP1-S1-04", "message", "Bruno Costa"))

    def test_no_sender_forms(self):
        self.assertIsNone(dl.parse_header("**EP1-S1-06 · question-text · (no sender)** [scores: Influence max 6]")[2])
        h = dl.parse_header("EP1-S1-02 · context")
        self.assertEqual((h[1], h[2]), ("context", None))

    def test_suffix_ids(self):
        self.assertEqual(dl.parse_header("**EP1-S3-02img · context-image** [unscored]")[0], "EP1-S3-02img")
        self.assertEqual(dl.parse_header("**EP1-END-note · author-note**")[0], "EP1-END-note")

    def test_fixture_items_and_fences(self):
        its = items(parse())
        self.assertIn("EP1-S1-04", its)
        self.assertNotIn("EP1-S9-99", its)  # inside a fence
        self.assertNotIn("EP1-S1-99", its)  # inside knowledge base
        self.assertEqual(its["EP1-S1-03"]["text"].startswith("Well, honestly"), True)
        self.assertEqual(its["EP1-S1-12"]["text"], "Talk with Bruno about the plan.")
        self.assertEqual(its["EP1-S1-06"]["text"], "What do you pick?")
        self.assertEqual(len(its["EP1-S1-06"]["options"]), 2)

    def test_header_like_reported(self):
        with self.assertRaises(dl.ParseError) as cm:
            dl.parse_manuscript("**EP1-S1-01 · message · A** [unscored]\n**EP1-S1-02 · Message · X**\n")
        self.assertIn("EP1-S1-02", str(cm.exception))

    def test_cli_error_exit(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "bad.txt")
            put(src, "nothing here\n")
            rc = dl.main(["--input", src, "--out-json", os.path.join(d, "o.json"), "--out-md", os.path.join(d, "o.md")])
            self.assertEqual(rc, 2)


class Metrics(unittest.TestCase):
    def test_cv_computation(self):
        self.assertEqual(dl.cv([10, 10, 10]), 0.0)
        # mean 20, pstdev 10 -> 0.5
        self.assertEqual(dl.cv([10, 30]), 0.5)
        self.assertIsNone(dl.cv([]))

    def test_word_count(self):
        self.assertEqual(dl.words("It's a well-known thing."), 4)

    def test_consecutive_same_speaker(self):
        v, _, _ = dl.simulate_paths(parse())
        # 03 and 04 by Ana (author note skipped, nothing between); branch 13A/13B are siblings, no violation between them
        self.assertIn(["EP1-S1-03", "EP1-S1-04"], v)
        self.assertFalse(any("EP1-S1-13A" in r and "EP1-S1-13B" in r for r in v))

    def test_variant_siblings_not_violation(self):
        txt = ('**EP1-S2-01 · message · A**\n"x"\n**EP1-S2-02Y · message · A**\n"y"\n**EP1-S2-02N · message · A**\n"z"\n')
        v, _, _ = dl.simulate_paths(parse(txt))
        self.assertEqual(v, [["EP1-S2-01", "EP1-S2-02Y"]])

    def test_branch_message_then_join_same_speaker(self):
        txt = ("### SCENE S1: a\n**EP1-S1-01 · context**\nx\n### BRANCH B: x\n**EP1-S1-02 · message · A** [gate: badge Z]\n\"hi\"\n"
               "### JOIN\n**EP1-S1-03 · message · A**\n\"again\"\n")
        v, _, _ = dl.simulate_paths(parse(txt))
        self.assertEqual(v, [["EP1-S1-02", "EP1-S1-03"]])

    def test_tell_matching(self):
        cfg = dl.load_tells(None)
        names = {n for n, _ in dl.find_tells("Great question! It's not about the money but the time.", cfg)}
        self.assertIn("great question", {n.lower() for n in names})
        self.assertIn("not_x_but_y", names)
        self.assertNotIn("multiple_exclamations", {n for n, _ in dl.find_tells("Go! Now!", cfg)})
        opt = dict(cfg, multi_exclamation=True)
        self.assertIn("multiple_exclamations", {n for n, _ in dl.find_tells("Go! Now!", opt)})
        self.assertTrue(dl.find_tells("Remember, call me.", cfg))
        self.assertIn("triple_adjectives", {n for n, _ in dl.find_tells("A clear, simple, practical plan.", cfg)})
        self.assertEqual(dl.find_tells("Ten forty. Service done.", cfg), [])

    def test_custom_tells_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "t.json")
            put(p, '{"phrases": ["banana"], "patterns": {}, "triple_adjectives": false, "multi_exclamation": false}')
            cfg = dl.load_tells(p)
            self.assertEqual([n for n, _ in dl.find_tells("A banana. Absolutely!!", cfg)], ["banana"])

    def test_tells_rate_and_fillers(self):
        r = dl.analyse(parse(), dl.load_tells(None))
        self.assertEqual(r["summary"]["messages"], 6)
        self.assertGreater(r["ai_tells"]["per_100_message_lines"], 0)
        ana = r["fillers"]["per_character"]["Ana Silva"]
        self.assertEqual(ana["lines_with_filler"], 1)
        self.assertIn("honestly", r["fillers"]["per_character"]["Bruno Costa"]["fillers"])
        self.assertIn("honestly", r["fillers"]["shared_by_two_or_more"])

    def test_signatures(self):
        r = dl.analyse(parse(), dl.load_tells(None), signatures={"Ana Silva": ["Really?"]})
        self.assertEqual(r["fillers"]["signatures"]["Ana Silva"]["lines_with_signature"], 1)


class Agency(unittest.TestCase):
    def test_runs_and_inputs(self):
        txt = ("### SCENE S1: a\n"
               "**EP1-S1-01 · context**\nx\n**EP1-S1-02 · context**\nx\n**EP1-S1-03 · context**\nx\n"
               "**EP1-S1-04 · context**\nx\n**EP1-S1-05 · context**\nx\n"
               "**EP1-S1-06 · question-text · (no sender)**\nQ?\n"
               "**EP1-S1-07 · context**\nx\n**EP1-S1-08 · ai-chat · A**\n**Prompt for participant:** Talk.\n")
        r = dl.analyse(parse(txt), dl.load_tells(None), minutes=20)
        ag = r["learner_agency"]
        self.assertEqual(ag["inputs"], 2)
        self.assertEqual(ag["inputs_per_10_min"], 1.0)
        self.assertEqual(ag["longest_non_input_run"]["length"], 5)
        self.assertEqual(ag["runs_over_4"], [{"start": "EP1-S1-01", "end": "EP1-S1-05", "length": 5}])

    def test_branch_alternatives_not_summed(self):
        body = "".join("**EP1-S1-%02d%s · context**\nx\n" % (i, s) for s in "A" for i in range(1, 4))
        txt = ("### SCENE S1: a\n### BRANCH A: x\n" + body + "### BRANCH B: y\n**EP1-S1-01B · context**\nx\n### JOIN\n"
               "**EP1-S1-09 · question-text · (no sender)**\nQ?\n")
        r = dl.analyse(parse(txt), dl.load_tells(None))
        self.assertEqual(r["learner_agency"]["longest_non_input_run"]["length"], 3)

    def test_reaction_heuristic(self):
        r = dl.analyse(parse(), dl.load_tells(None))
        rc = r["reaction_to_learner"]
        self.assertIn("HEURISTIC", rc["label"])
        by = {d["input"]: d for d in rc["detail"]}
        self.assertFalse(by["EP1-S1-06"]["covered"])  # nothing gated within next two items
        txt = ("**EP1-S1-01 · question-multiple-choice · X**\nPick?\n- (a) A\n"
               "**EP1-S1-02 · message · A** [gate: badge Q]\n\"ok\"\n")
        rc2 = dl.analyse(parse(txt), dl.load_tells(None))["reaction_to_learner"]
        self.assertEqual(rc2["coverage_pct"], 100.0)

    def test_end_to_end_cli(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "m.txt")
            put(src, FIXTURE)
            rc = dl.main(["--input", src, "--out-json", os.path.join(d, "o.json"), "--out-md", os.path.join(d, "o.md"), "--minutes", "10"])
            self.assertEqual(rc, 0)
            self.assertTrue(os.path.getsize(os.path.join(d, "o.md")) > 100)


def msg_ms(counts, scene="S1", extra_between=False):
    out = ["### SCENE %s: x\n" % scene]
    for i, n in enumerate(counts, 1):
        out.append('**EP1-%s-%02d · message · %s**\n"%s"\n' % (scene, i, "Ana" if i % 2 else "Bo", " ".join(["w"] * n)))
        if extra_between:
            out.append("**EP1-%s-%02dc · context**\nx\n" % (scene, i))
    return dl.parse_manuscript("\n".join(out))


def cad(counts, **kw):
    return dl.analyse(msg_ms(counts, **kw), dl.load_tells(None))["cadence"]


class Cadence(unittest.TestCase):
    def test_histogram_shares(self):
        c = cad([5, 9, 10, 25, 26, 45, 46, 70, 71, 100])
        h = c["length_histogram_words"]
        self.assertEqual([h[k]["count"] for k in ("under_10", "10_to_25", "26_to_45", "46_to_70", "over_70")], [2, 2, 2, 2, 2])
        self.assertEqual(h["under_10"]["share_pct"], 20.0)
        self.assertEqual(c["over_45_words_pct"], 40.0)

    def test_lines_estimate(self):
        self.assertEqual([dl.est_lines(w) for w in (1, 12, 13, 24, 25, 48, 49, 100)], [1, 1, 2, 2, 3, 4, 5, 9])
        s = cad([5, 12, 13, 30, 40, 50, 70])["lines_estimate"]["shares"]
        self.assertEqual([s[k]["count"] for k in ("1", "2", "3", "4", "5_plus")], [2, 1, 1, 1, 2])

    def test_sameness_share(self):
        # median 20 -> band 15..25
        c = cad([15, 20, 25, 26, 14])["sameness_share"]
        self.assertEqual(c["median_words"], 20)
        self.assertEqual(c["within_count"], 3)
        self.assertEqual(c["share_pct"], 60.0)

    def test_run_detection_across_non_messages(self):
        c = cad([20, 22, 18, 24, 80, 5], extra_between=True)
        self.assertEqual(c["runs"]["longest"]["length"], 4)
        self.assertEqual(c["runs"]["longest"]["start"], "EP1-S1-01")
        self.assertEqual(c["runs"]["longest"]["end"], "EP1-S1-04")
        self.assertEqual(c["runs"]["runs_of_4_or_more"], 1)

    def test_scene_pattern_and_flat(self):
        c = cad([10, 10, 10, 30])
        self.assertEqual(c["scene_patterns"][0]["pattern"], "1 1 1 3")
        self.assertEqual(c["flat_scenes"], [])
        self.assertEqual(cad([26, 28, 30])["flat_scenes"], ["S1"])

    def test_no_verdict_in_cadence(self):
        c = cad([25, 27, 30, 26, 28, 29, 25, 30])
        self.assertNotIn("verdict_criterion_24", c)
        self.assertEqual(c["runs"]["longest"]["length"], 8)

    def test_in_json_and_md(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "m.txt")
            put(src, FIXTURE)
            self.assertEqual(dl.main(["--input", src, "--out-json", os.path.join(d, "o.json"), "--out-md", os.path.join(d, "o.md")]), 0)
            with open(os.path.join(d, "o.md"), encoding="utf-8") as f:
                md = f.read()
                self.assertIn("## 9. Cadence", md)
                self.assertNotIn("verdict:", md.lower().replace("not pass/fail verdicts", ""))
                self.assertNotIn("Scorecard hints", md)


PLATFORM = '''# Case title

## Cast

### Ana Silva, CFO

### Bruno Costa, Engineer

### LiveCase Bot

## EPISODE EP1: Start

<!-- note: ignore me
EP1-99 · message · Ghost
-->

**EP1-01 · message · LiveCase Bot**
"Welcome!"
<!-- a comment line -->

**EP1-02 · message · Ana Silva, CFO**
"Bruno, we have a problem @nancy [TODO fix] and YADA."
_Leftover question data stored on this `message` chat (not displayed by its type, kept verbatim):_
question: hidden @leak [hidden note]
- (a) hidden option

**EP1-03 · question-multiple-choice · Ana Silva, CFO**
Which one, Brunno?
- (a) Yes -> [grants badge: E1-X]
- (b) No \u2192 [grants badge: E1-Y]

### BRANCH: entered when player holds badge E1-X (granted by: EP1-03)

**EP1-04 · message · Bruno Costa** [gate: badge E1-X]
"Left."

### BRANCH: entered when player holds badge E1-Y (granted by: EP1-03)

**EP1-05 · message · Bruno Costa** [gate: badge E1-Y]
"Right."

### JOIN (ungated items resume)

**EP1-06 · message · Anna Silvaa**
"Done."

## EPISODE EP2: Next

**EP2-01 · message · Bruno Costa**
"Again."

**EP2-02 · question-text · (no sender)**
What now?
'''


class PlatformFormat(unittest.TestCase):
    def setUp(self):
        self.ev = dl.parse_manuscript(PLATFORM)
        self.items = items(self.ev)

    def test_two_part_ids_and_structure(self):
        self.assertEqual(list(self.items), ["EP1-01", "EP1-02", "EP1-03", "EP1-04", "EP1-05", "EP1-06", "EP2-01", "EP2-02"])
        self.assertEqual([e[0] for e in self.ev if e[0] in ("branch", "join")], ["branch", "branch", "join"])

    def test_comments_and_leftover_ignored(self):
        self.assertNotIn("EP1-99", self.items)
        self.assertNotIn("hidden", self.items["EP1-02"]["text"])
        self.assertEqual(self.items["EP1-02"]["options"], [])
        self.assertEqual(self.items["EP1-02"]["body_lines"].__len__(), 1)

    def test_cast_parsed(self):
        cast = next(e[1] for e in self.ev if e[0] == "cast")
        self.assertEqual(cast, ["Ana Silva, CFO", "Bruno Costa, Engineer", "LiveCase Bot"])

    def test_branch_siblings_not_consecutive(self):
        v, _, _ = dl.simulate_paths(self.ev)
        self.assertEqual(v, [])

    def test_suffix_ids_still_parse(self):
        self.assertEqual(dl.parse_header("**EP1-S1-02r · message · A**")[0], "EP1-S1-02r")
        self.assertEqual(dl.parse_header("**EP2-08 · question-multiple-choice · V, VP** [time limit: 60s]")[2], "V, VP")


class HookBlock(unittest.TestCase):
    def hook(self, nc=None):
        ev = dl.parse_manuscript(PLATFORM)
        seq = [e[1] for e in ev if e[0] == "item"]
        return dl.hook_block(seq, nc or dl.DEFAULT_NON_CHARACTERS)

    def test_first_character_skips_bot(self):
        h = self.hook()
        self.assertEqual(h["first_character_message"]["id"], "EP1-02")
        self.assertEqual(h["first_character_message"]["index"], 2)
        self.assertEqual(h["first_character_message"]["items_before"], 1)
        self.assertEqual(h["first_learner_input"]["id"], "EP1-03")
        self.assertEqual(h["first_learner_input"]["index"], 3)

    def test_configurable_non_characters(self):
        h = self.hook(["LiveCase Bot", "Ana Silva"])
        self.assertEqual(h["first_character_message"]["id"], "EP1-04")

    def test_per_episode_types(self):
        h = self.hook()["per_episode"]
        self.assertEqual(h["EP1"]["first_item_type"], "message")
        self.assertEqual(h["EP2"]["last_item_type"], "question-text")
        self.assertEqual(h["EP2"]["first_character_message"]["index"], 1)
        self.assertEqual(h["EP2"]["first_learner_input"]["index"], 2)

    def test_empty_sender_is_non_character(self):
        self.assertTrue(dl.is_non_character(None, dl.DEFAULT_NON_CHARACTERS))
        self.assertTrue(dl.is_non_character("narrator", dl.DEFAULT_NON_CHARACTERS))
        self.assertFalse(dl.is_non_character("Ana Silva, CFO", dl.DEFAULT_NON_CHARACTERS))


class HygieneBlock(unittest.TestCase):
    def setUp(self):
        ev = dl.parse_manuscript(PLATFORM)
        self.hy = dl.hygiene_block([e[1] for e in ev if e[0] == "item"],
                                   next(e[1] for e in ev if e[0] == "cast"), dl.DEFAULT_NON_CHARACTERS)

    def test_markers(self):
        got = {(n["id"], n["matched"]) for n in self.hy["author_note_markers"]}
        self.assertIn(("EP1-02", "@nancy"), got)
        self.assertIn(("EP1-02", "[TODO fix]"), got)
        self.assertIn(("EP1-02", "TODO"), got)
        self.assertIn(("EP1-02", "YADA"), got)

    def test_leftover_and_badge_tails_not_flagged(self):
        got = {n["id"] for n in self.hy["author_note_markers"]}
        self.assertEqual(got, {"EP1-02"})

    def test_near_duplicates(self):
        pairs = {(n["kind"], n["a"], n["b"]) for n in self.hy["near_duplicate_names"]}
        self.assertIn(("sender vs cast", "Anna Silvaa", "Ana Silva"), pairs)
        self.assertIn(("mentioned name vs cast", "Brunno", "Bruno"), pairs)

    def test_edit_distance(self):
        self.assertEqual(dl.edit_distance("jamie", "jaime"), 2)
        self.assertEqual(dl.edit_distance("same", "same"), 0)

    def test_email_not_mention(self):
        self.assertIsNone(dl.AT_RE.search("write to a@b.com"))

    def test_main_writes_hook_and_hygiene(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "m.md")
            put(src, PLATFORM)
            self.assertEqual(dl.main(["--input", src, "--out-json", os.path.join(d, "o.json"), "--out-md", os.path.join(d, "o.md")]), 0)
            with open(os.path.join(d, "o.md"), encoding="utf-8") as f:
                md = f.read()
            self.assertIn("## 10. Hook", md)
            self.assertIn("## 11. Hygiene", md)


LAYOUT_V2 = '''## EPISODE EP1: T

### SCENE S1: Open [est. 4 min]

**EP1-S1-01 · question-multiple-choice · Marta** [scores: Judgement max 3]
Are you taking me off?
- (a) "Done." → POOR [Judgement: 0]
- (b) "Nothing is decided." → BEST [Judgement: 3] [grants badge: Asked First] (correct)
**Feedback:** Good.
**Instructor note:** Option (b) grants [gate: badge X] and [TODO check].

**EP1-S1-02 · ai-chat · Marta** [limit: 6 exchanges] [voice: calm]
**Prompt for participant:** You call Marta.
````knowledge-base
SITUATION
````
**Grading:**
- [Judgement] 6: good.

**EP1-S1-03 · message · Marta** [gate: badge Asked First]
"Hello there."

**EP1-S1-04 · message · Ana**
"Real note [Mood question] here @nancy - add more, TBD."
'''


class LayoutNotation(unittest.TestCase):
    def hits(self, text):
        ev = dl.parse_manuscript(text)
        hy = dl.hygiene_block([e[1] for e in ev if e[0] == "item"], [], dl.DEFAULT_NON_CHARACTERS)
        return {(n["id"], n["matched"]) for n in hy["author_note_markers"]}

    def test_layout_tags_not_flagged(self):
        got = self.hits(LAYOUT_V2)
        self.assertFalse({h for h in got if h[0] in ("EP1-S1-01", "EP1-S1-02", "EP1-S1-03")}, got)

    def test_real_notes_still_flagged(self):
        got = self.hits(LAYOUT_V2)
        self.assertIn(("EP1-S1-04", "[Mood question]"), got)
        self.assertIn(("EP1-S1-04", "@nancy"), got)
        self.assertIn(("EP1-S1-04", "TBD"), got)

    def test_default_suffixes_cover_alphabet(self):
        import inspect
        self.assertEqual(inspect.signature(dl.analyse).parameters["suffixes"].default, "ABCDEFGHIJKLMNOPQRSTUVWXYZ")


class UnsupportedQuestionType(unittest.TestCase):
    def test_unsupported_type_is_hygiene_hit(self):
        items = [{"id": "EP1-S1-01", "type": "question-allocated-balance", "sender": "Ana", "text": "", "options": [], "body_lines": []},
                 {"id": "EP1-S1-02", "type": "question-multiple-choice", "sender": "Ana", "text": "", "options": [], "body_lines": []}]
        hy = dl.hygiene_block(items, [], dl.DEFAULT_NON_CHARACTERS)
        self.assertEqual(hy["unsupported_question_type_count"], 1)
        self.assertEqual(hy["unsupported_question_types"][0]["id"], "EP1-S1-01")


class DeprecatedCorrectFlag(unittest.TestCase):
    def test_correct_flag_reported_with_ids(self):
        ev = dl.parse_manuscript(LAYOUT_V2)
        hy = dl.hygiene_block([e[1] for e in ev if e[0] == "item"], [], dl.DEFAULT_NON_CHARACTERS)
        self.assertEqual(hy["deprecated_correct_flag_count"], 1)
        self.assertEqual(hy["deprecated_correct_flags"][0]["id"], "EP1-S1-01")

    def test_no_flag_no_hit(self):
        ev = dl.parse_manuscript(LAYOUT_V2.replace(" (correct)", ""))
        hy = dl.hygiene_block([e[1] for e in ev if e[0] == "item"], [], dl.DEFAULT_NON_CHARACTERS)
        self.assertEqual(hy["deprecated_correct_flag_count"], 0)

    def test_platform_style_is_correct_true(self):
        self.assertTrue(dl.DEPRECATED_CORRECT_RE.search('"isCorrect": true'))
        self.assertFalse(dl.DEPRECATED_CORRECT_RE.search('"isCorrect": false'))


class EpisodeBoundary(unittest.TestCase):
    TXT = '''### SCENE S1: A [est. 1 min]

**EP1-S1-01 · message · Ana**
"One."

**EP1-S1-02 · message · Bo**
"Two."

**EP1-S1-03 · message · Ana**
"Three."

### SCENE S1: B [est. 1 min]

**EP2-S1-01 · message · Bo**
"Four."

**EP2-S1-02 · message · Ana**
"Five."

**EP2-S1-03 · question-text · Ana**
Why?
'''

    def test_longest_run_resets(self):
        ev = dl.parse_manuscript(self.TXT)
        _, longest, _ = dl.simulate_paths(ev)
        self.assertEqual(longest["length"], 3)  # not 5

    def test_same_speaker_streak_resets(self):
        t = self.TXT.replace('"Four." ', '').replace("EP2-S1-01 · message · Bo", "EP2-S1-01 · message · Ana")
        v, _, _ = dl.simulate_paths(dl.parse_manuscript(t))
        self.assertEqual(v, [["EP2-S1-01", "EP2-S1-02"]])  # EP1-S1-03 Ana + EP2-S1-01 Ana not joined

    def test_scenes_and_runs_do_not_span_episodes(self):
        ev = dl.parse_manuscript(self.TXT)
        scenes = [e[1] for e in ev if e[0] == "scene"]
        self.assertEqual(scenes, ["EP1/S1", "EP2/S1"])
        ids = ["EP1-S1-01", "EP1-S1-02", "EP2-S1-01"]
        self.assertEqual(dl.find_runs(ids, [10, 10, 10]), [(0, 2), (2, 1)])


class FeatureMix(unittest.TestCase):
    def test_per_episode_feature_counts(self):
        txt = ("### SCENE S1: a\n"
               "**EP1-S1-01 · voice-memo · Ana** [voice: calm]\n**Voice memo from Ana:** \"Call me.\"\n"
               "**EP1-S1-02 · ai-chat · Ana** [limit: 6 exchanges]\n**Prompt for participant:** Talk.\n"
               "**EP2-S1-01 · context**\nx\n")
        r = dl.analyse(parse(txt), dl.load_tells(None))
        pe = r["hook"]["per_episode"]
        self.assertEqual((pe["EP1"]["voice_memos"], pe["EP1"]["meetings"], pe["EP1"]["ai_chats"]), (1, 0, 1))
        self.assertEqual((pe["EP2"]["voice_memos"], pe["EP2"]["meetings"], pe["EP2"]["ai_chats"]), (0, 0, 0))


class VisualCounts(unittest.TestCase):
    def test_per_episode_image_gif_video_counts(self):
        txt = ("### SCENE S1: a\n"
               "**EP1-S1-01 · image · Ana**\nalt: a desk\n"
               "**EP1-S1-02 · context-image**\nalt: a street\n"
               "**EP1-S1-03 · gif · Ana**\nalt: shock\n"
               "**EP2-S1-01 · video · Ana**\ntitle: t\n")
        r = dl.analyse(parse(txt), dl.load_tells(None))
        pe = r["hook"]["per_episode"]
        self.assertEqual((pe["EP1"]["images"], pe["EP1"]["gifs"], pe["EP1"]["videos"]), (2, 1, 0))
        self.assertEqual((pe["EP2"]["images"], pe["EP2"]["gifs"], pe["EP2"]["videos"]), (0, 0, 1))


class TimelineBlock(unittest.TestCase):
    def run_tl(self, txt, flash=None):
        r = dl.analyse(parse(txt), dl.load_tells(None), flashback_ids=flash)
        return r["timeline"]

    def test_claims_listed_with_ids(self):
        txt = ("### SCENE S1: a\n"
               "**EP1-S1-02 · message · Marta**\n\"Ravi wants me off Harlow by morning. Eleven years.\"\n"
               "**EP1-S1-04 · context**\nYou are six weeks into the job. Marta trained you four years ago, last Thursday.\n")
        tl = self.run_tl(txt)
        got = {(c["id"], c["matched"].lower()) for c in tl["claims"]}
        self.assertIn(("EP1-S1-02", "eleven years"), got)
        self.assertIn(("EP1-S1-04", "six weeks"), got)
        self.assertIn(("EP1-S1-04", "four years"), got)
        self.assertIn(("EP1-S1-04", "thursday"), got)

    def test_instructor_notes_ignored(self):
        txt = ("### SCENE S1: a\n**EP1-S1-01 · context**\nHello.\n\n**Instructor note:** promoted 3 years ago at 09:00.\n")
        self.assertEqual(self.run_tl(txt)["claim_count"], 0)

    def test_clock_overnight_ok_backwards_flagged(self):
        ok = ("**EP1-S1-01 · context**\n21:47\n**EP1-S1-02 · context**\n22:00\n"
              "**EP1-S1-03 · context**\n08:30\n**EP1-S1-04 · context**\n08:44\n")
        self.assertEqual(self.run_tl(ok)["backwards_clock_count"], 0)
        bad = ok + "**EP1-S1-05 · context**\n08:30\n"
        tl = self.run_tl(bad)
        self.assertEqual(tl["backwards_clock_count"], 1)
        self.assertEqual(tl["backwards_clock_times"][0]["id"], "EP1-S1-05")

    def test_flashback_and_episode_reset(self):
        txt = ("**EP1-S1-01 · context**\n10:00\n**EP1-S1-02 · context**\n09:00\n"
               "**EP2-S1-01 · context**\n08:00\n")
        self.assertEqual(self.run_tl(txt)["backwards_clock_count"], 1)
        self.assertEqual(self.run_tl(txt, flash=["EP1-S1-02"])["backwards_clock_count"], 0)

    def test_deadline_after_later_present_time_no_hit(self):
        txt = ("**EP1-S1-01 · context**\nIt is 21:47 on Wednesday.\n"
               "**EP1-S1-02 · context**\nMarta needs it before the 9:00 call, and by 9:00 at the latest, not until 08:30.\n"
               "**EP1-S1-03 · context**\nThe 9:00 meeting is moved.\n")
        tl = self.run_tl(txt)
        self.assertEqual(tl["backwards_clock_count"], 0)
        self.assertEqual(tl["present_stamp_count"], 1)
        self.assertGreaterEqual(tl["claim_count"], 5)

    def test_real_backwards_present_stamp_hit(self):
        txt = ("**EP1-S1-01 · context**\nIt's 08:44.\n**EP1-S1-02 · context**\nIt is 08:30 now.\n")
        tl = self.run_tl(txt)
        self.assertEqual(tl["backwards_clock_count"], 1)
        self.assertEqual(tl["backwards_clock_times"][0]["id"], "EP1-S1-02")

    def test_branch_siblings_are_alternatives(self):
        txt = ("### SCENE EP1-S1: a\n**EP1-S1-01 · context**\nIt is 08:00.\n"
               "### BRANCH A\n**EP1-S1-02A · context**\nIt is 10:00.\n"
               "### BRANCH B\n**EP1-S1-02B · context**\nIt is 09:00.\n"
               "### JOIN\n**EP1-S1-03 · context**\nIt is 11:00.\n")
        self.assertEqual(self.run_tl(txt)["backwards_clock_count"], 0)

    def test_non_times_not_claims(self):
        tl = self.run_tl("**EP1-S1-01 · context**\nRatio 3:1, score 2.5, 1:1 call, 12 apples.\n")
        self.assertEqual(tl["claim_count"], 0)


if __name__ == "__main__":
    unittest.main()
