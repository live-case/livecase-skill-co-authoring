#!/usr/bin/env python3
"""Write an accessible Word document or an Excel workbook with only the Python 3 standard library.

Usage:
  python3 -I build_docs.py docx --input summary.md --output "Submission summary.docx" --title "LiveCase Simulation: Title" [--lang en-US]
  python3 -I build_docs.py xlsx --input sheet.csv --output "QA sheet.xlsx" [--sheet-name "QA sheet"] [--title "QA sheet"] [--numbers]

docx: converts a simple Markdown subset into a DOCX: headings (# ## ###), paragraphs, **bold**, *italic*,
`code`, links ([text](url) and bare http/https/mailto addresses), bulleted and numbered lists (two spaces
of indent per nesting level) and pipe tables. The file has a Title-styled first paragraph, real Heading 1 to 3
styles with outline levels, the document title and language in the properties, real list numbering, hyperlinks
that keep their text, and a repeated header row on every table.

xlsx: converts a CSV file (UTF-8, with or without a byte order mark) into a workbook whose data starts at A1,
with a bold frozen header row, column widths, wrapped text and an auto-filter on the header row. Every cell is
written as text unless --numbers is given (then cells that look like plain numbers become numbers).

The Markdown or CSV source is only a source to render: it is never the deliverable.
Exit code 0 on success, 2 on a usage or input error.
"""
import argparse
import csv
import datetime
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
XML_DECL = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f￾￿]")


def esc(s):
    return escape(CTRL_RE.sub("", str(s)))


def esc_attr(s):
    return escape(CTRL_RE.sub("", str(s)), {'"': "&quot;"})


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_zip(path, parts):
    """parts: list of (name, text). [Content_Types].xml goes first."""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in parts:
            z.writestr(name, text.encode("utf-8"))


def core_props(title, lang):
    ts = now_iso()
    return (XML_DECL + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f'<dc:title>{esc(title)}</dc:title><dc:creator>LiveCase</dc:creator>'
            + (f'<dc:language>{esc(lang)}</dc:language>' if lang else "")
            + f'<dcterms:created xsi:type="dcterms:W3CDTF">{ts}</dcterms:created>'
            f'<dcterms:modified xsi:type="dcterms:W3CDTF">{ts}</dcterms:modified></cp:coreProperties>')


def app_props(app):
    return (XML_DECL + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
            f'<Application>{esc(app)}</Application></Properties>')


# ------------------------------------------------------------------ docx: inline Markdown

INLINE_RE = re.compile(
    r"(?P<code>`(?P<codetext>[^`\n]+)`)"
    r"|(?P<link>\[(?P<ltext>[^\]\n]+)\]\((?P<lurl>[^)\s]+)\))"
    r"|(?P<bold>\*\*(?P<btext>.+?)\*\*|__(?P<btext2>.+?)__)"
    r"|(?P<ital>\*(?P<itext>[^*\s](?:[^*\n]*?[^*\s])?)\*|(?<![\w])_(?P<itext2>[^_\s](?:[^_\n]*?[^_\s])?)_(?![\w]))"
    r"|(?P<url>(?:https?://|mailto:)[^\s<>()\[\]]*[^\s<>()\[\].,;:!?'\"])"
)
SAFE_URL_RE = re.compile(r"^(https?://|mailto:)", re.I)


def parse_inline(text, bold=False, italic=False, code=False, link=None):
    """Return a list of runs: dict(text, bold, italic, code, link)."""
    runs, pos = [], 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            runs.append(dict(text=text[pos:m.start()], bold=bold, italic=italic, code=code, link=link))
        pos = m.end()
        if m.group("code"):
            runs.append(dict(text=m.group("codetext"), bold=bold, italic=italic, code=True, link=link))
        elif m.group("link"):
            url = m.group("lurl")
            if SAFE_URL_RE.match(url):
                runs += parse_inline(m.group("ltext"), bold, italic, code, url)
            else:
                runs += parse_inline(m.group("ltext"), bold, italic, code, link)
        elif m.group("bold"):
            runs += parse_inline(m.group("btext") or m.group("btext2"), True, italic, code, link)
        elif m.group("ital"):
            runs += parse_inline(m.group("itext") or m.group("itext2"), bold, True, code, link)
        else:
            url = m.group("url")
            runs.append(dict(text=url, bold=bold, italic=italic, code=code, link=url))
    if pos < len(text):
        runs.append(dict(text=text[pos:], bold=bold, italic=italic, code=code, link=link))
    return runs


