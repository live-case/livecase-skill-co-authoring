# Page checklist

Every row on the Harvard publishing page (`/author/{seriesId}?page=harvard`), in page order. The page is read from the saved case; the labels are verbatim. "Green" means the status "Available" (Optional rows are grey). The page only checks that something is present and well formed. The last column says what the package must contain to prove the row.

How rows are scored. Each row reads one or more saved HBI fields. A field counts as present when it is non-empty (a number, including 0, counts; a list needs at least one entry; text needs a non-blank character). Optional fields are not required. A row is "Validation failed" if any present field breaks a rule, "Missing" if a required field is empty, "Optional" if nothing is required and nothing is entered, otherwise "Available". Rows with no field of their own keep a fixed status. The overall readiness figure is the number of Available rows over the number of rows that are not Optional and not "Not applicable". "Submission information complete" shows only when all of them are Available, and says HBI approval is a separate step. Prefilled values come from the case once; saving stores the Harvard record, and cleared fields stay cleared. Until the first save the page shows prefilled values with a "Save to create its HBI record" notice, and the statuses reflect the prefill only.

Text fields hold at most 30,000 characters. A link field (URL) accepts a web address starting http or https, or a path starting with a single slash and no spaces; links hold at most 2,000 characters.

## Case information

| Row (id) | Label | Required | Green when | What actually proves it |
|---|---|---|---|---|
| title | Case title | yes | not blank | Title identical in the workbook (A and E), submission summary, email, materials and platform, in the form `LiveCase Simulation: <short title>` |
| language | Simulation language | yes | not blank (editor offers English, French, German, Spanish, Portuguese, Japanese, Chinese, Arabic, Italian, Korean, Other) | Matches the language of the experience and the workbook cell D |
| duration | Expected duration | yes | number above 0, in minutes | A realistic run time from the case; the workbook shows hours (minutes divided by 60) |
| authors | Authors | yes | the authors text is not blank (the nine Excel name fields are optional here) | Three-author name cells filled by hand and confirmed with each author; more than three flagged |
| bios | About the authors | yes | not blank | Bios current and approved by each author |
| affiliations | Author affiliations | yes | not blank (never prefilled) | Each author's institution confirmed; affiliations are not in the workbook |
| short-abstract | Short educator description | yes | not blank, at most 600 characters | Text read for accuracy; shown in workbook K |
| abstract | Educator description | yes | not blank, at most 2000 characters | Text read for accuracy; shown in workbook L |
| objectives | Learning objectives | yes | not blank, at most 500 characters | Matches the case's objectives; workbook N |
| audience | Intended audience | yes | not blank | Matches the experience; not in the workbook |
| outcome | Case outcome | yes | not blank | Matches the experience; not in the workbook |
| categories | LiveCase categories | yes | the case has at least one category (read from the case, not the Harvard record) | Categories read back from the saved case; not in the workbook |
| hbi-metadata | Complete HBI metadata package | yes | discipline, subject, industry, geography, product type, availability, player type and scenario count all valid; other product details optional | Values from the exact-match lists; up to 10 subjects, 10 industries, 5 geographies; player type SP or MP; scenario count a whole number above 0. Check against the real experience |

## Harvard pricing

| Row (id) | Label | Required | Green when | What actually proves it |
|---|---|---|---|---|
| degree | Harvard academic price | yes | a number of 0 or more (shown as dollars per seat) | The approved price in USD per seat, with the agreement. A 0 is green: confirm it is intended |
| non-degree | Harvard non-academic price | yes | same | Same |
| pricing-agreement | Harvard pricing evidence | yes | not blank text | The agreement or written confirmation of both prices, linked and opened; text alone proves nothing |

Prices are not in the workbook (the template has no price columns). They belong in the Word submission summary, the draft submission email and the QA workbook. Harvard has usually set the non-degree price at double the degree price and queries odd, non-round amounts; see [how submissions reach Harvard](harvard-practice.md).

## Teaching materials and resources

