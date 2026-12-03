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

5. Preserve the planned elements from the beats (the six qualities). Write the cold open exactly as planned: first character speaks within the first 3 items, the dilemma is felt within about 5 items, onboarding and orientation after the hook, but by the first learner action the learner can say who they are, where they work and what they must decide (a character says it in passing, or a short orientation item follows the hook). Keep each episode's planted loops, its cliffhanger and the payoffs recorded in the open-loop ledger (Loop | Size | Planted in | Paid off in | Payoff | Cliffhanger); do not resolve a loop early or drop it, and update the item IDs if items move. Keep the concept-to-learner-action map: a framework concept appears as something the learner uses (a number to set, a lever to pull, a trap to spot), ideally before or instead of being explained. Keep each character's agenda in their lines: they want something from the learner and press for it. Keep each episode's "What changes" beat and the class takeaway material (the position, number, role play, negotiation or debate the professor will run). If writing shows that a planned element cannot work, raise it as a change to the beats rather than silently dropping it.

6. Write dialogue as speech, not prose. Use contractions where the character would, fragments and interruptions. Avoid exposition in dialogue: no "As you know", no "Let me explain", no recap of facts both speakers know. Stock openers and stacked adjectives read as filler; cut them. Exclamation marks are fine when the character would say it that way. These are craft advice for natural, varied dialogue, not quotas or gates.

7. Let voice come from what each character wants, notices and refuses. A filler or verbal habit from the card can help when it is natural; use it sparingly and never as the only thing that distinguishes a character.

8. When characters disagree, each reply engages the previous line: it names or quotes it, pushes back on a specific point, or concedes something specific. A character may send several bubbles in a row when the moment calls for it (a burst, an interruption, a pause then a follow-up); vary the speaker when it reads better.

9. Keep chat bubbles readable and vary their length with meaning and medium: a one-word reply where that is what the person would say, a longer speech where the character is explaining or pressing. Put long material in a separate document item. Length follows what the person is saying and who they are. Variety means long bubbles as well as short ones: a scene where every bubble is short is as monotone as one where every bubble is long. Most scenes hold at least one very short line (a few words) and at least one longer one where a character explains, argues or presses (as a guide, 40 words or more), and characters differ in habit (one writes in clipped lines, another in full paragraphs, per their character card). Never chop one thought into fragments to manufacture rhythm. Check: for one scene per episode, list the word count of each character message in order and report the shortest and longest; if they all sit in a narrow band, vary them. This is a reported craft signal, not a gate.

10. After every learner input, let the next character line react to it, through a badge-gated variant, a reported-outcome reference or the AI chat's opening.

11. Let each main character change over the case when events or the learner give them a reason; the arc in the card should show in the lines.

