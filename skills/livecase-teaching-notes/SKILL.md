---
name: livecase-teaching-notes
description: Populate case-specific educator teaching notes from a reviewed LiveCase manuscript and a reusable template, with debrief, assessment and delivery checks.
---

# Teaching notes

Goal: Equip educators to prepare, facilitate and debrief the exact case confidently, using teaching notes aligned with the reviewed manuscript. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Identify the exact case, edition, method, audience and manuscript revision. When using an existing case example, consult its teaching-note source register and delivery-gap notes.

3. Copy assets/teaching-notes-template.md into the case folder as a companion file (for example `teaching-notes.md`), or into the Teaching notes section of the case file. Preserve the reusable master. Link the case-specific copy from the case file by relative path.

4. Populate the summary, objectives, framework, tentpoles, characters and detailed scenario sections from approved artifacts. Keep the educator explanation concise and case-specific rather than retelling all dialogue.

5. Write debrief questions tied to actual decisions and evidence. Provide analytical guidance, credible competing interpretations, common reasoning mistakes and transferable takeaways. Distinguish choice quality from reasoning quality.

6. Explain only the scoring, characteristics and roleplays actually used. Consult current teaching-notes guidance for the selected method. Apply the Decision Lab's exact section and evidence-matrix contract only when that method or its specified evidence/dilemma architecture applies. The scoring section names the case's one or two characteristics by their short names and reports objectives through the item-to-objective map, never by inventing a characteristic per objective.

7. Specify educator preparation outside the platform, learner actions inside it, pacing, materials, roles, private briefing, synchronization and contingencies that this case requires. Verify platform-control claims with direct documentation links; do not carry team sizes, role names or release rules over from the example.

8. Produce a spoiler-free learner session sheet separately from educator solutions. Check the resource links, timing totals and manuscript consistency. Remove author prompts and unused template sections from the finished teaching notes, retaining material gaps in a separate review record.

9. Run the quality check and obtain review. If the manuscript later changes, identify and refresh the affected notes before build.

## Stage design requirements

Develop the debrief plan from the outline onward, then finalize this stage against the reviewed typed manuscript in the case file. For each episode, include purpose, learner experience, teachable moments, educator watchouts, misconceptions and follow-up questions.
For each debrief phase, identify the learner decision, visible evidence, actual response or outcome to inspect, question, plausible reasoning and educator follow-up. Check that another educator can facilitate without unstated author knowledge. Reconcile task-level scoring and feedback with the assessment plan and manuscript, not merely with a source example.

## Inputs

Reviewed manuscript, objectives/framework, actual scoring and branch logic, delivery decisions and asset register.

## Output

Save this stage's deliverable in Teaching notes in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the debrief length and phases, the scoring line (characteristic, total, split by objective), the delivery mode, what is Needs verification. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Populated educator teaching notes (a companion file linked from the case file, or the Teaching notes section itself), learner session sheet, source provenance and consistency review, and the owned quality scorecard criteria scores with evidence.

## Reusable template and method contract

Copy [the teaching-note template](assets/teaching-notes-template.md) into the case folder. It includes the general sections and population instructions. Use the current LiveCase get_authoring_guidance teaching-notes topic for the selected method. For one-episode-decision-lab, require Key Framework, Case Debrief Guide, Evidence Debrief Matrix, and Scoring and Performance Interpretation. The evidence matrix preserves every evidence atom and its ID. Do not import four-option scoring or AI roleplay assumptions into other methods.

## Working rules and references

Read [Working contract](references/working-contract.md) for independent use, the case file, review records and revision handling. Read [Source basis](references/source-basis.md) when checking provenance or resolving old guidance.

Use [Teaching-note template](assets/teaching-notes-template.md) and [method contract](references/teaching-notes-methods.md) during population.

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

Primary example: FormFab, Debrief Session and Board Plan, pp. 26-29, complemented by Session Sheet, p. 32.
What to learn: the debrief uses timed phases, questions, expected reasoning and actual learner transcripts or dashboard evidence. Its opening compares correct analysis with the ability to gain stakeholder commitment. The board plan provides a visible synthesis. The session sheet addresses learners separately from educator guidance.
Adaptation: populate the teaching-note template from the reviewed manuscript in the case file. For each debrief phase, specify minutes, the learner decision being revisited, evidence to display, a question, plausible responses and a follow-up that examines trade-offs. Link the completed teaching notes back to the case file.
Proof check: another educator should be able to facilitate using the notes and linked resources. Verify actual scores, timing and delivery for the new case. Use the section-by-section template map in EXAMPLES.md at the repository root for the remaining sections.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. Score this stage's owned scorecard criteria, 15 Educator usability, 1 to 5 against the benchmark case as defined in the quality scorecard in the Validation skill, with one line of evidence per criterion citing item or beat ids; record the scores in the case file's Stage decisions. A score of 2 or less on an owned criterion is a major finding and the gate does not pass until it is repaired or the user explicitly accepts it.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- All objectives, characters, decision outcomes, scoring and evidence match the reviewed manuscript revision.
- Scoring section uses the case's actual characteristic names (at most two, short) and an item-to-objective map.
- Debrief guidance explains evidence and trade-offs, supports defensible reasoning and avoids generic praise.
- Delivery requirements are verified for this case; adaptations are labeled as suggestions.
- No inherited sample names, unsupported team configurations, hidden answer leaks or unfilled final fields remain.
- Method-specific sections are present only when applicable; essential evidence is accounted for without conflating metrics or scales.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
- 15 Educator usability: the teaching notes let an instructor run the debrief without the manuscript
