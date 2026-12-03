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

3. Assign stable episode, beat, question and evidence IDs. For every beat specify purpose, speaker or medium (message, meeting, voice memo, ai-chat, browser), new information, learner action, objective/framework links, estimated time, intended shift in tension and its link to the previous beat (but or therefore, with a few words on what turns; see Cliffhangers and loops).

4. For each decision, specify credible alternatives, evidence already available on that path, consequences, feedback and debrief connection. A question about missing information may be exploratory; it must not grade the learner on undisclosed facts.

5. Specify branch conditions, state changes and convergence in human-readable terms. Identify unreachable paths, unsupported joins and any route that skips prerequisites. Do not invent platform IDs.

6. Place actual or planned exhibits before their dependent task and record their readiness. For each AI roleplay, write a roleplay outcome contract in the beat sheet, in addition to the learner briefing, counterpart knowledge boundaries, resistance triggers and stopping condition: (a) the stake, meaning what the learner can earn from this counterpart (information, a concession, a conditional commitment or a clear refusal) and the learner moves that earn it, with one strong and one weak example; (b) at least two distinct ending states that the counterpart voices in its final turn (for example conditional yes, not yet, or no), each reached by the quality of the learner's moves and never by politeness, repetition of the counterpart's words or reaching the turn limit; (c) the exchange limit, stated in the learner-visible prompt; (d) the downstream beat that consumes the outcome, so that a refusal or a partial agreement is respected later: use a real branch or state where the runtime supports it, otherwise place a short learner-reported outcome question immediately after the chat (what the counterpart agreed to, declined or left open) and let later fixed text refer only to that reported outcome; (e) assessment criteria that grade the learner's moves and are decoupled from whether the counterpart agreed. A roleplay whose ending is identical for a dismissive and a thoughtful learner, or whose result no later beat uses, is not finished.

6b. Plan the visual layer. Rule of thumb, not a gate: about one to three images per episode, taken from the World's image list and recorded in the beat plan fields (type: image or gif; sender if a character shares it; what it shows; what it reveals; where it sits). Place an establishing image near the cold open after the first character lines so it never delays the hook, show evidence as a photo, screenshot or chart instead of a paragraph of exposition, and put a visual at the cliffhanger or key tension point. A gif is optional, for tone where it fits the case's register; plan it by emotion from the table in the manuscript skill's references/gif-emotions.md (happy, sad, angry, confused, excited, impatient, tired, worried, shocked, bored). Every image has alt text planned. A stage may deviate with a one-line reason recorded in the case file.

6a. Plan the feature mix. Rules of thumb, not gates: use at least one meeting or voice memo in the case to deliver context fast (briefing, backstory, two characters arguing their sides) where text exposition or a bot/context block would otherwise carry it, placed after the hook; and about one AI roleplay per episode, at the episode's key conversation or decision so the learner practises it (not more than needed). Record each in the beat plan fields (type: meeting, voice memo or ai-chat; speakers; the context or practice it delivers). A stage may deviate with a one-line reason recorded in the case file.

7. Plan the opening and the loops before the rest. Write the cold open as the first beats of episode 1 (first character speaks by item 3, the dilemma is felt by about item 5, at least one "but" in the first five items, onboarding and orientation placed after the hook). For each episode write its last item (the cliffhanger) and its first item before the middle, record the loop payoffs, and extend the open-loop ledger from the outline with scene loops and item IDs. Build the concept-to-learner-action map and write each episode's class takeaway (see Stage design requirements).

8. Review the rhythm of orientation, evidence, disagreement, action, consequence and reflection. Preserve purposeful repetition only when something changes.

9. Walk every planned route, run the quality check and save the detailed outline for review before drafting the full manuscript.

## Stage design requirements

Design the six qualities into the beat plan. Each is shown in the beat sheet itself, so a reader can point at it:

