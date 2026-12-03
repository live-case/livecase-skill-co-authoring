---
name: livecase-co-authoring
description: Guide a LiveCase through sequential design stages, evidence-backed quality gates, user reviews and context handoffs before a final authorized platform build.
---

# LiveCase co-authoring

Goal: Co-author a coherent, teachable LiveCase with the user, progressing from learning intent to a validated manuscript and educator materials, a final validation, then to an explicitly authorized platform build while preserving decisions and quality across stages. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Check for skill updates once at the start of a session. If a shell is available, run `scripts/check_update.sh` from this skill's folder. If the output starts with `UPDATE_CHECK: behind`, tell the author in one or two lines how many changes are waiting, what the newest ones are, and the update command, then continue with the current version unless they ask to update first. If it starts with `UPDATE_CHECK: failed`, say once that the update check could not run and why. Stay silent on `up to date`, `skipped` and `unavailable`. Never pull, reset or edit the skill files yourself during a case, and never let this check block the work.

2. Find or create the case file before anything else. If the author points to an existing case file, or one for this case already exists in the working folder, open it, record its path and current revision, and read the Progress table. Never start a second case file for the same case. If there is none, create it now, without waiting for the brief to be complete: create the case folder (see Case folder below), copy the [case template](assets/case-source-of-truth-template.md) into it as `case.md` with every section present, and fill in what is already known: the case title or working title, today's date, the case file path, the case folder, revision Rev 0, the working mode (Guided), and the Progress table with each step's skill file and step 0 set to In progress. Leave everything else as the template's square-bracket placeholders. Then give the author the link to the file, as a clickable Markdown link to its full path, and tell them they can keep it open beside the chat while it fills in.

3. Orient the author before asking for anything, following Working mode below. In a new case, the first reply explains the process in plain language (what a LiveCase is being built into, the stages in order, what the author decides at each one, where everything is saved and how to switch to automatic), then asks the first brief questions. It does not draft any stage output. On a resumed case, give the short version: where the case is, what was last approved and what happens next. Record the working mode in Document control.

4. Confirm audience, purpose, duration, delivery constraints, source materials and whether the case is factual or fictional, and write the answers into Brief and constraints as they are agreed. In guided mode, ask these a few at a time and wait for the answers; do not fill them with assumptions and move on. Case title (strong default; a deviation needs a one-line reason in the case file): `<Story name> | <Teaching topic>`, separator " | ". Story name: 1 to 4 words, memorable, usually the fictional company, product or a short hook (for example "Move", "Plymouth Corp", "Before the 9:00 Call"). Teaching topic: 1 to 4 words, the discipline or skill a professor would search the catalogue for (for example "Difficult Conversations", "Crisis Management", "Negotiations"); name a framework only if it is widely known by name (for example "Innovator's Method"). Whole title at most about 60 characters; no subtitle sentences, no learning-objective wording, no "A case about...". Example: "Before the 9:00 Call | Difficult Conversations". Replace placeholders section by section as the work progresses; a section that has not been started keeps its placeholders, and a step is never marked Done while its section still contains one.
5. Read the Progress table at the top of the case file first (inside Document control, under Progress), then the Resume checkpoint, stage decisions and relevant existing artifacts. Start at the earliest incomplete or materially affected stage. Existing work may satisfy a stage after review; do not restart sound work. If the case file has no Progress table, add one from the case template and fill it from the existing sections and approval records before doing anything else.
6. Run the numbered stages below, one at a time, in the working mode. In guided mode, that is one stage per turn at most: introduce the stage, ask what it needs, draft, present, then stop and wait for the author. Read the active subskill's instructions and necessary inputs. Each subskill can also be requested independently and must check its own prerequisites.
7. At each stage, deliver the concrete output, perform the proof check and quality control, discuss decisions with the user and record the approved revision.
8. Update the Progress table in Document control, save the Resume checkpoint and request context compaction between stages, following the transition procedure below. Load the next stage only after the current quality and review gate.
9. Make the LiveCase MCP build the final stage. Preparation and manuscript approval do not authorize platform creation. Confirm the exact target, source revision and write scope before the first mutation.

