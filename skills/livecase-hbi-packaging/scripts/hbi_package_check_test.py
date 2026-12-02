"""Unit tests for hbi_package_check.py. Run: python3 -I hbi_package_check_test.py"""
import contextlib
import hashlib
import io
import json
import os
import shutil
import struct
import sys
import tempfile
import unittest
import zipfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_docs as bd  # noqa: E402
import hbi_package_check as hc  # noqa: E402


# ---------------------------------------------------------------- fixture builders

def xlsx(path, core, sheet1=None, extra_rows=None):
    """Write a minimal xlsx. core: {address: value}. Strings use inline strings except one shared string."""
    def cell(addr, v, shared):
        if isinstance(v, (int, float)):
            return f'<c r="{addr}"><v>{v}</v></c>'
        if addr == "A1":
            shared.append(v)
            return f'<c r="{addr}" t="s"><v>{len(shared) - 1}</v></c>'
        v = v.replace("&", "&amp;").replace("<", "&lt;")
        return f'<c r="{addr}" t="inlineStr"><is><t>{v}</t></is></c>'
    def sheet(cells, shared):
        rows = {}
        for a, v in cells.items():
            n = int("".join(ch for ch in a if ch.isdigit()))
            rows.setdefault(n, []).append(cell(a, v, shared))
        body = "".join(f'<row r="{n}">{"".join(c)}</row>' for n, c in sorted(rows.items()))
        return f'<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>{body}</sheetData></worksheet>'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    shared = []
    s1 = sheet(core, shared)
    s2 = sheet(sheet1 if sheet1 is not None else {f"A{i}": f"Value {i}" for i in range(1, 15)}, shared)
    ss = "".join(f"<si><t>{s}</t></si>" for s in shared)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("xl/workbook.xml", '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Core&amp;Avail" sheetId="1" r:id="rId1"/><sheet name="Sheet1" sheetId="2" r:id="rId2"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Target="worksheets/sheet2.xml"/></Relationships>')
        z.writestr("xl/sharedStrings.xml", f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">{ss}</sst>')
        z.writestr("xl/worksheets/sheet1.xml", s1)
        z.writestr("xl/worksheets/sheet2.xml", s2)


def good_core():
    c = {f"{col}1": text for col, text in hc.HEADERS.items()}
    c.update({"A2": "LiveCase Simulation: Supplier Choice", "B2": "SP", "D2": "English", "E2": "LiveCase Simulation: Supplier Choice", "G2": "Simulations",
              "I2": "Widely Available", "J2": 1.5, "K2": "Short.", "L2": "Long text.", "N2": "Objectives.", "X2": "Operations Management",
              "O2": "Ana", "Q2": "Rossi", "Y2": "Supply Chain 391409", "AI2": "Italy 100234", "AN2": "Retail 200111",
              "BH2": "SUPPLIER-42", "BI2": "N", "BJ2": "N"})
    return c


def png(w, h, dpi=None):
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    out = b"\x89PNG\r\n\x1a\n" + struct.pack(">I4s", 13, b"IHDR") + ihdr + b"\0\0\0\0"
    if dpi:
        ppu = round(dpi / 0.0254)
        out += struct.pack(">I4s", 9, b"pHYs") + struct.pack(">IIB", ppu, ppu, 1) + b"\0\0\0\0"
    return out + struct.pack(">I4s", 0, b"IEND") + b"\0\0\0\0"


def jpeg(w, h, dpi=None):
    jfif = b"JFIF\x00\x01\x01" + struct.pack(">BHHBB", 1 if dpi else 0, dpi or 1, dpi or 1, 0, 0)
    out = b"\xff\xd8" + b"\xff\xe0" + struct.pack(">H", len(jfif) + 2) + jfif
    sof = struct.pack(">BHHB", 8, h, w, 1) + b"\x01\x11\x00"
    return out + b"\xff\xc0" + struct.pack(">H", len(sof) + 2) + sof + b"\xff\xd9"


def write(root, rel, data):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb" if isinstance(data, bytes) else "w") as fh:
        fh.write(data)
    return p


PDF = b"%PDF-1.7\n1 0 obj << /Type /Catalog /Lang (en-US) /MarkInfo << /Marked true >> >> endobj\n2 0 obj << /Title (Teaching note) >> endobj\n%%EOF\n"
TITLE = "LiveCase Simulation: Supplier Choice"


def report(pdf_bytes, passed=True, document="teaching.pdf"):
    return json.dumps({"document": document, "bytes": len(pdf_bytes), "checkedAt": "2026-12-02T10:00:00Z", "sha256": hashlib.sha256(pdf_bytes).hexdigest(),
                       "engine": "veraPDF 1.28", "profile": "PDF/UA-1", "machinePassed": passed, "passedRules": 100, "failedRules": 0 if passed else 2,
                       "failedChecks": 0 if passed else 7, "issues": [] if passed else [{"rule": "7.1.3", "description": "Bad tags", "occurrences": 7}], "humanReviewRequired": True})


SUMMARY = """# Case

- Title: LiveCase Simulation: Supplier Choice
- Version: version 3, exported 2 Dec 2026 10:00
- LTI integration code: SUPPLIER-42
- Demo link: https://demo.example.org/join/abc

# Prices

| Audience | Price per seat |
|---|---|
| Degree | USD 40 |
| Non-degree | USD 80 |

# Files

| File | Role | Audience |
|---|---|---|
| 01-metadata/LiveCase_Metadata_abc.xlsx | Import workbook | Harvard |
| 02-educator/teaching.pdf | Teaching Note | educator |
| 02-educator/teaching accessibility report.pdf | Accessibility report | Harvard |
| 03-participant/briefing.docx | Student briefing | participant |
| 04-artwork/web-580.jpg | Cover | Harvard |
| 04-artwork/landscape-700x470.jpg | Cover | Harvard |
| 04-artwork/landscape-750x500.jpg | Cover | Harvard |
| 04-artwork/portrait-467x700.jpg | Cover | Harvard |
| 05-evidence/Copyright and credits register.xlsx | Register | Harvard |
"""

EMAIL = """Subject: LiveCase Simulation: Supplier Choice

Title: LiveCase Simulation: Supplier Choice
Shared folder link: [shared folder link]
Demo link: https://demo.example.org/join/abc
Prices: degree USD 40, non-degree USD 80
LTI integration code: SUPPLIER-42
"""

CSV = "\ufeff" + '"Case","Asset","Asset ID","Image URL","Alt text","Copyright / attribution","Original source URL","Permission evidence URL"\r\n"T","Case cover","cover","u","A man","Photo X","","https://e.test/p"\r\n'

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "qa-sheet-template.csv")


