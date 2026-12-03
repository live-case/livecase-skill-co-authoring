---
name: livecase-platform-build
description: Convert a reviewed LiveCase manuscript into platform content through the LiveCase MCP only after staged validation and explicit build authorization. Supports standalone entry with the same prerequisites.
---

# Final platform build

Goal: Create a faithful, verified LiveCase implementation of the approved manuscript and educator materials within the user's authorized scope. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Verify the case file, approved objectives/framework/design/manuscript/teaching notes, current asset register, the manuscript validation report and the final validation report. Direct invocation does not bypass these prerequisites. Obtain missing approvals or repairs before any platform mutation. A Needs revision or Needs verification verdict involving required content, branches or assets blocks the build until resolved and rechecked.

3. Prepare a concrete build plan: exact manuscript revision, case title/type, target case ID or new-case intent, sections, entities, chats, assets, the cover image and each character's avatar with its source file in the case folder or the brief it will be generated from, scoring and teaching notes to write. Present material unresolved items. Require explicit authorization of this build scope; do not ask again if that exact scope is already authorized.

4. Before executing, re-read the case file's current revision and ensure it has not materially changed since authorization. Discover current LiveCase schemas and guidance. If the connector is absent, prepare the conversion plan and report the dependency; do not invent calls or claim a build occurred.

5. For an existing case, call list_my_cases and select_case with the verified ID; inspect existing structure and preserve unrelated content. For an authorized new case, call create_case and use its returned selected case. Confirm the active case before subsequent mutations and stop if selection changes.

6. Create required sections, characters, badges and characteristics before referring to their returned IDs. Use lookup_chat_type for exact payloads. Episode-type cases omit section_id; season/series chats require the episode ID, never the season ID. Read characteristic scales before assigning scores. Episode and section titles on the platform are the bare name only ("Two Stories"): never prefix them with "EP1", "Episode 1", "E1", "Part 1" or a number, because the platform adds the numbering itself. The title passed to create_section/update_section is the bare name; the internal EP id stays in the manuscript and item ids only. Create at most two characteristics, with short names from the assessment design; never create one per objective.