## Working mode

There are two working modes. Guided is the default. Automatic is used only when the author asks for it in their own words.

### Guided mode (default)

The author is taken through the process step by step. They should always know where they are, what is being asked of them and why, and what comes next. Being a little too explicit about the process is better than leaving the author to guess it.

**Opening orientation.** The first reply on a new case explains the process before any work is done. Keep it readable in about a minute, in plain language, with no internal labels (no Q1 to Q6, no gate or scorecard jargon). It covers:

- what the author will have at the end: a playable LiveCase on the platform, with teaching notes;
- the stages in order, as a numbered list, one line each saying what gets made and what the author decides there (brief, learning objectives, framework, basic outline, world building, detailed beats, manuscript, manuscript validation, teaching notes, final validation, platform build);
- how each stage works: a few questions, then a draft saved in the case file, then the checks that were run, then the author's review and approval before moving on;
- where everything lives: the link to the case file;
- what is needed from the author now, and roughly how much of their input the early stages take compared with the later ones;
- that they can say "run it automatically" at any point, for the whole case or for some stages, and can switch back.

End the orientation with the first brief questions. Do not draft objectives, an outline or any other stage output in the same reply.

**At the start of each stage.** Say in two to four lines what this stage is, why it matters for the finished case, what it needs from the author and what they will get back. Then ask the questions the stage needs, at most about three per message, each with a suggested answer or a short set of options the author can accept, change or reject. Wait for the answers. A suggestion is labelled as a suggestion and is never written into the case file as a decision until the author accepts it.

**Inside a stage.** Where a stage turns on a real choice (the central dilemma, the framework, the shape of the arc, the cast), show the options and get the author's pick before writing the full artifact around one of them. Do not ask for approval of a plan of work; ask about the choices that change the result.

**At the end of each stage.** Present the result as described in Proof check and user review, say plainly what approval means and what the next stage will be, then stop. Do not begin the next stage in the same turn. Silence, a thank-you or a question from the author is not approval.

**On resuming.** Give the short orientation: where the case is, what was last approved, what is waiting on the author and the next step, with the link to the case file.

An author who has supplied a complete brief or a lot of source material has saved questions, not asked for automatic mode. Skip the questions their material already answers, show how it was read, and still go stage by stage.

### Automatic mode (only on request)

Switch to automatic only when the author says so explicitly, for example "do it automatically", "run the whole thing", "don't stop to ask me" or "autopilot". Do not infer it from a short message, from impatience, from a detailed brief or from the absence of an answer. If the request is unclear about scope, ask once whether it covers the whole case or only some stages.

In automatic mode:

- give the opening orientation in a short paragraph instead of the full version, and say that the run is automatic and where it will stop;
- make the decisions the author would have been asked for, and record each one in the case file as an assumption with its reason, so the author can find and overturn it;
- run every stage's proof check and quality control in full; automatic changes who answers the questions, not the quality bar;
- move to the next stage without waiting when the stage check passes. Set the stage to Awaiting approval with the note "advanced in automatic mode, author review pending". Never set Done and never record an approval the author did not give;
- stop and ask when a stage check fails and cannot be repaired without an author decision, when a fact is needed that only the author has, or when a choice would be costly to undo;
- always stop before the platform build. Automatic mode never authorizes a platform write; that needs the explicit authorization described under Execution boundaries;
- at each stop and at the end, list the assumptions made and the stages waiting for review, with the link to the case file.

The author can return to guided mode at any time; the stages advanced automatically stay Awaiting approval until they review them.

### Recording the mode

Write the working mode in Document control: Guided, or Automatic with its scope, the date and the author's words that asked for it. Read it on resuming. A new session does not carry automatic mode over to a different case.

## Stage design requirements

