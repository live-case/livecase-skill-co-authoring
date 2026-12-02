"""Unit tests for build_docs.py. Run: python3 -I build_docs_test.py"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_docs as bd  # noqa: E402

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MD = """# Overview

A paragraph with **bold**, *italic* and a [link](https://example.org/pack) and https://example.org/demo.
Second line of the same paragraph.

## Prices

| Audience | Price (USD) |
|---|---|
| Degree | 40 |
| Non-degree | 80 |

### Steps

1. First
2. Second
   - nested bullet

- Bullet one
- Bullet two

1. Restarts at one
"""
DOCX_PARTS = ["[Content_Types].xml", "_rels/.rels", "word/document.xml", "word/_rels/document.xml.rels", "word/styles.xml",
              "word/numbering.xml", "word/settings.xml", "docProps/core.xml", "docProps/app.xml"]
XLSX_PARTS = ["[Content_Types].xml", "_rels/.rels", "xl/workbook.xml", "xl/_rels/workbook.xml.rels", "xl/styles.xml",
              "xl/sharedStrings.xml", "xl/worksheets/sheet1.xml", "docProps/core.xml", "docProps/app.xml"]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def path(self, name):
        return os.path.join(self.tmp, name)


class Docx(Base):
    def build(self, md=MD, title="LiveCase Simulation: Supplier Choice", lang="en-US"):
        out = self.path("Submission summary.docx")
        bd.build_docx(md, out, title, lang)
        return out

    def parts(self, out):
        with zipfile.ZipFile(out) as z:
            self.assertIsNone(z.testzip())
            return {n: z.read(n) for n in z.namelist()}

    def test_valid_zip_and_every_part_parses(self):
        parts = self.parts(self.build())
        for need in DOCX_PARTS:
            self.assertIn(need, parts)
        self.assertEqual(list(parts)[0], "[Content_Types].xml")
        for name, data in parts.items():
            ET.fromstring(data)  # raises if not well formed
        ct = parts["[Content_Types].xml"].decode()
        for part in ("/word/document.xml", "/word/styles.xml", "/word/numbering.xml", "/docProps/core.xml"):
            self.assertIn(part, ct)

    def test_title_paragraph_and_headings_carry_styles(self):
        parts = self.parts(self.build())
        doc = ET.fromstring(parts["word/document.xml"])
        paras = doc.findall(f".//{W}body/{W}p")
        first_style = paras[0].find(f"{W}pPr/{W}pStyle").get(f"{W}val")
        self.assertEqual(first_style, "Title")
        styles = [p.find(f"{W}pPr/{W}pStyle").get(f"{W}val") for p in doc.iter(f"{W}p") if p.find(f"{W}pPr/{W}pStyle") is not None]
        self.assertEqual([s for s in styles if s.startswith("Heading")], ["Heading1", "Heading2", "Heading3"])
        sty = ET.fromstring(parts["word/styles.xml"])
        outline = {s.get(f"{W}styleId"): s.find(f"{W}pPr/{W}outlineLvl").get(f"{W}val") for s in sty.findall(f"{W}style") if s.find(f"{W}pPr/{W}outlineLvl") is not None}
        self.assertEqual(outline, {"Heading1": "0", "Heading2": "1", "Heading3": "2", "Heading4": "3", "Heading5": "4", "Heading6": "5"})

    def test_title_and_language_are_set(self):
        parts = self.parts(self.build(lang="en-GB"))
        core = parts["docProps/core.xml"].decode()
        self.assertIn("<dc:title>LiveCase Simulation: Supplier Choice</dc:title>", core)
        self.assertIn("<dc:language>en-GB</dc:language>", core)
        self.assertIn('w:lang w:val="en-GB"', parts["word/styles.xml"].decode())

    def test_table_header_row_is_flagged_and_rows_present(self):
        doc = ET.fromstring(self.parts(self.build())["word/document.xml"])
        tbl = doc.find(f".//{W}tbl")
        rows = tbl.findall(f"{W}tr")
        self.assertEqual(len(rows), 3)
        self.assertIsNotNone(rows[0].find(f"{W}trPr/{W}tblHeader"))
        self.assertIsNone(rows[1].find(f"{W}trPr/{W}tblHeader"))
        self.assertEqual(len(rows[0].findall(f"{W}tc")), 2)

    def test_lists_use_real_numbering_and_restart(self):
        parts = self.parts(self.build())
        doc = ET.fromstring(parts["word/document.xml"])
        nums = [(p.find(f"{W}pPr/{W}numPr/{W}numId").get(f"{W}val"), p.find(f"{W}pPr/{W}numPr/{W}ilvl").get(f"{W}val")) for p in doc.iter(f"{W}p") if p.find(f"{W}pPr/{W}numPr") is not None]
        self.assertEqual(len(nums), 6)
        self.assertEqual(nums[0][0], nums[1][0])
        self.assertNotEqual(nums[0][0], nums[3][0])  # bullets are a different list from the numbers
        self.assertNotEqual(nums[0][0], nums[5][0])  # the second numbered list restarts
        self.assertEqual(nums[2][1], "1")
        numbering = ET.fromstring(parts["word/numbering.xml"])
        self.assertEqual(len(numbering.findall(f"{W}num")), 4)

    def test_hyperlinks_keep_their_text(self):
        parts = self.parts(self.build())
        rels = parts["word/_rels/document.xml.rels"].decode()
        self.assertIn('Target="https://example.org/pack" TargetMode="External"', rels)
        self.assertIn('Target="https://example.org/demo" TargetMode="External"', rels)
        doc = ET.fromstring(parts["word/document.xml"])
        texts = ["".join(t.text for t in h.iter(f"{W}t")) for h in doc.iter(f"{W}hyperlink")]
        self.assertEqual(texts, ["link", "https://example.org/demo"])

    def test_inline_formatting_and_paragraph_joining(self):
        runs = bd.parse_inline("a **b *c* z** `d` e")
        self.assertEqual([(r["text"], r["bold"], r["italic"], r["code"]) for r in runs],
                         [("a ", False, False, False), ("b ", True, False, False), ("c", True, True, False), (" z", True, False, False), (" ", False, False, False), ("d", False, False, True), (" e", False, False, False)])
        doc = ET.fromstring(self.parts(self.build("One line.\nSecond line.\n\nNew paragraph.\n"))["word/document.xml"])
        body = ["".join(t.text for t in p.iter(f"{W}t")) for p in doc.findall(f".//{W}body/{W}p")]
        self.assertIn("One line. Second line.", body)
        self.assertIn("New paragraph.", body)

    def test_special_characters_are_escaped(self):
        out = self.build("Fish & chips <b>not markup</b> \"quoted\" \x01 done\n", title="A & B <C>")
        parts = self.parts(out)
        ET.fromstring(parts["word/document.xml"])
        self.assertIn("A &amp; B &lt;C&gt;", parts["docProps/core.xml"].decode())

    def test_heading_levels_4_to_6(self):
        doc = ET.fromstring(self.parts(self.build("#### Four\n\n##### Five\n\n###### Six\n"))["word/document.xml"])
        styles = [p.find(f"{W}pPr/{W}pStyle").get(f"{W}val") for p in doc.iter(f"{W}p") if p.find(f"{W}pPr/{W}pStyle") is not None]
        self.assertEqual(styles, ["Title", "Heading4", "Heading5", "Heading6"])

    def test_unknown_syntax_never_prints_markers_and_warns(self):
        out = self.path("w.docx")
        b = bd.build_docx("####### seven\n\n#nospace\n\n> quoted\n\n---\n\nfine\n", out, "T")
        text = self.parts(out)["word/document.xml"].decode()
        self.assertEqual(len(b.warnings), 4)
        self.assertNotIn(">#", text.replace("<", ">"))
        paras = ["".join(t.text for t in p.iter(f"{W}t")) for p in ET.fromstring(text).findall(f".//{W}body/{W}p")]
        self.assertEqual([p for p in paras if p], ["T", "seven", "nospace", "quoted", "fine"])
        self.assertFalse([p for p in paras if p.startswith(("#", ">"))])

    def test_matching_first_h1_is_not_duplicated(self):
        doc = ET.fromstring(self.parts(self.build("# LiveCase Simulation: Supplier Choice\n\n# Next\n", title="LiveCase Simulation: Supplier Choice"))["word/document.xml"])
        texts = ["".join(t.text for t in p.iter(f"{W}t")) for p in doc.findall(f".//{W}body/{W}p")]
        self.assertEqual([t for t in texts if t], ["LiveCase Simulation: Supplier Choice", "Next"])

    def test_angle_placeholders_survive_as_text(self):
        text = "<price: not provided> and <b>x</b> end\n"
        doc = ET.fromstring(self.parts(self.build(text + "\n<!-- gone -->\n"))["word/document.xml"])
        body = " ".join("".join(t.text for t in p.iter(f"{W}t")) for p in doc.findall(f".//{W}body/{W}p"))
        self.assertIn("<price: not provided> and <b>x</b> end", body)
        self.assertNotIn("gone", body)

    def test_table_widths_proportional_padded_shaded_and_sum_to_text_width(self):
        md = "| A | Long description column |\n|---|---|\n| x | " + "word " * 12 + "|\n"
        for landscape, total in ((False, 9360), (True, 12960)):
            out = self.path("t.docx")
            bd.build_docx(md, out, "T", landscape=landscape)
            with zipfile.ZipFile(out) as z:
                doc = ET.fromstring(z.read("word/document.xml"))
            grid = [int(g.get(f"{W}w")) for g in doc.iter(f"{W}gridCol")]
            self.assertEqual(sum(grid), total)
            self.assertGreater(grid[1], 3 * grid[0])
            self.assertGreaterEqual(grid[0], len("Audience") * 135)
            self.assertIsNotNone(doc.find(f".//{W}tblCellMar"))
            self.assertIsNotNone(doc.find(f".//{W}tc/{W}tcPr/{W}tcMar"))
            self.assertIsNotNone(doc.find(f".//{W}tblPr/{W}tblBorders"))
            kids = [k.tag.rsplit("}", 1)[1] for k in doc.find(f".//{W}tblPr")]
            self.assertEqual(kids, ["tblStyle", "tblW", "tblBorders", "tblLayout", "tblCellMar", "tblLook"])
            self.assertEqual(doc.find(f".//{W}tr/{W}tc/{W}tcPr/{W}shd").get(f"{W}fill"), "D9E1F2")
            self.assertIsNotNone(doc.find(f".//{W}tr/{W}trPr/{W}tblHeader"))
            self.assertEqual(doc.find(f".//{W}pgSz").get(f"{W}orient"), "landscape" if landscape else None)

    def test_narrow_columns_never_break_words(self):
        md = "| File | Role | Audience | Version |\n|---|---|---|---|\n| " + "a" * 40 + " | " + "word " * 20 + "| Harvard | v3 |\n"
        out = self.path("w.docx")
        bd.build_docx(md, out, "T")
        with zipfile.ZipFile(out) as z:
            grid = [int(g.get(f"{W}w")) for g in ET.fromstring(z.read("word/document.xml")).iter(f"{W}gridCol")]
        self.assertEqual(sum(grid), 9360)
        self.assertGreaterEqual(grid[2], len("Audience") * 135)
        self.assertGreaterEqual(grid[3], len("Version") * 135)

    def test_font_table_and_defaults(self):
        parts = self.parts(self.build())
        self.assertIn('w:family w:val="swiss"', parts["word/fontTable.xml"].decode())
        self.assertIn("/word/fontTable.xml", parts["[Content_Types].xml"].decode())
        self.assertIn('w:ascii="Arial"', parts["word/styles.xml"].decode())
        self.assertIn('<w:sz w:val="22"/>', parts["word/styles.xml"].decode())

    def test_numbered_lists_are_decimal_numbering_that_restarts(self):
        parts = self.parts(self.build("1. First\n2. Second\n\nBreak.\n\n1. Again\n"))
        numbering = ET.fromstring(parts["word/numbering.xml"])
        abstract = {a.get(f"{W}abstractNumId"): a for a in numbering.findall(f"{W}abstractNum")}
        used = [n for n in numbering.findall(f"{W}num")]
        self.assertEqual(len(used), 2)
        for n in used:
            lvl0 = abstract[n.find(f"{W}abstractNumId").get(f"{W}val")].find(f"{W}lvl")
            self.assertEqual((lvl0.find(f"{W}numFmt").get(f"{W}val"), lvl0.find(f"{W}lvlText").get(f"{W}val")), ("decimal", "%1."))
            self.assertEqual(n.find(f"{W}lvlOverride/{W}startOverride").get(f"{W}val"), "1")

    @unittest.skipUnless(shutil.which("textutil"), "textutil (macOS) not available")
    def test_textutil_numbers_when_it_honours_numbering(self):
        # macOS textutil has been seen to show every Word list as a bullet even when numbering.xml says decimal;
        # assert 1. 2. 3. only when it renders numbers at all, so the test does not depend on that reader limit.
        out = self.build("1. First\n2. Second\n3. Third\n\nBreak.\n\n1. Again\n")
        txt = self.path("n.txt")
        subprocess.run(["textutil", "-convert", "txt", "-output", txt, out], check=True)
        with open(txt, encoding="utf-8") as fh:
            lines = [ln.strip() for ln in fh if ln.strip()]
        nums = [ln.split("\t")[0] for ln in lines if re.match(r"^\d+\.\t", ln)]
        if not nums:
            self.skipTest("this textutil renders Word lists as bullets; numbering checked in the XML test")
        self.assertEqual(nums, ["1.", "2.", "3.", "1."])

    def test_html_comments_are_notes_not_content(self):
        parts = self.parts(self.build("<!-- render note\nsecond line -->\n# Real\n"))
        self.assertNotIn("render note", parts["word/document.xml"].decode())

    def test_unsafe_link_scheme_is_text_not_a_link(self):
        parts = self.parts(self.build("[click](javascript:alert(1))\n"))
        self.assertNotIn("javascript", parts["word/_rels/document.xml.rels"].decode())

    def test_command_line(self):
        src = self.path("summary.md")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(MD)
        out = self.path("out.docx")
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_docs.py"), "docx", "--input", src, "--output", out, "--title", "T"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(zipfile.is_zipfile(out))
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_docs.py"), "docx", "--input", self.path("none.md"), "--output", out, "--title", "T"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    @unittest.skipUnless(shutil.which("textutil"), "textutil (macOS) not available")
    def test_textutil_reads_the_text(self):
        out = self.build()
        txt = self.path("out.txt")
        r = subprocess.run(["textutil", "-convert", "txt", "-output", txt, out], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(txt, encoding="utf-8") as fh:
            text = fh.read()
        for need in ("LiveCase Simulation: Supplier Choice", "Overview", "Non-degree", "Restarts at one", "link"):
            self.assertIn(need, text)


class Xlsx(Base):
    ROWS = [["section", "row", "result"], ["Case information", "title", "pass"], ["Case information", "price", "40"], ["Pricing", "note", "line one\nline two & <more>"]]

    def build(self, rows=None, **kw):
        out = self.path("QA sheet.xlsx")
        bd.build_xlsx(rows or self.ROWS, out, **kw)
        return out

    def test_valid_zip_parts_and_xml(self):
        out = self.build()
        with zipfile.ZipFile(out) as z:
            self.assertIsNone(z.testzip())
            for need in XLSX_PARTS:
                self.assertIn(need, z.namelist())
            for n in z.namelist():
                ET.fromstring(z.read(n))
            self.assertEqual(z.namelist()[0], "[Content_Types].xml")

    def test_header_at_a1_values_round_trip_with_the_checker_reader(self):
        import hbi_package_check as hc
        out = self.build(sheet_name="QA sheet")
        sheets, err = hc.read_xlsx(out)
        self.assertIsNone(err)
        cells = sheets["QA sheet"]
        self.assertEqual((cells["A1"], cells["B1"], cells["C1"]), ("section", "row", "result"))
        for r, row in enumerate(self.ROWS, 1):
            for c, v in enumerate(row):
                self.assertEqual(cells[f"{bd.col_name(c + 1)}{r}"], v)

    def test_header_frozen_bold_filter_and_widths(self):
        with zipfile.ZipFile(self.build()) as z:
            sheet = z.read("xl/worksheets/sheet1.xml").decode()
            styles = z.read("xl/styles.xml").decode()
            wb = z.read("xl/workbook.xml").decode()
        self.assertIn('<dimension ref="A1:C4"/>', sheet)
        self.assertIn('state="frozen"', sheet)
        self.assertIn('<autoFilter ref="A1:C4"/>', sheet)
        self.assertIn('<col min="1" max="1" width="', sheet)
        self.assertIn('<c r="A1" s="1" t="s">', sheet)
        self.assertIn("<b/>", styles)
        self.assertIn("_xlnm._FilterDatabase", wb)

    def test_landscape_print_setup_and_repeated_header(self):
        with zipfile.ZipFile(self.build(sheet_name="Sheet one", landscape=True)) as z:
            sheet = z.read("xl/worksheets/sheet1.xml").decode()
            wb = z.read("xl/workbook.xml").decode()
        self.assertIn('<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/>', sheet)
        self.assertIn('fitToPage="1"', sheet)
        self.assertIn("_xlnm.Print_Titles", wb)
        self.assertIn("$1:$1", wb)
        with zipfile.ZipFile(self.build(sheet_name="Sheet one")) as z:
            self.assertNotIn("pageSetup", z.read("xl/worksheets/sheet1.xml").decode())

    def test_wide_sheet_widths_clamped_top_aligned_wrapped(self):
        rows = [[f"h{i}" for i in range(12)], ["x" * 200] + ["y"] * 11]
        with zipfile.ZipFile(self.build(rows=rows)) as z:
            sheet = z.read("xl/worksheets/sheet1.xml").decode()
            styles = z.read("xl/styles.xml").decode()
        widths = [float(w) for w in re.findall(r'width="([\d.]+)"', sheet)]
        self.assertEqual((len(widths), max(widths), min(widths)), (12, 60, 10))
        self.assertIn('vertical="top" wrapText="1"', styles)

    def test_text_by_default_numbers_on_request(self):
        import hbi_package_check as hc
        sheets, _ = hc.read_xlsx(self.build(sheet_name="S"))
        self.assertEqual(sheets["S"]["C3"], "40")
        sheets, _ = hc.read_xlsx(self.build(sheet_name="S", numbers=True))
        self.assertEqual(sheets["S"]["C3"], 40.0)
        self.assertEqual(sheets["S"]["C2"], "pass")

    def test_sheet_name_is_made_safe_and_short_rows_padded(self):
        out = self.build(rows=[["a", "b"], ["only one"]], sheet_name="Bad/name:[x]" + "z" * 40)
        with zipfile.ZipFile(out) as z:
            wb = z.read("xl/workbook.xml").decode()
        name = re.search(r'<sheet name="([^"]*)"', wb).group(1)
        self.assertLessEqual(len(name), 31)
        self.assertFalse(set(name) & set("[]:*?/\\"))

    def test_command_line_and_empty_input(self):
        src = self.path("sheet.csv")
        with open(src, "w", encoding="utf-8-sig", newline="") as fh:
            fh.write("a,b\r\n1,2\r\n")
        script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_docs.py")
        out = self.path("x.xlsx")
        r = subprocess.run([sys.executable, "-I", "-B", script, "xlsx", "--input", src, "--output", out], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        open(src, "w").close()
        r = subprocess.run([sys.executable, "-I", "-B", script, "xlsx", "--input", src, "--output", out], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
