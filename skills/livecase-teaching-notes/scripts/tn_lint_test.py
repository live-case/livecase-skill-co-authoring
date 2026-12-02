"""Unit tests for tn_lint.py. Run: python3 -I tn_lint_test.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tn_lint as t  # noqa: E402


def rules(text, allow=()):
    return {(r, tok) for _, r, tok in t.lint(text, allow)}


class TnLintTest(unittest.TestCase):
    def test_clean_published_prose(self):
        text = ("# Teaching Note\n\nIn Episode 2, The Pressure's On, the CEO asks the learner to decide.\n"
                "Learners use the Best Alternative to a Negotiated Agreement (BATNA) in Episode 3. "
                "Review the BATNA again in the debrief.\n")
        self.assertEqual(t.lint(text), [])

    def test_identifiers_are_blockers(self):
        text = "See EP2-S2-02, S1-3, LO2, Q6, E1, F3 and B001.\n"
        got = {tok for _, _, tok in t.lint(text)}
        for tok in ("EP2-S2-02", "S1-3", "LO2", "Q6", "E1", "F3", "B001"):
            self.assertIn(tok, got)

    def test_answer_labels(self):
        got = rules("Mark it BEST, REASONABLE or POOR.\n")
        self.assertIn(("answer label", "BEST"), got)
        self.assertIn(("answer label", "POOR"), got)

    def test_jargon_and_allow(self):
        text = "The manuscript beat passed the gate. The negotiation has four stages.\n"
        toks = {tok.lower() for _, _, tok in t.lint(text)}
        self.assertTrue({"manuscript", "beat", "gate", "stages"} <= toks)
        left = {tok.lower() for _, _, tok in t.lint(text, ["stages"])}
        self.assertNotIn("stages", left)

    def test_acronym_rules(self):
        self.assertIn(("acronym not spelled out", "NPV"), rules("Learners compute NPV.\n"))
        self.assertEqual(t.lint("Net present value (NPV) matters. NPV falls.\n"), [])
        self.assertEqual(t.lint("The CEO and the MBA cohort.\n"), [])

    def test_placeholder_links_code_urls_and_comments(self):
        self.assertIn(("unfilled placeholder", "[Case title]"), rules("Title: [Case title]\n"))
        clean = "See [the hosting guide](https://example.test/EP1) and `EP1` text. https://x.test/Q6\n"
        self.assertEqual(t.lint(clean), [])
        self.assertIn(("leftover author prompt", "<!--"), rules("<!-- author note -->\nPlain text.\n"))

    def test_words_that_only_contain_a_code_are_fine(self):
        self.assertEqual(t.lint("Episode 1 (E-mail from the CEO) and Equation 12.\n"), [])

    def test_cli_exit_codes(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write("Clean text.\n")
        try:
            self.assertEqual(t.main([f.name]), 0)
            open(f.name, "w", encoding="utf-8").write("See LO2.\n")
            self.assertEqual(t.main([f.name]), 1)
        finally:
            os.unlink(f.name)
        self.assertEqual(t.main(["/nonexistent/file.md"]), 2)


if __name__ == "__main__":
    unittest.main()
