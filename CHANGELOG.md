# Changelog

## 2026-12

- 1 Dec 2026: Imported the local snapshot of the LiveCase authoring skill suite (v0.7.1-draft, 17 Nov 2026).
- 1 Dec 2026: Merged the newer online drafts of the skills (texts as of 18-19 Nov 2026).
- 1 Dec 2026: Added packaging for Claude Code, Codex and ChatGPT, the pre-commit checks and the team README.
- 1 Dec 2026: Added the progress checklist at the top of the case file.
- 1 Dec 2026: Added the case folder rule: everything generated for a case is kept in one case folder.
- 1 Dec 2026: Added the symlink installer and the start-of-session update reminder.
- 1 Dec 2026: Switched the case source of truth to a local Markdown case file (`case.md`) and removed the online-document dependency from the skills and docs.
- 1 Dec 2026: the platform build now sets the cover image and every character avatar as a required, read-back step; validation treats a missing cover or avatar as a major finding.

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