- **Cold open (Q1).** The beat plan shows the opening items in order: the first character speaks within the first 3 items, the dilemma is felt within about 5 items, and onboarding, role setup and orientation come after the hook, never before. After the hook does not mean never: by the first learner action the learner can say who they are, where they work and what they are being asked to decide. A character says it in passing (handing the learner the role mid-crisis) or a short orientation item follows the hook. Record the item numbers. The first five items contain at least one "but" (a contradiction, complication or threat to what the learner just believed), so the opening is a turn and not only a character talking.
- **Cliffhangers, loops and links (Q1).** Conflict opens a loop; context closes it; an episode alternates the two. Link every beat to the one before it by "but" (something contradicts, complicates or threatens what the learner just believed: new evidence, a character pushing back, a number that does not add up) or "therefore" (a consequence of what just happened, very often of the learner's own choice). Never "and then": a beat that can only be linked that way is information piled on, so merge it, move it or give it a turn. Put the link in a "link" field of the beat sheet.
  - The swap test decides the label. If two neighbouring beats could change places without the learner noticing or losing anything, the link is "and then", whatever it is labelled. "Therefore" means the earlier beat causes the later one; following in time is not a cause. "But" means the later beat makes something the learner believed or planned a moment ago wrong, harder or riskier.
  - Information runs are where "and then" usually hides. A document, image or explanatory message never arrives as the next thing on a list: it arrives because someone needs it now, as the answer to a question just raised, as proof against something just claimed, or after the learner has committed to a guess it will confirm or overturn. When two or more evidence items would follow each other, break the run: a character disputes or reacts to the first before the second arrives, the learner acts between them (a prediction, a quick choice, a number to set), or the items are merged into one.
  - Loops come in three sizes: scene loops (opened and closed within a scene, a few items apart), episode loops (carried across scenes, closed by the end of the episode or left as the cliffhanger) and the case loop (the main decision question, open from the cold open to the final episode). When a loop is paid off, the same beat or the next one opens another, so the learner is never left with nothing they want to know until the very end of the case. A hook comes from the situation (a fact someone has a real reason to hold back, a number that does not add up, a deadline, a demand), not from a character announcing that something interesting is coming; calm items that give the learner what they need to act are fine.
  - Write each episode's last item (the cliffhanger) and its first item before the middle. The first item of episode N+1 picks up the cliffhanger of episode N directly (its first line answers, escalates or twists it) and does not restart with a recap or re-orientation. The pickup refers only to what characters did or to what the learner actually chose: never attribute to the learner an action, statement or decision they did not make on every route that reaches the item, and gate it on the choice if it depends on one; episodes 2 onwards open in the action too.
  - Maintain the open-loop ledger as a table: Loop (the question, worded as a concrete question naming who or what is at stake) | Size (scene, episode or case) | Planted in (item ID) | Paid off in (item ID) | Payoff (what answers it: evidence, a decision or a consequence) | Cliffhanger (yes or no). Every loop has a payoff, and every episode plants at least one new loop.
  - A payoff must be worth the wait: it gives the learner evidence, a decision or a consequence that changes how they see the main decision, or makes an earlier choice of theirs matter. A payoff that only confirms what was already obvious, or answers a different question from the one planted, is a weak payoff and is reported as a finding.
- **Concept-to-learner-action map (Q4).** For each key framework concept, one row: the concept, the learner action that uses it (a number to set, a lever to pull, a trap to spot, a position to take), the item where that happens, and where, if at all, it is explained, ideally after the learner has used it or instead of explaining it. A concept that appears only as explanation has no row; redesign it as an action or cut it.
- **What changes (Q3) and the decision (Q2).** Carry the decision question, the clock and each episode's "What changes" line from the outline into the beats, and name the beat where the change lands.
- **Class takeaway (Q6).** For each episode, one line on what the professor can run live (a position to defend, a number to compare, a role play, a negotiation, a debate) and the beat or artifact that gives it material.

Before manuscript drafting, complete assessment design in the case file alongside the beat sheet. For each task, identify its objective, required earlier evidence by role/route, proposed chat type, scored or unscored status, metric, scale, aggregation and feedback behavior. Distinguish performance, engagement, formative feedback and reflection. Decide here the named cast character who sends every task or question and every browser document (the manuscript names the sender on each item and the build sets from_id); a question is never asked by the learner, a narrator, "the system" or a LiveCase bot, and only context items may be narration. A question without a character sender is a blocker, not a style note. Also set the characteristics here: a case has at most two, and one is usually enough. Names are short and learner-facing, one or two plain words such as "Leadership", "Understanding", "Judgement" or "Influence"; never put objective codes, LO notes, descriptions or sentences in a name. Report learning objectives through an item-to-objective map in this assessment design and in the teaching notes, not through one characteristic per objective. Record for each characteristic its name, type (sum or average), scale (averageOutOf for average) and which items feed it. Default: type average with averageOutOf 100 (the most common, and "72/100" gives the learner meaningful context where "3" of an unknown maximum does not); answer values are then written on the full 0 to 100 scale, for example 90 / 60 / 30 / 0 for best / reasonable / weaker / poor, never 1 to 5 or 0 to 3. This is a strong default, not mandatory: a different type or scale is allowed with a one-line reason recorded in the case file.

Walk every route, including role switches and branch joins. A type label is a design choice, not proof of runtime support. Mark unverified mechanics for schema checking; do not silently substitute a different interaction during conversion.

Beat sheet requirements for interaction: after every learner input (a choice or a typed answer) the next beat reacts to it, through a badge-gated variant, a reported-outcome reference or the AI chat's opening ). Keep the learner active as a matter of craft: avoid long runs of non-interactive items and give each scene a learner decision or typed input at a sensible rhythm; where the beats run long without one, say why. Plan loosely where short beats and long speeches fall so each scene has rhythm; the manuscript writes the bubbles. These are craft signals, reported and not gated.

## Inputs

Reviewed basic outline, world/evidence ledger, objectives, framework and delivery constraints.

## Output

Save this stage's deliverable in Detailed beats in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the scenes with one line each, the item count by type, the badges and what they gate, the roleplays with their endings, the characteristic name and total points. The Assessment design part gets its own TLDR: the characteristic, the total, the points by objective, the number of scored items. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Ordered beat sheet, question preparation map, branch/state map, asset placement and timing estimates, and the stage check answers (Q1, Q4, Q6) with quoted evidence.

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

Read [the portable example reference](references/examples.md) for source details and adaptation limits, and for a worked example of linked beats and ledger rows.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. This is a creative process, so the stage check is a set of questions answered by quoting the beat plan, not a quota (the opening item positions are the only numbers). A "no" or an answer that cannot be quoted is a finding to repair, or to accept explicitly with the user.
  - Q1 Hook and open loops: Quote items 1 to 5 of episode 1. Which item has the first character speaking (by item 3) and which makes the dilemma felt (by about item 5)? What comes before the hook that could move after it? Quote each episode's cliffhanger and the first item of the next episode: does it pick the cliffhanger up? Read the link column down the sheet: flag any run of two or more consecutive "and then" beats. Does every row of the ledger have a payoff, and is each payoff worth the wait?
  - Q4 The framework is a tool, not a lecture: Quote the concept-to-learner-action map. Which learner action uses each key concept? Is any concept only ever explained?
  - Q6 Something real to carry into class: Quote each episode's class takeaway. What exactly can the professor run live with it, and which beat provides the material?
- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- Every decision has prior accessible evidence on its route and a meaningful reasoning purpose.
- Each beat advances information, character, action, consequence or reflection; redundant filler is removed.
- Branches have valid entry and exit conditions and cannot strand learners or omit prerequisites.
- Visual layer (feeds the rated check V in validation; a case with zero images blocks Ready, other deviations need a one-line reason): about one to three images per episode with an establishing image after the first character lines, evidence shown rather than told, and a visual at the key tension point; any deviation has a one-line reason in the case file.
- Feature mix (default, not a gate): at least one meeting or voice memo delivers context, and about one AI roleplay sits at each episode's key conversation; any deviation has a one-line reason in the case file.
- Timing includes reading, thought, roleplay and reflection. Asset gaps are visible.
- Characteristics: at most two, short plain names, no objective codes; an item-to-objective map exists.
- Every question and document has a cast character as sender.
- Each AI roleplay has named ending states earned by learner moves, an announced exchange limit and a later beat that consumes its outcome. Walk a dismissive learner and a thoughtful learner through each roleplay: they must reach different counterpart endings and see that difference reflected afterwards, including after a refusal or a partial agreement.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
- Hygiene (credibility and continuity): nothing is tested that was not visibly delivered earlier on that route, names and numbers are consistent, and no author notes sit in learner text
- Craft signals, reported and not gated: consequence of choices (the branch/state map names where earlier choices change later beats), reaction to learner input (the next beat after a learner choice or typed answer reacts to it), preparation and practice kept separate, assessment that discriminates (no guessable keys), learner activity rhythm, pacing and bubble-length variety, opening length beyond the hook rule