Before stage 1, complete the Brief and constraints in the case file: audience, prior knowledge, learner role, central dilemma, factual/fictional scope, delivery mode and separate play, preparation and debrief time budgets. Record assumptions and open decisions.
Run this sequence: brief; objectives; framework; basic outline; world building; detailed beats and assessment design; typed manuscript; manuscript validation; completed teaching notes; final validation; authorized platform build. The brief belongs to this orchestration skill, not a new mandatory standalone skill. Start the debrief plan alongside the outline and complete it against the validated manuscript.
Stage 6 must deliver an ordered Markdown manuscript with explicit chat types, exact visible content, sender, item IDs, private AI knowledge bases, feedback and branch conditions. Read the [manuscript contract](../livecase-manuscript/references/manuscript-chat-types.md).
At each gate, require evidence IDs, findings and an approved revision, not a general statement that the work looks good. Distinguish document consistency, learner-route walkthrough, saved-platform fidelity and runtime/pilot checks. Keep unavailable checks marked Needs verification.

Quality model: the six qualities. Every stage check is a few questions answered by quoting the stage's artifact, not a numeric quota (the only numbers are the hook positions in Q1). A "no" or an unquotable answer blocks the gate until repaired or explicitly accepted by the user. Each quality is designed at the stage where it is created:

- Q1 Hook and open loops: the case opens in the middle of the action: first character speaks within the first 3 items, the dilemma is felt within about 5 items, onboarding and orientation come after the hook, never before. Each episode plants at least one curiosity question and ends on an unresolved one (cliffhanger). Loops are also made between beats: each beat links to the previous one by "but" or "therefore", never "and then", loops come in three sizes (scene, episode, case), and episodes after the first open by picking up the previous cliffhanger. Every loop opened is paid off with a payoff worth the wait; an open-loop ledger (loop, size, planted in, paid off in, payoff, cliffhanger) tracks it. Designed in stage 3 (cold-open plan, ledger start), stage 5 (cold open, cliffhangers, payoffs) and kept in stage 6.
- Q2 One decision with a clock: the case is about a single contested professional decision, statable as one question by the end of episode 1, with a deadline or pressure. Two sensible experts would answer it differently. Stage 3.
- Q3 Something changes every episode: new information, a twist or rising stakes forces the learner to re-think. An episode where nothing changes the decision is a lecture. Stage 3, carried by 5 and 6.
- Q4 The framework is a tool, not a lecture: every key framework concept appears as something the learner uses to act or decide (a number to set, a lever to pull, a trap to spot), ideally before or instead of being explained. Stage 5 (concept-to-learner-action map), kept in stage 6.
- Q5 Characters who want something from you: each character has an agenda, what they want from the learner and why giving it to them would be a plausible mistake. Agenda matters more than voice polish. Stage 4, kept in stage 6.
- Q6 Something real to carry into class: each episode leaves the professor something to run live (a position to defend, a number, a role play, a negotiation, a debate). Stage 5, kept in stage 6.

Alongside the six qualities, a rated visual layer check, V (0, 1 or 2; about one to three images per episode, an establishing image after the first character lines, evidence shown not told, one consistent style, alt text on every image; designed in stages 2, 3 and 5 and kept in 6; a 0 blocks Ready, a 1 is a reported finding, a deviation from the per-episode rule of thumb needs a recorded reason but a case with zero images still blocks), and a hygiene check (not a quality): credibility and continuity, meaning no contradictions, no author notes left in learner text, consistent names and business detail that holds up. Craft signals are reported and never gated: consequence of choices and branching, reaction to learner input, distinct voices, pacing and bubble-length variety, and opening length beyond the hook rule.