7. Assign voices automatically. After creating the characters, call assign_character_voices (all characters; pass voice_brief_overrides with each card's voice brief so the pick follows the World section; overwrite only on a rebuild that changed a brief). Read back get_series_characters and confirm every speaking character has aiVoice. After creating the chats, call generate_voice_memo_audio with every voice-memo chat id (batches of up to 20) and confirm each returns generated or existing with an audioPath. Build meeting chats with data.chats lines whose characterId is the speaker's real character _id (inner _id empty), so every meeting speaker also needs an aiVoice. The connector has no tool to generate meeting audio (only generate_voice_memo_audio exists for voice memos): meetings save as text transcripts, and playable meeting audio is a web-app step, recorded in the build ledger as a blocker or an explicit owner-accepted deviation, never a silent gap. Record voice labels and memo audio status in the build ledger. If these tools are absent from the connector (older server), stop the build at this step and report it as a blocker with the tool names; do not fall back to the web app silently. A manual web-app assignment (Select Voice in the character editor, then generate audio on each memo) is allowed only when the owner explicitly accepts it for that build, and it is recorded as a deviation.

8. Set the cover image and every character avatar. This step is required on every build and is never skipped silently.

    - Cover: the case has one cover image (target `cover`). If the case folder holds an approved cover file, attach it with add_image_from_url. Otherwise generate it with generate_image from the case's premise and setting, following the tool's cover guidance, and record what was used in the asset register.
    - Characters: every character created in step 6 gets an avatar (target `character`, target_id the character's returned ID). If the case folder holds an image for that character, normally under `assets/characters/`, that file is the avatar: attach it with add_image_from_url. Only if no file exists, generate one with generate_image from the card's avatar brief.
    - Local files: add_image_from_url needs a public https URL to a JPEG, PNG, WebP or GIF of at most 10MB. A file in the case folder has no such URL on its own. Make it reachable through a temporary public link that the environment supports, attach it, then remove the temporary link. If you cannot produce a public URL, stop and tell the author which files could not be uploaded, and offer the two ways forward: they supply a URL, or you generate the image on the platform from the brief. Do not replace an approved file with a generated image without the author's agreement.
    - Scene and context images named in the manuscript (the planned visual layer) are attached the same way to their image or context-image chat: create the chat first (data: `imagePrompt`, `alt`, `size`; from_id of the sharing character), then pass its ID to generate_image (target `chat`, the prompt in the case's recorded visual style, 16:9 by default, `alt_text`) or, if the case folder already holds the file, to add_image_from_url. Save a local copy or a record (prompt, platform ID, result) in the case folder's `assets/` subfolder. A gif chat is created with its alt text and a gifUrl taken from references/gif-emotions.md (in the livecase-manuscript skill) for the emotion the manuscript names, or the author's explicit URL. A gif whose emotion is not in that table stops the build and is reported, never silently skipped or swapped for another emotion. A planned image that fails to generate or attach is reported with the reason in the build report, never silently dropped.
    - Read back: confirm from the saved case that the cover is set and that every character has an avatar. Record each image in the build ledger: source file or prompt, target, platform ID and result. A missing cover or a character without an avatar is a build blocker to report, not a detail to leave for later.

9. Question types outside the supported list, such as question-allocated-balance, are a blocker: stop the build and report it. Convert faithfully, preserving wording, order, voices, length variation, evidence placement and branch behavior. Use supported batch creation within its current limits. Maintain a ledger from manuscript IDs to returned platform IDs and batch outcomes. After an uncertain write, inspect saved content before retrying so content is not duplicated. Set from_id on every question and browser chat to the manuscript's sender; if the manuscript lacks one, stop and report rather than omitting it. A browser payload carries title, screenReaderSummary and Markdown content as written. Map layout v2 elements (defined in the manuscript contract) to payload fields:

    - header sender: from_id
    - [gate: badge X]: top-level badge_id
    - [grants badge: X]: answers[i].givesBadgeId
    - [<Characteristic>: value]: answers[i].characteristics[{characteristicId, value}]. Create each characteristic as type average with averageOutOf 100 unless the case file records a deviation with its reason; read the characteristic back before assigning values and express every value on its own scale (0 to 100 by default, such as 90 / 60 / 30 / 0), never 1 to 5 or 0 to 3. If a manuscript value does not fit the characteristic's scale, stop and report rather than rescaling silently.
    - BEST / REASONABLE / POOR labels: author annotations only, not mapped to any field; scoring is the characteristic values. Never set the deprecated correct-answer flag (isCorrect, shouldScore, correct) on any option of any question type, even if the schema accepts it and even if an old manuscript has "(correct)": ignore it. After building, read back every question and confirm no answer has isCorrect true (a stored isCorrect: false default is fine); any true is a build defect to fix with update_chat before reporting done.
    - browser title:, summary:, fence: data.title, data.screenReaderSummary, data.content
    - ai-chat Prompt for participant: data.userPrompt; knowledge-base fence: data.knowledgeBase; [limit: n exchanges]: data.limit; Grading: data.gradingCriteria; Feedback instructions: data.feedbackInstructions
    - card voice brief: assign_character_voices.voice_brief_overrides
    - manuscript [voice: ...] tag: informational only; the sender's aiVoice is the source of truth  

    Confirm the field names gradingCriteria and feedbackInstructions (and the others) against lookup_chat_type at build time; if the schema differs, follow the schema and record the difference in the case file.

10. create_case (and any update_series title or marketing metadata) uses the case file's title exactly, in the format `<Story name> | <Teaching topic>`; if the title lacks a teaching topic, stop and ask the author rather than inventing one. Use current supported fields for metadata and teaching notes. As inspected in this draft, update_series accepts teacherNotes Markdown, not teachingNotesAdditionalSections. Recheck the schema at execution. Upload or generate only authorized assets; do not substitute unapproved material for missing evidence. The cover and avatars are handled in step 8.

11. Read back all saved sections, chats, branches, linked assets, the cover image and every character avatar; compare against the approved manuscript and run the saved-case quality review over every page. Repair conversion defects within the authorized scope. Substantive story changes return to the manuscript review stage. Read back that no section title starts with an episode or number prefix (EP1, Episode 1, E1, Part 1, 1.) and repair any with update_section. Read back that every question and browser chat has a from_id, that the characteristics count and names match the assessment design, and that browser content kept its Markdown structure. Read back the final author-note scorecard and confirm it carries the current revision's column. Read back that every speaking character has aiVoice (get_series_characters) and every voice memo has an audioPath (get_series_chats); absence of the voice tools is a reported blocker, never a silent gap.

12. After the build is read back, create or extend one author-note chat at the very end of the case holding the quality scorecard: a Markdown table whose columns are Quality (rows Q1 to Q6, then V Visual layer, then Hygiene) and one column per revision of this case only (Rev 1 (date), Rev 2 (date), ...), each Q cell holding the 0, 1 or 2 rating with its quoted evidence and the Hygiene cell Pass or Fail, plus a Verdict row (Ready when Q1 to Q4 are 2, V is at least 1 and hygiene passes), no other case's name, then the three highest-leverage changes and the five item ids an owner should read as a learner. Use type: "author-note", a top-level message string and position: "end", with no data and no from_id; the note is invisible to learners. On a rebuild or a later revision, update the existing note by adding a column; never overwrite earlier columns.

13. The final chat is the author-note scorecard with the current revision's column.

14. Record the case link, actual IDs, revision, conversion results, quality findings and unresolved runtime/pilot checks in the case file, and save payloads, the build report and fidelity checks as files under `build/` in the case folder. Stop on permission/schema failures, ambiguous writes or unexpected target changes and reconcile before continuing. Do not publish, distribute, invite users, delete content or overwrite unrelated work without separate applicable authorization.

## Stage design requirements

Use the approved typed manuscript as the conversion contract. Map authoring item IDs and display names to real returned platform IDs. Inspect current schemas for each used type, including scoring, feedback and media behavior; pipeline name-based fields are not MCP fields.
Do not repair a missing exhibit, rewrite a question, change scoring or redesign a branch silently while building. Record incompatibilities in the case file and return material content changes to manuscript review. After the authorized build, compare every saved item with the approved script, then report runtime behavior separately.

## Inputs

The case file, current stage approvals, completed manuscript and teaching notes, manuscript validation and final validation evidence, explicit build authorization, and LiveCase MCP access.

## Output

Save this stage's deliverable in Final build authorization and results in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the case id and title, the counts by type, the badges, the cover and avatars set, the other images, the deviations count, the unverified runtime items. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Saved case with source-to-platform mapping, readback comparison, saved-content quality review and scoped readiness report.

## Working rules and references

Read [Working contract](references/working-contract.md) for independent use, the case file, review records and revision handling. Read [Source basis](references/source-basis.md) when checking provenance or resolving old guidance.

## Stage transition and context compaction

After completing the final quality check and obtaining or reusing the user's approval of the current revision:
1. Save the artifact and quality evidence in the case file. Record unresolved items and actual approval; do not compress away a blocker. Update this stage's row and the Now, Next step and Next skill lines in the Progress table.
2. Update a short Resume checkpoint in the case file: case file path; current revision; completed stage; approved decisions and constraints; artifact section links and IDs; quality status and unresolved items; next stage and minimum sections to read; authorization boundaries and any platform IDs or uncertain writes.
3. Request context compaction before loading the next stage. Use an exposed compaction tool if the environment provides one. If compaction is user-operated, ask the user to run the supported compact command (for example /compact where available). Do not send a slash command through a shell or claim a plain-text request executed it.
4. If compaction is unavailable, say so once, retain the checkpoint and offer a fresh conversation using it if needed. A summary alone does not shrink the existing context window. Continue within the user's authorized scope while loading only the next skill and its required case file sections.
5. After compaction or a new session, reread the checkpoint and current relevant case file sections. Check revisions and preserve approvals, unresolved findings and permissions. Do not reread the entire library or paste earlier drafts into the next stage.

Use this transition when handing off to a next stage, including after a standalone skill. If the user requested only this stage, save the checkpoint and stop at that scope. A failed quality check returns to repair and review, not to the next stage. After the final build, save a closing checkpoint; no additional stage is implied.


## Source-of-truth handoff

Before handing off or requesting compaction, save and verify the current stage in the case file. Carry its path, revision, section links, approval status and unresolved findings in the Resume checkpoint. Resume from the case file rather than relying on conversation memory.

## Section example

Reference for a build verification checklist: FormFab, Tasks, p. 15, and Appendix A: Detailed Scenario Outline, pp. 34-35.
What to learn: the task inventory differentiates multiple-choice questions, open AI conversations, ranking, written responses and feedback, while the walkthrough explains their order. These are useful categories for checking fidelity after conversion.
Adaptation: in the case file's Build plan, map each approved manuscript item ID to the actual returned platform ID, type, order, evidence asset, branch condition, scoring behavior and readback result. Resolve assessment ambiguities before authorizing the build. Save the exact authorization and reviewed manuscript revision alongside that map.
Proof check: verify every saved page against the approved manuscript and log runtime behavior separately. These teaching notes do not demonstrate a successful MCP build, current schema support, or tested AI behavior. Use current tool schemas and the existing final authorization gate. No platform case should be created merely to use these examples.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- Exact target, manuscript revision and build scope match the user's authorization.
- All references use returned IDs, every required asset is present and chat ordering and branch conditions match the manuscript.
- Scoring scales and teaching notes survived conversion accurately, with no invented fields.
- Every saved page was reviewed; tool success is not substituted for content validation.
- The saved case has a cover image, confirmed by read-back.
- Every character has an avatar, taken from the case folder's file where one existed, confirmed by read-back; any image that could not be attached is reported as a blocker with the reason.
- Every speaking character (including meeting speakers) has aiVoice and every voice memo has audio; meeting audio status is reported; absence of the voice tools is a reported blocker, never a silent gap.
- The scorecard author note exists as the final chat, is invisible to learners, and carries the current revision's column with earlier columns intact.
- No publication or unrelated changes occurred. Any unresolved runtime or live AI behavior is reported.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