def filled_qa_rows():
    import csv
    with open(TEMPLATE, encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh))
    for r in rows[1:]:
        r[6], r[7] = "opened the file", "pass"
    return rows


def docx(path, md, title="Test document", lang="en-US"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bd.build_docx(md, path, title, lang)


def email_docx(work, text, name="Draft submission email.docx"):
    docx(os.path.join(work, name), "\n\n".join(text.strip().split("\n")) + "\n", "Draft submission email")


def qa_xlsx(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bd.build_xlsx(rows, path, "QA sheet")


def build_good(root, work, summary=SUMMARY):
    xlsx(os.path.join(root, "01-metadata", "LiveCase_Metadata_abc.xlsx"), good_core())
    write(root, "02-educator/teaching.pdf", PDF)
    time.sleep(0.01)
    write(root, "02-educator/teaching accessibility report.pdf", PDF + b"% report\n")
    write(work, "teaching-report.json", report(PDF))
    docx(os.path.join(root, "03-participant", "briefing.docx"), "# Overview\n\nText.\n", "Briefing")
    write(root, "04-artwork/web-580.jpg", jpeg(580, 387))
    write(root, "04-artwork/landscape-700x470.jpg", jpeg(700, 470))
    write(root, "04-artwork/landscape-750x500.jpg", jpeg(750, 500, 220))
    write(root, "04-artwork/portrait-467x700.jpg", jpeg(467, 700))
    os.makedirs(os.path.join(root, "05-evidence"), exist_ok=True)
    bd.build_xlsx([["Asset", "Alt text", "Credit"], ["Case cover", "A man", "Photo X"]], os.path.join(root, "05-evidence", "Copyright and credits register.xlsx"), "Register")
    write(work, "LiveCase_Copyright_Register_abc.csv", CSV)
    qa_xlsx(os.path.join(work, "QA sheet.xlsx"), filled_qa_rows())
    email_docx(work, EMAIL)
    docx(os.path.join(root, "Submission summary.docx"), summary, TITLE)


class Base(unittest.TestCase):
    def setUp(self):
        base = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, base, ignore_errors=True)
        self.tmp = os.path.join(base, "pack")
        self.work = os.path.join(base, "working")
        os.makedirs(self.tmp)
        os.makedirs(self.work)

    def facts(self, working=True):
        return hc.analyse(self.tmp, self.work if working else None)

    def has(self, cands, text):
        self.assertTrue(any(text in c for c in cands), f"{text!r} not in {cands}")

    def hasnt(self, cands, text):
        self.assertFalse(any(text in c for c in cands), f"{text!r} unexpectedly in {cands}")


class GoodPackage(Base):
    def test_good_package_has_no_candidates(self):
        build_good(self.tmp, self.work)
        f = self.facts()
        for key in ("formats", "summary", "office", "covers", "pdfs", "register", "layout", "qa", "email", "working"):
            self.assertEqual(f[key]["candidates"], [], key)
        self.assertEqual(f["workbooks"][0]["candidates"], [])
        self.assertEqual(f["covers"]["complete_presets"], ["internal-2025"])
        self.assertEqual(f["junk"], [])
        self.assertEqual(f["secrets"], [])
        self.assertEqual(len(f["files"]), 10)

    def test_workbook_and_summary_facts(self):
        build_good(self.tmp, self.work)
        f = self.facts()
        wb = f["workbooks"][0]
        self.assertEqual(wb["data_rows"], [2])
        self.assertEqual(wb["cells"]["J"], 1.5)
        self.assertEqual(wb["taxonomy_counts"], {"subject": 1, "geography": 1, "industry": 1})
        self.assertEqual(wb["lti"], "SUPPLIER-42")
        sm = f["summary"]
        self.assertEqual((sm["path"], sm["title"], sm["lang"]), ("Submission summary.docx", TITLE, "en-US"))
        self.assertEqual((sm["prices"], sm["lti_value"], sm["demo_links"]), (["USD 40", "USD 80"], "SUPPLIER-42", ["https://demo.example.org/join/abc"]))
        self.assertGreaterEqual(sm["headings"], 3)
        pdf = f["pdfs"]["pdfs"][0]
        self.assertEqual((pdf["pac_reports"], pdf["reports"]), (["02-educator/teaching accessibility report.pdf"], ["teaching-report.json"]))

    def test_cli_output_and_exit_codes(self):
        build_good(self.tmp, self.work)
        out_md = os.path.join(os.path.dirname(self.tmp), "facts.md")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(hc.main(["--package", self.tmp, "--working", self.work, "--out-md", out_md]), 0)
        self.assertIn("# HBI package facts", out.getvalue())
        self.assertIn("## Submission summary", out.getvalue())
        self.assertTrue(os.path.exists(out_md))
        for argv, text in (([ "--package", os.path.join(self.tmp, "nope")], "Cannot read"),
                           (["--package", self.tmp, "--working", os.path.join(self.tmp, "02-educator")], "separate folders"),
                           (["--package", self.tmp, "--out-md", os.path.join(self.tmp, "facts.md")], "would add a file to the pack"),
                           (["--package", self.tmp, "--working", os.path.join(self.tmp, "nope")], "Cannot read")):
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                self.assertEqual(hc.main(argv), 2, argv)
            self.assertIn(text, err.getvalue())
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "facts.md")))

    def test_empty_folder_reports_not_found(self):
        f = self.facts()
        self.assertEqual(f["workbooks"], [])
        self.assertIn("No image files", f["covers"]["candidates"][0])
        self.assertIn("No submission summary", f["summary"]["candidates"][0])
        self.assertIn("Not found", hc.render_md(f))
        self.has(f["pdfs"]["candidates"], "No teaching-note PDF")
        self.has(f["qa"]["candidates"], "No QA sheet XLSX")
        self.has(f["email"]["candidates"], "No draft submission email")

    def test_without_working_folder_says_not_checked(self):
        build_good(self.tmp, self.work)
        f = self.facts(working=False)
        self.has(f["working"]["candidates"], "No --working folder given")
        md = hc.render_md(f)
        self.assertIn("Not checked (no --working folder)", md)
        self.assertEqual(f["qa"]["candidates"], [])
        self.assertEqual(f["pdfs"]["pdfs"][0]["pac_reports"], ["02-educator/teaching accessibility report.pdf"])


