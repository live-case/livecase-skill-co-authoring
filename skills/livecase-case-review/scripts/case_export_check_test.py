"""Unit tests for case_export_check.py. Run: python3 -I case_export_check_test.py"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_export_check as cc  # noqa: E402


def fixture():
    return {
        "title": "Test Story | Test Topic",
        "avatar": "https://example.test/cover.png",
        "teacherNotes": "Ana leads the case. It has 5 saved chats. Dr Quinn appears. ```unbalanced",
        "metadata": {"expectedDurationInMinutes": 20, "keywords": "", "teachingNotesAdditionalSections": [
            {"title": "Debrief", "content": "Bruno argues. Ana agrees."}, {"title": "Empty", "content": ""}]},
        "authoringGuide": {"challenge": "", "how": "Cara decides."},
        "sections": [{"title": "EP1: Opening"}, {"title": "Two Stories"}],
        "characters": [
            {"_id": "c1", "displayName": "Ana Silva", "avatar": "a.png", "aiVoice": {"voiceId": "v"}, "generalKnowledge": "x"},
            {"_id": "c2", "displayName": "Bruno Costa", "avatar": "", "generalKnowledge": ""},
            {"_id": "c3", "displayName": "Cara Dent"},
        ],
        "badges": [{"_id": "b1", "name": "Gave"}, {"_id": "b2", "name": "Unused"}, {"_id": "b3", "name": "Gated"}],
        "characteristics": [
            {"_id": "k1", "name": "Judgement", "type": "average", "data": {"averageOutOf": 100}},
            {"_id": "k2", "name": "A very long characteristic name here", "type": "average", "data": {"averageOutOf": 5}},
        ],
        "chats": [
            {"_id": "h1", "type": "context", "order": 0, "message": "You arrive. [TODO fix this]"},
            {"_id": "h2", "type": "message", "order": 1, "fromId": "c1", "message": "Hello @bob, quick one."},
            {"_id": "h3", "type": "message", "order": 2, "fromId": "c1", "message": "Second."},
            {"_id": "h4", "type": "message", "order": 3, "fromId": "c1", "message": "Third."},
            {"_id": "h5", "type": "question-multiple-choice", "order": 5, "message": "",
             "data": {"question": "Pick?", "answers": [
                 {"_id": "a1", "text": "One", "givesBadgeId": "b1", "characteristics": [{"characteristicId": "k2", "value": 90}]},
                 {"_id": "a2", "text": "Two", "isCorrect": True}]}},
            {"_id": "h6", "type": "message", "order": 5, "fromId": "zzz", "message": "Gated reply", "badgeId": "b3"},
            {"_id": "h7", "type": "image", "order": 6, "fromId": "c1", "data": {"alt": ""}},
            {"_id": "h8", "type": "ai-chat", "order": 7, "fromId": "c2",
             "data": {"knowledgeBase": "KB ```", "userPrompt": "Talk to Bruno", "interactionName": "Bruno chat",
                      "gradingCriteria": [{"characteristicId": "k1", "criteria": "c"}], "voiceEnabled": True}},
        ],
    }


class CaseExportCheckTest(unittest.TestCase):
    def setUp(self):
        self.f = cc.analyse(fixture())

    def test_title_and_cover(self):
        self.assertTrue(self.f["title"]["matches_story_pipe_topic"])
        self.assertTrue(self.f["title"]["cover_present"])
        bad = cc.analyse({"title": "Only a story"})
        self.assertFalse(bad["title"]["matches_story_pipe_topic"])
        self.assertFalse(bad["title"]["cover_present"])

    def test_counts_and_order(self):
        self.assertEqual(self.f["chat_count"], 8)
        self.assertEqual(self.f["counts_by_type"]["message"], 4)
        self.assertEqual(self.f["order"]["gaps"], [4])
        self.assertEqual(self.f["order"]["duplicates"], [5])

    def test_senders(self):
        s = self.f["senders"]
        self.assertEqual(s["no_fromId_by_type"], {"context": 1, "question-multiple-choice": 1})
        self.assertEqual(s["fromId_not_in_characters_by_type"], {"message": 1})
        missing = {(m["order"], m["type"]) for m in s["sender_expected_types_missing_or_unknown"]}
        self.assertIn((5, "question-multiple-choice"), missing)
        self.assertNotIn((0, "context"), missing)

    def test_hook(self):
        h = self.f["hook"]
        self.assertEqual(h["first_character_item"]["position"], 2)
        self.assertEqual(h["first_character_item"]["items_before"], 1)
        self.assertEqual(h["first_learner_input_any"]["order"], 5)
        self.assertEqual(h["first_ai_chat"]["order"], 7)
        self.assertEqual(h["first_question"]["order"], 5)

    def test_runs(self):
        r = self.f["runs"]
        self.assertEqual(r["longest_same_sender_run"]["length"], 3)
        self.assertEqual(r["longest_same_sender_run"]["sender"], "Ana Silva")
        self.assertEqual(r["longest_non_input_run"]["length"], 4)
        self.assertEqual(r["longest_non_input_run"]["start_order"], 0)

    def test_characters(self):
        c = self.f["characters"]
        self.assertEqual(c["count"], 3)
        self.assertEqual(c["send_nothing"], ["Cara Dent"])
        self.assertEqual(c["without_avatar"], ["Bruno Costa", "Cara Dent"])
        self.assertEqual(c["without_voice"], ["Bruno Costa", "Cara Dent"])

    def test_ai_chat(self):
        a = self.f["ai_chats"][0]
        self.assertEqual(a["sender"], "Bruno Costa")
        self.assertTrue(a["has_grading_criteria"])
        self.assertFalse(a["has_feedback_instructions"])
        self.assertTrue(a["voice_enabled"])

    def test_characteristics_and_badges(self):
        ch = self.f["characteristics"]
        self.assertEqual(ch["count"], 2)
        self.assertEqual(ch["answer_values_above_scale"], [{"order": 5, "value": 90, "averageOutOf": 5}])
        self.assertEqual(ch["deprecated_correct_flag_orders"], [5])
        self.assertEqual(ch["unreferenced"], [])
        b = self.f["badges"]
        self.assertEqual(b["unused"], ["Unused"])
        self.assertEqual(b["given_never_used"], ["Gave"])
        self.assertEqual(b["used_never_given"], ["Gated"])

    def test_sections_and_empty_fields(self):
        self.assertEqual(self.f["sections"]["titles_with_number_or_episode_prefix"], ["EP1: Opening"])
        e = self.f["empty_fields"]
        self.assertIn("challenge", e["authoringGuide"])
        self.assertIn("keywords", e["metadata"])
        self.assertEqual(e["teachingNotesAdditionalSections_empty_content"], ["Empty"])

    def test_hygiene(self):
        h = self.f["hygiene_candidates"]
        self.assertEqual([x["text"] for x in h["at_mentions"]], ["@bob"])
        self.assertEqual([x["text"] for x in h["todo_markers"]], ["TODO"])
        self.assertTrue(any("TODO fix this" in x["text"] for x in h["bracket_notes"]))
        self.assertEqual(h["images_without_alt_orders"], [6])
        fields = {x["field"] for x in h["unbalanced_code_fences_any_field"]}
        self.assertIn("teacherNotes", fields)
        self.assertIn("data.knowledgeBase", fields)

    def test_markdown_link_is_not_bracket_note(self):
        d = {"chats": [{"_id": "x", "type": "message", "order": 1, "message": "See [the memo](http://x.test)."}]}
        self.assertEqual(cc.analyse(d)["hygiene_candidates"]["bracket_notes"], [])

    def test_notes_consistency(self):
        n = self.f["notes_consistency_candidates"]
        self.assertEqual(n["per_field"]["teacherNotes"]["cast_first_name_counts"]["Ana"], 1)
        self.assertEqual(n["cast_not_named_in_any_notes_field"], [])
        self.assertEqual([x["text"] for x in n["titled_names_not_in_cast"]], ["Dr Quinn"])
        claim = n["chat_count_claims"][0]
        self.assertEqual((claim["number"], claim["matches_chat_count"]), (5, False))

    def test_defensive_on_garbage(self):
        for junk in ({}, {"chats": "x", "characters": None, "metadata": [], "authoringGuide": "s"},
                     {"chats": [None, 3, {"type": None, "data": "str", "order": "1"}], "badges": [1]}):
            facts = cc.analyse(junk)
            cc.render_md(facts)
            json.dumps(facts)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "case.json")
            with open(src, "w", encoding="utf-8") as fh:
                json.dump(fixture(), fh)
            md, js = os.path.join(tmp, "f.md"), os.path.join(tmp, "f.json")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cc.main(["--input", src, "--out-md", md, "--out-json", js]), 0)
            self.assertIn("Case export facts", open(md, encoding="utf-8").read())
            self.assertEqual(json.load(open(js, encoding="utf-8"))["chat_count"], 8)
            bad = os.path.join(tmp, "bad.json")
            with open(bad, "w") as fh:
                fh.write("[1]")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(cc.main(["--input", bad]), 2)
                self.assertEqual(cc.main(["--input", os.path.join(tmp, "missing.json")]), 2)


if __name__ == "__main__":
    unittest.main()
