---
name: livecase-detailed-beats
description: Turn a LiveCase outline and world into an ordered beat plan with learner actions, prior evidence, feedback and branch logic. Runs independently on supplied design artifacts.
---

# Detailed outline and beats

Goal: Produce an ordered, answerable experience in which every beat has a purpose and every route provides the prerequisites for its tasks. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md and the outline, World section, objectives and framework. Identify unresolved inputs that prevent a coherent beat sequence.

3. Assign stable episode, beat, question and evidence IDs. For every beat specify purpose, speaker or medium, new information, learner action, objective/framework links, estimated time and intended shift in tension.

4. For each decision, specify credible alternatives, evidence already available on that path, consequences, feedback and debrief connection. A question about missing information may be exploratory; it must not grade the learner on undisclosed facts.

5. Specify branch conditions, state changes and convergence in human-readable terms. Identify unreachable paths, unsupported joins and any route that skips prerequisites. Do not invent platform IDs.

6. Place actual or planned exhibits before their dependent task and record their readiness. For each AI roleplay, write a roleplay outcome contract in the beat sheet, in addition to the learner briefing, counterpart knowledge boundaries, resistance triggers and stopping condition: (a) the stake, meaning what the learner can earn from this counterpart (information, a concession, a conditional commitment or a clear refusal) and the learner moves that earn it, with one strong and one weak example; (b) at least two distinct ending states that the counterpart voices in its final turn (for example conditional yes, not yet, or no), each reached by the quality of the learner's moves and never by politeness, repetition of the counterpart's words or reaching the turn limit; (c) the exchange limit, stated in the learner-visible prompt; (d) the downstream beat that consumes the outcome, so that a refusal or a partial agreement is respected later: use a real branch or state where the runtime supports it, otherwise place a short learner-reported outcome question immediately after the chat (what the counterpart agreed to, declined or left open) and let later fixed text refer only to that reported outcome; (e) assessment criteria that grade the learner's moves and are decoupled from whether the counterpart agreed. A roleplay whose ending is identical for a dismissive and a thoughtful learner, or whose result no later beat uses, is not finished.

7. Review the rhythm of orientation, evidence, disagreement, action, consequence and reflection. Preserve purposeful repetition only when something changes.

8. Walk every planned route, run the quality check and save the detailed outline for review before drafting the full manuscript.

## Stage design requirements

Before manuscript drafting, complete assessment design in the case file alongside the beat sheet. For each task, identify its objective, required earlier evidence by role/route, proposed chat type, scored or unscored status, metric, scale, aggregation and feedback behavior. Distinguish performance, engagement, formative feedback and reflection. Decide here the named cast character who sends every task or question and every browser document (the manuscript names the sender on each item and the build sets from_id); a question is never asked by the learner, a narrator, "the system" or a LiveCase bot, and only context items may be narration. A question without a character sender is a blocker, not a style note. Also set the characteristics here: a case has at most two, and one is usually enough. Names are short and learner-facing, one or two plain words such as "Leadership", "Understanding", "Judgement" or "Influence"; never put objective codes, LO notes, descriptions or sentences in a name. Report learning objectives through an item-to-objective map in this assessment design and in the teaching notes, not through one characteristic per objective. Record for each characteristic its name, type (sum or average), scale (averageOutOf for average) and which items feed it.

Walk every route, including role switches and branch joins. A type label is a design choice, not proof of runtime support. Mark unverified mechanics for schema checking; do not silently substitute a different interaction during conversion.

Beat sheet requirements for interaction: after every learner input (a choice or a typed answer) the next beat reacts to it, through a badge-gated variant, a reported-outcome reference or the AI chat's opening (criterion 20). Allow no more than four consecutive non-interactive items, and place a learner decision or typed input at least every four items and at least two per ten minutes of estimated play (criterion 23). Plan where the one-word replies and the long speeches fall so each scene has rhythm (criterion 24, co-owned with 06 Manuscript, which writes the bubbles). Record the owned criteria 20 and 23 scores, with evidence from the item sequence, in the Stage decisions.