class Defects(Base):
    def setUp(self):
        super().setUp()
        build_good(self.tmp, self.work)

    def wb_with(self, **changes):
        core = good_core()
        for k, v in changes.items():
            if v is None:
                core.pop(k, None)
            else:
                core[k] = v
        xlsx(os.path.join(self.tmp, "01-metadata", "LiveCase_Metadata_abc.xlsx"), core)
        return self.facts()["workbooks"][0]["candidates"]

    # ---- workbook (unchanged behaviour)
    def test_blank_author_cells(self):
        self.has(self.wb_with(O2=None, Q2=None), "author name cells")

    def test_blank_required_and_limits(self):
        c = self.wb_with(B2=None, K2="x" * 601, L2="y" * 2001, N2="z" * 501)
        self.has(c, "Required cell B2")
        self.has(c, "K2 has 601 characters")
        self.has(c, "L2 has 2001")
        self.has(c, "N2 has 501")

    def test_short_description_500_for_the_intake_form(self):
        self.hasnt(self.wb_with(K2="x" * 500), "intake form")
        c = self.wb_with(K2="x" * 550)
        self.has(c, "fits the page and the Excel template (600) but not Harvard's intake form (500)")
        self.hasnt(c, "K2 has 550")

    def test_title_form(self):
        self.has(self.wb_with(A2="Supplier Choice", E2="Supplier Choice"), "does not start with 'LiveCase Simulation: '")
        c = self.wb_with(A2="LiveCase Simulation: Before the 9:00 Call", E2="LiveCase Simulation: Before the 9:00 Call")
        self.has(c, "second colon (a clock time such as 9:00")
        self.has(c, "the owner chooses the wording")
        self.has(self.wb_with(A2="LiveCase Simulation: Supplier: Cost", E2="LiveCase Simulation: Supplier: Cost"), "second colon")
        self.assertEqual(self.wb_with(A2="LiveCase Simulation: Supplier - Cost", E2="LiveCase Simulation: Supplier - Cost"), [])

    def test_duration_and_lists(self):
        c = self.wb_with(J2=0, X2="Social Enterprise", G2="Video Supplement", I2="Open")
        self.has(c, "J2 (hours)")
        self.has(c, "X2 'Social Enterprise'")
        self.has(c, "G2 'Video Supplement'")
        self.has(c, "I2 'Open'")

    def test_template_spellings_are_accepted(self):
        self.assertEqual(self.wb_with(X2="Social Entreprise", G2="Vide Supplement"), [])

    def test_taxonomy_shape_and_counts(self):
        extra = {f"{col}2": f"Term {i} 9{i}" for i, col in enumerate(hc.col_range("AI", "AM"))}
        extra["AN2"] = "no uid here"
        c = self.wb_with(**extra, AO2="Dup 5", AP2="Dup 5")
        self.has(c, "does not look like")
        self.has(c, "Duplicate industry")

    def test_lti_alt_id_and_flags(self):
        c = self.wb_with(BG2="LTI", BI2="Maybe", C2="HBP123", H2="01/02/2027")
        self.has(c, "BG2 (Alt ID Type)")
        self.has(c, "BI2 is 'Maybe'")
        self.has(c, "C2")
        self.has(c, "H2")

    def test_second_data_row(self):
        core = good_core()
        core["A3"] = "Sample record"
        xlsx(os.path.join(self.tmp, "01-metadata", "LiveCase_Metadata_abc.xlsx"), core)
        self.has(self.facts()["workbooks"][0]["candidates"], "2 data rows")

    def test_altered_header_and_missing_sheet(self):
        core = good_core()
        core["B1"] = "Players"
        xlsx(os.path.join(self.tmp, "01-metadata", "LiveCase_Metadata_abc.xlsx"), core)
        self.has(self.facts()["workbooks"][0]["candidates"], "Header B1")
        with zipfile.ZipFile(os.path.join(self.tmp, "bad.zip"), "w"):
            pass
        os.replace(os.path.join(self.tmp, "bad.zip"), os.path.join(self.tmp, "LiveCase_Metadata_broken.xlsx"))
        broken = [w for w in self.facts()["workbooks"] if w["path"].endswith("broken.xlsx")][0]
        self.has(broken["candidates"], "could not be read")

    # ---- covers (unchanged behaviour)
    def test_mixed_cover_presets(self):
        os.remove(os.path.join(self.tmp, "04-artwork/portrait-467x700.jpg"))
        write(self.tmp, "04-artwork/portrait-500x750.png", png(500, 750, 240))
        c = self.facts()["covers"]
        self.assertEqual(c["complete_presets"], [])
        self.assertTrue(any("Mixed presets" in x for x in c["candidates"]))
        self.assertTrue(any("portrait-467x700" in m for m in c["presets"]["internal-2025"]["missing"]))

    def test_cover_wrong_dpi_and_format(self):
        write(self.tmp, "04-artwork/landscape-750x500.jpg", jpeg(750, 500, 72))
        c = self.facts()["covers"]
        self.assertTrue(any("72 dpi, expected 220" in w for w in c["presets"]["internal-2025"]["wrong"]))
        write(self.tmp, "04-artwork/web-580.jpg", png(580, 387))
        c = self.facts()["covers"]
        self.assertTrue(any("expected jpeg" in w for w in c["presets"]["internal-2025"]["wrong"]))

    def test_png_preset_complete(self):
        shutil.rmtree(os.path.join(self.tmp, "04-artwork"))
        write(self.tmp, "a/web-580.png", png(580, 400))
        write(self.tmp, "a/landscape-700x470.png", png(700, 470))
        write(self.tmp, "a/portrait-500x750.png", png(500, 750, 240))
        self.assertEqual(self.facts()["covers"]["complete_presets"], ["hbp-2023"])

    def test_density_not_read_is_reported(self):
        write(self.tmp, "04-artwork/landscape-750x500.jpg", jpeg(750, 500))
        wrong = self.facts()["covers"]["presets"]["internal-2025"]["wrong"]
        self.assertTrue(any("no density tag in the file (viewers will assume 72 dpi); expected 220 dpi" in w for w in wrong))
        self.assertNotIn("density not read", hc.render_md(self.facts()))
        self.assertIn("no density tag in the file (viewers will assume 72 dpi)", hc.render_md(self.facts()))

    # ---- formats
    def test_formats_named_individually(self):
        for rel in ("02-educator/notes.md", "05-evidence/register.csv", "05-evidence/report.json", "02-educator/readme.txt", "02-educator/page.html", ".DS_Store"):
            write(self.tmp, rel, "x")
        c = self.facts()["formats"]["candidates"]
        for rel in ("02-educator/notes.md", "05-evidence/register.csv", "05-evidence/report.json", "02-educator/readme.txt", "02-educator/page.html"):
            self.has(c, f"{rel}: not a format to send: keep in the working folder or convert")
        self.assertEqual(len(c), 5)
        write(self.tmp, "02-educator/captions.vtt", "WEBVTT")
        write(self.tmp, "02-educator/video.mp4", b"x")
        write(self.tmp, "02-educator/slides.pptx", b"x")
        self.assertEqual(len(self.facts()["formats"]["candidates"]), 5)

    # ---- PDFs and reports
    def test_pdf_edited_after_report(self):
        write(self.tmp, "02-educator/teaching.pdf", PDF + b"% edited\n")
        os.remove(os.path.join(self.tmp, "02-educator/teaching accessibility report.pdf"))
        c = self.facts()["pdfs"]["candidates"]
        self.has(c, "teaching.pdf has a stale checker report: teaching-report.json")
        self.hasnt(c, "has no accessibility report")

    def test_json_for_another_file_matches_no_pdf(self):
        write(self.work, "other.json", report(b"something else", document="other.pdf"))
        self.has(self.facts()["pdfs"]["candidates"], "other.json (working folder) matches no PDF in the pack")

    def test_pdf_without_any_report(self):
        write(self.tmp, "02-educator/quick start.pdf", PDF + b"% qs\n")
        c = self.facts()["pdfs"]["candidates"]
        self.has(c, "quick start.pdf has no accessibility report")
        self.hasnt(c, "teaching.pdf has no")
        c = self.facts(working=False)["pdfs"]["candidates"]
        self.has(c, "no --working folder was given")

    def test_pac_report_by_name_and_report_pdf_needs_none(self):
        write(self.tmp, "02-educator/quick start.pdf", PDF + b"% qs\n")
        time.sleep(0.01)
        write(self.tmp, "05-evidence/quick start - PAC report.pdf", PDF + b"% pac\n")
        f = self.facts()["pdfs"]
        self.assertEqual(f["candidates"], [])
        self.assertEqual(len(f["report_pdfs"]), 2)

    def test_report_older_than_pdf(self):
        pdf = os.path.join(self.tmp, "02-educator/teaching.pdf")
        report_pdf = os.path.join(self.tmp, "02-educator/teaching accessibility report.pdf")
        old = os.path.getmtime(pdf) - 100
        os.utime(report_pdf, (old, old))
        self.has(self.facts()["pdfs"]["candidates"], "is older than 02-educator/teaching.pdf: the report must be re-run")

    def test_failed_report_and_missing_pdf_tags(self):
        write(self.work, "teaching-report.json", report(PDF, passed=False))
        write(self.tmp, "02-educator/plain.pdf", b"%PDF-1.4\n1 0 obj << >> endobj\n")
        c = self.facts()["pdfs"]["candidates"]
        self.has(c, "machinePassed False: 2 rules failed, 7 failed checks")
        self.has(c, "plain.pdf: /Lang not found")
        self.has(c, "plain.pdf: /MarkInfo")
        self.has(c, "plain.pdf: /Title")

    def test_not_a_pdf(self):
        write(self.tmp, "02-educator/fake.pdf", "hello")
        self.has(self.facts()["pdfs"]["candidates"], "fake.pdf does not start with %PDF-")

    # ---- Office files
    def test_docx_without_heading_or_title(self):
        docx(os.path.join(self.tmp, "03-participant", "plain.docx"), "Just text, no heading.\n", "")
        c = self.facts()["office"]["candidates"]
        self.has(c, "03-participant/plain.docx: no document title")
        self.has(c, "03-participant/plain.docx: no heading-styled paragraph")
        e = [x for x in self.facts()["office"]["files"] if x["path"] == "03-participant/briefing.docx"][0]
        self.assertEqual((e["title"], e["lang"]), ("Briefing", "en-US"))

    def test_xlsx_resource_must_start_at_a1(self):
        qa_xlsx(os.path.join(self.tmp, "05-evidence", "Resource.xlsx"), [["a"]])
        self.assertEqual(self.facts()["office"]["candidates"], [])
        xlsx(os.path.join(self.tmp, "05-evidence", "Offset.xlsx"), {"B3": "x", "C4": "y"})
        c = self.facts()["office"]["candidates"]
        self.has(c, "Offset.xlsx: sheet 'Core&Avail' used range starts at B3, not A1")

    # ---- register
    def test_register_missing_columns_values_in_working_folder(self):
        row = '"T","Bubble 1","c1","u","","","","" \r\n'
        write(self.work, "LiveCase_Copyright_Register_abc.csv", CSV + row)
        self.has(self.facts()["register"]["candidates"], "missing Alt text, Copyright / attribution, Permission evidence URL")

    def test_register_csv_needs_xlsx_in_pack(self):
        os.remove(os.path.join(self.tmp, "05-evidence", "Copyright and credits register.xlsx"))
        self.has(self.facts()["register"]["candidates"], "no copyright and credits register XLSX")

    # ---- submission summary
    def summary_with(self, md, title=TITLE):
        docx(os.path.join(self.tmp, "Submission summary.docx"), md, title)
        return self.facts()["summary"]

    def test_summary_missing(self):
        os.remove(os.path.join(self.tmp, "Submission summary.docx"))
        sm = self.facts()["summary"]
        self.assertFalse(sm["found"])
        self.has(sm["candidates"], "No submission summary")

    def test_summary_without_title_or_headings(self):
        sm = self.summary_with(SUMMARY.replace("# ", ""), title="")
        self.has(sm["candidates"], "no document title")
        self.has(sm["candidates"], "no heading-styled paragraph")

    def test_summary_title_form(self):
        self.has(self.summary_with(SUMMARY, title="Supplier Choice")["candidates"], "Summary title 'Supplier Choice' does not start")
        self.has(self.summary_with(SUMMARY, title="LiveCase Simulation: A: B")["candidates"], "second colon")

    def test_summary_open_items_text_is_a_candidate(self):
        for text in ("Open items: none yet", "Outstanding: price", "Peer review TBD", "Authors: not provided"):
            sm = self.summary_with(SUMMARY + f"\n{text}\n")
            self.has(sm["candidates"], "holds open-item text")
            self.assertTrue(sm["open_text"], text)
        self.hasnt(self.summary_with(SUMMARY)["candidates"], "open-item text")

    def test_price_pair_and_forms(self):
        for form in ("$12", "$12.50", "USD 12", "12 USD", "12.00 USD", "$1,200"):
            sm = self.summary_with(SUMMARY.replace("USD 40", form))
            self.assertEqual(len(sm["prices"]), 2, form)
            self.assertEqual(sm["candidates"], [], form)
        sm = self.summary_with(SUMMARY.replace("USD 80", "to follow"))
        self.has(sm["candidates"], "1 USD price amount(s)")
        sm = self.summary_with(SUMMARY.replace("USD per seat", "per seat").replace("| USD 40 |", "| USD per seat |"))
        self.assertEqual(sm["prices"], ["USD 80"])

    def test_price_not_provided_candidate(self):
        sm = self.summary_with(SUMMARY.replace("USD 80", "price: not provided"))
        self.has(sm["candidates"], "Price not provided")
        self.assertEqual(len(sm["price_not_provided"]), 1)

    def test_lti_variants(self):
        sm = self.summary_with(SUMMARY.replace("SUPPLIER-42", "not set"))
        self.assertIsNone(sm["lti_value"])
        self.has(sm["candidates"], "LTI code is recorded as not set")
        sm = self.summary_with(SUMMARY.replace("- LTI integration code: SUPPLIER-42\n", ""))
        self.has(sm["candidates"], "No LTI integration code")
        sm = self.summary_with(SUMMARY.replace("- LTI integration code: SUPPLIER-42", "| LTI integration code | SUPPLIER-42 |\n|---|---|"))
        self.assertEqual(sm["lti_value"], "SUPPLIER-42")

    def test_demo_link_missing(self):
        sm = self.summary_with(SUMMARY.replace("https://demo.example.org/join/abc", "to follow"))
        self.has(sm["candidates"], "No demo or join link")

    def test_file_list_cross_check(self):
        sm = self.summary_with(SUMMARY.replace("| 04-artwork/web-580.jpg | Cover | Harvard |\n", "") + "\n| 02-educator/missing.pdf | gone | educator |\n")
        self.has(sm["candidates"], "'02-educator/missing.pdf', which is not in the pack")
        self.has(sm["candidates"], "'04-artwork/web-580.jpg' is in the pack but not named")

    def test_file_names_with_spaces_are_found(self):
        sm = self.summary_with(SUMMARY + "| Teaching Note final.pdf | gone | x |\n")
        self.has(sm["candidates"], "'Teaching Note final.pdf', which is not in the pack")

    def test_title_mismatch_and_version(self):
        sm = self.summary_with(SUMMARY.replace("LiveCase Simulation: Supplier Choice", "LiveCase Simulation: Another").replace("Version: version 3, exported", "Exported"), title="LiveCase Simulation: Another")
        self.has(sm["candidates"], "Workbook title")
        self.has(sm["candidates"], "No version or revision")

    def test_summary_facts_in_markdown(self):
        md = hc.render_md(self.facts())
        section = md.split("## Submission summary")[1].split("## QA sheet")[0]
        self.assertIn("Prices: USD 40, USD 80", section)
        self.assertIn("LTI code: found (SUPPLIER-42)", section)
        self.assertIn("Demo link: https://demo.example.org/join/abc", section)
        self.assertIn("Open-item text: none found", section)

    # ---- layout
    def test_missing_and_empty_folders(self):
        shutil.rmtree(os.path.join(self.tmp, "03-participant"))
        os.remove(os.path.join(self.tmp, "02-educator/teaching.pdf"))
        os.remove(os.path.join(self.tmp, "02-educator/teaching accessibility report.pdf"))
        f = self.facts()
        self.assertEqual(f["layout"]["absent"], ["03-participant (participant materials)"])
        self.hasnt(f["layout"]["candidates"], "Nothing yet")
        self.has(f["layout"]["candidates"], "02-educator/ is empty: remove it or fill it")
        self.has(f["pdfs"]["candidates"], "No teaching-note PDF")
        os.makedirs(os.path.join(self.tmp, "02-educator", "sub"))
        self.has(self.facts()["layout"]["candidates"], "02-educator/ is empty: remove it or fill it")
        self.assertIn("- Not yet present: 03-participant (participant materials)", hc.render_md(self.facts()))

    # ---- no mid-token cuts, placeholders, field lists, facts
    def test_clip_cuts_at_a_word_boundary(self):
        text = "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda"
        for n in range(12, len(text)):
            c = hc.clip(text, n)
            self.assertTrue(c.endswith("..."), c)
            self.assertIn(c[:-3], [" ".join(text.split()[:k]) for k in range(1, 12)], (n, c))
        self.assertEqual(hc.clip("short", 120), "short")

    def test_clip_keeps_a_bracketed_placeholder_whole(self):
        text = "LTI code: [LTI integration code: not provided] and more words after it to make the line long"
        c = hc.clip(text, 25)
        self.assertEqual(c, "LTI code: [LTI integration code: not provided]...")

    def test_email_lti_placeholder_is_printed_whole(self):
        text = EMAIL.replace("SUPPLIER-42", "[LTI integration code: not provided]")
        email_docx(self.work, text)
        em = self.facts()["email"]
        self.assertIsNone(em["lti_value"])
        self.assertIn("LTI code: [LTI integration code: not provided]", hc.render_md(self.facts()))

    def test_email_placeholders_are_bracketed_not_provided_text_only(self):
        text = ("DRAFT. Not ready to send. Every bracketed item is unknown.\nTo: [Harvard contact: not provided]\nStatus: nothing is not provided here\n"
                "Prices: [degree price: not provided] and [non-degree price: TBD], [launch: to be confirmed], [note: ordinary text]\n"
                "Shared folder link: [shared folder link: not provided]\nDemo link: [join link: not provided]\nLTI integration code: [LTI code: not provided]\n")
        email_docx(self.work, text)
        em = self.facts()["email"]
        self.assertEqual(em["not_provided_fields"], ["Harvard contact", "degree price", "non-degree price", "launch", "shared folder link", "join link", "LTI code"])
        self.assertEqual(em["candidates"], [])

    def test_summary_field_list_uses_label_value_lines_and_two_cell_rows(self):
        os.remove(os.path.join(self.tmp, "Submission summary.docx"))
        md = """# Status of this document

Open items, in short: prices (not provided), authors (not provided).

# Authors

Author name: not provided. Affiliation: not provided.

- Bio: not provided (none recorded)
- Publication date: to be agreed with Harvard

# Prices

| Audience | Price per seat (USD) |
|---|---|
| Degree | not provided |
| Non-degree | to be confirmed |

Rationale: not provided.

# Peer review not provided
"""
        docx(os.path.join(self.work, "DRAFT Submission summary.docx"), md, "DRAFT " + TITLE)
        sm = self.facts()["summary"]
        self.assertEqual(sm["not_provided_fields"], ["Author name", "Affiliation", "Bio", "Degree", "Rationale"])

    def test_summary_prices_fact_is_amounts_or_not_provided_once(self):
        os.remove(os.path.join(self.tmp, "Submission summary.docx"))
        draft = SUMMARY.replace("USD 40", "not provided").replace("USD 80", "not provided")
        docx(os.path.join(self.work, "DRAFT Submission summary.docx"), draft, "DRAFT " + TITLE)
        md = hc.render_md(self.facts())
        self.assertIn("- Prices: not provided\n", md)
        docx(os.path.join(self.work, "DRAFT Submission summary.docx"), SUMMARY, "DRAFT " + TITLE)
        self.assertIn("- Prices: USD 40, USD 80\n", hc.render_md(self.facts()))

    def test_absent_folders_are_facts_and_empty_ones_stay_candidates(self):
        build_good(self.tmp, self.work)
        shutil.rmtree(os.path.join(self.tmp, "05-evidence"))
        shutil.rmtree(os.path.join(self.tmp, "03-participant"))
        os.makedirs(os.path.join(self.tmp, "03-participant"))
        f = self.facts()
        self.assertEqual(f["layout"]["absent"], ["05-evidence (evidence)"])
        self.assertEqual(f["layout"]["candidates"], ["03-participant/ is empty: remove it or fill it."])
        self.assertIn("- Not yet present: 05-evidence (evidence)", hc.render_md(f))

    def test_working_folder_draft_files_and_register(self):
        build_good(self.tmp, self.work)
        os.remove(os.path.join(self.tmp, "05-evidence", "Copyright and credits register.xlsx"))
        write(self.work, "DRAFT Notes.docx", b"x")
        bd.build_xlsx([["Asset", "Status"], ["Cover", "cleared"], ["Portrait", "Complete"], ["Voice", "outstanding"], ["Frame", ""]], os.path.join(self.work, "Copyright and credits register.xlsx"), "Register")
        f = self.facts()
        self.assertEqual(f["working"]["draft_files"], ["DRAFT Notes.docx"])
        self.assertEqual(f["working"]["registers"], [{"path": "Copyright and credits register.xlsx", "rows": 4, "open": 2, "in_pack": False}])
        md = hc.render_md(f)
        self.assertIn("Files with DRAFT in the name: DRAFT Notes.docx", md)
        self.assertIn("Copyright register is in the working folder: not yet in the pack (Copyright and credits register.xlsx): 4 rows, 2 with a Status other than cleared or complete", md)
        bd.build_xlsx([["Asset", "Alt"], ["Cover", "x"]], os.path.join(self.work, "Copyright and credits register.xlsx"), "Register")
        self.assertIn("1 rows, no Status column", hc.render_md(self.facts()))

    # ---- QA sheet
    def test_qa_row_ids_match_template(self):
        self.assertEqual([r[1] for r in filled_qa_rows()[1:]], hc.QA_ROWS)

    def test_qa_sheet_facts_and_defects(self):
        qa = self.facts()["qa"]["files"][0]
        self.assertEqual((qa["rows"], qa["missing_ids"], qa["unknown_ids"], qa["by_result"]), (37, [], [], {"pass": 37}))
        rows = [r for r in filled_qa_rows() if r[1] != "lti"]
        rows[1][7] = ""
        rows[2][6] = ""
        rows[3][7] = "fail"
        rows.append(["x", "made-up", "", "", "", "", "how", "pass", "", ""])
        qa_xlsx(os.path.join(self.work, "QA sheet.xlsx"), rows)
        f = self.facts()["qa"]
        qa = f["files"][0]
        self.assertEqual((qa["rows"], qa["missing_ids"], qa["unknown_ids"]), (37, ["lti"], ["made-up"]))
        self.assertEqual((qa["empty_result"], qa["empty_verified_how"]), (["title"], ["language"]))
        self.assertEqual(qa["by_result"], {"(empty)": 1, "pass": 35, "fail": 1})
        self.has(f["candidates"], "has no row for 1 template id(s): lti")
        self.has(f["candidates"], "1 row(s) with an id not in the template: made-up")
        self.has(f["candidates"], "1 row(s) with an empty result: title")
        self.has(f["candidates"], "1 row(s) with an empty 'verified how': language")
        self.assertIn("Rows by result: (empty) 1, fail 1, pass 35", hc.render_md(self.facts()))

    def test_result_buckets(self):
        rows = filled_qa_rows()
        rows[1][7] = "Fail: field empty (limit 600)"
        rows[2][7] = "not applicable: none supplied"
        rows[3][7] = "Outstanding"
        rows[4][7] = "not checked"
        rows[5][7] = "n/a"
        rows[6][7] = "passed"
        qa_xlsx(os.path.join(self.work, "QA sheet.xlsx"), rows)
        f = self.facts()["qa"]
        self.assertEqual(f["files"][0]["by_result"], {"fail": 1, "not applicable": 1, "outstanding": 1, "not checked": 1, "other": 2, "pass": 31})
        self.assertEqual(f["files"][0]["other_result"], [rows[5][1], rows[6][1]])
        self.has(f["candidates"], f"(counted as other): {rows[5][1]}, {rows[6][1]}")

    def test_qa_sheet_found_by_header_csv_only_and_in_pack(self):
        os.rename(os.path.join(self.work, "QA sheet.xlsx"), os.path.join(self.work, "checks.xlsx"))
        self.assertEqual(self.facts()["qa"]["files"][0]["path"], "checks.xlsx")
        os.remove(os.path.join(self.work, "checks.xlsx"))
        write(self.work, "qa-sheet.csv", "row\n")
        self.has(self.facts()["qa"]["candidates"], "Only a CSV was found")
        qa_xlsx(os.path.join(self.tmp, "05-evidence", "QA sheet.xlsx"), filled_qa_rows())
        self.has(self.facts()["qa"]["candidates"], "is the internal QA sheet but it is in the pack")

    # ---- draft email
    def test_email_facts(self):
        em = self.facts()["email"]
        self.assertEqual((em["found"], em["prices"], em["lti_value"], em["folder_placeholder"]), (True, ["USD 40", "USD 80"], "SUPPLIER-42", True))
        self.assertEqual(len(em["demo_lines"]), 1)

    def test_email_defects(self):
        email_docx(self.work, "Subject: x\nPrices: USD 40\nLTI: tbd\n")
        c = self.facts()["email"]["candidates"]
        self.has(c, "1 USD price amount(s)")
        self.has(c, "LTI code is recorded as not set")
        self.has(c, "no shared folder link")
        self.has(c, "no demo or join link")
        email_docx(self.work, EMAIL.replace("[shared folder link]", "https://share.example.org/pack"))
        em = self.facts()["email"]
        self.assertEqual((em["candidates"], em["folder_urls"]), ([], ["https://share.example.org/pack"]))
        os.remove(os.path.join(self.work, "Draft submission email.docx"))
        self.has(self.facts()["email"]["candidates"], "No draft submission email")

    def test_email_as_text_file_asks_for_word(self):
        os.remove(os.path.join(self.work, "Draft submission email.docx"))
        write(self.work, "Draft submission email.txt", EMAIL)
        em = self.facts()["email"]
        self.assertTrue(em["found"])
        self.has(em["candidates"], "save it as a Word document")

    def test_email_not_provided_placeholders_are_one_fact(self):
        text = EMAIL.replace("Prices: degree USD 40, non-degree USD 80", "Prices: [degree price: not provided] and [non-degree price: not provided]").replace("SUPPLIER-42", "[LTI integration code: not provided]")
        email_docx(self.work, text)
        em = self.facts()["email"]
        self.assertEqual(em["not_provided_fields"], ["degree price", "non-degree price", "LTI integration code"])
        self.assertEqual(em["candidates"], [])
        self.assertIn("Placeholders marked not provided: degree price, non-degree price, LTI integration code", hc.render_md(self.facts()))

    # ---- draft summary in the working folder
    def test_draft_summary_is_one_fact_and_consolidated_candidates(self):
        os.remove(os.path.join(self.tmp, "Submission summary.docx"))
        draft = SUMMARY.replace("USD 40", "[degree price: not provided]").replace("USD 80", "[non-degree price: not provided]").replace("SUPPLIER-42", "[LTI integration code: not provided]")
        docx(os.path.join(self.work, "DRAFT Submission summary.docx"), draft, "DRAFT " + TITLE)
        sm = self.facts()["summary"]
        self.assertTrue(sm["draft"])
        c = sm["candidates"]
        self.assertEqual(len([x for x in c if x.startswith("Draft summary in the working folder: the pack is not ready to send")]), 1)
        self.assertEqual([x for x in c if "not provided" in x], ["Draft summary says 'not provided' for: LTI integration code, degree price, non-degree price."])
        self.assertEqual(len(c), 2)
        self.hasnt(c, "open-item text")
        self.hasnt(c, "second colon")
        self.assertIn("Draft summary in the working folder: the pack is not ready to send", hc.render_md(self.facts()))

    def test_quoted_text_is_one_row_and_short(self):
        long_row = "Degree price: not provided " + "x" * 300
        sm = self.facts()
        docx(os.path.join(self.tmp, "Submission summary.docx"), SUMMARY + "\n" + long_row + "\n", TITLE)
        c = [x for x in self.facts()["summary"]["candidates"] if "Price not provided" in x]
        self.assertEqual(len(c), 1)
        self.assertLessEqual(len(c[0]), 260)
        self.assertIn("...", c[0])

    def test_missing_workbook_is_a_candidate(self):
        os.remove(os.path.join(self.tmp, "01-metadata", "LiveCase_Metadata_abc.xlsx"))
        f = self.facts()
        self.has(f["workbook_candidates"], "the Harvard import workbook is outstanding")
        self.assertIn("the Harvard import workbook is outstanding", hc.render_md(f))

    def test_colon_in_file_name(self):
        write(self.tmp, "02-educator/Notes 9:00.pdf", PDF)
        self.has(self.facts()["formats"]["candidates"], "contains a colon")

    # ---- inventory
    def test_junk_and_secrets(self):
        write(self.tmp, ".DS_Store", b"x")
        write(self.tmp, "02-educator/~$notes.docx", b"x")
        write(self.tmp, "02-educator/slides v1 final final.pptx", b"x")
        write(self.tmp, "02-educator/empty.txt", b"")
        write(self.tmp, "02-educator/notes copy.docx", b"x")
        write(self.tmp, ".env", "KEY=1")
        write(self.tmp, "keys/server.pem", "x")
        write(self.tmp, "05-evidence/login password list.txt", "x")
        f = self.facts()
        junk = {j["path"]: j["why"] for j in f["junk"]}
        self.assertIn("system file", junk[".DS_Store"])
        self.assertIn("office lock file", junk["02-educator/~$notes.docx"])
        self.assertIn("working-copy", junk["02-educator/slides v1 final final.pptx"])
        self.assertIn("zero-byte", junk["02-educator/empty.txt"])
        self.assertIn("working-copy", junk["02-educator/notes copy.docx"])
        secrets = {s["path"] for s in f["secrets"]}
        self.assertEqual(secrets, {".env", "keys/server.pem", "05-evidence/login password list.txt"})