Validation runs twice, with the same skill. The full review is the manuscript validation at stage 7, right after the manuscript is written and before any teaching notes exist; a shorter final validation at stage 9 confirms the whole package after the teaching notes. The scorecard is produced at stage 7, Manuscript validation, and confirmed or updated at stage 9, Final validation. It uses the Validation skill's scorecard v3: the six qualities rated 0, 1 or 2 with quoted evidence, hygiene, craft signals, and a side-by-side comparison against a reference case. The gate passes only when Q1, Q2, Q3 and Q4 are all rated 2 and V is at least 1; Q5, Q6 and V are rated and reported (a V of 1 is a finding, a V of 0 blocks). The scorecard lives in the case file's Quality scorecard section, after the Manuscript, with one column per revision of this case (Rev 1, Rev 2, ...) and never another case's name, and the build writes it into the case as the final author note. A stage gate does not pass while its stage check has an unaddressed "no", unless the user accepts it explicitly.

### Case file readability rules

**TLDR in every section.** Every top-level section of the case file opens with a TLDR: three to six short bullets a human can read in thirty seconds, giving counts and names before any detail. World lists the cast (name and role, one line each), the organisations, the period, and the counts of evidence atoms and assets. Detailed beats lists the scenes with one line each, the item count, the badges, the roleplays and the total points. Learning objectives lists the objectives one line each. Framework lists its elements one line each. Basic outline lists scenes and tentpoles. Manuscript lists the scenes with item counts and a one-line hook each. Quality scorecard gives the six quality ratings, whether the gate passed and the confidence checks passed. Teaching notes gives debrief length, phases and the scoring line. Manuscript validation and Final validation each give verdict and counts. Final build gives the case id and counts. The TLDR is written last, after the section is complete, and updated whenever the section changes.

**Formatting.** The case file is Markdown. Use one heading level for each top-level section, the next level for its parts and the next for an entity such as a character card or a scene; Markdown tables for every register (cast overview, organisations, evidence ledger, asset register, badges, item-to-objective map, scorecard, findings); bold labels followed by short text for card fields; paragraphs of at most four lines. Do not fake structure with bold lines or manual numbering where a heading, list or table belongs. Fenced blocks in the Manuscript (knowledge bases, documents) are kept verbatim because the platform build reads them as written.

**Quality check.** Each stage's quality check includes: the section opens with a TLDR that matches the content; registers are Markdown tables; parts and entities have real headings.

## Case folder

Everything created for a specific case lives in one folder for that case, so the author can find it and nothing is scattered across temporary or unrelated locations.

- **One folder per case.** Name it with a short lowercase slug of the case title or topic (for example `target-nobody-believes-in`). Create it in the location the author names; if they named none, create it inside the current working folder under `cases/` and say where it is. If the title is not known yet, use a working slug from the topic and rename the folder once the title is agreed, updating the paths in Document control. Reuse an existing case folder if there is one, and never create a second folder for the same case. Record the location in Document control, beside the Progress table.
- **The case file sits at its root.** `case.md` is the source of truth and lives at the top level of the case folder. Companion files, such as separate teaching notes, sit beside it and are linked from it by relative path.
- **Every generated file goes in it**, in these subfolders, created only when first needed:
  - `assets/characters/` for character portraits and other character images;
  - `assets/scenes/` for scene, setting and context images;
  - `assets/documents/` for exhibits, data tables and other learner-facing documents;
  - `assets/audio/` for voice memos and other audio;
  - `research/` for sources, interview notes and extended calculations;
  - `reviews/` for scorecards, reference-case comparisons and validation reports;
  - `build/` for platform payloads, build reports and fidelity checks;
  - `drafts/` for alternate or superseded drafts worth keeping.
- **File names** start with the stable ID or name they belong to and say what they are (for example `helena-portrait.png`, `E1-S2-context.png`, `rev3-scorecard.md`). No spaces, no generic names such as `image1.png`.
- **The asset register points to the files.** Each asset row in the case file gives the file's path inside the case folder, and the platform URL or ID once it is uploaded.
- **Nothing is left outside.** If a tool can only write to a temporary location, move the result into the case folder before the stage is saved, and say so if a file could not be moved. Do not store case files in the skill library, and do not mix two cases in one folder.

A standalone subskill run uses the same folder and the same subfolders.

## Progress table

