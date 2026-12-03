---
name: livecase-teaching-notes
description: Populate case-specific educator teaching notes from a reviewed LiveCase manuscript and a reusable template, with debrief, assessment and delivery checks.
---

# Teaching notes

Goal: Equip educators to prepare, facilitate and debrief the exact case confidently, using teaching notes aligned with the reviewed manuscript. The result must look and read like LiveCase's published teaching notes (Move, Alpha, Maribat-Allegra, FormFab, The AI Ultimatum): an educator-facing document that refers to the case the way a facilitator does, with no internal authoring codes. The working record (traceability, ratings, open items) stays in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Identify the exact case, edition, method, audience and manuscript revision. When using an existing case example, consult its teaching-note source register and delivery-gap notes.

3. Copy assets/teaching-notes-template.md into the case folder as a companion file named `teaching-notes.md`. This companion file is the published form and is written under the writing rules below. Preserve the reusable master. Link the companion from the case file by relative path. The Teaching notes section of the case file holds the working record instead: the TLDR, the item-to-objective map, evidence links, quality ratings and open items. Ids and codes are allowed there and only there.

4. Populate the Executive Summary, objectives, framework, Tentpole Events, Characters and Detailed Scenario Outline from approved artifacts, in the order and at the lengths of the template. Translate every internal reference into what an educator would say: the episode number and title, the character and what happens, the asset by what it is (a voicemail from the CEO). Keep the educator explanation concise and case-specific rather than retelling all dialogue.

5. Write the Debrief Session as the real notes do: a timed plan, four to six themes each with a question, a Discussion question and an Expected answer, an episode by episode reference, what learners see after each decision, reflective questions and final takeaways. Tie questions to the decisions learners actually made and what they saw. Provide credible competing interpretations, common reasoning mistakes and transferable takeaways. Distinguish choice quality from reasoning quality.

6. Explain only the scoring, characteristics and roleplays actually used. Consult current teaching-notes guidance for the selected method. Apply the Decision Lab's exact section and evidence-matrix contract only when that method or its specified evidence/dilemma architecture applies. Game Scores names the case's one or two characteristics by their short names, as learners see them, and explains in plain words what is scored and what is feedback only. Keep the item-to-objective map in the case file working record; never invent a characteristic per objective, and never print the map in the notes.

7. Specify educator preparation outside the platform, learner actions inside it, pacing, materials, roles, private briefing, synchronization and contingencies that this case requires. Verify platform-control claims with direct documentation links; do not carry team sizes, role names or release rules over from the example.

8. Write the Session Sheet as the template's labelled paragraphs, spoiler-free and in the second person, separate from educator solutions. Check the resource links, timing totals and consistency with the reviewed manuscript. Remove author prompts and unused optional sections from the finished notes, retaining material gaps in the case file working record, never in the published notes.

9. Run the published-form check: `python3 -I skills/livecase-teaching-notes/scripts/tn_lint.py teaching-notes.md`. Any hit is a blocker. Fix the text; do not suppress. The only allowed exception is `--allow WORD` for a word that is ordinary vocabulary of this case (for example the stages of a negotiation), recorded with its reason in the case file.

10. Once the content checks and the published-form check pass, run the natural prose pass in [references/natural-prose.md](references/natural-prose.md) over the whole `teaching-notes.md`. Fix wording-only issues directly, keeping the template's structure, headings and order, then rerun the published-form check. Tell the author briefly which kinds of tells were fixed and list any left in place because fixing them needs a content decision.

11. Run the quality check and obtain review. If the manuscript later changes, identify and refresh the affected notes before build.

## Writing rules for the published notes

Teaching notes are published, educator-facing documents. These rules are hard.

1. **No internal identifiers or codes.** Never write item ids (EP2-S2-02), scene codes, objective codes (LO2), quality codes (Q1 to Q6), evidence codes (E1), framework codes (F3), beat or asset ids, or the answer labels BEST, REASONABLE and POOR. Do not name badges unless learners see them.
2. **No skill jargon.** Never write case file, manuscript, beats, gate, hygiene, lint, scorecard, evidence atom, needs verification, or stage as a process word. Say "the LiveCase", "the episode", "the debrief".
3. **Refer to moments the way the real notes do:** by episode number and title ("Episode 2, The Pressure's On"), by character and what happens ("the CEO blasts the team in a voicemail"), by the asset ("the photo of the team maps"), or by the question as learners read it. Write "Episode 2", not "E2".
4. **Spell out every acronym** at first use. Only everyday ones need no expansion (CEO, CFO, MBA, AI, HR, IT, VP, US, UK). Discipline terms the real notes use are expanded once and then abbreviated (Best Alternative to a Negotiated Agreement, BATNA).
5. **Name scores as learners see them**, in plain language, and say what is a sentiment check with no right answer.
6. **Voice:** warm, practical, colleague to colleague. "You" for the educator, "Learners" for students, "we recommend", "you can". Give permission and say what to ask, not only what happened.
7. **Form:** headings in Title Case, bullets for lists, bold run-in labels, paragraphs of at most four to six lines. Tables only for the at-a-glance summary, time plans, assessment types and option comparison. Never a table of item ids or an item-by-item traceability table.
8. **Keep traceability out.** The item-to-objective map, evidence links, quality ratings, revision, approvals, sources and open items go in the case file working record. The published notes carry a credit line and, where relevant, a footnote, not a provenance table.
9. **Length and order** follow the template: about 5,000 to 8,000 words for a season of about 90 minutes, the debrief 25 to 35 percent. See references/style-profile.md for what the real notes do section by section.

