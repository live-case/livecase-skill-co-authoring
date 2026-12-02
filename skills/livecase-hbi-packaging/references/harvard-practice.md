# How submissions really reach Harvard

Facts from past real submissions. Roles, not names: the Harvard simulations product manager (the product partnerships contact), Harvard's project manager, a LiveCase team member, the owner (the person who sends).

## What a submission is

A submission is an email: plain text, no attachments, to the Harvard simulations product manager. Several cases can go in one email. Per case it gives:

- the title, in Harvard's form (below);
- a one-line pitch;
- a shared folder link: the pack;
- a demo or join link;
- target prices as a degree and non-degree pair in USD, with a short rationale;
- an author bio;
- the testing history: peer reviewed, classroom tested, in how many courses;
- the LTI integration code (see below).

The skill drafts this email from [the template](../assets/submission-email-template.md), gives it to the owner in the chat and saves it as a Word document in the working folder, with unknowns as visible bracketed placeholders such as `[degree price: not provided]`. The owner sends it. The skill never sends.

## What the pack holds

Only formats people open. Nothing has ever been sent to Harvard as Markdown, CSV, JSON or plain text files, and none may go in the pack.

| Item | Format Harvard takes |
|---|---|
| Teaching Note | PDF (required), with its PDF accessibility report. Keep an editable Word copy in the folder for LiveCase's use. |
| Quick Start Guide | PDF with its report (recommended) |
| Teaching slides, briefing and debrief slides | Editable PowerPoint (recommended) |
| Videos | Captions, audio description and a transcript |
| Excel resources | XLSX, starting at cell A1 |
| Covers | JPG or PNG, one agreed export set |
| Copyright and credits register | XLSX (the platform exports CSV: keep the CSV in the working folder) |
| Anything else | Hosted externally and linked. Links must not expire: download links have died before. |

Platform exports that are CSV or JSON (copyright register CSV, the HBI JSON, checker JSON reports) stay in the internal working folder. Their content goes into the pack as XLSX (the copyright and credits register) or PDF (the accessibility report per PDF).

## Copyright and credits register

An XLSX in the evidence folder, one row per asset (cover, portraits, image and GIF bubbles, figures, excerpts, multimedia, including material inside attachments), starting at cell A1 with these columns:

| Column | Holds |
|---|---|
| Asset | What it is (for example "Case cover", "Portrait of the supplier") |
| Where used | Episode, chat or page |
| File or URL | The file name in the pack, or the link |
| Format and pixel size | For example "JPG, 1600 x 900" |
| Alt text | The text alternative as published |
| Creator | Photographer, illustrator or the generating tool |
| Original source | Where it came from |
| Rights holder | Who owns it |
| Licence or permission | The licence or the permission obtained |
| Credit line as displayed | Exactly as a learner sees it |
| Evidence | Link or file that proves the licence or permission |
| Status | pass, fail, outstanding, not applicable or not checked |

The platform's register CSV covers only the cover and image and GIF bubbles; keep that CSV in the working folder and add the other assets to this XLSX.

## Accessibility reports

- Harvard prefers the PAC checker report. Any checker that shows PDF/UA or WCAG 2.1 AA is accepted. WCAG 2.2 is not required.
- Whenever a PDF changes, even a page-number fix, re-run the report and send it again. A stale or missing report has cost a round trip more than once.
- The VPAT is one document for the whole LiveCase platform, not per product. Reference it in the summary; do not produce one per case.

## Fields Harvard queried or sent back

Each of these cost a round trip. Check them before the owner sends.

- **LTI integration code.** State it in the email, as a short readable code.
- **Accessibility reports** missing or stale.
- **Title form.** "LiveCase Simulation: <short title>", with no second colon; a dash is acceptable. Too long or the wrong form was sent back.
- **Pre-abstract and abstract** are written for the student or participant, not the instructor.
- **Short description length.** Harvard's 2023 Word intake form caps the pre-abstract at 500 characters; the Excel template and the LiveCase page allow 600. Write it to 500 so it fits both.
- **Prices.** Too high for a simulation under an hour was queried. Odd, non-round prices were queried. Non-degree has usually been double the degree price. Give a rationale.
- **Industry label** too narrow was queried. Harvard may rename or drop taxonomy terms.
- **Teaching Note.** No blank page. It must not cite a product number from another catalogue.
- **Images.** Check every image in the learner view; images missing in the student view and missing alt text were sent back.
- **Questions to answer in advance:** how the case was course tested, and how AI data is used.
- **Found in review, so test before sending:** a grading loophole (copy and paste) and a voice-mode bug.

## What happens after the email

1. The Harvard simulations product manager reviews. First feedback usually arrives within about two weeks, as a Word document of comments.
2. Harvard's project manager does intake, sets up the product page, asks for anything missing and QA tests the launch.
3. About 11 weeks passed from first email to live in the most recent case.
4. After release, Harvard needs 2 to 3 weeks' notice for any change and prefers the Teaching Note not to change.

Answering a feedback document: write one document per case (Word) listing each Harvard comment with the fix made. Re-run and re-send the accessibility report for any PDF that changed. Update the pack, the summary and the draft email together.

## Open items versus Harvard's decisions

The pack is not sent while required items are open. Open items go to the owner in one bundled message and in the QA workbook, not to Harvard. The only items that go to Harvard are decisions that are genuinely Harvard's, such as the agreed cover specification, taxonomy terms or the publication date.
