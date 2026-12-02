# Workbook map and other exports

Facts about what the Harvard publishing page exports. Read it before opening a downloaded file.

## The Excel workbook

- Button: "Download HBI metadata (Excel)". File name: `LiveCase_Metadata_{seriesId}.xlsx`. The endpoint needs the web app's own authentication; a plain request with only the browser session returns 401, so get the file by clicking the button or from a LiveCase team member.
- It fills Harvard's supplied template. The page saves unsaved Harvard edits first. The export reads the live saved case, not a versioned snapshot: record the export date and time, and confirm the case has not changed since.
- Sheets: `Core&Avail` (68 columns; one case row in row 2, all template sample records removed) and `Sheet1` (the reference lists "Product Type", "Restrictions" and "Major Discipline", untouched). The template's own `Discipline` named range is broken and it has no dropdown validations; the export preserves it as supplied.
- The page prefills values once from the case (title, language, duration, authors text, bios, descriptions, objectives, audience, outcome, teaching guidance, videos). Saved Harvard values override them.

### Column map

Header text is verbatim from the template (line breaks inside a header shown as a space; typos are the template's own and stay). Only the cells below are written.

| Cell | Header | Source field | Transformation |
|---|---|---|---|
| A | Sim | title | as is |
| B | Player Type | player type | SP or MP |
| D | Language | language | as is |
| E | Full Title | title | as is |
| G | Product Type? | product type | exact list value |
| I | Special Restrictions? | availability | exact list value |
| J | Length/Duration - hours | duration (minutes) | minutes divided by 60, not rounded (100 minutes gives 1.666...) |
| K | Pre-Abstract (600 characters Max) | short educator description | as is |
| L | Abstract  (2,000 Charactors Max) | educator description | as is |
| N | Learning Objective Description (500 Character Max) | learning objectives | as is |
| O, P, Q | 1st Author First Name, 1st Author Middle Name (optional), 1st Author Last Name | author 1 first, middle, last (Excel author names) | as entered; never derived from the authors text |
| R, S, T | 2nd Author First Name, 2nd Author Middle Name, 2nd Author Last Name | author 2 parts | same |
| U, V, W | 3rd Author First Name, 3rd Author Middle Name, 3rd Author Last Name | author 3 parts | same |
| X | Major Disipline (select from dropdown) | discipline | exact list value |
| Y to AH | Subject Term 1 to Subject Term 10 | subjects | `<label> <TERM_UID>` per cell, in selection order |
| AI to AM | Geography (setting of sim) Info 1, Geography Info 2 to 5 | geography | `<label> <TERM_UID>` |
| AN to AW | Industry Term 1 to Industry Term 10 | industries | `<label> <TERM_UID>` |
| BB | Instructional Videos HBP Field | educator video URL | as is |
| BH | Alt ID Value HBP Field | LTI code | as is. The matching "Alt ID Type" (BG) stays blank |
| BI | Multi Scenario Y/N HBP Field | scenario count | Y if above 1, N if 1, blank if unset |
| BJ | Multi-Player Y/N HBP Field | player type | Y for MP, N for SP, blank if unset |

Cells that stay blank (Harvard assigns them or nothing is recorded): C HBP Product #, F Field, Library or General Experience? (Optional), H PUB Date MM/DD/YYYY, M Post-Abstract (600 Characters Max), AX and AY (related products, related teaching notes), AZ Demo URL, BA Enroll Now URL, BC Brochure, BD Student Preview, BE Instructor Preview, BF Free Trial, BG Alt ID Type, BK Management Screens Y/N, BL Status Data Y/N, BM Platform, BN External Resource Path, BO External Prod URL, BP External Admin URL (each with "HBP Field" in its header).

Not in the workbook: prices, author bios, affiliations, intended audience, case outcome, LiveCase categories, other product details, teaching materials and links, covers and every evidence field. Carry them in the Word submission summary and the materials.

### Validation and the 422 behaviour

Empty fields leave blank cells and the file still downloads. Any populated value that breaks a rule stops the export: the server answers HTTP 422 with the messages, one per line, and no file is produced. The values checked are title, language, duration, short and full descriptions, objectives, discipline, subject, industry, geography, product type, availability, player type, scenario count, educator video and LTI code. Fix the value in the case or the HBI record and download again. The response body is JSON with `success: false` and a `message` holding the lines, for example `Learning objectives: 501 characters; maximum 500. Remove at least 1 characters.`

Limits: short educator description 600 characters (write it to 500: Harvard's 2023 Word intake form caps the pre-abstract at 500, see [how submissions reach Harvard](harvard-practice.md)); educator description 2,000; learning objectives 500; duration above 0 (minutes); scenario count a whole number above 0; subjects at most 10, industries at most 10, geographies at most 5, no duplicates, each from Harvard's reference list; links start http or https, or one slash.

Exact-match lists (case and spelling as written; two template spellings must not be corrected):

- Discipline (19): Accounting; Business & Government Relations; Business Ethics; Economics; Entrepreneurship; Finance; General Management; Human Resource Management; Information Technology; International Business; Marketing; Negotiation; Operations Management; Organizational Behavior; Sales; Service Management; Social Entreprise; Strategy; Teaching & the Case Method.
- Product type (17): Case; Course Overview Note; Exercise; Industry & Background Note; Module Note; PowerPoint Slides; Spreadsheet; Supporting Material; Teaching Note; Teaching Plan; Vide Supplement; Video Short; Simulations; Online Exercises; Tutorials; Online Courses; Online Course Sections.
- Availability: Widely Available; HE Educator Site Only; Faculty Only.
- Player type: SP; MP.

Taxonomy lists live in the server (Harvard's reference sheets retrieved October 2026): subject 699 terms, industry 135, geography 325, each with a stable TERM_UID. A selection is stored as the TERM_UID and exported as `<label> <TERM_UID>`.

### After downloading, verify

1. Open the file; both sheets exist; headers unchanged.
2. `Core&Avail` has exactly one data row and no sample records; `Sheet1` still has its lists.
3. Title in A and E matches the summary and the platform, in Harvard's form `LiveCase Simulation: <short title>` (no second colon).
4. J is hours: duration in minutes divided by 60.
5. Author cells O to W hold the confirmed names; none blank by mistake; no more than three authors.
6. X, G, I and B match the lists exactly; K, L, N within limits (K to 500 for Harvard's intake form).
7. Subject, geography and industry cells read `<label> <TERM_UID>`, within 10, 5 and 10.
8. BH holds the agreed LTI code, BG is blank, BI and BJ agree with the experience.
9. Cells meant to stay blank are blank.
10. The export time is recorded and the case has not changed since.

`scripts/hbi_package_check.py` reports the mechanical items above; the content is still read by a person.

Checked against a real file: the platform builder was run on a fully filled synthetic case (three authors, 3 subjects, 2 geographies, 2 industries, 100 minutes, 2 scenarios, MP, an LTI code) and the script read the output with every mapped header and value as described here. In that file J is `1.6666666666666667`, taxonomy cells read like `Accounting 391409`, BH holds the code, BG is blank, BI and BJ are `Y`, an author middle name left empty stays blank, and the template's own header text keeps trailing spaces and line breaks (the script compares with whitespace collapsed). The sheets are stored as `sheet3.xml` and `sheet4.xml` with shared strings.

## Copyright register (CSV)

Button: "Download copyright register (CSV)" in the "Copyright and attribution register" row. File name: `LiveCase_Copyright_Register_{seriesId}.csv`. UTF-8 with a byte order mark; text cells that start with a formula character are prefixed with an apostrophe.

Columns, in order: `Case`, `Asset`, `Asset ID`, `Image URL`, `Alt text`, `Copyright / attribution`, `Original source URL`, `Permission evidence URL`.

Scope: one row for the cover (id `cover`, no source URL) and one per image, GIF, context-image and context-GIF bubble. It records what is saved and infers no permission. It does not cover character portraits, figures inside Markdown or attachments, excerpts, slides, videos, audio or text. Blank cells mean the detail is not recorded. Editing image details on the page saves to the case's chats.

## JSON export

"Download HBI metadata (JSON)" saves `HBI-{seriesId}.json`: the Harvard record as shown (fields as in the page checklist, plus the documents list and cover export data). Use it as a record of values; it is not Harvard's import file.

## Cover exports

"Generate cover exports" renders from the case's cover (an uploaded JPG, PNG or WebP, at most 20 MB, within 40 million pixels). Landscape sizes keep proportions on white padding; portrait sizes use a centred crop. The files are stored with the case and listed on the page. Re-generate after any cover or specification change.

| Preset | Files | Size (pixels) | Format | Density | Fit |
|---|---|---|---|---|---|
| 2025 internal JPG guide (`internal-2025`) | web-580.jpg | 580 wide, proportional height | JPEG, quality 95 | source density | contain |
| | landscape-700x470.jpg | 700 x 470 | JPEG | source density | contain |
| | landscape-750x500.jpg | 750 x 500 | JPEG | 220 dpi | contain |
| | portrait-467x700.jpg | 467 x 700 | JPEG | source density | cover (crop) |
| 2023 HBP PNG checklist (`hbp-2023`) | web-580.png | 580 wide, proportional height | PNG | source density | contain |
| | landscape-700x470.png | 700 x 470 | PNG | source density | contain |
| | portrait-500x750.png | 500 x 750 | PNG | 240 dpi | cover (crop) |

The page states the two specifications disagree on the portrait size and format and the accepted one is unconfirmed. Get it confirmed by the Harvard contact. Deliver one set.

## PDF accessibility check and report

Upload accepts PDFs only, at most 20 MB, with a "%PDF-" header; the server stores the file's SHA-256. "Run accessibility check" runs veraPDF against PDF/UA-1 only (60 second limit). It cannot check WCAG. If the checker is not installed, or the PDF is encrypted or damaged, the page shows an error and records nothing. "Download report (JSON)" works only while the PDF's hash equals the report's.

Report keys: `document`, `bytes`, `checkedAt`, `sha256`, `engine` (for example "veraPDF 1.28"), `profile` ("PDF/UA-1"), `machinePassed` (true or false), `passedRules`, `failedRules`, `failedChecks`, `issues` (a list of `rule`, `description`, `occurrences`), and `humanReviewRequired` (always true). A pass is a machine pass: reading order, table structure, alternative text quality and contrast still need a recorded human review. A report belongs to one exact file; after any edit, upload again and rerun. Uploaded PDFs and reports appear on the HBI preview and turn no checklist row green.