The case file opens with Document control, and Document control opens with the Progress table, under the heading "Progress". It is the first thing in the case file, the first thing read in every session and the last thing updated before stopping, so that neither the author nor the agent loses track of where the case is. On resuming after a break, a compaction or a change of chat, read this table before anything else, then open the skill file named in Next skill.

It has three lines and one table:

- **Now:** the stage in progress and the step inside it (for example "Stage 5, Detailed outline and beats: beat sheet for scenes 3 and 4").
- **Next step:** the single next action, and who owns it (agent or author).
- **Next skill:** the skill to load once the current gate passes, by name and file (for example `livecase-manuscript` and its SKILL.md path). After the final build, write "None, case built".
- A table with one row per step, 0 to 10, in order. Step 0 is the brief and case setup, owned by this skill. The columns are the step number and name, the skill file (the skill name plus the path its SKILL.md was loaded from here), the status, the approved revision and date, and a short note (open findings, what is waiting on the author). Refresh a path if it differs when you resume.

Status is exactly one of: Not started, In progress, Awaiting approval, Done, Stale. Done means the quality check passed and the author approved that revision; it is never set on a draft, an unsaved result or an assumed approval. Stale marks a stage that was Done but is affected by a later material change and needs review again.

Update the table at each of these moments, and read it back after saving:

1. When a stage starts: set it to In progress and fill Now, Next step and Next skill.
2. When the deliverable is saved and waiting for the author: set it to Awaiting approval.
3. When the gate passes and the author approves: set it to Done with the revision and date, then move Now, Next step and Next skill to the following stage.
4. When a material change affects earlier work: set every affected stage to Stale and point Next step at the earliest one.
5. Before any compaction, handoff or end of session, even mid-stage: make Now and Next step describe the exact point reached.

The table is a summary, not a record of approval. The stage sections and the Resume checkpoint hold the evidence. If the table and those sections disagree, trust the sections, correct the table and tell the author. A standalone subskill run updates its own row and the three lines the same way.

## Showing the author where the case file is

Give the author the link to the case file, as a clickable Markdown link to its full path, at these moments: when the file is created, at the start of every session or resumed chat, and each time a stage's deliverable is saved for review. When images or other assets are generated, link the files or their folder the same way. Do not paste whole sections of the case file into the chat in place of the link; summarise what changed and point to the file.

## Output

Save all stage artifacts and their approval records in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending. Open every section with its TLDR and format per the Case file readability rules.

## Sequence of skills

### 1. Learning objectives

Skill: [Learning objectives](../livecase-learning-objectives/SKILL.md).

Purpose: Define the learner change, audience, prerequisites and scope before designing a story.

Required output: An objective register with observable learner actions, success evidence and delivery constraints.

Proof check and quality control: For every objective, show what the learner will do and how the result demonstrates it. Challenge vague outcomes, missing prerequisites and objectives that exceed the time budget.

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 2, Framework.

### 2. Framework

Skill: [Framework](../livecase-framework/SKILL.md).

Purpose: Turn the selected theory into a practical way to reason about the case.

Required output: A sourced framework brief mapping objectives to application questions, common mistakes, best practices and evidence needs.

Proof check and quality control: Check the theory against its source, explain its limits and demonstrate how it changes a decision. Reject a framework that is only named or does not fit the objectives.

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 3, Basic outline.

### 3. Basic outline

Skill: [Basic outline](../livecase-basic-outline/SKILL.md).

Purpose: Shape the learner journey around a central dilemma and consequential tentpole events.

Required output: A scene-by-scene outline in play order, with the decision question and clock, each episode's what-changes line, the cold-open plan, the open-loop ledger start, and each scene's tentpole events, learner role, stakes, tasks, progression, estimated timing and planned evidence.

Proof check and quality control: Trace every tentpole to an objective, identify credible alternatives and check opening, development and payoff. Test whether the arc fits the audience and available time. Stage check by quoted evidence: Q1 (cold-open plan, ledger), Q2 (decision question and clock) and Q3 (what changes per episode).

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 4, World building.

