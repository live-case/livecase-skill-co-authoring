# Changelog

## 2026-12

- 3 Dec 2026: README: the skill tree shows HBI packaging and case review at the root as standalone skills, and the install section now starts with which install to pick, puts the clone with symlinks first as the setup for everyone who edits the skills, and spells out the pull, edit, check, commit, push loop.
- 3 Dec 2026: The co-authoring skill is now guided by default. On a new case the first reply explains the process in plain language (the stages, how each works, the case file link, how to switch to automatic) and asks a few brief questions before any drafting; each stage is introduced, asks at most about three questions at a time with suggested answers, and the skill stops after each stage. Automatic mode exists only when the author asks for it explicitly: it makes and records assumptions, runs every check in full, advances stages as Awaiting approval (never Done), and always stops before the platform build. The working mode is recorded in the case file's Document control, the case template gained a Working mode line, the quality check gained a working mode check, and tests T11 and T12 cover both modes.
- 3 Dec 2026: Fixed four misfires of the storytelling rules found in a blind comparison. The "and then" check now uses a swap test, treats runs of documents, images and explanatory messages as where it hides, and is re-run on the written text. The rhythm rule no longer pushes every bubble short: length follows the speaker, with a reported word-count check per scene. Engineered hooks (announced suspense, repeated dramatic fragments) are a reported craft signal. Pickups never attribute to the learner an action they did not take on every route, and the cold open keeps the learner's role clear by the first learner action.
- 3 Dec 2026: Added a natural prose pass as the last step of the manuscript and teaching notes quality review. Each skill carries its own `references/natural-prose.md` listing wording that reads as machine-written (inflated significance, reflex triples, contrast framing, stock vocabulary, vague attributions, tidy closers, signposting, formatting tics) plus tells specific to the skill: identical character voices, exhibits in one narrator voice and templated feedback in the manuscript; generic pedagogy filler, unanchored claims, interchangeable debrief questions and overselling in the teaching notes. The pass changes wording only, keeps distinctive voices, leaves the teaching notes structure untouched and flags anything needing a content decision.
- 3 Dec 2026: Storytelling craft for open loops. Loops are now made between beats and not only at episode ends: every beat is linked to the one before by "but" or "therefore" (never "and then"), loops come in three sizes (scene, episode, case), the cold open contains a "but", each episode's last and first items are written before the middle and the next episode opens on the previous cliffhanger, loops are worded as concrete questions, and a payoff must be worth the wait. One ledger definition (Loop, Size, Planted in, Paid off in, Payoff, Cliffhanger) is used by the outline, beats, manuscript, validation, case review and the case template. Validation Q1 now has explicit 2, 1 and 0 ratings. Added a jagged-edge test for bubble-length rhythm and a worked example in the beats references. Gates are unchanged.
- 3 Dec 2026: Validation now runs twice, with the same `livecase-validate` skill. A full manuscript validation (stage 7) runs right after the manuscript, so the manuscript is reviewed, checked and repaired before teaching notes are built on it; it carries the scorecard gate and marks teaching-note checks not applicable. A shorter final validation (stage 9) runs after the teaching notes: it cross-checks the notes against the manuscript, reuses the stage 7 scorecard if the manuscript is unchanged, and runs the confidence procedure. Teaching notes are now stage 8 and the final platform build is stage 10. The Progress table now has rows 0 to 10, and the case template has Manuscript validation and Final validation sections in place of Validation and revisions. No skill was added.
- 2 Dec 2026: Teaching notes now follow the form of LiveCase's published teaching notes. Studied nine published notes (Move, Alpha, Plymouth Corp, First Global Bank, Maribat-Allegra, Kruger Bau, BioLife, FormFab, The AI Ultimatum). The template is rewritten in their order (Executive Summary, Tentpole Events, Characters, Game Scores, Detailed Scenario Outline, Debrief Session with timed plan and Discussion question and Expected answer pairs, Delivery Recommendations, Session Sheet) with typical lengths, and `references/style-profile.md` records the findings. New hard writing rules: no item ids, scene, objective, quality, evidence or framework codes, no BEST, REASONABLE or POOR, no skill jargon, moments named by episode number and title and by character, every acronym spelled out; traceability, ratings and open items stay in the case file working record. New `scripts/tn_lint.py` (with unit tests, run by `scripts/check.sh`) scans the finished notes and any hit is a blocker. Reason: the notes produced for the "Before the 9:00 Call" test case carried hundreds of internal ids (EP2-S2-02, LO2, E1, F3) and did not look like real teaching notes.
- 2 Dec 2026: Added the standalone `livecase-hbi-packaging` skill. It prepares and quality-checks a Harvard Business Impact submission package: pricing, the import workbook, teaching materials, covers, copyright evidence, accessibility reports and reviewer access. It is run after the case is built and published. It ships a page checklist (every row, what turns it green, what proves it), a workbook map (column map, limits, exact-match lists, cover presets, report keys), reviewer index and QA sheet templates, and `hbi_package_check.py`, a standard-library script that reports facts about the delivery folder (inventory, workbook cells, cover sizes and dpi, PDF-to-report hash pairing, copyright register, reviewer index).
- 2 Dec 2026: Revised `livecase-hbi-packaging` after its first real run: how to get the workbook (page button, web-app authentication, never a substitute file), never-saved HBI records, internal content check, unprovided prices, portrait credits, teaching-note PDF ownership, cover master facts and a moving-case rule. `hbi_package_check.py` now prints the reviewer index facts, requires a real amount for a price, says when a file has no density tag, flags missing or empty numbered folders and a package with no PDF, and checks the QA sheet against the template. Its workbook reading was verified against a file written by the platform's own builder.
- 2 Dec 2026: `livecase-hbi-packaging` now matches how submissions really reach Harvard and never hands a human a Markdown file. A submission is a plain-text email (drafted for the owner, never sent) with a shared folder link to a pack that holds only PDF, DOCX, PPTX, XLSX and images; the Markdown reviewer index is replaced by a Word submission summary with no open items, the QA sheet is an XLSX in a sibling working folder, and open items go to the owner, not to Harvard. New `references/harvard-practice.md` (formats, PAC report and platform VPAT, title form, 500-character short description, price pair, LTI code in the email, what Harvard sent back, the timeline, answering a feedback document), new `scripts/build_docs.py` (accessible DOCX and XLSX with the standard library only, with unit tests run by `scripts/check.sh`), and `hbi_package_check.py` gained `--working`, a format check, a Word summary reader, report pairing per PDF, title form and A1 checks, and a draft email check.
- 2 Dec 2026: Follow-up pass on `livecase-hbi-packaging`. When required items are open the pack holds only finished deliverables; the summary and email are DRAFTs in the working folder with unknowns written "not provided", and the owner gets an "Open items for the owner" Word document plus the QA workbook. A clock time in a title counts as a second colon and is the owner's decision. The draft email is a Word document. Numbered folders exist only when they have a file; sources are kept in `sources/`; the copyright and credits register columns and the QA result vocabulary (pass, fail, outstanding, not applicable, not checked) are defined; Teaching Note Word copy and tagged PDF export are described. `build_docs.py` gained Heading 4 to 6, no duplicate title heading, content-proportional padded table widths with a shaded header, `--landscape`, literal angle-bracket placeholders, warnings for unsupported syntax, Arial with a sans-serif font table, and print setup for Excel. `hbi_package_check.py` reads a draft summary in the working folder, the Word email, the fixed QA vocabulary, absent versus empty folders and a missing workbook.
- 2 Dec 2026: Added the standalone `livecase-case-review` skill: a read-only quality check, grade and feedback report on a finished or nearly finished case, including one not written with this suite and without a case file. It takes a platform JSON export, a saved case read through the LiveCase MCP, or a manuscript, rates the six qualities and the visual layer from quoted evidence, checks objectives, preparation, AI roleplay prompts, assessment, teaching-notes consistency, pacing and hygiene, and gives a letter grade (A to D) by a stated rule with a prioritised list of what to change. Includes `scripts/case_export_check.py` (deterministic facts about an export, with unit tests), a review rubric that gathers the standards of the other skills, and a report template. Use livecase-validate for the pipeline stage inside a case file.
- 1 Dec 2026: Imported the local snapshot of the LiveCase authoring skill suite (v0.7.1-draft, 17 Nov 2026).
- 1 Dec 2026: Merged the newer online drafts of the skills (texts as of 18-19 Nov 2026).
- 1 Dec 2026: Added packaging for Claude Code, Codex and ChatGPT, the pre-commit checks and the team README.
- 1 Dec 2026: Added the progress checklist at the top of the case file.
- 1 Dec 2026: Added the case folder rule: everything generated for a case is kept in one case folder.
- 1 Dec 2026: Added the symlink installer and the start-of-session update reminder.
- 1 Dec 2026: Switched the case source of truth to a local Markdown case file (`case.md`) and removed the online-document dependency from the skills and docs.
- 1 Dec 2026: the platform build now sets the cover image and every character avatar as a required, read-back step; validation treats a missing cover or avatar as a major finding.
- 2 Dec 2026: Replaced scorecard v2 (24 criteria, max 120, surface-style measures such as exclamation marks, bubble-length quotas and blind attribution) in the outline, world, beats, manuscript and co-authoring skills with the six qualities (Q1 Hook and open loops, Q2 One decision with a clock, Q3 Something changes every episode, Q4 The framework is a tool, Q5 Characters who want something from you, Q6 Something real to carry into class), a hygiene check and unscored craft signals. Each quality is designed at the stage that creates it with a stage check of two to four questions answered by quoting the artifact: decision question, clock, cold-open plan and open-loop ledger in the outline; Agenda field on character cards; cold open, cliffhangers, concept-to-learner-action map and class takeaways in the beats; the manuscript preserves them and no longer forces mechanical dialogue quotas. The final review uses scorecard v3 from the Validation skill (Q1 to Q4 must be 2). Reason: scoring five best-selling cases showed v2 measured style and missed what makes them work, and all five opened slowly.
- 2 Dec 2026: Validation skill rewritten around scorecard v3: Q1 to Q6 each rated 0, 1 or 2 with required quoted evidence (item ids plus verbatim quote), an open-loop ledger, pass/fail hygiene, unscored craft signals, a pairwise comparison against a reference case the author nominates, and two independent reviewers with disagreements reported. Verdict: Ready when Q1 to Q4 are all 2 and hygiene passes. The 24-criterion, 120-point scorecard and the blind attribution gate are removed (blind attribution stays an optional craft signal). The dialogue lint gained a hook block (first character message and first learner input index per case and per episode) and a hygiene block (author-note markers, near-duplicate names), no longer counts multiple exclamation marks as AI tells by default, reports cadence as data only with no verdicts or scorecard hints, and reads the platform export format (two-part ids, BRANCH/JOIN headings, comments and leftover question data ignored). Reason: scoring five best-selling cases with v2 showed mis-specified criteria and missed the real drivers of quality.
- 2 Dec 2026: Authoring skills now promote newer platform features as firm defaults (not gates): at least one meeting or voice memo for fast context delivery after the hook, and about one AI roleplay per episode at its key conversation; deviations get a one-line reason in the case file. Added to outline, beats, manuscript, validation craft signals (lint reports per-episode counts) and the build (meeting speakers need voices; meeting audio is not generated by the connector).
- 2 Dec 2026: Added a timeline and learner-visible continuity check. World building: the World gets a Timeline table (joins, promotions, tenures, key events, present moment) and a stage check that every duration or date in the World is on it. Manuscript: every time, tenure or sequence claim in learner-visible text must be reconcilable from learner-visible text alone, with the anchor stated where it first appears; clock times progress forward. Validation hygiene: the reviewer builds a timeline from learner-visible text only and fails hygiene on contradictions, impossible sequences, backwards clock times or claims needing information the learner never sees (example in references/quality-review.md). The dialogue lint gained a timeline block (all learner-visible time claims with item ids; backwards clock times as hits; `--flashback-ids`) with unit tests. Reason: a case was consistent in the World (promoted six weeks ago, trained you four years ago, eleven years on the account) but the learner saw only "six weeks", "eleven years" and "trained you", which reads as a contradiction.
- 2 Dec 2026: The correct-answer / should-score flag on question options (`isCorrect` in platform data, `(correct)` in manuscripts) is deprecated. Scoring is by characteristic values only. The manuscript no longer writes `(correct)` (BEST, REASONABLE and POOR remain only as author annotations mapped to characteristic values), the build never sets `isCorrect` and reads back that no answer has it true, validation treats a question with the flag as a blocker, and the dialogue lint hygiene block reports "deprecated correct flag" hits with item ids (unit tested). Reason: the case "Before the 9:00 Call" was built with isCorrect true on three multiple-choice answers.
- 2 Dec 2026: Characteristics now default to type average out of 100 (averageOutOf 100), with answer values on the full 0 to 100 scale (for example 90 / 60 / 30 / 0), never 1 to 5 or 0 to 3. A different type or scale is allowed with a one-line reason in the case file. Updated beats, case-file template, manuscript (scores tag `[scores: Judgement, average out of 100]`, examples), build (create as average/100, values on that scale) and validation (a non-default scale without a reason is a craft finding; values not fitting the characteristic's scale are a blocker). Reason: a case was built with "Judgement max 3" and values 0/1/3, which means little to the learner.
- 2 Dec 2026: Added a visual layer as a strong default (a rule of thumb of about one to three images per episode, deviations explained in one line, never a gate). World building: a "Visual world" part of the assets (one visual style for all images and avatars, key places, key objects or evidence, an image list). Outline and beats: plan images per episode (establishing image after the first character lines, evidence shown rather than told, a visual at the cliffhanger, optional gif) with a stage-check line. Manuscript: image items carry sender, alt text, a prompt in the recorded style and an optional caption. Build: each planned image is generated with the platform image tool (or the case folder's file), a local record is kept under `assets/`, and a failed image is reported, never dropped. Validation: a reported craft signal (alt text missing is a hygiene finding); the lint per-episode table gained image, gif and video counts. Reason: the case "Before the 9:00 Call" had no images except the cover and avatars, while best sellers use images, gifs and videos regularly.

## History before this repository (November 2026)

These notes come from the period when the skills were drafted as online documents. Wording in them such as "Doc" refers to that period. They are kept verbatim from `references/source-basis.md` of each skill and from two other files that carried revision notes.

### livecase-co-authoring

#### references/source-basis.md

Revision note, 17 November 2026: quality scorecard (15 criteria against FormFab v63) added as a standing proof check, owned per stage, scored in full at validation and written into the case as the final author note. Reason: the owner cannot review whole manuscripts; one scored table per revision replaces that.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: Doc readability rules added (section TLDRs, real headings and tables, no literal Markdown outside manuscript fences). Reason: the owner found the case Doc hard to read.

Revision note, 18 November 2026 (night): quality scorecard v2 with Group B dialogue and interaction (criteria 16 to 23, measurable procedures), dialogue lint and blind attribution test, confidence procedure, scorecard moved into the case Doc after the Manuscript with this case's revisions only. Reason: the owner needs evidence he can trust before sharing a case.

Revision note, 18 November 2026 (late): criterion 24 Length variance and cadence added (owner 06, co 05); criterion 19 narrowed to rebuttal and turn-taking. Reason: generated bubbles are uniformly two to three lines; the owner wants variance and cadence measured.

### livecase-learning-objectives

#### references/source-basis.md

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

### livecase-framework

#### references/source-basis.md

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

### livecase-basic-outline

#### references/source-basis.md

Revision note, 17 November 2026: this stage now scores its owned quality scorecard criteria (1, 7, 8, 10, 14) against the benchmark as part of its proof check, with 2 or less blocking the gate. Reason: the owner cannot review whole manuscripts; scored criteria per stage replace that.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

### livecase-world-building

#### references/source-basis.md

Revision note, 17 November 2026: this stage now scores its owned quality scorecard criteria (3) against the benchmark as part of its proof check, with 2 or less blocking the gate. Reason: the owner cannot review whole manuscripts; scored criteria per stage replace that.

Revision note, 18 November 2026: section renamed World; required output restructured into setting and time, organisation, learner role, cast with a seven-group character card, numeric model and data, evidence ledger, assets; quality check extended. Sources: LiveCase method world-building stages, Character Ensemble, Writing Guide, character-voices and visual-assets guidance. Reason: the owner found the previous World bible thin on characters, organisation and data.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

Revision note, 18 November 2026: character voice requirement added (voice brief in the card, voice tag on memos, voice assignment at build, silent-memo check at validation). Reason: built cases had voice memos with no character voice, so the feature did not work.

Revision note, 18 November 2026 (night): quality scorecard v2 with Group B dialogue and interaction (criteria 16 to 23, measurable procedures), dialogue lint and blind attribution test, confidence procedure, scorecard moved into the case Doc after the Manuscript with this case's revisions only. Reason: the owner needs evidence he can trust before sharing a case.

### livecase-detailed-beats

#### references/source-basis.md

Revision note, 17 November 2026: procedure step 6 now requires a roleplay outcome contract and the quality check has a matching dismissive-versus-thoughtful walkthrough. Added after the Test 02 review of The Target Nobody Believes In, where roleplays ended identically for every learner and nothing downstream used their result.

Revision note, 17 November 2026: the assessment design step now requires a named cast character as sender of every question and document, at most two characteristics with short plain names and an item-to-objective map, and the quality check has matching bullets. Added after the platform test build of 17 November 2026 (Test 02), which showed sender-less questions, objective-named characteristics and unformatted documents.

Revision note, 17 November 2026: this stage now scores its owned quality scorecard criteria (2, 5, 6, 10, 13) against the benchmark as part of its proof check, with 2 or less blocking the gate. Reason: the owner cannot review whole manuscripts; scored criteria per stage replace that.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

Revision note, 18 November 2026 (night): quality scorecard v2 with Group B dialogue and interaction (criteria 16 to 23, measurable procedures), dialogue lint and blind attribution test, confidence procedure, scorecard moved into the case Doc after the Manuscript with this case's revisions only. Reason: the owner needs evidence he can trust before sharing a case.

Revision note, 18 November 2026 (late): criterion 24 Length variance and cadence added (owner 06, co 05); criterion 19 narrowed to rebuttal and turn-taking. Reason: generated bubbles are uniformly two to three lines; the owner wants variance and cadence measured.

### livecase-manuscript

#### references/source-basis.md

Revision note, 17 November 2026: the writing rules now require a cast character as sender on every question and document line and formatted Markdown (title, summary, headings, bold labels, bullets, tables for numbers) for every browser document, with matching quality-check bullets. Added after the platform test build of 17 November 2026 (Test 02), which showed sender-less questions, objective-named characteristics and unformatted documents.

Revision note, 17 November 2026: this stage now scores its owned quality scorecard criteria (3, 4, 9, 11, 12, 14) against the benchmark as part of its proof check, with 2 or less blocking the gate. Reason: the owner cannot review whole manuscripts; scored criteria per stage replace that.

Revision note, 17 November 2026: items in the manuscript now follow layout v2 as defined in the manuscript contract (script-style header with ID, type, sender and tags; speech, option scores, gates and grants, fenced documents and fenced knowledge bases visible on the item), with a matching quality-check bullet. Reason: the owner could not read the previous manuscript as a script.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

Revision note, 18 November 2026: character voice requirement added (voice brief in the card, voice tag on memos, voice assignment at build, silent-memo check at validation). Reason: built cases had voice memos with no character voice, so the feature did not work.

Revision note, 18 November 2026 (night): quality scorecard v2 with Group B dialogue and interaction (criteria 16 to 23, measurable procedures), dialogue lint and blind attribution test, confidence procedure, scorecard moved into the case Doc after the Manuscript with this case's revisions only. Reason: the owner needs evidence he can trust before sharing a case.

Revision note, 18 November 2026 (late): criterion 24 Length variance and cadence added (owner 06, co 05); criterion 19 narrowed to rebuttal and turn-taking. Reason: generated bubbles are uniformly two to three lines; the owner wants variance and cadence measured.

### livecase-teaching-notes

#### references/source-basis.md

Revision note 2026-11-17: Added the characteristics rule (at most two, short learner-facing names, objectives reported through an item-to-objective map) to the scoring step and quality check. Reason: platform test build 17 November 2026 (Test 02) showed sender-less questions, objective-named characteristics and unformatted documents.

Revision note, 17 November 2026: this stage now scores its owned quality scorecard criteria (15) against the benchmark as part of its proof check, with 2 or less blocking the gate. Reason: the owner cannot review whole manuscripts; scored criteria per stage replace that.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

### livecase-validate

#### references/source-basis.md

Revision note 2026-11-17: Added three checkpoints to the manuscript and saved-platform fidelity reviews: question and document sender (blocker), characteristics count, names and item-to-objective map (major), and structured Markdown browser documents (major). Reason: platform test build 17 November 2026 (Test 02) showed sender-less questions, objective-named characteristics and unformatted documents.

Revision note, 17 November 2026: quality scorecard (15 criteria against FormFab v63) added as a standing proof check, owned per stage, scored in full at validation and written into the case as the final author note. Reason: the owner cannot review whole manuscripts; one scored table per revision replaces that.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

Revision note, 18 November 2026: character voice requirement added (voice brief in the card, voice tag on memos, voice assignment at build, silent-memo check at validation). Reason: built cases had voice memos with no character voice, so the feature did not work.

Revision note, 18 November 2026 (evening): checkpoint (iv) Voices now checks aiVoice and audioPath on a saved case and treats a manual web-app voice assignment without the owner's acceptance as a major. Reason: voice assignment is now automatic through assign_character_voices and generate_voice_memo_audio, so the owner wants it done without a human step.

Revision note, 18 November 2026 (night): quality scorecard v2 with Group B dialogue and interaction (criteria 16 to 23, measurable procedures), dialogue lint and blind attribution test, confidence procedure, scorecard moved into the case Doc after the Manuscript with this case's revisions only. Reason: the owner needs evidence he can trust before sharing a case.

Revision note, 18 November 2026 (late): criterion 24 Length variance and cadence added (owner 06, co 05); criterion 19 narrowed to rebuttal and turn-taking. Reason: generated bubbles are uniformly two to three lines; the owner wants variance and cadence measured.

### livecase-platform-build

#### references/source-basis.md

Revision note 2026-11-17: Added the question sender (from_id), characteristics (at most two, short names) and browser document (Markdown title, summary and content) rules to the character, conversion and readback steps. Reason: platform test build 17 November 2026 (Test 02) showed sender-less questions, objective-named characteristics and unformatted documents.

Revision note, 17 November 2026: quality scorecard (15 criteria against FormFab v63) added as a standing proof check, owned per stage, scored in full at validation and written into the case as the final author note. Reason: the owner cannot review whole manuscripts; one scored table per revision replaces that.

Revision note, 17 November 2026: step 7 now maps manuscript layout v2 elements to payload fields (sender to from_id, gates and grants to badge_id and givesBadgeId, option scores to characteristics, correct flag, browser and ai-chat fields). Reason: the owner could not read the previous manuscript as a script, so the manuscript contract moved to layout v2 and the build must read it unchanged.

Revision note, 18 November 2026: 'World bible' renamed 'World' to match the case template.

Revision note, 18 November 2026: section TLDR and Doc formatting rules added (see the orchestrator's Doc readability rules). Reason: the owner found the case Doc hard to read.

Revision note, 18 November 2026: character voice requirement added (voice brief in the card, voice tag on memos, voice assignment at build, silent-memo check at validation). Reason: built cases had voice memos with no character voice, so the feature did not work.

Revision note, 18 November 2026 (evening): voice assignment is now automatic through assign_character_voices and generate_voice_memo_audio; the web app is no longer a default fallback. Reason: the owner wants the process to do it without a human step.

Revision note, 18 November 2026 (night): quality scorecard v2 with Group B dialogue and interaction (criteria 16 to 23, measurable procedures), dialogue lint and blind attribution test, confidence procedure, scorecard moved into the case Doc after the Manuscript with this case's revisions only. Reason: the owner needs evidence he can trust before sharing a case.

Revision note, 18 November 2026 (late): criterion 24 Length variance and cadence added (owner 06, co 05); criterion 19 narrowed to rebuttal and turn-taking. Reason: generated bubbles are uniformly two to three lines; the owner wants variance and cadence measured.

### livecase-manuscript

#### references/manuscript-chat-types.md

Revision note 2026-11-17: added the question-sender rule (cast character on every question and document, from\_id set by the build), the characteristics naming and count limit, and the formatted-Markdown rule for browser documents. Reason: the platform test build of 17 November 2026 (Test 02) showed sender-less questions, objective-named characteristics and unformatted documents.

Revision note, 17 November 2026: item layout v2 (script-style header with ID, type and sender; option-level scoring; badge grants and gates; fenced markdown/html documents; fenced knowledge bases for AI roleplay), adapted from the server pipeline script conventions. Reason: the owner could not read the previous manuscript as a script.

Revision note, 18 November 2026: character voice requirement added (voice brief in the card, voice tag on memos, voice assignment at build, silent-memo check at validation). Reason: built cases had voice memos with no character voice, so the feature did not work.

### livecase-co-authoring

#### assets/case-source-of-truth-template.md

Revision note, 18 November 2026 (late): criterion 24 Length variance and cadence added (owner 06, co 05); criterion 19 narrowed to rebuttal and turn-taking. Reason: generated bubbles are uniformly two to three lines; the owner wants variance and cadence measured.
- 2 Dec 2026: Removed the allocated-balance question type (`question-allocated-balance`) from all skills; the build stops and validation hygiene (lint: "unsupported question type") reports it as a blocker.
- 2 Dec 2026: Added references/gif-emotions.md (manuscript skill): the platform's AI packager emotion-to-GIF mapping (10 emotions, 33 URLs, from livecaseplus-server `stages/packager.ts` `gifMapping`). A gif item now carries `emotion:` plus alt text, the build sets gifUrl from the table (author may override with a URL), and an emotion not in the table stops the build. The visual layer is now a rated validation check, V (0, 1 or 2 with quoted evidence): a 0 (no images beyond cover and avatars) blocks Ready, a 1 is a reported finding, missing alt text stays hygiene; updated validation, quality review, the case-file scorecard table, the build's scorecard author note and co-authoring. Reason: the visual layer was only a craft signal and cases still shipped without images.
- 2 Dec 2026: Episode and section titles are the bare name (no EP1, Episode 1, E1, Part 1 or number prefix) because the platform numbers episodes itself; added to the manuscript contract, the build (set and read back) and validation hygiene. Reason: a built case showed "E1: EP1: Two Stories". The lint is unchanged (it does not parse episode titles).
- 2 Dec 2026: Added case-title guidance as a strong default: `<Story name> | <Teaching topic>` (1 to 4 words each, at most about 60 characters, topic is what a professor would search for, no subtitle sentences; deviations get a one-line reason). Set in co-authoring and the case-file template, checked in learning objectives, used by the build for create_case, and a missing teaching topic is a validation hygiene finding (not a blocker). Reason: a case was titled "Before the 9:00 Call", which says nothing about what it teaches; best sellers follow "Move - Leadership Performance", "Plymouth Corp | Crisis Management".