def real_style_xlsx(path, core):
    """Mimic the structure of a file written by the platform's builder (ExcelJS on Harvard's template):
    sheet ids 3 and 4, files sheet3/sheet4, every string shared, empty styled cells, headers with trailing spaces and line breaks."""
    shared = []
    def cell(a, v):
        if isinstance(v, float):
            return f'<c r="{a}" s="2"><v>{v!r}</v></c>'
        shared.append(v.replace("&", "&amp;"))
        return f'<c r="{a}" s="1" t="s"><v>{len(shared) - 1}</v></c>'
    rows = {}
    for a, v in core.items():
        rows.setdefault(int("".join(ch for ch in a if ch.isdigit())), []).append(cell(a, v))
    rows[2].append('<c r="C2" s="3"/>')
    body = "".join(f'<row r="{n}">{"".join(c)}</row>' for n, c in sorted(rows.items()))
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    s2 = "".join(f'<row r="{i}"><c r="A{i}" t="s"><v>{len(shared) + i}</v></c></row>' for i in range(1, 15))
    ss = "".join(f'<si><t xml:space="preserve">{t}</t></si>' for t in shared + [f"List {i}" for i in range(0, 20)])
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("xl/workbook.xml", f'<workbook {ns} xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet sheetId="3" name="Core&amp;Avail" state="visible" r:id="rId4"/><sheet sheetId="4" name="Sheet1" state="visible" r:id="rId5"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId4" Target="/xl/worksheets/sheet3.xml"/><Relationship Id="rId5" Target="/xl/worksheets/sheet4.xml"/></Relationships>')
        z.writestr("xl/sharedStrings.xml", f'<sst {ns}>{ss}</sst>')
        z.writestr("xl/worksheets/sheet3.xml", f'<worksheet {ns}><sheetData>{body}</sheetData></worksheet>')
        z.writestr("xl/worksheets/sheet4.xml", f'<worksheet {ns}><sheetData>{s2}</sheetData></worksheet>')