### 4. World building

Skill: [World building](../livecase-world-building/SKILL.md).

Purpose: Make the setting, people and decision evidence coherent and credible.

Required output: A World section with setting and time, organisation(s) with decision rights and measures, the learner role in the world, a cast with one seven-group character card per character, a numeric model and data, an evidence ledger and an asset register.

Proof check and quality control: Check facts, arithmetic, chronology, incentives and distinct voices. Separate source-supported facts, authorized fiction and assumptions. Verify that evidence can distinguish the proposed choices. Stage check by quoted evidence: Q5 (every speaking character has an agenda and a plausible reason to give in).

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 5, Detailed outline and beats.

### 5. Detailed outline and beats

Skill: [Detailed outline and beats](../livecase-detailed-beats/SKILL.md).

Purpose: Specify the ordered experience before writing full dialogue.

Required output: A beat sheet identifying speaker or medium, evidence, learner action, consequence, objective, branch condition and timing.

Proof check and quality control: Walk each route. Required learner evidence must appear before the dependent question on that route. Check branch joins, pacing, meaningful agency and asset dependencies. Stage check by quoted evidence: Q1 (cold open by item 3 and about item 5, cliffhangers, loop payoffs), Q4 (concept-to-learner-action map) and Q6 (class takeaway per episode).

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 6, Manuscript.

### 6. Manuscript

Skill: [Manuscript](../livecase-manuscript/SKILL.md).

Purpose: Write the complete experience that learners will actually encounter.

Required output: Full dialogue, questions, answer options, feedback, exhibits, roleplay specifications and branch directions, with private instructions separated.

Proof check and quality control: Read every route as a learner. Prove answerability from prior visible evidence, recalculate numbers, inspect feedback and scoring, and check voice and pacing. Resolve essential missing assets before calling it build-ready. Stage check by quoted evidence that the planned Q1, Q4, Q5 and Q6 elements survived the writing. Report craft signals; they are not gates.

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 7, Manuscript validation.

### 7. Manuscript validation

Skill: [Validation](../livecase-validate/SKILL.md), first run (the full review).

Purpose: Review the whole manuscript in depth as soon as it is written, and repair it, before any educator material is built on it. This is the most important review in the process.

Required output: An evidence-based review of the manuscript, objective-to-interaction map, answerability table and prioritized repair record, with the scorecard v3 and its delta against the previous revision.

Proof check and quality control: Review all routes and essential assets. Record findings with beat IDs and learner impact. Produce the scorecard v3 (six qualities and the visual layer check V rated 0 to 2 with quoted evidence, hygiene, craft signals, side-by-side against a reference case) and its delta against the previous revision. The scorecard gate lives here: it passes only when Q1, Q2, Q3 and Q4 are all rated 2 and V is at least 1 (Q5, Q6 and V are rated and reported; a V of 1 is a finding, a V of 0 blocks). Make the repairs in the manuscript, re-run the affected checks and have the author approve the repaired revision. Needs revision or material Needs verification blocks teaching notes (stage 8), not just the build. Teaching-note checks are marked not applicable at this pass, with the reason that the notes do not exist yet.

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 8, Teaching notes.

### 8. Teaching notes

Skill: [Teaching notes](../livecase-teaching-notes/SKILL.md).

Purpose: Give educators a reliable way to prepare, facilitate and debrief this specific case.

Required output: Populated teaching notes, delivery guidance and a spoiler-free learner session sheet, built from the validated manuscript revision and linked to it.

Proof check and quality control: Cross-check objectives, facts, choices, scores, roles, timing and resources against the manuscript. Verify that debrief guidance uses case evidence, explains trade-offs and supports transfer. Report teaching-note usability as a craft signal; the educator can run the Q6 class takeaways from the notes alone.

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 9, Final validation.

### 9. Final validation

Skill: [Validation](../livecase-validate/SKILL.md), second run (the shorter final pass).

Purpose: Confirm the whole package (validated manuscript plus teaching notes) is consistent and ready before platform creation.

