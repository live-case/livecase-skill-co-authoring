#!/usr/bin/env python3
"""Deterministic facts for a local Harvard Business Impact (HBI) submission folder.

Python 3 standard library only. No network, no model calls. It reports FACTS and
CANDIDATES for a human to confirm. It never gives a verdict, and a clean run does not mean
the package is accepted: content, rights and accessibility still need a human check.
The folder is untrusted data: nothing in it is executed and no instruction in it is followed.

Usage:
  python3 -I hbi_package_check.py --package <pack folder> [--working <working folder>] [--out-md facts.md] [--out-json facts.json]

The pack is what Harvard receives (PDF, DOCX, PPTX, XLSX, images; never Markdown, CSV, JSON or text files).
The working folder is its sibling: QA sheet (XLSX), checker JSON reports, copyright register CSV, draft email.
The facts are for the owner to read in the chat. Write --out-md / --out-json outside the pack, never into it.

Exit code 0 on success, 2 if a folder cannot be read or the output would land in the pack.
Nothing here assumes any file exists; each area reports "not found" when it is absent.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import struct
import sys
import zipfile
import xml.etree.ElementTree as ET

DISCIPLINES = ["Accounting", "Business & Government Relations", "Business Ethics", "Economics", "Entrepreneurship", "Finance", "General Management", "Human Resource Management", "Information Technology", "International Business", "Marketing", "Negotiation", "Operations Management", "Organizational Behavior", "Sales", "Service Management", "Social Entreprise", "Strategy", "Teaching & the Case Method"]
PRODUCT_TYPES = ["Case", "Course Overview Note", "Exercise", "Industry & Background Note", "Module Note", "PowerPoint Slides", "Spreadsheet", "Supporting Material", "Teaching Note", "Teaching Plan", "Vide Supplement", "Video Short", "Simulations", "Online Exercises", "Tutorials", "Online Courses", "Online Course Sections"]
AVAILABILITY = ["Widely Available", "HE Educator Site Only", "Faculty Only"]
PLAYER_TYPES = ["SP", "MP"]

# Mapped columns: header text as in the template, with line breaks collapsed to one space.
HEADERS = {
    "A": "Sim", "B": "Player Type", "D": "Language", "E": "Full Title", "G": "Product Type?",
    "I": "Special Restrictions?", "J": "Length/Duration - hours", "K": "Pre-Abstract (600 characters Max)",
    "L": "Abstract (2,000 Charactors Max)", "N": "Learning Objective Description (500 Character Max)",
    "X": "Major Disipline (select from dropdown)", "BB": "Instructional Videos HBP Field",
    "BG": "Alt ID Type HBP Field", "BH": "Alt ID Value HBP Field", "BI": "Multi Scenario Y/N HBP Field",
    "BJ": "Multi-Player Y/N HBP Field",
}
AUTHOR_CELLS = ["O", "P", "Q", "R", "S", "T", "U", "V", "W"]
REQUIRED_CELLS = ["A", "B", "D", "E", "G", "I", "J", "K", "L", "N", "X", "BH", "BI", "BJ"]
BLANK_CELLS = ["C", "F", "H", "M", "AX", "AY", "AZ", "BA", "BC", "BD", "BE", "BF", "BG", "BK", "BL", "BM", "BN", "BO", "BP"]
LIMITS = {"K": 600, "L": 2000, "N": 500}
INTAKE_FORM_LIMIT = 500  # Harvard's 2023 Word intake form caps the pre-abstract here


def col_letters(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def col_range(first, last):
    def num(c):
        v = 0
        for ch in c:
            v = v * 26 + ord(ch) - 64
        return v
    return [col_letters(i) for i in range(num(first), num(last) + 1)]


TAXONOMY = {"subject": (col_range("Y", "AH"), 10), "geography": (col_range("AI", "AM"), 5), "industry": (col_range("AN", "AW"), 10)}
TERM_RE = re.compile(r"^.+\s\d+$")

PRESETS = {
    "internal-2025": {"format": "jpeg", "specs": [("web-580", 580, None, None), ("landscape-700x470", 700, 470, None), ("landscape-750x500", 750, 500, 220), ("portrait-467x700", 467, 700, None)]},
    "hbp-2023": {"format": "png", "specs": [("web-580", 580, None, None), ("landscape-700x470", 700, 470, None), ("portrait-500x750", 500, 750, 240)]},
}
IMAGE_FORMATS = ("png", "jpeg", "webp", "gif")
NO_DENSITY = "no density tag in the file (viewers will assume 72 dpi)"


def norm(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


# ---------------------------------------------------------------- inventory

JUNK_NAME_RE = re.compile(r"(?i)(?:^|[ _.\-()])(draft|copy|old|backup|wip|tmp|temp)(?:$|[ _.\-()\d])|final[ _\-]*final|\bv\d+[ _\-]*final|copy of|\(\d+\)")
SECRET_NAME_RE = re.compile(r"(?i)password|passwd|credential|secret|token|api[_-]?key|id_rsa|id_ed25519")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def inventory(root):
    files, junk, secrets, unreadable = [], [], [], []
    for dp, dn, fn in os.walk(root, followlinks=False):
        dn.sort()
        for n in sorted(fn):
            p = os.path.join(dp, n)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if os.path.islink(p):
                junk.append({"path": rel, "why": "symbolic link (not followed)"})
                continue
            try:
                size = os.path.getsize(p)
                digest = sha256_file(p)
            except OSError as e:
                unreadable.append({"path": rel, "error": str(e)})
                continue
            files.append({"path": rel, "size": size, "sha256": digest})
            low = n.lower()
            why = []
            if n in (".DS_Store", "Thumbs.db", "desktop.ini") or n.startswith("._"):
                why.append("system file")
            if n.startswith("~$") or n.startswith(".~lock"):
                why.append("office lock file")
            if size == 0:
                why.append("zero-byte file")
            if JUNK_NAME_RE.search(os.path.splitext(n)[0]):
                why.append("working-copy style name")
            if why:
                junk.append({"path": rel, "why": "; ".join(why)})
            if low.startswith(".env") or low.endswith((".pem", ".key", ".p12", ".pfx")) or SECRET_NAME_RE.search(n):
                secrets.append({"path": rel, "why": "name looks like a secret or credential"})
    return files, junk, secrets, unreadable


# ---------------------------------------------------------------- xlsx

def _text_of(si):
    return "".join(t.text or "" for t in si.iter() if t.tag.endswith("}t") or t.tag == "t")


def read_xlsx(path):
    """Return ({sheet name: {cell address: value}}, error or None). Values are strings or floats."""
    sheets = {}
    try:
        with zipfile.ZipFile(path) as z:
            names = set(z.namelist())
            shared = []
            if "xl/sharedStrings.xml" in names:
                root = ET.fromstring(z.read("xl/sharedStrings.xml"))
                shared = [_text_of(si) for si in root.findall("{*}si")]
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            rels = {}
            if "xl/_rels/workbook.xml.rels" in names:
                for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")):
                    rels[r.get("Id")] = r.get("Target")
            rid_key = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
            for sh in wb.findall(".//{*}sheet"):
                target = rels.get(sh.get(rid_key), "")
                target = target.lstrip("/")
                if not target.startswith("xl/"):
                    target = "xl/" + target
                cells = {}
                if target in names:
                    for c in ET.fromstring(z.read(target)).findall(".//{*}c"):
                        addr, t = c.get("r"), c.get("t")
                        v = c.find("{*}v")
                        if t == "inlineStr":
                            val = _text_of(c.find("{*}is")) if c.find("{*}is") is not None else ""
                        elif v is None or v.text is None:
                            continue
                        elif t == "s":
                            val = shared[int(v.text)] if int(v.text) < len(shared) else ""
                        elif t in ("str", "e"):
                            val = v.text
                        elif t == "b":
                            val = "TRUE" if v.text == "1" else "FALSE"
                        else:
                            try:
                                val = float(v.text)
                            except ValueError:
                                val = v.text
                        if addr and val not in (None, ""):
                            cells[addr] = val
                sheets[sh.get("name")] = cells
    except (OSError, KeyError, ET.ParseError, zipfile.BadZipFile, ValueError) as e:
        return {}, f"{type(e).__name__}: {e}"
    return sheets, None


def split_addr(addr):
    m = re.match(r"^([A-Z]+)(\d+)$", addr)
    return (m.group(1), int(m.group(2))) if m else (None, None)


def check_workbook(path, rel):
    sheets, err = read_xlsx(path)
    out = {"path": rel, "error": err, "candidates": [], "cells": {}}
    if err:
        out["candidates"].append(f"Workbook could not be read ({err}).")
        return out
    out["sheets"] = list(sheets.keys())
    for need in ("Core&Avail", "Sheet1"):
        if need not in sheets:
            out["candidates"].append(f"Sheet '{need}' is missing.")
    core = sheets.get("Core&Avail", {})
    s1 = sheets.get("Sheet1", {})
    out["sheet1_cells"] = len(s1)
    if "Sheet1" in sheets and len(s1) < 10:
        out["candidates"].append("Sheet1 has almost no content; the reference lists look removed.")
    rows = {}
    for addr, val in core.items():
        c, r = split_addr(addr)
        if c and r and r > 1:
            rows.setdefault(r, {})[c] = val
    out["data_rows"] = sorted(rows.keys())
    if len(rows) != 1:
        out["candidates"].append(f"Core&Avail has {len(rows)} data rows (rows {sorted(rows)}); expected exactly 1.")
    row_no = sorted(rows)[0] if rows else 2
    row = rows.get(row_no, {})
    out["row"] = row_no
    for c, want in HEADERS.items():
        got = norm(core.get(f"{c}1"))
        if got != want:
            out["candidates"].append(f"Header {c}1 is '{got}', expected '{want}'. The template may have been altered.")
    get = lambda c: row.get(c)
    for c in HEADERS:
        if get(c) is not None:
            out["cells"][c] = get(c)
    blanks = [c for c in REQUIRED_CELLS if get(c) in (None, "")]
    out["blank_required"] = blanks
    for c in blanks:
        out["candidates"].append(f"Required cell {c}{row_no} ({HEADERS.get(c, c)}) is blank.")
    for c, limit in LIMITS.items():
        if isinstance(get(c), str) and len(get(c)) > limit:
            out["candidates"].append(f"{c}{row_no} has {len(get(c))} characters; the limit is {limit}.")
    if isinstance(get("K"), str) and len(get("K")) > INTAKE_FORM_LIMIT:
        out["candidates"].append(f"K{row_no} (short description) has {len(get('K'))} characters: it fits the page and the Excel template ({LIMITS['K']}) but not Harvard's intake form ({INTAKE_FORM_LIMIT}). Write it to {INTAKE_FORM_LIMIT} so it fits both.")
    j = get("J")
    if j is not None and not (isinstance(j, float) and j > 0):
        out["candidates"].append(f"J{row_no} (hours) is '{j}'; expected a number greater than 0.")
    for c, allowed, label in (("X", DISCIPLINES, "discipline"), ("G", PRODUCT_TYPES, "product type"), ("I", AVAILABILITY, "availability"), ("B", PLAYER_TYPES, "player type")):
        if get(c) is not None and str(get(c)) not in allowed:
            out["candidates"].append(f"{c}{row_no} '{get(c)}' is not an exact match to the {label} list.")
    out["taxonomy_counts"] = {}
    for key, (cols, maximum) in TAXONOMY.items():
        filled = [c for c in cols if get(c) not in (None, "")]
        out["taxonomy_counts"][key] = len(filled)
        if not filled:
            out["candidates"].append(f"No {key} terms are filled ({cols[0]} to {cols[-1]}).")
        if len(filled) > maximum:
            out["candidates"].append(f"{len(filled)} {key} terms; the maximum is {maximum}.")
        values = [str(get(c)) for c in filled]
        for c in filled:
            if not TERM_RE.match(str(get(c))):
                out["candidates"].append(f"{c}{row_no} '{get(c)}' does not look like '<label> <TERM_UID>'.")
        if len(set(values)) != len(values):
            out["candidates"].append(f"Duplicate {key} terms.")
        idx = [cols.index(c) for c in filled]
        if idx and idx != list(range(len(idx))):
            out["candidates"].append(f"{key} terms leave a gap between {cols[0]} and {cols[-1]}.")
    if get("BH") is not None and get("BG") is not None:
        out["candidates"].append(f"BG{row_no} (Alt ID Type) is '{get('BG')}'; it should stay blank. The LTI code goes in BH.")
    for c in ("BI", "BJ"):
        if get(c) is not None and str(get(c)) not in ("Y", "N"):
            out["candidates"].append(f"{c}{row_no} is '{get(c)}'; expected Y or N.")
    for c in BLANK_CELLS:
        if c != "BG" and get(c) not in (None, ""):
            out["candidates"].append(f"{c}{row_no} ({norm(core.get(c + '1'))}) is filled ('{get(c)}') but is meant to stay blank (Harvard assigns it).")
    out["author_cells"] = {c: get(c) for c in AUTHOR_CELLS if get(c) not in (None, "")}
    if not out["author_cells"]:
        out["candidates"].append("All author name cells (O to W) are empty. They are never filled from the authors text: enter them by hand in the 'Excel author names' fold-out and export again.")
    elif not all(get(c) for c in ("O", "Q")):
        out["candidates"].append("Author 1 first or last name is blank.")
    out["title_cells"] = {"A": get("A"), "E": get("E")}
    if get("E") or get("A"):
        out["candidates"] += title_form_candidates("Workbook title", get("E") or get("A"))
    if get("A") is not None and get("E") is not None and norm(get("A")) != norm(get("E")):
        out["candidates"].append("A (Sim) and E (Full Title) differ; the export writes the same title in both.")
    out["lti"] = get("BH")
    return out


# ---------------------------------------------------------------- images

def sniff_image(data):
    """Return dict(format, width, height, dpi (tuple or None), density_note)."""
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        dpi, pos = None, 8
        while pos + 8 <= len(data):
            ln, typ = struct.unpack(">I4s", data[pos:pos + 8])
            if typ == b"pHYs" and ln >= 9 and pos + 17 <= len(data):
                x, y, unit = struct.unpack(">IIB", data[pos + 8:pos + 17])
                if unit == 1:
                    dpi = (round(x * 0.0254), round(y * 0.0254))
                break
            if typ in (b"IDAT", b"IEND"):
                break
            pos += 12 + ln
        return {"format": "png", "width": w, "height": h, "dpi": dpi, "density_note": "" if dpi else NO_DENSITY}
    if data[:3] == b"\xff\xd8\xff":
        pos, w, h, dpi, note, exif_dpi = 2, None, None, None, "", None
        while pos + 4 <= len(data):
            if data[pos] != 0xFF:
                pos += 1
                continue
            marker = data[pos + 1]
            if marker == 0xFF:
                pos += 1
                continue
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                pos += 2
                continue
            if marker == 0xD9:
                break
            ln = struct.unpack(">H", data[pos + 2:pos + 4])[0]
            seg = data[pos + 4:pos + 2 + ln]
            if marker == 0xE0 and seg[:5] == b"JFIF\x00" and len(seg) >= 12:
                units, xd, yd = struct.unpack(">BHH", seg[7:12])
                if units == 1:
                    dpi = (xd, yd)
                elif units == 2:
                    dpi = (round(xd * 2.54), round(yd * 2.54))
            elif marker == 0xE1 and seg[:6] == b"Exif\x00\x00":
                exif_dpi = read_exif_dpi(seg[6:])
            elif marker in range(0xC0, 0xD0) and marker not in (0xC4, 0xC8, 0xCC) and len(seg) >= 5:
                h, w = struct.unpack(">HH", seg[1:5])
                break
            pos += 2 + ln
        if w is None:
            return {"format": "jpeg", "width": None, "height": None, "dpi": None, "density_note": "size not read"}
        if exif_dpi and (dpi is None or dpi == (1, 1)):
            dpi = exif_dpi
        if dpi is None:
            note = NO_DENSITY
        return {"format": "jpeg", "width": w, "height": h, "dpi": dpi, "density_note": note}
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return {"format": "webp", "width": None, "height": None, "dpi": None, "density_note": "size and density not read for WebP"}
    if data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        w, h = struct.unpack("<HH", data[6:10])
        return {"format": "gif", "width": w, "height": h, "dpi": None, "density_note": "no density in GIF"}
    return None


def read_exif_dpi(tiff):
    try:
        order = "<" if tiff[:2] == b"II" else ">" if tiff[:2] == b"MM" else None
        if not order:
            return None
        ifd = struct.unpack(order + "I", tiff[4:8])[0]
        n = struct.unpack(order + "H", tiff[ifd:ifd + 2])[0]
        xr, unit = None, 2
        for i in range(n):
            e = tiff[ifd + 2 + 12 * i: ifd + 14 + 12 * i]
            tag, typ, cnt = struct.unpack(order + "HHI", e[:8])
            if tag == 0x011A and typ == 5:
                off = struct.unpack(order + "I", e[8:12])[0]
                num, den = struct.unpack(order + "II", tiff[off:off + 8])
                xr = num / den if den else None
            elif tag == 0x0128:
                unit = struct.unpack(order + "H", e[8:10])[0]
        if xr:
            v = round(xr * 2.54) if unit == 3 else round(xr)
            return (v, v)
    except (struct.error, IndexError):
        return None
    return None


def check_covers(root, files):
    images = []
    for f in files:
        try:
            with open(os.path.join(root, f["path"]), "rb") as fh:
                data = fh.read(4 * 1024 * 1024)
        except OSError:
            continue
        info = sniff_image(data)
        if info:
            info = dict(info)
            info["path"] = f["path"]
            info["ext"] = os.path.splitext(f["path"])[1].lower()
            images.append(info)
    out = {"images": images, "presets": {}, "candidates": []}
    if not images:
        out["candidates"].append("No image files found (no cover or cover exports in the package).")
        return out
    for pname, preset in PRESETS.items():
        matched, missing, wrong, used = [], [], [], set()
        for sname, w, h, dpi in preset["specs"]:
            size_ok = [i for i in images if i["width"] == w and (h is None or i["height"] == h)]
            if h is None:
                size_ok = [i for i in size_ok if i["width"] == w]
            exact = [i for i in size_ok if i["format"] == preset["format"]]
            if not size_ok:
                missing.append(f"{sname}: no image {w}" + (f"x{h}" if h else " wide"))
                continue
            if not exact:
                wrong.append(f"{sname}: {size_ok[0]['path']} is {size_ok[0]['format']}, expected {preset['format']}")
                continue
            img = exact[0]
            used.add(img["path"])
            if dpi:
                if img["dpi"] is None:
                    wrong.append(f"{sname}: {img['path']} has {NO_DENSITY[0].lower() + NO_DENSITY[1:]}; expected {dpi} dpi")
                elif abs(img["dpi"][0] - dpi) > 1:
                    wrong.append(f"{sname}: {img['path']} is {img['dpi'][0]} dpi, expected {dpi}")
                else:
                    matched.append(sname)
                    continue
            else:
                matched.append(sname)
                continue
        out["presets"][pname] = {"matched": matched, "missing": missing, "wrong": wrong, "files": sorted(used), "complete": not missing and not wrong}
    complete = [p for p, v in out["presets"].items() if v["complete"]]
    touched = [p for p, v in out["presets"].items() if v["files"]]
    out["complete_presets"] = complete
    if not complete:
        out["candidates"].append("No preset is satisfied fully by the images found: " + ", ".join(f"{p}: {len(v['matched'])} of {len(PRESETS[p]['specs'])} matched" for p, v in out["presets"].items()) + ".")
    if len(complete) == 2:
        out["candidates"].append("Both presets are satisfied; the package should hold one agreed set.")
    jpg_used = {i["path"] for i in images if i["format"] == "jpeg" and i["path"] in out["presets"]["internal-2025"]["files"]}
    png_used = {i["path"] for i in images if i["format"] == "png" and i["path"] in out["presets"]["hbp-2023"]["files"]}
    if jpg_used and png_used and len(complete) != 2:
        out["candidates"].append("Mixed presets: files match the 2025 JPG set (" + ", ".join(sorted(jpg_used)) + ") and the 2023 PNG set (" + ", ".join(sorted(png_used)) + "). Keep one agreed set.")
    for i in images:
        if i["ext"] in (".jpg", ".jpeg") and i["format"] != "jpeg" or i["ext"] == ".png" and i["format"] != "png":
            out["candidates"].append(f"{i['path']} has extension {i['ext']} but its bytes are {i['format']}.")
    return out


# ---------------------------------------------------------------- formats and Office files

ALLOWED_EXT = (".pdf", ".docx", ".pptx", ".xlsx", ".jpg", ".jpeg", ".png", ".mp4", ".vtt", ".srt")
NOISE_NAMES = (".DS_Store", "Thumbs.db", "desktop.ini")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def is_noise(name):
    return name in NOISE_NAMES or name.startswith(("._", "~$", ".~lock"))


def check_formats(files):
    out = {"not_sendable": [], "candidates": []}
    for f in files:
        name = os.path.basename(f["path"])
        ext = os.path.splitext(name)[1].lower()
        if ":" in name:
            out["candidates"].append(f"{f['path']}: the file name contains a colon; file names never do (rename it, for example with a dash).")
        if is_noise(name) or ext in ALLOWED_EXT:
            continue
        out["not_sendable"].append(f["path"])
        out["candidates"].append(f"{f['path']}: not a format to send: keep in the working folder or convert (extension {ext or 'none'}; the pack holds PDF, DOCX, PPTX, XLSX, JPG or PNG, and MP4 with VTT or SRT captions).")
    return out


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def read_core(z):
    info = {"title": None, "lang": None}
    if "docProps/core.xml" in z.namelist():
        for el in ET.fromstring(z.read("docProps/core.xml")):
            t = _local(el.tag)
            if t in ("title", "language"):
                info["title" if t == "title" else "lang"] = (el.text or "").strip() or None
    return info


def read_docx(path):
    """Return dict(error, title, lang, paragraphs [{style, heading, text, urls}], lines, cells)."""
    out = {"error": None, "title": None, "lang": None, "paragraphs": [], "lines": [], "cells": []}
    try:
        with zipfile.ZipFile(path) as z:
            core = read_core(z)
            out["title"], out["lang"] = core["title"], core["lang"]
            names = z.namelist()
            style_names, default_lang = {}, None
            if "word/styles.xml" in names:
                st = ET.fromstring(z.read("word/styles.xml"))
                for s in st.findall(f"{W}style"):
                    nm = s.find(f"{W}name")
                    style_names[s.get(f"{W}styleId")] = nm.get(f"{W}val") if nm is not None else ""
                lang = st.find(f"{W}docDefaults/{W}rPrDefault/{W}rPr/{W}lang")
                default_lang = lang.get(f"{W}val") if lang is not None else None
            if not out["lang"]:
                out["lang"] = default_lang
            targets = {}
            if "word/_rels/document.xml.rels" in names:
                for r in ET.fromstring(z.read("word/_rels/document.xml.rels")):
                    targets[r.get("Id")] = r.get("Target")
            body = ET.fromstring(z.read("word/document.xml")).find(f"{W}body")
    except (OSError, KeyError, ET.ParseError, zipfile.BadZipFile, ValueError) as e:
        out["error"] = f"{type(e).__name__}: {e}"
        return out

    def para(p):
        ppr = p.find(f"{W}pPr")
        sid = ppr.find(f"{W}pStyle").get(f"{W}val") if ppr is not None and ppr.find(f"{W}pStyle") is not None else None
        sname = style_names.get(sid, sid or "")
        outline = ppr is not None and ppr.find(f"{W}outlineLvl") is not None
        text = "".join((t.text or "") if _local(t.tag) == "t" else " " for t in p.iter() if _local(t.tag) in ("t", "tab"))
        urls = [targets[h.get(f"{R}id")] for h in p.iter(f"{W}hyperlink") if h.get(f"{R}id") in targets]
        heading = bool(re.match(r"(?i)heading\s*\d", sname or "") or re.match(r"(?i)heading\s*\d", sid or "") or outline)
        d = {"style": sname or sid or "", "heading": heading, "text": text.strip(), "urls": urls}
        out["paragraphs"].append(d)
        return d

    for el in (body if body is not None else []):
        if _local(el.tag) == "p":
            d = para(el)
            out["lines"].append(d["text"])
            out["cells"].append(d["text"])
        elif _local(el.tag) == "tbl":
            for tr in el.iter(f"{W}tr"):
                row = []
                for tc in tr.findall(f"{W}tc"):
                    row.append(" ".join(para(p)["text"] for p in tc.iter(f"{W}p")).strip())
                out["lines"].append(" | ".join(row))
                out["cells"] += row
    return out


def sheet_start(cells):
    """Return the address of the top-left used cell of a sheet, or None when it is empty."""
    pos = []
    for a in cells:
        c, r = split_addr(a)
        if c:
            n = 0
            for ch in c:
                n = n * 26 + ord(ch) - 64
            pos.append((r, n))
    if not pos:
        return None
    return f"{col_letters(min(n for _, n in pos))}{min(r for r, _ in pos)}"


def check_office(root, files, summary_path):
    out = {"files": [], "candidates": []}
    for f in files:
        ext = os.path.splitext(f["path"])[1].lower()
        if ext not in (".docx", ".pptx", ".xlsx") or is_noise(os.path.basename(f["path"])):
            continue
        p = os.path.join(root, f["path"])
        entry = {"path": f["path"], "kind": ext[1:]}
        out["files"].append(entry)
        if ext == ".docx":
            d = read_docx(p)
            if d["error"]:
                out["candidates"].append(f"{f['path']} could not be read as a Word document ({d['error']}).")
                continue
            entry.update(title=d["title"], lang=d["lang"], headings=sum(1 for x in d["paragraphs"] if x["heading"]))
            if f["path"] != summary_path:
                if not d["title"]:
                    out["candidates"].append(f"{f['path']}: no document title in the file properties.")
                if not entry["headings"]:
                    out["candidates"].append(f"{f['path']}: no heading-styled paragraph (no real headings).")
        else:
            try:
                with zipfile.ZipFile(p) as z:
                    core = read_core(z)
            except (OSError, ET.ParseError, zipfile.BadZipFile) as e:
                out["candidates"].append(f"{f['path']} could not be read ({type(e).__name__}: {e}).")
                continue
            entry.update(title=core["title"], lang=core["lang"])
            if ext == ".xlsx":
                sheets, err = read_xlsx(p)
                if err:
                    out["candidates"].append(f"{f['path']} could not be read as a workbook ({err}).")
                    continue
                entry["sheet_starts"] = {}
                for name, cells in sheets.items():
                    start = sheet_start(cells)
                    entry["sheet_starts"][name] = start
                    if start and start != "A1":
                        out["candidates"].append(f"{f['path']}: sheet '{name}' used range starts at {start}, not A1 (Harvard needs Excel resources to start at cell A1).")
    return out


TITLE_PREFIX = "LiveCase Simulation: "


def title_form_candidates(label, title):
    t = norm(title)
    if not t:
        return []
    if not t.startswith(TITLE_PREFIX):
        return [f"{label} '{t}' does not start with 'LiveCase Simulation: ' (Harvard's title form is 'LiveCase Simulation: <short title>')."]
    if ":" in t[len(TITLE_PREFIX):]:
        return [f"{label} '{t}' has a second colon (a clock time such as 9:00 or a ratio counts); Harvard's form allows only the first and a dash is acceptable. Do not rewrite it: the owner chooses the wording (for example '9 am' or a dash form), recorded as an open item."]
    return []


# ---------------------------------------------------------------- PDFs and reports

REPORT_NAME_RE = re.compile(r"(?i)accessibility[ _\-]*report|(?<![a-z])pac(?![a-z])")


def name_key(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def check_pdfs(root, files, wroot=None, wfiles=()):
    out = {"pdfs": [], "report_pdfs": [], "reports": [], "candidates": [], "working_checked": bool(wroot)}
    for f in files:
        low = f["path"].lower()
        if not low.endswith(".pdf"):
            continue
        p = os.path.join(root, f["path"])
        try:
            with open(p, "rb") as fh:
                data = fh.read(60 * 1024 * 1024)
        except OSError:
            continue
        entry = {"path": f["path"], "sha256": f["sha256"], "size": f["size"], "magic_ok": b"%PDF-" in data[:1024]}
        if not entry["magic_ok"]:
            out["candidates"].append(f"{f['path']} does not start with %PDF-.")
        if REPORT_NAME_RE.search(os.path.basename(f["path"])):
            out["report_pdfs"].append(entry)  # a report PDF needs no report of its own
            continue
        entry["lang"] = bool(re.search(rb"/Lang\s*[(<]", data))
        entry["marked"] = bool(re.search(rb"/MarkInfo\s*<<[^>]*?/Marked\s+true", data, re.S))
        entry["title"] = bool(re.search(rb"/Title\s*[(<]", data))
        entry["mtime"] = os.path.getmtime(p)
        out["pdfs"].append(entry)
    for f in wfiles:
        if not f["path"].lower().endswith(".json") or f["size"] >= 5 * 1024 * 1024:
            continue
        try:
            with open(os.path.join(wroot, f["path"]), encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and "sha256" in data and "machinePassed" in data:
            out["reports"].append({"path": f["path"], "sha256": data.get("sha256"), "machinePassed": data.get("machinePassed"), "failedRules": data.get("failedRules"), "failedChecks": data.get("failedChecks"), "issues": data.get("issues") if isinstance(data.get("issues"), list) else [], "profile": data.get("profile"), "engine": data.get("engine"), "checkedAt": data.get("checkedAt"), "document": data.get("document"), "humanReviewRequired": data.get("humanReviewRequired")})
    if not out["pdfs"]:
        out["candidates"].append("No teaching-note PDF: the pack contains no deliverable PDF at all.")
    by_hash = {}
    for r in out["reports"]:
        by_hash.setdefault(r["sha256"], []).append(r)
    pdf_hashes = {e["sha256"] for e in out["pdfs"]}
    where = "" if out["working_checked"] else " (no --working folder was given, so checker JSON reports were not looked for)"
    for e in out["pdfs"]:
        base = name_key(os.path.splitext(os.path.basename(e["path"]))[0])
        e["pac_reports"] = [r["path"] for r in out["report_pdfs"] if base and base in name_key(os.path.basename(r["path"]))]
        e["reports"] = [r["path"] for r in by_hash.get(e["sha256"], [])]
        e["stale_reports"] = [r["path"] for r in out["reports"] if r["sha256"] != e["sha256"] and r["sha256"] not in pdf_hashes and r.get("document") and norm(os.path.basename(str(r["document"]))).lower() == os.path.basename(e["path"]).lower()]
        for rp in e["pac_reports"]:
            rm = os.path.getmtime(os.path.join(root, rp))
            if rm + 1 < e["mtime"]:
                out["candidates"].append(f"{rp} is older than {e['path']}: the report must be re-run and re-sent whenever the PDF changes, even for a page-number fix.")
        if e["stale_reports"]:
            out["candidates"].append(f"{e['path']} has a stale checker report: {', '.join(e['stale_reports'])} (working folder) names this file but its sha256 does not match these bytes.")
        if not e["pac_reports"] and not e["reports"] and not e["stale_reports"]:
            out["candidates"].append(f"{e['path']} has no accessibility report: no report PDF in the pack named after it with 'accessibility report' or 'PAC', and no checker JSON in the working folder whose sha256 matches these bytes{where}.")
        for tag, label in (("lang", "/Lang"), ("marked", "/MarkInfo with Marked true"), ("title", "/Title")):
            if not e[tag]:
                out["candidates"].append(f"{e['path']}: {label} not found in uncompressed bytes (candidate only; object streams can hide it).")
    for r in out["reports"]:
        if r["sha256"] not in pdf_hashes and not any(r["path"] in e["stale_reports"] for e in out["pdfs"]):
            out["candidates"].append(f"{r['path']} (working folder) matches no PDF in the pack (stale after an edit, or its PDF is missing).")
        if r["machinePassed"] is not True:
            out["candidates"].append(f"{r['path']} has machinePassed {r['machinePassed']}: {r['failedRules']} rules failed, {r['failedChecks']} failed checks.")
        if r.get("humanReviewRequired") is not True:
            out["candidates"].append(f"{r['path']}: humanReviewRequired is {r.get('humanReviewRequired')}; expected true in a server report. Check where this file came from.")
    return out


# ---------------------------------------------------------------- copyright register

def check_register(wroot, wfiles, files):
    out = {"files": [], "candidates": [], "pack_register": [], "working_checked": bool(wroot)}
    out["pack_register"] = [f["path"] for f in files if f["path"].lower().endswith(".xlsx") and re.search(r"(?i)copyright|credits|register", os.path.basename(f["path"])) and not re.match(r"(?i)LiveCase_Metadata_", os.path.basename(f["path"]))]
    for f in wfiles:
        name = os.path.basename(f["path"])
        if not re.match(r"(?i)LiveCase_Copyright_Register_.*\.csv$", name):
            continue
        try:
            with open(os.path.join(wroot, f["path"]), encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.reader(fh))
        except (OSError, UnicodeDecodeError, csv.Error) as e:
            out["candidates"].append(f"{f['path']} could not be read ({e}).")
            continue
        header = rows[0] if rows else []
        entry = {"path": f["path"], "rows": max(len(rows) - 1, 0), "problems": []}
        idx = {h: i for i, h in enumerate(header)}
        for need in ("Alt text", "Copyright / attribution", "Permission evidence URL"):
            if need not in idx:
                out["candidates"].append(f"{f['path']}: column '{need}' not found.")
        for n, row in enumerate(rows[1:], 2):
            missing = [h for h in ("Alt text", "Copyright / attribution", "Permission evidence URL") if h in idx and not (row[idx[h]].strip() if idx[h] < len(row) else "")]
            if missing:
                label = row[idx["Asset"]] if "Asset" in idx and idx["Asset"] < len(row) else f"row {n}"
                entry["problems"].append({"row": n, "asset": label, "missing": missing})
                out["candidates"].append(f"{f['path']} row {n} ({label}): missing " + ", ".join(missing) + ".")
        out["files"].append(entry)
    if out["files"] and not out["pack_register"]:
        out["candidates"].append("A copyright register CSV is in the working folder but the pack has no copyright and credits register XLSX (render the register to XLSX for the pack).")
    return out


# ---------------------------------------------------------------- submission summary (Word) and draft email

AMOUNT_RE = re.compile(r"(?i)\$\s?\d(?:[\d,]*\d)?(?:\.\d+)?|\bUSD\s?\d(?:[\d,]*\d)?(?:\.\d+)?|\b\d(?:[\d,]*\d)?(?:\.\d+)?\s?USD\b")
LTI_UNSET = {"not", "none", "tbd", "n/a", "na", "pending", "unknown", "missing", "to"}
PRICE_LABEL_RE = re.compile(r"(?i)\bprices?\b|per seat|degree")
NOT_PROVIDED_RE = re.compile(r"(?i)not provided|\bTBD\b|to be (?:confirmed|agreed|decided)|not yet (?:provided|agreed|confirmed)|\bunknown\b")
OPEN_TEXT_RE = re.compile(r"(?i)open items?|outstanding|unresolved|\bTBD\b|\bTODO\b|not provided|to be (?:confirmed|agreed|decided)|not yet (?:provided|agreed|confirmed)")
FILE_TOKEN_RE = re.compile(r"[^\s|,;()\[\]<>\"']+\.(?:pdf|docx|pptx|xlsx|jpe?g|png|mp4|vtt|srt)\b", re.I)
WHOLE_FILE_RE = re.compile(r"^[^|<>]{1,150}\.(?:pdf|docx|pptx|xlsx|jpe?g|png|mp4|vtt|srt)$", re.I)
URL_RE = re.compile(r"https?://[^\s<>()\[\]\"']+[^\s<>()\[\]\"'.,;:!?]")


def extract_lti(text):
    res = {"mentioned": bool(re.search(r"(?i)\blti\b", text)), "value": None, "not_set": None}
    m = re.search(r"(?i)\blti\b[^\n:|]{0,40}[:|][ \t]*([^\n|]*)", text)
    rest = norm(m.group(1)) if m else ""
    if m and not rest:
        rest = next((norm(ln.split("|")[0]) for ln in text[m.end():].split("\n") if norm(ln)), "")
    bracket = re.match(r"\[[^\]\n]*\]", rest)  # a bracketed placeholder is kept whole
    first = re.match(r"`?([^\s`<>(),;]+)", rest)
    token = first.group(1).rstrip(".") if first else ""
    if bracket:
        res["not_set"] = bracket.group(0)
    elif token and token.lower() not in LTI_UNSET:
        res["value"] = token
    elif m:
        res["not_set"] = clip(rest, 80) or "(empty)"
    return res


def lti_candidates(res, where):
    if res["not_set"]:
        return [f"LTI code is recorded as not set in {where} ('{res['not_set']}')."]
    if not res["value"] and res["mentioned"]:
        return [f"LTI is mentioned in {where} but no 'LTI ...: <code>' line was found."]
    if not res["mentioned"]:
        return [f"No LTI integration code appears in {where}."]
    return []


DRAFT_PREFIX_RE = re.compile(r"(?i)^\s*draft\b[\s:\-\u2013\u2014]*")


def clip(text, n=120):
    """Shorten quoted text at a word boundary with an ellipsis; a bracketed placeholder is never cut."""
    t = norm(text)
    if len(t) <= n:
        return t
    cut = t[:n - 3]
    if not t[n - 3].isspace() and " " in cut:
        cut = cut[:cut.rfind(" ")]  # never end mid-token
    if cut.count("[") > cut.count("]"):
        i = cut.rfind("[")
        close = t.find("]", i)
        cut = t[:close + 1] if 0 <= close - i < 100 else cut[:i]
    return cut.rstrip(" ,;:|-") + "..."


BRACKET_RE = re.compile(r"\[([^\[\]\n]*)\]")
PLACEHOLDER_RE = re.compile(r"(?i)not provided|\bTBD\b|to be confirmed")
LABEL_VALUE_RE = re.compile(r"^\s*(?:[-\u2022*]\s*)?([^:|\[\]]{1,60}?)\s*:\s*(.+)$")


def placeholder_labels(text, words=PLACEHOLDER_RE):
    """Labels (the text before the colon) of bracketed placeholders whose text matches `words`, each once."""
    names = []
    for inner in BRACKET_RE.findall(text):
        if not words.search(inner):
            continue
        label = norm(inner.split(":", 1)[0])
        if label and label.lower() not in [x.lower() for x in names]:
            names.append(clip(label, 60))
    return names


def not_provided_fields(lines, headings=()):
    """Field names of 'Label: value' lines, two-cell table rows and bracketed placeholders whose value says 'not provided'.

    Headings and status bullets (such as 'Open items, in short: ...') are skipped, and a value like
    'to be agreed with Harvard' is not a hit."""
    names = []

    def add(n):
        n = norm(n)
        if n and n.lower() not in [x.lower() for x in names]:
            names.append(n)

    heading_set = {norm(h) for h in headings}
    np = re.compile(r"(?i)not provided")
    for ln in lines:
        if norm(ln) in heading_set or not np.search(ln):
            continue
        for n in placeholder_labels(ln, np):
            add(n)
        bare = BRACKET_RE.sub("", ln)
        if " | " in bare:
            cells = [c.strip() for c in bare.split(" | ")]
            if len(cells) == 2 and np.search(cells[1]) and cells[0]:
                add(cells[0])
            continue
        for sentence in re.split(r"(?<=[.;])\s+", bare):
            m = LABEL_VALUE_RE.match(sentence)
            if m and np.search(m.group(2)) and "," not in m.group(1) and not re.search(r"(?i)open items?|status", m.group(1)):
                add(m.group(1))
    return names


def check_summary(root, files, workbook, wroot=None, wfiles=()):
    out = {"candidates": [], "found": False, "draft": False}
    at_root = [f for f in files if "/" not in f["path"] and f["path"].lower().endswith(".docx") and not is_noise(f["path"])]
    pick = [f for f in at_root if re.search(r"(?i)summary", f["path"])] or at_root
    base = root
    if not pick and wroot:
        drafts = [f for f in wfiles if f["path"].lower().endswith(".docx") and re.search(r"(?i)summary", os.path.basename(f["path"]))]
        if drafts:
            pick, base = drafts[:1], wroot
            out["draft"] = True
            out["candidates"].append("Draft summary in the working folder: the pack is not ready to send.")
    if not pick:
        out["candidates"].append("No submission summary: no DOCX at the pack root (expected 'Submission summary.docx').")
        return out
    path = pick[0]["path"]
    out.update(found=True, path=("working folder: " if out["draft"] else "") + path)
    d = read_docx(os.path.join(base, path))
    if d["error"]:
        out["candidates"].append(f"{path} could not be read as a Word document ({d['error']}).")
        return out
    text = "\n".join(d["lines"])
    out["title"], out["lang"] = d["title"], d["lang"]
    out["headings"] = sum(1 for p in d["paragraphs"] if p["heading"])
    if not d["title"]:
        out["candidates"].append(f"{path}: no document title in the file properties.")
    if not out["headings"]:
        out["candidates"].append(f"{path}: no heading-styled paragraph (no real headings).")
    shown = d["title"] or next((p["text"] for p in d["paragraphs"] if p["style"].lower() == "title"), "")
    out["title_form"] = shown
    out["candidates"] += title_form_candidates("Summary title", DRAFT_PREFIX_RE.sub("", shown) if out["draft"] else shown)
    out["not_provided_fields"] = not_provided_fields(d["lines"], [p["text"] for p in d["paragraphs"] if p["heading"]])
    quiet = out["draft"] and bool(out["not_provided_fields"])  # one consolidated candidate instead of one per sentence
    if out["draft"] and out["not_provided_fields"]:
        out["candidates"].append("Draft summary says 'not provided' for: " + ", ".join(out["not_provided_fields"]) + ".")
    if out["draft"]:
        existing = set()
    else:
        existing = {f["path"] for f in files}
    refs = set()
    bases = {os.path.basename(p).lower() for p in existing}
    for ln in d["lines"]:
        for cell in ln.split(" | "):
            c = cell.strip()
            if WHOLE_FILE_RE.match(c) and "://" not in c and ": " not in c:
                refs.add(c)  # a whole cell or list item that is a file name (may contain spaces)
            else:
                refs.update(t for t in FILE_TOKEN_RE.findall(c) if "://" not in t and not any(b.endswith(t.lower()) for b in bases))
    out["missing_refs"] = [] if out["draft"] else sorted(r for r in refs if os.path.normpath(r).replace(os.sep, "/") not in existing and os.path.basename(r).lower() not in bases)
    for r in out["missing_refs"]:
        out["candidates"].append(f"The summary names '{r}', which is not in the pack.")
    low = text.lower()
    out["unmentioned"] = [] if out["draft"] else [f["path"] for f in files if f["path"] != path and not is_noise(os.path.basename(f["path"])) and f["path"].lower() not in low and os.path.basename(f["path"]).lower() not in low]
    for p in out["unmentioned"]:
        out["candidates"].append(f"'{p}' is in the pack but not named in the summary.")
    out["prices"] = [norm(m.group(0)) for m in AMOUNT_RE.finditer(text)]
    out["price_not_provided"] = [clip(ln) for ln in d["lines"] if PRICE_LABEL_RE.search(ln) and NOT_PROVIDED_RE.search(ln)]
    if not out["draft"]:
        for ln in out["price_not_provided"]:
            out["candidates"].append(f"Price not provided: the summary says '{ln}'. Never estimate; the pack is not sent while a price is open.")
    if len(out["prices"]) < 2 and not out["price_not_provided"] and not quiet:
        out["candidates"].append(f"{len(out['prices'])} USD price amount(s) in the summary; expected a degree and a non-degree pair (an amount such as $12, USD 12 or 12 USD).")
    lti = extract_lti(text)
    out["lti_mentioned"], out["lti_value"], out["lti_not_set"] = lti["mentioned"], lti["value"], lti["not_set"]
    if not quiet:
        out["candidates"] += lti_candidates(lti, "the summary")
    urls = []
    for i, p in enumerate(d["paragraphs"]):
        if re.search(r"(?i)demo|join|launch", p["text"]):
            for q in d["paragraphs"][i:i + 2]:
                urls += q["urls"] + URL_RE.findall(q["text"])
    for ln in d["lines"]:
        if re.search(r"(?i)demo|join link", ln):
            urls += URL_RE.findall(ln)
    out["demo_links"] = sorted(set(urls))
    if not out["demo_links"] and not quiet:
        out["candidates"].append("No demo or join link found next to a 'demo', 'join' or 'launch' label in the summary.")
    out["open_text"] = [clip(ln) for ln in d["lines"] if OPEN_TEXT_RE.search(ln) and not (ln and NOT_PROVIDED_RE.search(ln) and out["draft"])]
    if out["open_text"] and not out["draft"]:
        out["candidates"].append("The summary holds open-item text (" + " | ".join(out["open_text"][:5]) + "). The pack is not sent while required items are open, and open items go to the owner, not to Harvard.")
    vm = re.search(r"(?i)(?:version|revision)[^\n]{0,40}|\bv\d[\w.\-]*", text)
    out["version_text"] = norm(vm.group(0)) if vm else None
    if not vm and not quiet:
        out["candidates"].append("No version or revision appears in the summary.")
    for wb in workbook:
        row = wb.get("cells", {})
        title = row.get("E") or row.get("A")
        if title and norm(title).lower() not in norm(text).lower():
            out["candidates"].append(f"Workbook title '{title}' does not appear in the summary.")
        if wb.get("lti") and str(wb["lti"]).lower() not in low and not quiet:
            out["candidates"].append(f"Workbook LTI code '{wb['lti']}' (BH) does not appear in the summary.")
    return out


EMAIL_PLACEHOLDER_RE = re.compile(r"(?i)[\[<{(]\s*[^\]>})\n]*(?:shared\s+)?(?:folder|pack)[^\]>})\n]*link[^\]>})\n]*[\]>})]")


def check_email(wroot, wfiles):
    out = {"found": False, "candidates": [], "working_checked": bool(wroot), "not_provided_fields": []}
    if not wroot:
        return out
    named = [f for f in wfiles if re.search(r"(?i)email", os.path.basename(f["path"]))]
    docx_files = [f for f in named if f["path"].lower().endswith(".docx")]
    text_files = [f for f in named if f["path"].lower().endswith((".txt", ".eml", ".md"))]
    if not docx_files and not text_files:
        out["candidates"].append("No draft submission email in the working folder (expected a Word file with 'email' in its name, for example 'Draft submission email.docx').")
        return out
    pick = (docx_files or text_files)[0]
    out.update(found=True, path=pick["path"])
    try:
        if docx_files:
            d = read_docx(os.path.join(wroot, pick["path"]))
            if d["error"]:
                out["candidates"].append(f"{pick['path']} could not be read as a Word document ({d['error']}).")
                return out
            lines, text = d["lines"], "\n".join(d["lines"])
            for p_ in d["paragraphs"]:
                for u in p_["urls"]:
                    if u not in text:
                        text += "\n" + u
        else:
            with open(os.path.join(wroot, pick["path"]), encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            lines = text.split("\n")
            out["candidates"].append(f"The draft email is a text file ({pick['path']}): save it as a Word document in the working folder.")
    except OSError as e:
        out["candidates"].append(f"{pick['path']} could not be read ({e}).")
        return out
    out["not_provided_fields"] = placeholder_labels(text)  # only bracketed placeholders count
    names = " ".join(out["not_provided_fields"]).lower()  # and only they stand in for a missing item
    covered = lambda pat: bool(re.search(pat, names))
    out["prices"] = [norm(m.group(0)) for m in AMOUNT_RE.finditer(text)]
    if len(out["prices"]) < 2 and not covered(r"price|degree"):
        out["candidates"].append(f"{len(out['prices'])} USD price amount(s) in the draft email; expected a degree and a non-degree pair.")
    lti = extract_lti(text)
    out["lti_value"], out["lti_mentioned"], out["lti_not_set"] = lti["value"], lti["mentioned"], lti["not_set"]
    if not covered(r"\blti\b"):
        out["candidates"] += lti_candidates(lti, "the draft email")
    out["folder_urls"] = [u for ln in text.split("\n") if not re.search(r"(?i)demo|join", ln) for u in URL_RE.findall(ln)]
    out["folder_placeholder"] = bool(EMAIL_PLACEHOLDER_RE.search(text))
    if not out["folder_urls"] and not out["folder_placeholder"] and not covered(r"folder|pack|link"):
        out["candidates"].append("The draft email has no shared folder link (a URL or a placeholder such as [shared folder link]).")
    demo = [ln for ln in text.split("\n") if re.search(r"(?i)demo|join", ln)]
    out["demo_lines"] = [clip(ln) for ln in demo if URL_RE.search(ln) or re.search(r"[\[<{][^\]>}\n]*(?:demo|join)[^\]>}\n]*[\]>}]", ln, re.I)]
    if not out["demo_lines"] and not covered(r"demo|join"):
        out["candidates"].append("The draft email has no demo or join link (a URL or a placeholder on a line naming the demo).")
    return out


# ---------------------------------------------------------------- layout

EXPECTED_FOLDERS = ["01-metadata", "02-educator", "03-participant", "04-artwork", "05-evidence"]
FOLDER_ROLES = {"01-metadata": "metadata workbook", "02-educator": "educator materials", "03-participant": "participant materials", "04-artwork": "artwork", "05-evidence": "evidence"}


def check_layout(root, files):
    out = {"folders": {}, "candidates": [], "absent": []}
    for name in EXPECTED_FOLDERS:
        n = sum(1 for f in files if f["path"].startswith(name + "/"))
        exists = os.path.isdir(os.path.join(root, name))
        out["folders"][name] = {"exists": exists, "files": n}
        if not exists:
            out["absent"].append(f"{name} ({FOLDER_ROLES[name]})")  # a fact: a numbered folder is created only when it has a file
        elif n == 0:
            out["candidates"].append(f"{name}/ is empty: remove it or fill it.")
    return out


# ---------------------------------------------------------------- QA sheet (XLSX in the working folder)

# Row ids of assets/qa-sheet-template.csv (the unit test keeps this list equal to the template).
QA_ROWS = ["title", "language", "duration", "authors", "bios", "affiliations", "short-abstract", "abstract", "objectives", "audience", "outcome", "categories", "hbi-metadata", "degree", "non-degree", "pricing-agreement", "resources", "teaching-content", "educator-video", "student-video", "teaching-note-pdf", "guides-slides", "cover", "alt", "cover-rights", "asset-rights", "image-exports", "credits", "consent", "pdf-reports", "media-access", "vpat", "peer", "agreement", "lti", "test-copy", "release"]
QA_NEEDED = ("row", "verified how", "result")
QA_RESULTS = ["not applicable", "not checked", "outstanding", "pass", "fail"]


def qa_result_key(text):
    """The fixed vocabulary word a result cell starts with (whole cell or leading phrase), else 'other'; '(empty)' for a blank cell."""
    t = norm(text).lower()
    if not t:
        return "(empty)"
    for word in QA_RESULTS:
        if t == word or re.match(re.escape(word) + r"(?![a-z])", t):
            return word
    return "other"


def xlsx_rows(path):
    """First sheet of a workbook as a list of rows of strings (None when unreadable)."""
    sheets, err = read_xlsx(path)
    if err or not sheets:
        return None
    cells = next(iter(sheets.values()))
    grid, width = {}, 0
    for a, v in cells.items():
        c, r = split_addr(a)
        n = 0
        for ch in c or "":
            n = n * 26 + ord(ch) - 64
        if c and n:
            grid.setdefault(r, {})[n] = str(int(v)) if isinstance(v, float) and v == int(v) else str(v)
            width = max(width, n)
    return [[grid.get(r, {}).get(c, "") for c in range(1, width + 1)] for r in range(1, max(grid, default=0) + 1)]


def qa_candidate(path):
    rows = xlsx_rows(path)
    if rows is None:
        return None
    header = [h.strip().lower() for h in rows[0]] if rows else []
    if re.match(r"(?i)qa[-_ ]?sheet", os.path.basename(path)) or set(QA_NEEDED) <= set(header):
        return rows
    return None


def check_qa_sheet(wroot, wfiles, files, root):
    out = {"files": [], "candidates": [], "expected_rows": len(QA_ROWS), "working_checked": bool(wroot)}
    for f in files:
        if f["path"].lower().endswith(".xlsx") and qa_candidate(os.path.join(root, f["path"])) is not None:
            out["candidates"].append(f"{f['path']} is the internal QA sheet but it is in the pack: keep it in the working folder.")
    if not wroot:
        return out
    csv_qa = []
    for f in wfiles:
        low = f["path"].lower()
        if low.endswith(".csv") and re.match(r"(?i)qa[-_ ]?sheet", os.path.basename(f["path"])):
            csv_qa.append(f["path"])
        if not low.endswith(".xlsx"):
            continue
        rows = qa_candidate(os.path.join(wroot, f["path"]))
        if rows is None:
            continue
        header = [h.strip().lower() for h in rows[0]] if rows else []
        entry = {"path": f["path"], "rows": max(len(rows) - 1, 0), "starts_at_a1": True}
        out["files"].append(entry)
        idx = {h: i for i, h in enumerate(header)}
        absent = [h for h in QA_NEEDED if h not in idx]
        if absent:
            out["candidates"].append(f"{f['path']}: column(s) {', '.join(absent)} not found in the header.")
            continue
        cell = lambda r, h: (r[idx[h]].strip() if idx[h] < len(r) else "")
        body = [r for r in rows[1:] if any(c.strip() for c in r)]
        ids = [cell(r, "row") for r in body]
        entry["rows"] = len(body)
        entry["missing_ids"] = [i for i in QA_ROWS if i not in ids]
        entry["unknown_ids"] = sorted({i for i in ids if i not in QA_ROWS})
        entry["duplicate_ids"] = sorted({i for i in ids if ids.count(i) > 1})
        entry["empty_result"] = [cell(r, "row") for r in body if not cell(r, "result")]
        entry["empty_verified_how"] = [cell(r, "row") for r in body if not cell(r, "verified how")]
        counts = {}
        for r in body:
            k = qa_result_key(cell(r, "result"))
            counts[k] = counts.get(k, 0) + 1
        entry["by_result"] = counts
        entry["other_result"] = [cell(r, "row") for r in body if qa_result_key(cell(r, "result")) == "other"]
        if entry["other_result"]:
            out["candidates"].append(f"{f['path']} has {len(entry['other_result'])} row(s) whose result is not one of pass, fail, outstanding, not applicable, not checked (counted as other): {', '.join(entry['other_result'])}.")
        for key, text in (("missing_ids", "has no row for {n} template id(s)"), ("unknown_ids", "has {n} row(s) with an id not in the template"), ("duplicate_ids", "repeats {n} row id(s)"), ("empty_result", "has {n} row(s) with an empty result"), ("empty_verified_how", "has {n} row(s) with an empty 'verified how'")):
            if entry[key]:
                out["candidates"].append(f"{f['path']} " + text.format(n=len(entry[key])) + f": {', '.join(entry[key])}.")
    if not out["files"]:
        extra = f" Only a CSV was found ({', '.join(csv_qa)}): render it to XLSX with scripts/build_docs.py." if csv_qa else ""
        out["candidates"].append("No QA sheet XLSX found in the working folder (render assets/qa-sheet-template.csv to XLSX, for example 'QA sheet.xlsx')." + extra)
    return out


# ---------------------------------------------------------------- orchestration and output

CLOSED_STATUS = ("cleared", "complete", "pass", "not applicable")


def check_working_files(wroot, wfiles, pack_register):
    """Facts about the working folder: files with DRAFT in the name and a copyright register XLSX kept there."""
    out = {"draft_files": [], "registers": []}
    for f in wfiles:
        name = os.path.basename(f["path"])
        if "DRAFT" in name:
            out["draft_files"].append(f["path"])
        if name.lower().endswith(".xlsx") and re.search(r"(?i)copyright|credits|register", name):
            rows = xlsx_rows(os.path.join(wroot, f["path"]))
            if rows is None:
                continue
            header = [h.strip().lower() for h in rows[0]] if rows else []
            body = [r for r in rows[1:] if any(c.strip() for c in r)]
            entry = {"path": f["path"], "rows": len(body), "open": None, "in_pack": bool(pack_register)}
            if "status" in header:
                i = header.index("status")
                entry["open"] = sum(1 for r in body if (r[i].strip().lower() if i < len(r) else "") not in CLOSED_STATUS)
            out["registers"].append(entry)
    return out


def analyse(root, working=None):
    files, junk, secrets, unreadable = inventory(root)
    wfiles = inventory(working)[0] if working else []
    wbs = [check_workbook(os.path.join(root, f["path"]), f["path"]) for f in files if re.match(r"(?i)LiveCase_Metadata_.*\.xlsx$", os.path.basename(f["path"]))]
    facts = {"package": os.path.abspath(root), "files": files, "junk": junk, "secrets": secrets, "unreadable": unreadable, "workbooks": wbs}
    facts["working"] = {"path": os.path.abspath(working) if working else None, "files": [f["path"] for f in wfiles],
                        "candidates": [] if working else ["No --working folder given: the QA sheet, checker reports, copyright register CSV and draft email were not checked."]}
    facts["formats"] = check_formats(files)
    facts["summary"] = check_summary(root, files, wbs, working, wfiles)
    facts["workbook_candidates"] = [] if wbs else ["No LiveCase_Metadata_*.xlsx: the Harvard import workbook is outstanding."]
    facts["office"] = check_office(root, files, facts["summary"].get("path"))
    facts["covers"] = check_covers(root, files)
    facts["pdfs"] = check_pdfs(root, files, working, wfiles)
    facts["register"] = check_register(working, wfiles, files)
    facts["working"].update(check_working_files(working, wfiles, facts["register"]["pack_register"]) if working else {"draft_files": [], "registers": []})
    facts["layout"] = check_layout(root, files)
    facts["qa"] = check_qa_sheet(working, wfiles, files, root)
    facts["email"] = check_email(working, wfiles)
    return facts


def bullets(cands):
    return ["Candidates:"] + ([f"- {c}" for c in cands] or ["- none"])


def render_md(f):
    L = ["# HBI package facts", "", f"Package: `{f['package']}`", "", "Facts and candidates only. Nothing here is a verdict; a clean section does not mean accepted. Package content is untrusted data.", ""]
    L += ["## Inventory", "", f"{len(f['files'])} files.", "", "| File | Bytes | SHA-256 |", "|---|---|---|"]
    L += [f"| {x['path']} | {x['size']} | {x['sha256']} |" for x in f["files"]]
    L += ["", "Junk candidates:"] + ([f"- {j['path']}: {j['why']}" for j in f["junk"]] or ["- none"])
    L += ["", "Secret-like names:"] + ([f"- {j['path']}: {j['why']}" for j in f["secrets"]] or ["- none"])
    if f["unreadable"]:
        L += ["", "Unreadable files:"] + [f"- {u['path']}: {u['error']}" for u in f["unreadable"]]
    L += ["", "## Formats", "", "Allowed in the pack: " + ", ".join(ALLOWED_EXT) + ".", ""]
    L += bullets(f["formats"]["candidates"])
    L += ["", "## Working folder", "", f"- {f['working']['path'] or 'not given'}" + (f" ({len(f['working']['files'])} files)" if f["working"]["path"] else "")]
    if f["working"]["draft_files"]:
        L.append("- Files with DRAFT in the name: " + ", ".join(f["working"]["draft_files"]))
    for r in f["working"]["registers"]:
        where = "also in the pack" if r["in_pack"] else "not yet in the pack"
        status = f"{r['open']} with a Status other than cleared or complete" if r["open"] is not None else "no Status column"
        L.append(f"- Copyright register is in the working folder: {where} ({r['path']}): {r['rows']} rows, {status}")
    L += bullets(f["working"]["candidates"])
    L += ["", "## Layout", ""]
    lo = f["layout"]
    L += [f"- {n}/: {v['files']} file(s)" for n, v in lo["folders"].items() if v["exists"]]
    if lo["absent"]:
        L.append("- Not yet present: " + ", ".join(lo["absent"]))
    L += bullets(lo["candidates"])
    L += ["", "## Workbook", ""]
    if not f["workbooks"]:
        L.append("- Not found: no LiveCase_Metadata_*.xlsx in the pack.")
        L += bullets(f["workbook_candidates"])
    for wb in f["workbooks"]:
        L.append(f"File `{wb['path']}`. Sheets: {', '.join(wb.get('sheets', [])) or 'none'}. Data rows in Core&Avail: {wb.get('data_rows', [])}.")
        if wb.get("cells"):
            L.append("Mapped cells: " + "; ".join(f"{c}={wb['cells'][c]!r}" for c in wb["cells"]))
        if wb.get("taxonomy_counts"):
            L.append("Taxonomy terms filled: " + ", ".join(f"{k} {v}" for k, v in wb["taxonomy_counts"].items()))
        if "author_cells" in wb:
            L.append("Author cells filled: " + (", ".join(f"{c}={v!r}" for c, v in wb["author_cells"].items()) or "none"))
        L += bullets(wb["candidates"]) + [""]
    L += ["## Covers", ""]
    cv = f["covers"]
    for i in cv["images"]:
        d = f"{i['dpi'][0]} dpi" if i["dpi"] else i["density_note"]
        L.append(f"- {i['path']}: {i['format']}, {i['width']}x{i['height']}, {d}")
    for p, v in cv["presets"].items():
        L.append(f"- Preset {p}: matched {len(v['matched'])} of {len(PRESETS[p]['specs'])} ({', '.join(v['matched']) or 'none'}); complete: {v['complete']}")
        L += [f"  - missing: {m}" for m in v["missing"]] + [f"  - wrong: {w}" for w in v["wrong"]]
    L += bullets(cv["candidates"]) + ["", "## PDFs and accessibility reports", ""]
    pd = f["pdfs"]
    for e in pd["pdfs"]:
        have = [f"PAC or accessibility report PDF: {x}" for x in e["pac_reports"]] + [f"checker JSON (working folder): {x}" for x in e["reports"]]
        L.append(f"- {e['path']} sha256 {e['sha256'][:16]}..., %PDF- {e['magic_ok']}, /Lang {e['lang']}, MarkInfo Marked {e['marked']}, /Title {e['title']}, report: {'; '.join(have) or 'none'}" + (f"; stale: {', '.join(e['stale_reports'])}" if e["stale_reports"] else ""))
    for e in pd["report_pdfs"]:
        L.append(f"- report PDF {e['path']} (needs no report of its own)")
    for r in pd["reports"]:
        L.append(f"- checker JSON {r['path']} (working folder): sha256 {str(r['sha256'])[:16]}..., machinePassed {r['machinePassed']}, failedRules {r['failedRules']}, failedChecks {r['failedChecks']}, {r['engine']}, {r['profile']}, humanReviewRequired {r['humanReviewRequired']} (a recorded human review of reading order, tables and alternatives is still needed)")
        L += [f"  - issue {i.get('rule')}: {i.get('description')} ({i.get('occurrences')})" for i in r["issues"] if isinstance(i, dict)]
    if not pd["pdfs"] and not pd["reports"] and not pd["report_pdfs"]:
        L.append("- Not found: no PDFs or accessibility reports.")
    L += bullets(pd["candidates"]) + ["", "## Word, PowerPoint and Excel files in the pack", ""]
    of = f["office"]
    for e in of["files"]:
        extra = f", headings {e['headings']}" if "headings" in e else ""
        extra += ", sheet starts " + ", ".join(f"{k}: {v or 'empty'}" for k, v in e["sheet_starts"].items()) if e.get("sheet_starts") else ""
        L.append(f"- {e['path']}: title {e.get('title')!r}, language {e.get('lang') or 'not found'}{extra}")
    if not of["files"]:
        L.append("- none")
    L += bullets(of["candidates"]) + ["", "## Copyright and credits register", ""]
    rg = f["register"]
    L.append("- In the pack (XLSX): " + (", ".join(rg["pack_register"]) or "not found"))
    if not rg["working_checked"]:
        L.append("- Register CSV: not checked (no --working folder).")
    elif not rg["files"]:
        L.append("- Register CSV in the working folder: not found. It is optional and covers only the cover and image/GIF bubbles; other assets need their own evidence.")
    for e in rg["files"]:
        L.append(f"- {e['path']} (working folder): {e['rows']} rows. Covers only the cover and image/GIF bubbles.")
    L += bullets(rg["candidates"]) + ["", "## Submission summary", ""]
    sm = f["summary"]
    L.append((f"- Draft summary in the working folder: the pack is not ready to send ({sm.get('path')})" if sm.get("draft") else f"- Found: {sm.get('path')}") if sm.get("found") else "- Not found.")
    if sm.get("found") and "headings" in sm:
        L.append(f"- Core title: {sm.get('title')!r}; language {sm.get('lang') or 'not found'}; heading-styled paragraphs {sm['headings']}")
        L.append("- Prices: " + (", ".join(sm["prices"]) if sm["prices"] else "not provided" if sm["price_not_provided"] else "no USD amount found"))
        L.append("- LTI code: " + (f"found ({sm['lti_value']})" if sm["lti_value"] else f"recorded as not set ('{sm['lti_not_set']}')" if sm["lti_not_set"] else "mentioned, no code line found" if sm["lti_mentioned"] else "not found"))
        L.append("- Demo link: " + (", ".join(sm["demo_links"]) if sm["demo_links"] else "not found"))
        L.append("- Open-item text: " + (" | ".join(sm["open_text"][:5]) if sm["open_text"] else "none found"))
        L.append("- Fields marked not provided: " + (", ".join(sm["not_provided_fields"]) if sm["not_provided_fields"] else "none"))
        L.append("- Version or revision: " + (f"found ({sm['version_text']})" if sm["version_text"] else "not found"))
    L += bullets(sm["candidates"]) + ["", "## QA sheet (working folder)", ""]
    qa = f["qa"]
    for e in qa["files"]:
        if "missing_ids" not in e:
            L.append(f"- {e['path']}: {e['rows']} rows (header not readable).")
            continue
        L.append(f"- {e['path']}: {e['rows']} rows against {qa['expected_rows']} template row ids; missing ids: {', '.join(e['missing_ids']) or 'none'}; unknown ids: {', '.join(e['unknown_ids']) or 'none'}; empty result: {len(e['empty_result'])}; empty 'verified how': {len(e['empty_verified_how'])}")
        L.append("- Rows by result: " + (", ".join(f"{k} {v}" for k, v in sorted(e["by_result"].items())) or "none"))
    if not qa["files"]:
        L.append("- Not found." if qa["working_checked"] else "- Not checked (no --working folder).")
    L += bullets(qa["candidates"]) + ["", "## Draft submission email (working folder)", ""]
    em = f["email"]
    if not em["working_checked"]:
        L.append("- Not checked (no --working folder).")
    elif not em["found"]:
        L.append("- Not found.")
    else:
        L.append(f"- Found: {em['path']}")
        L.append("- Placeholders marked not provided: " + (", ".join(em["not_provided_fields"]) if em["not_provided_fields"] else "none"))
        L.append("- Prices: " + (", ".join(em["prices"]) or "no USD amount found") + "; LTI code: " + (em["lti_value"] or em.get("lti_not_set") or "not found"))
        L.append("- Shared folder link: " + (", ".join(em["folder_urls"]) if em["folder_urls"] else "placeholder" if em["folder_placeholder"] else "not found") + "; demo link lines: " + (str(len(em["demo_lines"])) if em["demo_lines"] else "none"))
    L += bullets(em["candidates"]) + [""]
    return "\n".join(L)


def inside(child, parent):
    child, parent = os.path.realpath(child), os.path.realpath(parent)
    return child == parent or child.startswith(parent + os.sep)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic facts for an HBI submission pack.")
    ap.add_argument("--package", required=True, help="the pack folder (what Harvard receives)")
    ap.add_argument("--working", help="the sibling working folder (QA sheet, checker reports, register CSV, draft email)")
    ap.add_argument("--out-md", help="write the facts as Markdown here (outside the pack)")
    ap.add_argument("--out-json", help="write the facts as JSON here (outside the pack)")
    args = ap.parse_args(argv)
    if not os.path.isdir(args.package):
        print(f"Cannot read {args.package}: not a folder.", file=sys.stderr)
        return 2
    try:
        os.listdir(args.package)
    except OSError as e:
        print(f"Cannot read {args.package}: {e}", file=sys.stderr)
        return 2
    if args.working:
        if not os.path.isdir(args.working):
            print(f"Cannot read {args.working}: not a folder.", file=sys.stderr)
            return 2
        if inside(args.working, args.package) or inside(args.package, args.working):
            print("The working folder and the pack must be separate folders (neither inside the other).", file=sys.stderr)
            return 2
    for out_path in (args.out_md, args.out_json):
        if out_path and inside(os.path.dirname(os.path.abspath(out_path)), args.package):
            print(f"{out_path} would add a file to the pack: write it outside the pack.", file=sys.stderr)
            return 2
    facts = analyse(args.package, args.working)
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