## Inputs

Reviewed basic outline, world/evidence ledger, objectives, framework and delivery constraints.

## Output

Save this stage's deliverable in Detailed beats in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the scenes with one line each, the item count by type, the badges and what they gate, the roleplays with their endings, the characteristic name and total points. The Assessment design part gets its own TLDR: the characteristic, the total, the points by objective, the number of scored items. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Ordered beat sheet, question preparation map, branch/state map, asset placement and timing estimates, and the owned quality scorecard criteria scores with evidence.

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

Primary example: The AI Ultimatum: The Telecom Strike Negotiation, episode outlines, PDF pp. 16-21, especially Episode 2 on pp. 17-18 and Episode 3 on pp. 18-19.
What to learn: each episode connects Learning Objectives, Plot Summary, Dilemmas, Key Interactions, Tasks and Assets. Role-specific information in Episode 2 prepares learners to assess leverage before discovery, negotiation, outcome reporting and reflection in Episode 3. Named media and files make evidence dependencies visible.
Adaptation: expand each episode into ordered beat rows with stable IDs, objective IDs, speaker, learner-visible evidence, action, disclosure conditions, branch entry and exit, and feedback. Save the rows in Detailed outline and beats in the case file. Proof check: trace every role and route to establish that required evidence arrives before its decision. The teaching-note outline is not a complete manuscript or implementation specification.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. Score this stage's owned scorecard criteria, 2 Evidence before checks, 5 Earned support, 6 Preparation and expectations, 10 Consequences and continuity, 13 Assessment discriminates, 20 Reaction to the learner, 23 Learner agency density, and co-owned 24 Length variance and cadence (where the short beats land), 1 to 5 as defined in the quality scorecard in the Validation skill, with one line of evidence per criterion citing item or beat ids (the dialogue lint's learner-input gaps and reaction coverage for 20 and 23); record the scores in the case file's Stage decisions. A score of 2 or less on an owned criterion is a major finding and the gate does not pass until it is repaired or the user explicitly accepts it.
- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- Every decision has prior accessible evidence on its route and a meaningful reasoning purpose.
- Each beat advances information, character, action, consequence or reflection; redundant filler is removed.
- Branches have valid entry and exit conditions and cannot strand learners or omit prerequisites.
- Timing includes reading, thought, roleplay and reflection. Asset gaps are visible.
- Characteristics: at most two, short plain names, no objective codes; an item-to-objective map exists.
- Every question and document has a cast character as sender.
- Each AI roleplay has named ending states earned by learner moves, an announced exchange limit and a later beat that consumes its outcome. Walk a dismissive learner and a thoughtful learner through each roleplay: they must reach different counterpart endings and see that difference reflected afterwards, including after a refusal or a partial agreement.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
- 2 Evidence before checks: nothing is tested that was not visibly delivered earlier on that route
- 5 Earned support: strong, moderate and weak endings are each reachable in the available exchanges and differ from one another
- 6 Preparation and expectations: preparation and practice are separate and purposeful, and expectations are stated before graded work
- 10 Consequences and continuity: earlier choices visibly change later beats, and the branch/state map names where
- 13 Assessment discriminates: no guessable keys (always A, longest option) and the scoring can be explained to an educator
- 20 Reaction to the learner: after each learner choice or typed answer, the next beat reacts to it (a badge-gated variant, a reported-outcome reference or the AI chat's opening), in at least 80 percent of cases for a 5
- 23 Learner agency density: a learner decision or typed input at least every 4 items and at least 2 per 10 minutes of estimated play, with no more than 4 consecutive non-interactive items
- 24 Length variance and cadence (co-owned with 06 Manuscript): the beat sheet plans where one-word replies and long speeches fall, so each scene has rhythm