Required output: A short final review: the teaching-notes-to-manuscript cross-check (objectives, facts, choices, scores, roles, timing, resources), a statement of whether the manuscript changed since the stage 7 approval, and the build-readiness verdict.

Proof check and quality control: If the manuscript did not change since stage 7, do not redo the full review; reuse the stage 7 scorecard and record that. If it changed (for example writing the teaching notes exposed a problem), re-run the affected checks and scorecard rows, add a new scorecard column for the new revision with its delta, and mark stage 7 Stale as needed. Confirm every stage 7 finding is closed or explicitly accepted by the author. Run the confidence procedure before any external share. Needs revision or material Needs verification blocks the build.

Transition: After this gate passes and the revision is approved, save the Resume checkpoint and request compaction before stage 10, Final platform build.

### 10. Final platform build

Skill: [Final platform build](../livecase-platform-build/SKILL.md).

Purpose: Convert the reviewed content into LiveCase only after the final build scope is explicitly authorized.

Required output: A saved case, manuscript-to-platform ID map, conversion log, saved-content review, and cover image and character avatars set and read back.

Proof check and quality control: Verify target, revision and authorization before writing. Read every saved page back against the manuscript and review the saved experience. Report runtime and pilot checks separately from content fidelity. Write the scorecard author note.

Transition: After readback and review, save the case link, findings and closing checkpoint. Publication and distribution require separate applicable authorization.

## Proof check and user review at every stage

Run the active subskill's final quality check against the actual artifact, not its intended design. Record each applicable check as Pass, Needs revision or Needs verification, with evidence (objective, beat, evidence or section IDs), a short reason and a concrete repair or verification task. Mark inapplicable checks explicitly with a reason. Check factual and numerical consistency and proofread language, names, references and formatting.

Present the user with the artifact path, a brief account of what it accomplishes, the quality findings and the specific decisions requiring review. Do not ask for approval of an outline of work that has not been done. Reuse approvals that still apply. Do not mark approval on the user's behalf or infer it from silence.

Before advancing, resolve material failures and verify required dependencies, then obtain or reuse approval of that revision. Draft-only unknowns may remain if they do not undermine the current stage, but record who must resolve them and the stage they block. Changes to upstream decisions reopen only affected downstream reviews.

## Stage transition and context compaction

After completing the final quality check and obtaining or reusing the user's approval of the current revision:
1. Save the artifact and quality evidence in the case file. Record unresolved items and actual approval; do not compress away a blocker.
   Update the Progress table in Document control: this stage's status, and the Now, Next step and Next skill lines.
2. Update a short Resume checkpoint in the case file: case file path; current revision; completed stage; approved decisions and constraints; artifact section links and IDs; quality status and unresolved items; next stage and minimum sections to read; authorization boundaries and any platform IDs or uncertain writes.
3. Request context compaction before loading the next stage. Use an exposed compaction tool if the environment provides one. If compaction is user-operated, ask the user to run the supported compact command (for example /compact where available). Do not send a slash command through a shell or claim a plain-text request executed it.
4. If compaction is unavailable, say so once, retain the checkpoint and offer a fresh conversation using it if needed. A summary alone does not shrink the existing context window. Continue within the user's authorized scope while loading only the next skill and its required case file sections.
5. After compaction or a new session, reread the Progress table in Document control, the checkpoint and current relevant case file sections. Check revisions and preserve approvals, unresolved findings and permissions. Do not reread the entire library or paste earlier drafts into the next stage.

Use this transition when handing off to a next stage, including after a standalone skill. If the user requested only this stage, save the checkpoint and stop at that scope. A failed quality check returns to repair and review, not to the next stage. After the final build, save a closing checkpoint; no additional stage is implied.

## Case file and resuming work