## Stage design requirements

Develop the debrief plan from the outline onward, then finalize this stage against the reviewed typed manuscript in the case file. For each episode, say in plain words what learners experience, the teachable moments, educator watchouts, likely misconceptions and follow-up questions.
For each debrief segment, give the minutes, the decision learners made, what to show from the educator dashboard, the question, a plausible expected answer and the educator follow-up. Check that another educator can facilitate without unstated author knowledge. Reconcile task-level scoring and feedback with the assessment plan and manuscript, not merely with a source example.

## Inputs

Reviewed manuscript, objectives/framework, actual scoring and branch logic, delivery decisions and asset register.

## Output

Save this stage's deliverable in Teaching notes in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

The Teaching notes section of the case file opens with a TLDR of three to six bullets, written after the notes are complete and updated when they change, giving counts and names before detail: the debrief length and segments, the scoring line (characteristic, total, split by objective), the delivery mode, what needs verification. The TLDR and the working record below it may use ids. The companion `teaching-notes.md` has no TLDR block; it opens with the title and Executive Summary like the real notes. Format the companion in Markdown as the template does.

Populated educator teaching notes (the companion `teaching-notes.md`, clean of internal codes) including the Session Sheet, plus in the case file working record: item-to-objective map, source provenance and consistency review, published-form check result, and the owned quality scorecard rating (Q6) with evidence.

## Reusable template and method contract

Copy [the teaching-note template](assets/teaching-notes-template.md) into the case folder. It includes the general sections and population instructions. Use the current LiveCase get_authoring_guidance teaching-notes topic for the selected method. For one-episode-decision-lab, require Key Framework, Case Debrief Guide, Evidence Debrief Matrix, and Scoring and Performance Interpretation as the headings of the framework, debrief, evidence and scoring parts (the platform requires these titles). In the published notes the matrix names each piece of evidence in plain words in its first column; the matching ids stay in the case file working record. Do not import four-option scoring or AI roleplay assumptions into other methods.

## Working rules and references

Read [Working contract](references/working-contract.md) for independent use, the case file, review records and revision handling. Read [Source basis](references/source-basis.md) when checking provenance or resolving old guidance.

Use [Teaching-note template](assets/teaching-notes-template.md), [style profile of published notes](references/style-profile.md) and [method contract](references/teaching-notes-methods.md) during population. Run [the published-form check](scripts/tn_lint.py) before review; its unit tests are in scripts/tn_lint_test.py. Finish with the [natural prose pass](references/natural-prose.md).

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

Primary examples: FormFab, Debrief Session and Board Plan, pp. 26-29, and Session Sheet, p. 32 (timed plans, Discussion question and Expected answer pairs, dashboard views, board plan); Move, Detailed Scenario Outline and Debrief Session (episode by episode reference, themes, reflective questions, final takeaways); Alpha, Game Scores (point scores versus characteristic scores).
What to learn: the real notes refer to episodes by number and title, characters by name and role, and assets by what they are. The debrief uses timed phases, questions, expected reasoning and dashboard evidence; the session sheet addresses learners separately from educator guidance. The whole pattern is summarised in references/style-profile.md.
Adaptation: populate the teaching-note template from the reviewed manuscript in the case file. For each debrief segment, specify minutes, the learner decision being revisited, what to display, a question, a plausible expected answer and a follow-up that examines trade-offs. Link the completed teaching notes back to the case file.
Proof check: another educator should be able to facilitate using the notes and linked resources. Verify actual scores, timing and delivery for the new case. Use the section-by-section template map in EXAMPLES.md at the repository root for the remaining sections.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. Rate this stage's co-owned quality, Q6 something real to carry into class, 0, 1 or 2 as defined in the quality scorecard (v3) in the Validation skill, with quoted evidence citing item or beat ids (in the case file only, never in the published notes); record the rating in the case file's Stage decisions. A rating of 0 or 1 on Q6 is a major finding and the gate does not pass until it is repaired or the user explicitly accepts it.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- All objectives, characters, decision outcomes, scoring and evidence match the reviewed manuscript revision.
- Game Scores uses the case's actual characteristic names (at most two, short) in plain words; the item-to-objective map is in the case file working record.
- Published-form check: `tn_lint.py` on the companion file reports no hits. Any hit, including an acronym not spelled out, an internal code or a skill word, is a blocker. The result is recorded in the case file.
- The notes read like the real ones: compare the section order, headings and lengths with the template and references/style-profile.md; moments are named by episode number and title, character and what happens.
- Natural prose pass run last per references/natural-prose.md: wording-only fixes made, content-level tells flagged for the author, published-form check rerun clean, structure and headings unchanged.
- Debrief guidance explains evidence and trade-offs, supports defensible reasoning and avoids generic praise.
- Delivery requirements are verified for this case; adaptations are labeled as suggestions.
- No inherited sample names, unsupported team configurations, hidden answer leaks or unfilled final fields remain.
- Method-specific sections are present only when applicable; essential evidence is accounted for without conflating metrics or scales.
- The case file section opens with a TLDR that matches the content (counts and names first); the companion has real headings and tables only where the template uses them
- 15 Educator usability: the teaching notes let an instructor run the debrief without the manuscript
