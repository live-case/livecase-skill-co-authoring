---
name: livecase-framework
description: Select and operationalize a learning framework for a LiveCase, linking theory, mistakes and best practices to decisions. Works independently with supplied objectives.
---

# Framework

Goal: Establish an accurate, usable framework that helps learners interpret case evidence and make defensible decisions. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md and the current objectives. If objectives are absent, obtain the intended learning outcome before choosing a framework.

3. Use the author's supplied framework or compare a small number of relevant candidates. Explain fit, limits, source provenance and the decisions each helps learners make. Verify primary theory sources when needed; do not invent citations.

4. Separate theory, the explanatory logic, from practice, the dimensions or questions a learner applies. Assign stable framework IDs and map them to objective IDs.

5. Develop common mistakes with consequences, corresponding best practices and transferable takeaways. Use only as many as serve the case rather than inheriting numerical quotas from old worksheets.

6. Define the evidence learners need to apply the framework, a practical worksheet or analytical structure where useful, and what distinguishes strong reasoning from name-checking theory.

7. Save the framework brief and mapping, run the quality check and discuss the selection before advancing.

## Stage design requirements

For every framework element, map a case evidence item, a learner decision, a likely reasoning error and a debrief question. Save this mapping in Framework in the case file.
Demonstrate how using the framework changes an interpretation or choice. A theoretical label alone does not pass the stage gate.

## Inputs

Learning objectives, audience, constraints and any required theory or source material.

## Output

Save this stage's deliverable in Framework in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the framework name, its elements one line each, the source verification status in one line. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Framework brief, cited source list, LO-to-framework map, application questions, mistakes, best practices and evidence needs.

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

Primary example: The AI Ultimatum: The Telecom Strike Negotiation, Framework and Key Takeaways, PDF pp. 12-14, paired with the episode sequence on pp. 16-21.
What to learn: each concept is defined, connected to specific case events, translated into observable learner reasoning, and carried into debrief. Information asymmetry asks learners to assess leaks and competing claims before changing strategy. Adaptive BATNA management requires revisiting alternatives as information and pressure change.
Complement: FormFab p. 11 shows what an influence technique does, when it works and how it fails.
Adaptation: map each framework element to a learner decision, available evidence, likely error and debrief question. Save the mapping and verified theoretical sources in the case file's Framework section. Proof check: can the reviewer point to a moment when the framework changes the learner's reasoning? Do not transfer negotiation concepts or case facts to a case where they do not fit.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- The framework supports the intended learner decisions and its boundaries are stated.
- Theory is accurate and traceable; assumptions and unverified citations are visible.
- Application requires case evidence and supports defensible reasoning rather than a predetermined slogan.
- Common mistakes and best practices describe consequences and can be used in feedback and debrief.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