Use [Case file template](assets/case-source-of-truth-template.md). Keep objectives, framework, outline, world, beats, manuscript, quality scorecard, manuscript validation, teaching notes, final validation, evidence, assets, reviews and build records in or linked from this case file. Use Appendices for research, interview notes, extended calculations, alternate drafts and supporting material. Label appendices by purpose, source, date and status; an appendix is not automatically an approved decision or learner-visible evidence. Document control carries the revision label (Rev 1, Rev 2, ... with a date); raise it whenever an approved section changes materially.

Keep the reusable skill library separate from case content. Make scoped edits and preserve collaborators' work. If the case file cannot be written, label the output as provisional and saving pending. Never claim a save or approval that did not occur.

Preserve stable IDs across stages. Evidence available only in private notes, appendices or later beats does not satisfy a learner prerequisite. Material changes invalidate affected approvals. An uncertain platform write must be reconciled before retrying.

## Execution boundaries

Read the linked subskill directly when named-skill invocation is unavailable. The co-authoring workflow needs its sibling skills; each standalone skill contains its own required references. Missing instructions are a dependency to resolve, not a completed handoff. This is a sequential workflow, not an instruction to spawn agents. To review a case that already exists, such as one written without this suite or one that has no case file, use [Case review](../livecase-case-review/SKILL.md) instead of the validation stages; it is standalone and read-only.

At the final build gate, require the current approved manuscript with its manuscript validation, the teaching notes and a complete final validation, and resolved material dependencies. Present the exact target/new-case plan and revision for authorization. Inspect current LiveCase schemas, use returned IDs and preserve unrelated content. Review all saved pages after writing. A successful write is not proof of quality or learning effectiveness.

## Source-of-truth handoff

Before handing off or requesting compaction, save and verify the current stage in the case file. Carry its path, revision, section links, approval status and unresolved findings in the Resume checkpoint. Resume from the case file rather than relying on conversation memory.

## Section example

Use the section examples (EXAMPLES.md at the repository root, or each skill's references/examples.md) to select one relevant pattern at the current stage. Load only that example and its cited pages. FormFab links objectives (p. 4), character behavior (pp. 16-17), assessment criteria (p. 23), and debrief (pp. 26-29), making it a useful model of cross-section coherence.
Adaptation: in the case file, trace an objective to its learner task, available evidence, feedback, and debrief. Save the selected reference and what was adapted in Appendices. Preserve the case's own approved facts and method. Teaching notes do not demonstrate the authoring approval history or compaction process; use the existing checkpoint procedure for those.
Proof check: can a reviewer follow that chain using only the current case file and its linked artifacts?

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The update check ran at the start of the session where a shell was available, and a `behind` or `failed` result was reported to the author.

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.

- Working mode check: the mode is recorded in Document control. In guided mode, the author received the opening orientation before any stage output, each stage was introduced and its questions asked before drafting, and no turn ran more than one stage. Automatic mode was used only on the author's explicit request, its assumptions are recorded, no stage it advanced is marked Done without the author's approval, and it stopped before the platform build.
- The case file was created at the start from the template, with every section present, and the author was given its link.
- No section belonging to a step marked Done contains a square-bracket placeholder.
- Each stage has a concrete artifact, evidence-backed proof check and review status tied to its revision.
- Objectives trace through framework, decisions, prior evidence, feedback and teaching-note debrief.
- Every transition has a saved Resume checkpoint and an honest compaction status: performed, requested or unavailable.
- Case folder check: the folder location is recorded in Document control, every file generated for the case is inside it in the right subfolder, and each asset register row points to its file.
- The Progress table in Document control is current: every step has one status, Done appears only on approved revisions, and Now, Next step and Next skill match the Resume checkpoint.
- The next stage can resume from linked current artifacts without loading the full conversation or source library.
- Appendices remain supporting material unless their content is explicitly incorporated into approved artifacts.
- Validation ran twice: the full manuscript validation (stage 7) before the teaching notes, and the final validation (stage 9) after them, with the scorecard produced at stage 7 and confirmed or updated at stage 9.
- No platform mutation occurs before the final validation and authorization gate; saved-case findings state the scope actually reviewed.