12. For every question provide the prompt, answer options if relevant, rationale, feedback and approved scoring logic. Scoring is done only through characteristic values on each option (for example [Judgement: 90] on the characteristic's own scale, 0 to 100 by default); never mark a "correct" option or write "(correct)", because the correct-answer / should-score flag is deprecated. Explain why plausible distractors tempt a thoughtful learner. Preserve defensible disagreement for open judgments. Name a cast character as sender on every question line; a question is never asked by the learner, a narrator, "the system" or a LiveCase bot, and only context items may be narration.

13. Supply required exhibits with concrete decision evidence, including readable figures or text alternatives. Name a cast character as sender on every document line. Write each browser document as formatted Markdown with a title, a one-sentence screenReaderSummary and a body that uses headings, bold labels, bullet lists and tables for numbers; a document longer than one idea delivered as flat paragraphs is a defect. Use HTML only where Markdown cannot express the layout. If an asset is unfinished, retain its explicit status and do not call the manuscript ready for build.

14. For each roleplay provide a self-contained counterpart brief, learner preparation, known/private facts, goal, tone, resistance, calibration, end condition and evaluation criteria. Use current LiveCase roleplay guidance for eventual supported behavior.

15. Read the complete learner sequence along each branch. Perform answerability, consistency, pacing and voice checks, then revise and save a reviewable manuscript. Substantive repairs happen here, not silently during platform conversion.

16. Once the content checks pass and before presenting the manuscript for review, run the natural prose pass in [references/natural-prose.md](references/natural-prose.md) over the whole manuscript. Fix wording-only issues directly. Tell the author briefly which kinds of tells were fixed and list any left in place because fixing them needs a content decision.

## Stage design requirements

Read the manuscript and chat-type contract before drafting: [Manuscript and chat types](references/manuscript-chat-types.md). Gifs are chosen by emotion from [GIF emotions](references/gif-emotions.md).

Write an ordered Markdown script, not a prose summary or JSON. Every item has a stable ID, episode/scene, explicit chat type, sender, visibility and branch condition where applicable. The sender of every question and browser item is a named cast character; the build sets from_id on each, and a question or document without one is a blocker, not a style note. Include actual dialogue, exhibits, question stems/options, feedback instructions and assessment rules. Keep author bookmarks invisible and learner grounding visible. Items follow layout v2 as defined in the manuscript contract. Each item opens with a header line, `**<ID> · <chat type> · <Sender>**` plus optional bracket tags (`[unscored]`, `[scores: <Characteristic>, average out of 100]`, `[limit: n exchanges]`, `[gate: badge <Name>]`, `[est. n min]`, `[voice: <label or brief>]` on voice-memo items). Five body elements must be visible on the item: the speech in quotes, options with their scores, gates and grants, documents in a fenced markdown or html block, and AI roleplay knowledge bases in a fenced block.

Choose types by purpose: message for typed speech; browser for documents/evidence; context for necessary framing; meeting for observed group dialogue; voice-memo for actual spoken words, only from a character whose card carries a voice brief, with the item header carrying the tag `[voice: <label or brief>]`; alert for sourced urgent updates; image/context-image for media; questions for choices/reflection; ai-chat for live practice. Prefer a meeting or voice memo over long text exposition or a bot/context block when delivering context (a discussion between characters, or a character's voice note); keep at least one in the case and about one ai-chat per episode at its key conversation, unless the case file records a one-line reason to deviate. Every voice memo and every meeting speaker needs a voice brief on their character card. Use reaction types sparingly. Carry the planned visual layer: every image item has a sender when a character shares it (omit the sender only for a source-less context-image), an `alt:` line (learner-visible accessibility text, describing what matters for the decision), a `prompt:` line in the case's recorded visual style, an `asset:` line and an optional `caption:` line; a gif carries the same plus the character's reaction purpose. Show evidence as an image or document rather than narrating it, and put the establishing image after the first character lines. Consult the full guide for type-specific requirements and uncommon types.

Each AI chat has a learner prompt and a separate four-backtick knowledge-base block with SITUATION, GOAL OF THE CONVERSATION, TONE & VIBE, INFORMATION THE CHARACTER HAS, IDEAL CONVERSATION and LIMITS. Put grading and feedback instructions outside the private block. Specify disclosure conditions and separate learner and counterpart goals.

Q1, loops in the prose: word each loop as a concrete question the learner can hold, naming who or what is at stake (for example "Why did the supplier sign two days before the audit?"), never as a vague tease ("something is off", "you will not believe what happens next"). The first line of an episode says what the situation is about and picks up the previous cliffhanger. Keep the beat links readable: the "but" or "therefore" planned in the beat sheet shows in the written items (a character reacts to what just happened or to what the learner just chose), not flattened into neutral exposition. A hook comes from the situation, not from a character announcing that something interesting is coming ("you won't like it", "wait until you hear this"): the pull is a fact someone has a real reason to hold back, a number that does not add up, a deadline or a demand. Test each hook line: would this person really say this, in this medium, to this colleague? If the line exists only to tease, replace it with the fact itself or cut it. Use dramatic one or two word fragments sparingly, not as a repeated device. Not every item needs a turn: a calm item that gives the learner what they need to act is fine; the rule is against flat runs, not against calm. A pickup of the previous cliffhanger refers only to what characters did or to what the learner actually chose, never to an action, statement or decision the learner did not make on every route reaching the item; gate it on the choice if it depends on one.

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

Complete manuscript with stable IDs, exhibit content, questions, answer rationales, feedback, branch directions and roleplay specifications, and the stage check answers (Q1, Q4, Q5, Q6) with quoted evidence.

## Working rules and references

Read [Working contract](references/working-contract.md) for independent use, the case file, review records and revision handling. Read [Source basis](references/source-basis.md) when checking provenance or resolving old guidance.

Use [Content quality guidance](references/quality-review.md) for the evidence-based review rubric, and [Natural prose pass](references/natural-prose.md) as the last step of the review.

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

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. This is a creative process, so the stage check is a set of questions answered by quoting the manuscript, not a quota (the opening item positions are the only numbers). A "no" or an answer that cannot be quoted is a finding to repair, or to accept explicitly with the user.
  - Q1 Hook and open loops: Quote items 1 to 5 of episode 1. Does a character speak by item 3 and is the dilemma felt by about item 5? Does onboarding come after the hook? Quote each episode's last items: is the cliffhanger there, and does the ledger show where each loop is paid off? Is each loop a concrete question, not a vague tease? Quote a "but" or "therefore" moment from each episode and the first line of each later episode: does it pick up the previous cliffhanger? Walk one full route per episode and classify every consecutive pair of items with the swap test (if the two could change places without the learner noticing or losing anything, the link is "and then", whatever the beat sheet labelled it); repair any run of two or more "and then" links, especially runs of documents, images and explanatory messages, before the stage passes. Find every line where a character refers to something the learner did or said and confirm it happened on every route reaching that item.
  - Q4 The framework is a tool, not a lecture: Quote the item where the learner first uses each key concept. Is it used before or instead of being explained?
  - Q5 Characters who want something from you: Quote one line per main character in which they press their agenda on the learner. Is it plausible to give in?
  - Q6 Something real to carry into class: Quote each episode's takeaway material. What would the professor run live?
  - Q2 and Q3 are carried from the beats: did the manuscript keep the decision question and the beat where something changes in each episode?
- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- No essential decision facts exist only in hidden prompts, later beats or absent assets.
- Trace any decision-critical item mentioned by multiple sources through the learner-visible sequence. Verify its identity, timing and scope at each mention. If witnesses disagree deliberately, give learners a way to recognize or investigate the discrepancy.
- Speakers are distinguishable by priorities and language, and dialogue responds to the situation.
- Options, scoring, feedback and consequences agree; sentiment is not treated as correctness.
- No question or document item lacks a cast character sender.
- No voice memo from a character, and no meeting speaker, without a voice brief.
- Visual layer (feeds the rated check V in validation; a case with zero images blocks Ready, other deviations need a one-line reason): about one to three images per episode as planned in the beats, every image with alt text, a prompt in the recorded style and a sender when a character shares it; deviations have a one-line reason in the case file.
- Feature mix (default, not a gate): context is delivered by a meeting or voice memo at least once and about one ai-chat per episode, or the deviation is recorded in the case file.
- Every browser item has a title, a summary and a fenced markdown or html block whose content uses headings, bold labels, lists and tables for numbers; no flat paragraph dumps. Fenced blocks are kept verbatim.
- Every item follows layout v2: header with ID, type, sender and tags; type-specific body complete.
- Hygiene (credibility and continuity): no contradictions, no author notes or bookmarks left in learner text, consistent names, business detail that holds up.
- Timeline and learner-visible continuity: for every time, tenure or sequence claim in learner-visible text (durations like "eleven years" or "six weeks", "trained you", dates, times of day, "last Thursday", deadlines), can the learner reconcile it from learner-visible text alone? The anchor must be stated where the claim first appears ("eleven years on this account", "promoted six weeks ago", "trained you four years ago"). An ambiguous anchor is a defect even when the World is consistent, because the reconciling fact never reached the learner. Clock times across items must progress forward (21:47, then 22:00, then 08:30 the next morning, then 08:44). Quote each claim with its item id and where its anchor is.
- Craft signals, reported and not gated: consequence of choices, reaction to learner input, distinct voices (a quick blind read of unlabelled lines is a useful optional test), pacing and bubble-length variety, engineered hooks (teasers, repeated dramatic fragments), opening length beyond the hook rule.
- Every objective has a learner action and feedback/reflection, with unresolved facts and assets flagged.
- Natural prose pass (last check, after the others pass): run over the whole manuscript per references/natural-prose.md; wording-only fixes are made, content-level tells are flagged, and the author gets a short summary of both. Facts, scoring and feedback logic are unchanged by it.
- The manuscript is reviewed as a manuscript, not certified as a saved or tested LiveCase.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
