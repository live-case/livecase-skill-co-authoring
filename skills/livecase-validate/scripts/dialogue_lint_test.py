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
        self.assertIn("multiple_exclamations", {n for n, _ in dl.find_tells("Go! Now!", cfg)})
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

    def test_verdict_uniform_is_1(self):
        v = cad([25, 27, 30, 26, 28, 29, 25, 30])["verdict_criterion_24"]
        self.assertEqual(v["score"], 1)
        self.assertTrue(v["failing_conditions"])

    def test_verdict_varied_is_5(self):
        v = cad([4, 60, 8, 25, 90, 3, 40, 12, 75, 6])["verdict_criterion_24"]
        self.assertEqual(v["score"], 5, v)
        self.assertEqual(v["failing_conditions"], [])

    def test_verdict_middle_is_3(self):
        score, fails = dl.cadence_verdict(0.5, 20, 20, 30, 2)
        self.assertEqual(score, 3)
        self.assertIn("CV", fails[0])
        self.assertEqual(dl.cadence_verdict(0.7, 10, 20, 30, 2)[0], 3)
        self.assertEqual(dl.cadence_verdict(0.7, 20, 20, 30, 6)[0], 1)

    def test_in_json_and_md(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "m.txt")
            put(src, FIXTURE)
            self.assertEqual(dl.main(["--input", src, "--out-json", os.path.join(d, "o.json"), "--out-md", os.path.join(d, "o.md")]), 0)
            with open(os.path.join(d, "o.md"), encoding="utf-8") as f:
                self.assertIn("Criterion 24 verdict", f.read())


if __name__ == "__main__":
    unittest.main()