class RealStyleWorkbook(Base):
    def test_builder_style_file_reads_without_candidates(self):
        core = good_core()
        core.update({"L1": "Abstract  (2,000 Charactors Max)", "O1": "1st Author First Name ", "BG1": "Alt ID Type\nHBP Field", "BH1": "Alt ID Value\nHBP Field",
                     "BB1": "Instructional Videos\nHBP Field", "BI1": "Multi Scenario Y/N\nHBP Field", "BJ1": "Multi-Player Y/N\nHBP Field",
                     "J2": 100 / 60, "B2": "MP", "BI2": "Y", "BJ2": "Y", "P2": "del Carmen", "Z2": "Activists 391219", "AJ2": "Algeria 362764", "AO2": "Aerospace and defense sector 416711"})
        os.makedirs(os.path.join(self.tmp, "01-metadata"))
        real_style_xlsx(os.path.join(self.tmp, "01-metadata", "LiveCase_Metadata_abc.xlsx"), core)
        wb = self.facts()["workbooks"][0]
        self.assertEqual(wb["candidates"], [])
        self.assertEqual(wb["cells"]["J"], 100 / 60)
        self.assertEqual(wb["taxonomy_counts"], {"subject": 2, "geography": 2, "industry": 2})
        self.assertEqual(wb["cells"]["BI"], "Y")
        self.assertEqual(wb["author_cells"]["P"], "del Carmen")


