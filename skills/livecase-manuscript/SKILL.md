---
name: livecase-manuscript
description: Write or revise the complete learner-facing LiveCase manuscript, exhibits, questions, roleplay briefs and feedback from a detailed beat plan.
---

# Manuscript

Goal: Deliver a complete, engaging learner-facing manuscript with credible dialogue, usable evidence, meaningful interactions and reasoned feedback. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md and the detailed beats, World section and evidence ledger. Preserve approved facts, order, objective links and decisions unless a needed change is raised explicitly.

3. Write the actual learner-facing messages and artifacts, using stable beat IDs. Separate private author notes, scoring rubrics and AI instructions from what learners can see.

4. Write dialogue that reflects each character's knowledge, goals and voice. Vary message length with meaning and medium. Keep full thoughts intact and remove repeated exposition.

5. Write dialogue as speech, not prose (criterion 16). Use contractions where the character would, fragments and interruptions. Put no exposition in dialogue: no "As you know", no "Let me explain", no recap of facts both speakers know. Avoid AI tells: stock openers, exclamation marks, stacked adjectives, "not X but Y" constructions and lines that habitually end in a question.

6. Give each main character the 2 to 3 signature habits from their card (criteria 17 and 18) and use them sparsely: in at most 30 percent of that character's lines, never shared with another character. A voice also shows in what the character notices and refuses, not only in fillers.

7. When characters disagree, each reply engages the previous line (criterion 19): it names or quotes it, pushes back on a specific point, or concedes something specific. Never write two consecutive messages from the same character.

8. Keep chat bubbles short (criterion 21): median at most 40 words, maximum 90. Put longer material in a separate document item.

9. Vary bubble length on purpose: at least one in seven bubbles is a one-liner under 10 words, at least one in ten runs past 45 words, and no four bubbles in a row are the same length; give each character a rhythm (one clipped, one expansive, one that swings) (criterion 24).

10. After every learner input, the next character line reacts to it (criterion 20), through a badge-gated variant, a reported-outcome reference or the AI chat's opening.

11. Show a visible shift in each main character (criterion 22): their temperature changes at least once, for a cause the learner or an event supplies, and the arc in the card shows in the lines.

12. For every question provide the prompt, answer options if relevant, rationale, feedback and approved scoring logic. Explain why plausible distractors tempt a thoughtful learner. Preserve defensible disagreement for open judgments. Name a cast character as sender on every question line; a question is never asked by the learner, a narrator, "the system" or a LiveCase bot, and only context items may be narration.

13. Supply required exhibits with concrete decision evidence, including readable figures or text alternatives. Name a cast character as sender on every document line. Write each browser document as formatted Markdown with a title, a one-sentence screenReaderSummary and a body that uses headings, bold labels, bullet lists and tables for numbers; a document longer than one idea delivered as flat paragraphs is a defect. Use HTML only where Markdown cannot express the layout. If an asset is unfinished, retain its explicit status and do not call the manuscript ready for build.

14. For each roleplay provide a self-contained counterpart brief, learner preparation, known/private facts, goal, tone, resistance, calibration, end condition and evaluation criteria. Use current LiveCase roleplay guidance for eventual supported behavior.

15. Read the complete learner sequence along each branch. Perform answerability, consistency, pacing and voice checks, then revise and save a reviewable manuscript. Substantive repairs happen here, not silently during platform conversion.

## Stage design requirements

Read the manuscript and chat-type contract before drafting: [Manuscript and chat types](references/manuscript-chat-types.md).

