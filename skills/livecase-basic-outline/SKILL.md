---
name: livecase-basic-outline
description: Sketch the narrative arc and tentpole events of a LiveCase from learning objectives and a framework. Use before detailed world building or beat writing.
---

# Basic outline

Goal: Create a coherent learner journey whose dilemmas, tasks and consequences bring the learning objectives to life. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md and the objective/framework decisions. Identify the learner role, core dilemma and desired progression without prematurely writing dialogue.

3. Propose an appropriate episode or season structure for the duration and purpose. If using a LiveCase authoring method, inspect list_templates and get_template without creating a case; record the chosen method and its actual stage requirements. Use the playbook's tentpole model: learning point, plot change, dilemma and learner task.

4. For each tentpole, record objective/framework IDs, credible alternatives, evidence needs, stakes, intended consequence and what changes from the previous event. Plan an opening question that the case eventually pays off.

5. Map pressure, agency, recovery and reflection. Explain how the learner's reasoning develops, not just how the plot becomes more dramatic.

6. List world-building questions and planned assets. Distinguish established facts from fictional proposals; leave detailed names and dialogue for the next stages unless already supplied.

7. Estimate reading, decision and debrief time, run the quality check and present the arc for review. Present it as the same scene sequence, not as a summary table.

## Stage design requirements

Write the outline as a sequence of scenes in play order, not as a table. Give each scene its own heading with a number, a short title that says what happens, and its minutes. Under the heading, list the scene's tentpole events in the order the learner meets them, one short bullet each with a bold label: how the scene opens, what changes or interrupts, and the learner's move, meaning the decision or task and its credible alternatives. Tag each event with the objective, framework and evidence IDs it serves. Close each scene with one line on what changes for the next scene and why that scene is needed. A reader should be able to follow the story and see every tentpole by reading the headings and bullets from top to bottom. A summary table of scenes (purpose, learner action, teaching focus, assessment link) may follow the sequence as a cross-check; it never replaces it. For a season, group the scenes under one heading per episode. Record assumptions about evidence and timing.
Begin a provisional debrief plan now: identify which decisions and evidence an educator will revisit. Store it in Teaching notes in the case file, explicitly provisional until manuscript reconciliation. Do not treat planned evidence as delivered content.

## Inputs

Objectives, framework, audience, duration, delivery mode and any fixed story constraints.

## Output

Save this stage's deliverable in Basic outline in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the scenes one line each, the tentpoles, the count of branches and badges, the later development, the nominal play time. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Scene-by-scene outline with the tentpole events of each scene, decision progression, rough timing, evidence needs and world-building questions, and the owned quality scorecard criteria scores with evidence.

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

Primary example: The AI Ultimatum: The Telecom Strike Negotiation, Series Outline: Main Events at a Glance, PDF p. 16.
What to learn: the five-episode table separates core function, learner move, teaching focus and assessment link. It progresses from context and role setup to uncertain information, negotiation, a role switch, and a second negotiation with reflection. The role switch changes the learning purpose rather than merely repeating content.
Adaptation: write the scenes in play order, each with its tentpole events (objective, change in situation, learner action, dilemma, consequence and assessment link); a summary table like this one may follow as a cross-check but never replaces the sequence. Save it in Basic outline in the case file. Proof check: does each stage change what the learner knows or must do, and can its teaching purpose be explained? Five episodes, two negotiations and a role switch are choices for this case, not universal requirements.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. Score this stage's owned scorecard criteria, 1 Role and constraint, 7 Later development, 8 Revise after evidence, 10 Consequences and continuity, 14 Opening hook, 1 to 5 against the benchmark case as defined in the quality scorecard in the Validation skill, with one line of evidence per criterion citing item or beat ids; record the scores in the case file's Stage decisions. A score of 2 or less on an owned criterion is a major finding and the gate does not pass until it is repaired or the user explicitly accepts it.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- The outline reads as a sequence of scenes with their tentpole events in play order; a table on its own does not pass.
- Every tentpole serves an objective and asks the learner to do something meaningful.
- Alternatives are credible and consequences or reflection matter; branching is not required for its own sake.
- The beginning establishes role and stakes, the middle develops evidence and tension, and the ending resolves or explicitly reflects on the main dilemma.
- The outline does not pretend that planned assets or unapproved fictional details already exist.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
- 1 Role and constraint: the learner has a clear role, a meaningful limit on their power and something consequential to accomplish
- 7 Later development: a new event after the main decision complicates the earlier move and is placed in the outline
- 8 Revise after evidence: the outline gives the learner a point to change a decision after new information
- 10 Consequences and continuity: earlier choices are planned to visibly change later content
- 14 Opening hook: the first five items are planned to make the learner want to continue rather than read exposition