class Parsers(unittest.TestCase):
    def test_png_and_jpeg_sniffing(self):
        self.assertEqual(hc.sniff_image(png(10, 20, 240))["dpi"], (240, 240))
        self.assertEqual(hc.sniff_image(png(10, 20))["density_note"], "no density tag in the file (viewers will assume 72 dpi)")
        self.assertEqual(hc.sniff_image(jpeg(10, 20))["density_note"], "no density tag in the file (viewers will assume 72 dpi)")
        j = hc.sniff_image(jpeg(467, 700, 220))
        self.assertEqual((j["format"], j["width"], j["height"], j["dpi"]), ("jpeg", 467, 700, (220, 220)))
        self.assertIsNone(hc.sniff_image(b"not an image"))

    def test_jpeg_exif_density(self):
        tiff = b"II*\x00\x08\x00\x00\x00" + struct.pack("<H", 2) + struct.pack("<HHII", 0x011A, 5, 1, 38) + struct.pack("<HHII", 0x0128, 3, 1, 2) + b"\0\0\0\0" + struct.pack("<II", 240, 1)
        exif = b"Exif\x00\x00" + tiff
        sof = struct.pack(">BHHB", 8, 10, 20, 1) + b"\x01\x11\x00"
        data = b"\xff\xd8\xff\xe1" + struct.pack(">H", len(exif) + 2) + exif + b"\xff\xc0" + struct.pack(">H", len(sof) + 2) + sof + b"\xff\xd9"
        self.assertEqual(hc.sniff_image(data)["dpi"], (240, 240))

    def test_col_range(self):
        self.assertEqual(hc.col_range("Y", "AB"), ["Y", "Z", "AA", "AB"])
        self.assertEqual(len(hc.TAXONOMY["subject"][0]), 10)


if __name__ == "__main__":
    unittest.main()