| Row (id) | Label | Required | Green when | What actually proves it |
|---|---|---|---|---|
| resources | Attached resources | yes | at least one case file with a download; "Needs verification" if some have none; this row has no field of its own | Each attached file is the final version and is also in the package folders |
| teaching-content | Teaching guidance | yes | not blank | Guidance text read and consistent with the teaching note |
| educator-video | Educator video | no | optional link (grey when empty) | If supplied, the link opened, captioned and described |
| student-video | Student video | no | same | Same |
| teaching-note-pdf | Final teaching note PDF | yes | a link (URL) is entered; an uploaded PDF does not count | The final PDF in 02-educator, its URL working, its accessibility report beside it |
| guides-slides | Quick-start guide, briefing and teaching slides | yes | not blank text (links or notes) | The quick-start guide, student briefing and editable slides present, each with audience and version |

Uploaded PDFs ("PDF documents and accessibility checks" under this section) are for checking only: they turn no row green and are not part of the workbook.

## Images, credits and text alternatives

| Row (id) | Label | Required | Green when | What actually proves it |
|---|---|---|---|---|
| cover | Case cover image | yes | the case has a cover link (any URL turns it green) | The master file opened; real format, pixel size and aspect ratio recorded; cropping inspected |
| alt | Image and GIF bubble alt text | yes | every image and GIF bubble has alt text and a valid link; "Not applicable" when there are none | Alt text read in context; decorative treatment decided; covers, portraits and embedded figures are not covered by this row |
| cover-rights | Cover alt text, attribution and evidence | yes | cover alt text, attribution and evidence link all present (all three) | The evidence link opened; the credit matches the source and licence |
| asset-rights | Image copyright and permissions | yes | every image and GIF bubble has a copyright credit and an evidence link (the source link is not required); "Not applicable" when there are none | Each evidence link opened and matched to the asset. Saving image details changes the case's chats: update the Markdown case file |
| image-exports | HBI cover exports | yes | "Needs verification" until exports are generated; then green only if the exports were made from the current cover with the selected specification, otherwise "Validation failed" | The agreed set in 04-artwork, with real sizes, format and dpi read from the files; regenerated after any cover or preset change |
| credits | Copyright and attribution register | no | always Optional | Copyright register CSV, if used, as a seed only; it covers only the cover and image/GIF bubbles |
| consent | Permissions and case consent | yes | not blank text | Organization and protagonist releases, signed and in 05-evidence; text alone proves nothing |

## Accessibility and review evidence

| Row (id) | Label | Required | Green when | What actually proves it |
|---|---|---|---|---|
| pdf-reports | Accessibility reports for final PDFs | yes | not blank text. Not tied to the uploaded reports | One passing report per final PDF whose SHA-256 equals the delivered bytes, plus a recorded human review; or accepted WCAG 2.1 AA evidence from elsewhere |
| media-access | Accessible slides, videos and worksheets | yes | not blank text | Captions, transcripts, audio description where needed, and review notes for slides and worksheets |
| vpat | Harvard Business Impact VPAT | yes | the report link is valid. It is filled by default with the platform's Harvard edition (October 2026); acceptance evidence is optional on the page | The VPAT file in 05-evidence, and Harvard's acceptance recorded separately (a note or message from the Harvard contact) |
| peer | Peer and classroom testing | yes | not blank text | Two peer reviews and classroom trial results (normally two classes of at least 15): reviewers, dates, cohort sizes, tested revision, findings, changes |
| agreement | Author agreement and editorial approval | yes | not blank text | The signed agreement and the editorial decision, matched to the submitted revision |

## Harvard review access

| Row (id) | Label | Required | Green when | What actually proves it |
|---|---|---|---|---|
| lti | Human-readable LTI code | yes | not blank. On the page it is a card at the top ("Set code") with a copy button, not a line in the section list | The code in the workbook (Alt ID Value), the submission summary, the draft email and the test and production setups, all identical |
| test-copy | Test-server review copy | yes | never: always "Needs verification" (no field, and "Send to test server" is disabled) | A test link and launch steps from a LiveCase team member, opened and verified as educator and as learner |
| release | Production launch and release date | yes | not blank text | A recorded production check and the agreed publication date; if unknown, list it as an open item |

## Other page controls

"Save HBI submission", "Refresh from saved case", "Download HBI metadata (Excel)", "Download HBI metadata (JSON)", "Download copyright register (CSV)", "Generate cover exports" with an "Export specification" choice, the PDF upload with "Run accessibility check" and report download, and "Open HBI preview" (team-only). "Send to test server" and "Create reviewer share link" are disabled and do nothing. Details of each export are in [the workbook map](workbook-map.md).