Write an ordered Markdown script, not a prose summary or JSON. Every item has a stable ID, episode/scene, explicit chat type, sender, visibility and branch condition where applicable. The sender of every question and browser item is a named cast character; the build sets from_id on each, and a question or document without one is a blocker, not a style note. Include actual dialogue, exhibits, question stems/options, feedback instructions and assessment rules. Keep author bookmarks invisible and learner grounding visible. Items follow layout v2 as defined in the manuscript contract. Each item opens with a header line, `**<ID> · <chat type> · <Sender>**` plus optional bracket tags (`[unscored]`, `[scores: <Characteristic> max n]`, `[limit: n exchanges]`, `[gate: badge <Name>]`, `[est. n min]`, `[voice: <label or brief>]` on voice-memo items). Five body elements must be visible on the item: the speech in quotes, options with their scores, gates and grants, documents in a fenced markdown or html block, and AI roleplay knowledge bases in a fenced block.

Choose types by purpose: message for typed speech; browser for documents/evidence; context for necessary framing; meeting for observed group dialogue; voice-memo for actual spoken words, only from a character whose card carries a voice brief, with the item header carrying the tag `[voice: <label or brief>]`; alert for sourced urgent updates; image/context-image for media; questions for choices/reflection; ai-chat for live practice. Use reaction types sparingly. Consult the full guide for type-specific requirements and uncommon types.

Each AI chat has a learner prompt and a separate four-backtick knowledge-base block with SITUATION, GOAL OF THE CONVERSATION, TONE & VIBE, INFORMATION THE CHARACTER HAS, IDEAL CONVERSATION and LIMITS. Put grading and feedback instructions outside the private block. Specify disclosure conditions and separate learner and counterpart goals.

Complete a visible-only walkthrough before user review. Map every required question fact and roleplay prerequisite to an earlier visible item on that route. Ask each stem once; keep shared MCQ feedback answer-agnostic and text/AI feedback response-sensitive. Fixed follow-up text must not invent what happened in a live AI conversation.

Save the script, assessment map and evidence-backed review in Manuscript in the case file. Approval applies to the exact manuscript revision. Conversion must preserve its content and order; material redesign returns here for review.

## Player transcript for approval

Put a playable reading copy at the start of Manuscript. Write exactly what appears in LiveCase, in order, one visible item per entry. Show the sender, full bubble or exhibit, actual input control and choices, and where feedback appears. Label feedback attached to an answer as feedback on that item. Count a roleplay as one item and state its exchange limit. Keep private prompts, scoring, gates and implementation IDs in the production key. Dynamic dialogue may use a clearly marked sample route; identify what can vary.

Read one complete route straight through without author commentary. Supply the exact substitutions or continuations for every other route. Record the visible item sequence per scene, input count and longest uninterrupted run of inputs. Identify stretches of repeated prompt/answer rhythm even when feedback intervenes. Cite what learners witness between decisions and why each interruption earns its place. Approval covers this transcript and its branch variations. Preserve item boundaries, placement, wording and order during conversion. If the platform requires a change to any of them, revise the transcript and obtain approval before building.

## Inputs

Detailed beats, world/evidence ledger, approved objectives/framework, asset content and scoring decisions.

## Output

Save this stage's deliverable in Manuscript in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the scenes with item counts and a one-line hook each, the total items, the roleplays, the documents. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines. Fenced blocks in the Manuscript are kept verbatim.

Complete manuscript with stable IDs, exhibit content, questions, answer rationales, feedback, branch directions and roleplay specifications, and the owned quality scorecard criteria scores with evidence.

## Working rules and references

Read [Working contract](references/working-contract.md) for independent use, the case file, review records and revision handling. Read [Source basis](references/source-basis.md) when checking provenance or resolving old guidance.

Use [Content quality guidance](references/quality-review.md) for the evidence-based review rubric.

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