# Per-cell margins as well as table-level ones: some readers (Apple's Quick Look) honour only the cell form.
CELL_MAR = ('<w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="115" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
            '<w:right w:w="115" w:type="dxa"/></w:tcMar>')


class DocxBuilder:
    def __init__(self, title, lang, landscape=False):
        self.title, self.lang, self.landscape = title, lang, landscape
        self.warnings = []
        self.body = []
        self.rels = []  # (id, type, target, external)
        self.link_ids = {}
        self.nums = []  # (numId, kind) kind "bullet" or "decimal"
        self.heading_count = 0

    # -- relationships
    def link_id(self, url):
        if url not in self.link_ids:
            rid = f"rIdL{len(self.link_ids) + 1}"
            self.link_ids[url] = rid
            self.rels.append((rid, R_NS + "/hyperlink", url, True))
        return self.link_ids[url]

    # -- runs
    def run_xml(self, r, force_bold=False):
        props = ""
        if r["link"]:
            props += '<w:rStyle w:val="Hyperlink"/>'
        if r["code"]:
            props += '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>'
        if r["bold"] or force_bold:
            props += "<w:b/><w:bCs/>"
        if r["italic"]:
            props += "<w:i/><w:iCs/>"
        rpr = f"<w:rPr>{props}</w:rPr>" if props else ""
        run = f'<w:r>{rpr}<w:t xml:space="preserve">{esc(r["text"])}</w:t></w:r>'
        if r["link"]:
            return f'<w:hyperlink r:id="{self.link_id(r["link"])}" w:history="1">{run}</w:hyperlink>'
        return run

    def runs_xml(self, text, force_bold=False):
        return "".join(self.run_xml(r, force_bold) for r in parse_inline(text))

    def para(self, text, style=None, num=None, force_bold=False, keep_next=False):
        ppr = ""
        if style:
            ppr += f'<w:pStyle w:val="{style}"/>'
        if keep_next:
            ppr += "<w:keepNext/>"
        if num:
            ppr += f'<w:numPr><w:ilvl w:val="{num[1]}"/><w:numId w:val="{num[0]}"/></w:numPr>'
        ppr = f"<w:pPr>{ppr}</w:pPr>" if ppr else ""
        return f"<w:p>{ppr}{self.runs_xml(text, force_bold)}</w:p>"

    def new_num(self, kind):
        num_id = len(self.nums) + 1
        self.nums.append((num_id, kind))
        return num_id

    def table(self, rows):
        ncols = max(len(r) for r in rows)
        total = 12960 if self.landscape else 9360  # page text width in twips (Letter, 1 inch margins)
        weights, mins = [], []
        for c in range(ncols):
            cells = [re.sub(r"[*_`]|\[([^\]]*)\]\([^)]*\)", r"\1", r[c]) if c < len(r) else "" for r in rows]
            longest_word = max((len(w) for cell in cells for w in cell.split()), default=1)
            longest = max((len(cell) for cell in cells), default=1)
            weights.append(max(min(longest, 60), longest_word + 2, 8))
            mins.append(longest_word * 135 + 240)  # the longest word (bold, 11 pt) plus the cell padding never breaks mid-word
        widths = fit_widths(weights, mins, total)
        out = [f'<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="{total}" w:type="dxa"/>'
               '<w:tblBorders>' + "".join(f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="808080"/>' for b in ("top", "left", "bottom", "right", "insideH", "insideV")) + '</w:tblBorders><w:tblLayout w:type="fixed"/>'
               '<w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="115" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="115" w:type="dxa"/></w:tblCellMar>'
               '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>'
               "<w:tblGrid>" + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>"]
        for i, row in enumerate(rows):
            row = row + [""] * (ncols - len(row))
            trpr = "<w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>" if i == 0 else "<w:trPr><w:cantSplit/></w:trPr>"
            shade = '<w:shd w:val="clear" w:color="auto" w:fill="D9E1F2"/>' if i == 0 else ""
            cells = "".join(f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shade}{CELL_MAR}</w:tcPr>{self.para(c, force_bold=(i == 0))}</w:tc>' for c, w in zip(row, widths))
            out.append(f"<w:tr>{trpr}{cells}</w:tr>")
        out.append("</w:tbl>")
        self.body.append("".join(out))
        self.body.append("<w:p/>")

    # -- Markdown blocks
    def convert(self, md):
        self.body_started = False
        self.body.append(self.para(self.title, style="Title"))
        lines = md.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        i, para = 0, []
        list_nums = {}  # (indent level) -> numId for the current list run

        def flush():
            if para:
                self.body.append(self.para(" ".join(s.strip() for s in para)))
                para.clear()

        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            if not stripped:
                flush()
                list_nums = {}
                i += 1
                continue
            h = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", stripped)
            if h:
                flush()
                list_nums = {}
                if not self.body_started and len(h.group(1)) == 1 and norm_text(h.group(2)) == norm_text(self.title):
                    self.body_started = True
                    i += 1
                    continue
                self.body_started = True
                self.heading_count += 1
                self.body.append(self.para(h.group(2), style=f"Heading{len(h.group(1))}", keep_next=True))
                i += 1
                continue
            if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", lines[i + 1]) and "|" in lines[i + 1]:
                flush()
                list_nums = {}
                rows = []
                j = i
                while j < len(lines) and lines[j].strip().startswith("|"):
                    if j != i + 1:
                        rows.append(split_row(lines[j]))
                    j += 1
                self.table(rows)
                i = j
                continue
            m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
            if m:
                flush()
                level = min(len(m.group(1).replace("\t", "  ")) // 2, 8)
                kind = "decimal" if m.group(2)[0].isdigit() else "bullet"
                key = (level, kind)
                for k in [k for k in list_nums if k[0] > level]:
                    del list_nums[k]
                for k in [k for k in list_nums if k[0] == level and k[1] != kind]:
                    del list_nums[k]
                if key not in list_nums:
                    list_nums[key] = self.new_num(kind)
                self.body.append(self.para(m.group(3), style="ListParagraph", num=(list_nums[key], level)))
                i += 1
                continue
            list_nums = {}
            self.body_started = True
            odd = re.match(r"^(#+|>+)\s*(.*)$", stripped)
            if odd and (odd.group(1)[0] == ">" or len(odd.group(1)) > 6 or not stripped[len(odd.group(1)):][:1].isspace()):
                flush()
                self.warnings.append(f"line {i + 1}: unsupported syntax '{stripped[:30]}'; written as a plain paragraph without the {odd.group(1)[0]} markers")
                if odd.group(2):
                    self.body.append(self.para(odd.group(2)))
                i += 1
                continue
            if re.match(r"^(-{3,}|\*{3,}|_{3,}|```.*)$", stripped):
                flush()
                self.warnings.append(f"line {i + 1}: '{stripped[:20]}' is not supported and was skipped")
                i += 1
                continue
            para.append(stripped)
            i += 1
        flush()

    # -- parts
    def parts(self):
        pg = '<w:pgSz w:w="15840" w:h="12240" w:orient="landscape"/>' if self.landscape else '<w:pgSz w:w="12240" w:h="15840"/>'
        sect = ('<w:sectPr>' + pg + '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
                'w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>')
        document = (XML_DECL + f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>' + "".join(self.body) + sect + "</w:body></w:document>")
        rels = [("rIdStyles", R_NS + "/styles", "styles.xml", False), ("rIdNumbering", R_NS + "/numbering", "numbering.xml", False),
                ("rIdSettings", R_NS + "/settings", "settings.xml", False), ("rIdFonts", R_NS + "/fontTable", "fontTable.xml", False)] + self.rels
        rel_xml = XML_DECL + f'<Relationships xmlns="{REL_NS}">' + "".join(
            f'<Relationship Id="{i}" Type="{t}" Target="{esc_attr(tg)}"' + (' TargetMode="External"' if ext else "") + "/>" for i, t, tg, ext in rels) + "</Relationships>"
        content_types = (XML_DECL + f'<Types xmlns="{CT_NS}">'
                         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                         '<Default Extension="xml" ContentType="application/xml"/>'
                         '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                         '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                         '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
                         '<Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/>'
                         '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
                         '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                         '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
                         "</Types>")
        root_rels = (XML_DECL + f'<Relationships xmlns="{REL_NS}">'
                     f'<Relationship Id="rId1" Type="{R_NS}/officeDocument" Target="word/document.xml"/>'
                     '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                     f'<Relationship Id="rId3" Type="{R_NS}/extended-properties" Target="docProps/app.xml"/></Relationships>')
        return [("[Content_Types].xml", content_types), ("_rels/.rels", root_rels), ("word/document.xml", document),
                ("word/_rels/document.xml.rels", rel_xml), ("word/styles.xml", styles_xml(self.lang)), ("word/numbering.xml", numbering_xml(self.nums)),
                ("word/settings.xml", settings_xml(self.lang)), ("word/fontTable.xml", font_table_xml()), ("docProps/core.xml", core_props(self.title, self.lang)), ("docProps/app.xml", app_props("build_docs.py"))]


def fit_widths(weights, mins, total):
    """Column widths proportional to content, never below a column's minimum, summing exactly to total."""
    n = len(weights)
    if sum(mins) >= total:
        mins = [int(m * total / sum(mins)) for m in mins]
    fixed = {}
    while True:
        free = [i for i in range(n) if i not in fixed]
        room = total - sum(fixed.values())
        share = {i: room * weights[i] / sum(weights[j] for j in free) for i in free}
        low = [i for i in free if share[i] < mins[i]]
        if not low:
            break
        for i in low:
            fixed[i] = mins[i]
    widths = [fixed[i] if i in fixed else int(share[i]) for i in range(n)]
    widths[widths.index(max(widths))] += total - sum(widths)
    return widths


def norm_text(s):
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", s or "")).strip().lower()


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s)]


def styles_xml(lang):
    def heading(n, size, before):
        return (f'<w:style w:type="paragraph" w:styleId="Heading{n}"><w:name w:val="heading {n}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
                f'<w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="{before}" w:after="80"/><w:outlineLvl w:val="{n - 1}"/></w:pPr>'
                f'<w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/><w:b/><w:bCs/><w:color w:val="1F3864"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/></w:rPr></w:style>')
    return (XML_DECL + f'<w:styles xmlns:w="{W_NS}"><w:docDefaults><w:rPrDefault><w:rPr>'
            '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/>'
            f'<w:lang w:val="{esc_attr(lang)}" w:eastAsia="{esc_attr(lang)}" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>'
            '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
            '<w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>'
            '<w:style w:type="character" w:default="1" w:styleId="DefaultParagraphFont"><w:name w:val="Default Paragraph Font"/><w:uiPriority w:val="1"/><w:semiHidden/></w:style>'
            '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:uiPriority w:val="99"/><w:semiHidden/>'
            '<w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/>'
            '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
            '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:uiPriority w:val="10"/><w:qFormat/>'
            '<w:pPr><w:spacing w:after="240"/></w:pPr><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"/><w:b/><w:bCs/><w:color w:val="1F3864"/><w:sz w:val="44"/><w:szCs w:val="44"/></w:rPr></w:style>'
            + heading(1, 32, 360) + heading(2, 28, 280) + heading(3, 24, 240) + heading(4, 22, 200) + heading(5, 22, 200) + heading(6, 22, 200)
            + '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:uiPriority w:val="34"/><w:qFormat/>'
            '<w:pPr><w:spacing w:after="60"/><w:ind w:left="720"/><w:contextualSpacing/></w:pPr></w:style>'
            '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:basedOn w:val="DefaultParagraphFont"/><w:uiPriority w:val="99"/>'
            '<w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>'
            '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/><w:uiPriority w:val="39"/>'
            '<w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:tblPr><w:tblBorders>'
            + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="808080"/>' for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + "</w:tblBorders></w:tblPr></w:style></w:styles>")


def numbering_xml(nums):
    def lvl(i, fmt, text, font=None):
        left = 720 + 360 * i
        rpr = f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:hint="default"/></w:rPr>' if font else ""
        return (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/><w:lvlText w:val="{text}"/><w:lvlJc w:val="left"/>'
                f'<w:pPr><w:ind w:left="{left}" w:hanging="360"/></w:pPr>{rpr}</w:lvl>')
    bullets = "".join(lvl(i, "bullet", "•" if i % 2 == 0 else "o", None) for i in range(9))
    decimals = "".join(lvl(i, "decimal", f"%{i + 1}.") for i in range(9))
    out = (XML_DECL + f'<w:numbering xmlns:w="{W_NS}">'
           f'<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/>{bullets}</w:abstractNum>'
           f'<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="hybridMultilevel"/>{decimals}</w:abstractNum>')
    for num_id, kind in nums:
        abstract = 0 if kind == "bullet" else 1
        over = "".join(f'<w:lvlOverride w:ilvl="{i}"><w:startOverride w:val="1"/></w:lvlOverride>' for i in range(9)) if kind == "decimal" else ""
        out += f'<w:num w:numId="{num_id}"><w:abstractNumId w:val="{abstract}"/>{over}</w:num>'
    return out + "</w:numbering>"


def font_table_xml():
    """Declare Calibri and Consolas with a generic family and a metric-friendly sans-serif substitute, so readers without them fall back to sans-serif, not a serif."""
    def font(name, alt, panose, family, pitch):
        return (f'<w:font w:name="{name}"><w:altName w:val="{alt}"/><w:panose1 w:val="{panose}"/><w:charset w:val="00"/>'
                f'<w:family w:val="{family}"/><w:pitch w:val="{pitch}"/></w:font>')
    return (XML_DECL + f'<w:fonts xmlns:w="{W_NS}">' + font("Arial", "Helvetica", "020B0604020202020204", "swiss", "variable")
            + font("Calibri", "Arial", "020F0502020204030204", "swiss", "variable")
            + font("Consolas", "Courier New", "020B0609020204030204", "modern", "fixed") + "</w:fonts>")


def settings_xml(lang):
    return (XML_DECL + f'<w:settings xmlns:w="{W_NS}"><w:zoom w:percent="100"/><w:defaultTabStop w:val="720"/>'
            f'<w:themeFontLang w:val="{esc_attr(lang)}"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>')


def build_docx(md_text, output, title, lang="en-US", landscape=False):
    b = DocxBuilder(title, lang, landscape)
    b.convert(re.sub(r"<!--.*?-->", "", md_text, flags=re.S))  # HTML comments in a source file are notes, not content
    write_zip(output, b.parts())
    return b


# ------------------------------------------------------------------ xlsx

def col_name(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


NUMBER_RE = re.compile(r"^-?(?:0|[1-9]\d*)(?:\.\d+)?$")


def build_xlsx(rows, output, sheet_name="Sheet1", title=None, numbers=False, landscape=False):
    if not rows:
        raise ValueError("the CSV has no rows")
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    safe_name = re.sub(r"[\[\]:*?/\\]", " ", sheet_name).strip()[:31] or "Sheet1"
    shared, index = [], {}

    def sst(v):
        if v not in index:
            index[v] = len(shared)
            shared.append(v)
        return index[v]

    widths = []
    for c in range(ncols):
        longest = max((max((len(p) for p in str(r[c]).split("\n")), default=0) for r in rows), default=0)
        longest_word = max((len(w) for r in rows for w in str(r[c]).split()), default=0)
        widths.append(max(10, min(60, max(longest + 2, longest_word + 2))))
    body = []
    for n, row in enumerate(rows, 1):
        cells = []
        for c, v in enumerate(row, 1):
            addr = f"{col_name(c)}{n}"
            style = 1 if n == 1 else 2
            if v == "":
                if n == 1:
                    cells.append(f'<c r="{addr}" s="{style}"/>')
                continue
            if numbers and n > 1 and NUMBER_RE.match(v):
                cells.append(f'<c r="{addr}" s="{style}"><v>{v}</v></c>')
            else:
                cells.append(f'<c r="{addr}" s="{style}" t="s"><v>{sst(v)}</v></c>')
        body.append(f'<row r="{n}">{"".join(cells)}</row>')
    last = f"{col_name(ncols)}{len(rows)}"
    ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    fit = '<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>' if landscape else ""
    page = '<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/>' if landscape else ""
    sheet = (XML_DECL + f'<worksheet xmlns="{ns}" xmlns:r="{R_NS}">{fit}<dimension ref="A1:{last}"/>'
             '<sheetViews><sheetView workbookViewId="0" tabSelected="1"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>'
             '<selection pane="bottomLeft" activeCell="A2" sqref="A2"/></sheetView></sheetViews><sheetFormatPr defaultRowHeight="15"/><cols>'
             + "".join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(widths, 1))
             + f'</cols><sheetData>{"".join(body)}</sheetData><autoFilter ref="A1:{last}"/>'
             '<pageMargins left="0.7" right="0.7" top="0.75" bottom="0.75" header="0.3" footer="0.3"/>' + page + '</worksheet>')
    sst_xml = (XML_DECL + f'<sst xmlns="{ns}" count="{len(shared)}" uniqueCount="{len(shared)}">'
               + "".join(f'<si><t xml:space="preserve">{esc(s)}</t></si>' for s in shared) + "</sst>")
    workbook = (XML_DECL + f'<workbook xmlns="{ns}" xmlns:r="{R_NS}"><bookViews><workbookView/></bookViews>'
                f'<sheets><sheet name="{esc_attr(safe_name)}" sheetId="1" r:id="rId1"/></sheets>'
                f"<definedNames><definedName name=\"_xlnm.Print_Titles\" localSheetId=\"0\">'{esc(safe_name)}'!$1:$1</definedName><definedName name=\"_xlnm._FilterDatabase\" localSheetId=\"0\" hidden=\"1\">'{esc(safe_name)}'!$A$1:${col_name(ncols)}${len(rows)}</definedName></definedNames></workbook>")
    wb_rels = (XML_DECL + f'<Relationships xmlns="{REL_NS}">'
               f'<Relationship Id="rId1" Type="{R_NS}/worksheet" Target="worksheets/sheet1.xml"/>'
               f'<Relationship Id="rId2" Type="{R_NS}/styles" Target="styles.xml"/>'
               f'<Relationship Id="rId3" Type="{R_NS}/sharedStrings" Target="sharedStrings.xml"/></Relationships>')
    styles = (XML_DECL + f'<styleSheet xmlns="{ns}"><fonts count="2"><font><sz val="11"/><name val="Arial"/><family val="2"/></font>'
              '<font><b/><sz val="11"/><name val="Arial"/><family val="2"/></font></fonts>'
              '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
              '<fill><patternFill patternType="solid"><fgColor rgb="FFD9E1F2"/><bgColor indexed="64"/></patternFill></fill></fills>'
              '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
              '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
              '<cellXfs count="3"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
              '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf>'
              '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs>'
              '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')
    content_types = (XML_DECL + f'<Types xmlns="{CT_NS}">'
                     '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                     '<Default Extension="xml" ContentType="application/xml"/>'
                     '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                     '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                     '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                     '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
                     '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                     '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/></Types>')
    root_rels = (XML_DECL + f'<Relationships xmlns="{REL_NS}">'
                 f'<Relationship Id="rId1" Type="{R_NS}/officeDocument" Target="xl/workbook.xml"/>'
                 '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                 f'<Relationship Id="rId3" Type="{R_NS}/extended-properties" Target="docProps/app.xml"/></Relationships>')
    write_zip(output, [("[Content_Types].xml", content_types), ("_rels/.rels", root_rels), ("xl/workbook.xml", workbook),
                       ("xl/_rels/workbook.xml.rels", wb_rels), ("xl/styles.xml", styles), ("xl/sharedStrings.xml", sst_xml),
                       ("xl/worksheets/sheet1.xml", sheet), ("docProps/core.xml", core_props(title or safe_name, None)),
                       ("docProps/app.xml", app_props("build_docs.py"))])


# ------------------------------------------------------------------ command line

def main(argv=None):
    ap = argparse.ArgumentParser(description="Write an accessible DOCX or an XLSX with the standard library only.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("docx", help="Markdown subset to Word")
    d.add_argument("--input", required=True)
    d.add_argument("--output", required=True)
    d.add_argument("--title", required=True)
    d.add_argument("--lang", default="en-US")
    d.add_argument("--landscape", action="store_true", help="landscape pages, for wide tables")
    x = sub.add_parser("xlsx", help="CSV to Excel")
    x.add_argument("--input", required=True)
    x.add_argument("--output", required=True)
    x.add_argument("--sheet-name")
    x.add_argument("--title")
    x.add_argument("--numbers", action="store_true", help="write plain-number cells as numbers")
    x.add_argument("--landscape", action="store_true", help="print landscape, fit to one page wide")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "docx":
            if not args.output.lower().endswith(".docx"):
                raise ValueError("the output name must end in .docx")
            with open(args.input, encoding="utf-8-sig") as fh:
                warnings = build_docx(fh.read(), args.output, args.title, args.lang, args.landscape).warnings
            for w in warnings:
                print(f"build_docs: warning: {w}", file=sys.stderr)
        else:
            if not args.output.lower().endswith(".xlsx"):
                raise ValueError("the output name must end in .xlsx")
            with open(args.input, encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.reader(fh))
            name = args.sheet_name or os.path.splitext(os.path.basename(args.output))[0]
            build_xlsx(rows, args.output, name, args.title, args.numbers, args.landscape)
    except (OSError, ValueError, UnicodeDecodeError, csv.Error) as e:
        print(f"build_docs: {e}", file=sys.stderr)
        return 2
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
