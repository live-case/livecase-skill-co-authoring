---
name: livecase-learning-objectives
description: Define or revise observable learning objectives, audience, scope and success evidence for a LiveCase. Can run independently before story design.
---

# Learning objectives

Goal: Agree on observable, achievable learning outcomes and success evidence that guide every later design decision. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Gather the intended learners, prior knowledge, course placement, available time, delivery constraints and the change the educator wants to produce. Separate individual/team participation from synchronous/asynchronous timing.

3. Write a concise learning ambition explaining why this experience matters and what learners should be able to do differently. Separate observable performance from intended feelings or mindset shifts.

4. Draft a proportionate set of objectives, each with an ID, action verb, situation, observable learner output and evidence of successful performance. Replace vague 'understand' claims with a task that could demonstrate understanding.

5. Identify common misconceptions, productive tensions and prerequisite knowledge. Specify what must be taught before or within the case, without inventing a framework or story as an approved decision.

6. Propose scope and duration trade-offs when the objectives exceed the available experience. Record exclusions and open decisions, then run the quality check and obtain review of the concrete objective set.

## Stage design requirements

Read the starting brief in the case file before agreeing objectives: audience, prior knowledge, role, dilemma, delivery mode and time budget. Record missing assumptions rather than silently choosing them.
For each objective, specify an observable learner action, task, success evidence and prerequisite. Check that the task demonstrates the objective, rather than merely asking the learner to recall its terminology.

## Inputs

Educator intent, learner audience and teaching context. Missing audience or purpose is a material question, not permission to guess.

## Output

Save this stage's deliverable in Learning objectives in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: each objective on one line (id, verb, what the learner does), the audience in one line, the time budget. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Learning ambition, LO register, prerequisites, misconceptions, delivery constraints and measurable success evidence.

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

Primary example: FormFab, Learning Objectives, p. 4, read alongside Tasks, p. 15, and the written-justification rubric, p. 23.
What to learn: objectives describe observable judgment, including adapting influence to stakeholder motivations, sequencing conversations, and justifying a decision across competing constraints. The task table identifies how practice is elicited; the rubric makes stronger reasoning visible.
Adaptation example, newly written: LO-01: justify a stakeholder engagement sequence using each stakeholder's concerns and decision influence. Evidence: an ordered plan with a rationale for each step. Success: the rationale explains how earlier conversations prepare later ones and acknowledges a credible alternative. Tailor the objective and criterion to the new case; this is not a quoted source objective.
Source-of-truth output: save the objective, task and success-evidence mapping in Learning objectives. Proof check: does the task actually elicit the verb in the objective, and is the evidence accessible to the learner? Do not inherit FormFab's task scoring without reconciling the inconsistencies identified in the validation example.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- Case title check: the title in the case file is `<Story name> | <Teaching topic>` (each 1 to 4 words, at most about 60 characters) and the teaching topic names the discipline these objectives teach, or a one-line reason for deviating is recorded.
- Every objective has an observable task and success evidence suited to the audience.
- Scope fits the proposed time, including thinking and debrief time; estimates are labeled.
- Prior knowledge and delivery assumptions are explicit. Emotional goals are not presented as measured outcomes.
- The author has reviewed the objective set before it is recorded as approved.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