Teaching-note example: FormFab, Appendix B: Better Answers, pp. 36-37. It models explanation of the reasoning behind stronger responses and a written justification. It explicitly distinguishes its stable reasoning summary from exact platform question wording.
Additional format reference: the authoring guide 05-manuscript.md, especially Structure, Character Dialogue, Decision Points and AI Chat Interactions.
What to learn: separate setting, speaker turns, decisions, feedback and transitions; define an AI character's knowledge and disclosure conditions. The guide contains illustrative snippets, not a verified finished case. Its message-length advice is internally inconsistent, and its score bands are not universal. Follow the selected method and current approved case contract instead.
Adaptation: write the actual learner-visible prompt, alternatives and feedback from the approved beats, then attach the evidence and reasoning supporting each response. Save the complete script in Manuscript in the case file. Proof check: review exact wording and all paths, not a summary. No complete published manuscript was established from the teaching notes reviewed.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. Score this stage's owned scorecard criteria, 3 Distinct people, 4 Respond to the person, 9 Feedback on behaviour, 11 Variation and pacing, 12 Exhibits and imagery, 14 Opening hook, 16 Natural dialogue, 17 Distinct voices (blind test), 18 Signature texture and fillers, 19 Rebuttal and turn-taking, 21 Message length hygiene, 22 Emotional arc per character, 24 Length variance and cadence, 1 to 5 as defined in the quality scorecard in the Validation skill, with one line of evidence per criterion citing item or beat ids and the dialogue lint output (16, 18, 19, 21, 24) and blind attribution transcript (17) attached; record the scores in the case file's Stage decisions. A score of 2 or less on an owned criterion is a major finding and the gate does not pass until it is repaired or the user explicitly accepts it.
- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- No essential decision facts exist only in hidden prompts, later beats or absent assets.
- Trace any decision-critical item mentioned by multiple sources through the learner-visible sequence. Verify its identity, timing and scope at each mention. If witnesses disagree deliberately, give learners a way to recognize or investigate the discrepancy.
- Speakers are distinguishable by priorities and language, and dialogue responds to the situation.
- Options, scoring, feedback and consequences agree; sentiment is not treated as correctness.
- No question or document item lacks a cast character sender.
- No voice memo from a character without a voice brief.
- Every browser item has a title, a summary and a fenced markdown or html block whose content uses headings, bold labels, lists and tables for numbers; no flat paragraph dumps. Fenced blocks are kept verbatim.
- Every item follows layout v2: header with ID, type, sender and tags; type-specific body complete.
- Dialogue lint run on the draft and attached; blind attribution test at or above 60 percent before handing off
- No consecutive same-speaker messages; median bubble at most 40 words.
- Dialogue lint cadence verdict at least 3 before handoff; criterion 24 scored.
- Every objective has a learner action and feedback/reflection, with unresolved facts and assets flagged.
- The manuscript is reviewed as a manuscript, not certified as a saved or tested LiveCase.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
- 3 Distinct people: each character has a defensible reason to be there, a distinct voice and something to add, with no interchangeable resisters
- 4 Respond to the person: what the learner says changes the character's next exchange, and polite acknowledgement alone earns nothing
- 9 Feedback on behaviour: feedback grades what the learner said and did with a specific improvement, and a character agreeing is not the grade
- 11 Variation and pacing: message lengths, chat types and rhythm vary, with no uniform blocks
- 12 Exhibits and imagery: documents and images are purposeful, titled and summarised, with numbers in tables
- 14 Opening hook: the first five items make the learner want to continue rather than read exposition
- 16 Natural dialogue: lines read as speech, under 3 AI tells per 100 message lines and no exposition in dialogue
- 17 Distinct voices, blind test: unlabelled lines are attributed to the right character from the cards alone, 80 percent or more for a 5
- 18 Signature texture and fillers: each main character has 2 to 3 distinct habits from the card, used in at most 30 percent of their lines and never shared
- 19 Rebuttal and turn-taking: each disagreeing reply engages the previous line and speakers alternate
- 21 Message length hygiene: bubble median at most 40 words, maximum 90, documents as separate items
- 22 Emotional arc per character: each main character shifts temperature at least once, for a cause
- 24 Length variance and cadence: bubbles vary like real talk, with one-liners, a few long ones and no run of same-length bubbles (CV at least 0.6 for a 5)
