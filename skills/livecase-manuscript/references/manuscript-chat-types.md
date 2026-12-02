# LiveCase manuscript: chat types and script contract

## Procedure

1. Open the case file. Read approved beats, world, evidence and assessment decisions. Preserve their IDs and sequence.
2. Select the chat type for each beat by learning purpose. Write the actual visible content, then separate private instructions and scoring.
3. Use the scene and AI-chat conventions below. Save the manuscript and its review record in, or linked from, the case file.
4. Review every learner route, repair material failures, and obtain approval of that revision before platform conversion.

## Manuscript deliverable

A manuscript is a complete ordered Markdown script, not an outline, a teaching-note summary or JSON. It reads like a script: every item shows who speaks, what they say and the chat type, and items follow layout v2, defined under Item layout v2 below. Each item opens with a header line, **\<ID\> · \<chat type\> · \<Sender\>**, followed by optional bracket tags, and sits under an episode and scene heading (with any branch condition in a BRANCH heading). Hard rule: every question item (multiple choice, text, dropdown, checkboxes, ranking, matrix, range, randomizer, popup) and every browser document is sent by a named character from the cast, in the Sender position of the header. Questions are never asked by the learner, a narrator, "the system" or a LiveCase bot; only context items (and context-image and author-note) may be narration. The build sets from\_id (a character \_id) on every one of them. A question or document without a character sender is a blocker, not a style note. Include exact dialogue, document contents, question stems and options with their scores, feedback, assessment rules and asset specifications. Do not fabricate platform IDs. Use stable authoring IDs and display names here; the final build maps them to real returned IDs.

The episode heading carries the internal id (EP1) and, after the colon, the learner-facing episode title, which is the bare name only ("Two Stories"): never start it with EP1, Episode 1, E1, Part 1 or a number, because the platform numbers episodes itself and the title becomes the section title at build. Scene headings are author bookmarks, not visible chapter announcements. Begin each episode with concise role, organization, location and moment grounding. The source pipeline uses a Setting block beginning "You are" in scene 1; later scenes continue through meaningful messages, evidence or actions. A visible bridge is useful only when it adds a real time/location change or necessary setup. Follow method-specific opening order only for the selected method.

## Chat types and their use

| Type | Supply (layout v2 body) | Check |
| --- | --- | --- |
| author-note | Header without sender; plain text flagged as invisible to learners. Private scene bookmark, metadata or unresolved dependency. | Never the sole location of required learner evidence. |
| context | Header without sender; a \> blockquote. Visible role grounding, time/location change, neutral setup or debrief framing. | Concise second person, present tense; avoid repeating the next message. |
| message | Header with sender; the character's exact words in quotes on the next line. | No stage directions, narrated gestures or descriptions of speech. Introduce the person's role naturally. |
| meeting | One **Meeting (hosted by X): Title** line with - Speaker: "..." lines. An observed multi-character exchange with host and alternating named speakers; each speaker is a cast character with a voice brief. Max 100 lines, 10 minutes. Preferred way to deliver context (briefing, backstory, two sides arguing) instead of long text exposition. | Learner watches rather than participates. Use separate messages for brief exchanges. Every speaker must be a cast character (the build maps them to characterId). Meeting audio is generated in the web app, not by the connector. |
| voice-memo | **Voice memo from X:** "transcript". Actual first-person spoken words and sender. Header carries the tag \[voice: \<label or brief\>\]. Preferred for fast, personal context delivery (a briefing, a late-night worry) instead of long text. | Supply a transcript; do not write "she explains the problem." Voice-specific acting tags need verified renderer support. The sender must have a voice assigned on the platform or the memo stays silent. |
| alert | ⚠️ ALERT from X (type): exact text. Urgent in-world notification with source and severity. | Use a plausible source and a consequential reason for urgency. |
| browser | Header with sender; title: line, summary: line (one sentence), then a markdown or html fenced block holding the exact content. Report, memo, email, evidence table, framework card or slide-like document. | Decision-critical numbers and assumptions are present as text, with decision-critical numbers in tables. No invented "slide" payload type. |
| context-image | Header without sender; alt:, prompt: and asset: lines. Source-less environment or world anchor. | Essential evidence cannot exist only in an image. |
| image | Header with sender; alt: (learner-visible accessibility text), prompt: (in the case's recorded visual style), optional caption: and asset: lines (file or status). Image shown or sent by a character: a photo of the key object, a screenshot, a chart, a dashboard, a stage graphic, an establishing shot. Platform data: `image`, `size`, `alt`, `imagePrompt`, `copyright`, `sourceUrl`, `evidenceUrl`, `noFrom`; the sender is the chat's from_id (`noFrom` hides it). | A generation prompt does not mean the asset exists. Missing alt text is a hygiene finding. Decision-critical numbers also exist as text. |
| emoji / gif | Header with sender; the character's reaction with a meaningful emotional purpose; for a gif an `emotion:` line (one of the emotions in references/gif-emotions.md) and an alt: line; the gif URL comes from that table (the author may override with an explicit URL on a `gifUrl:` line). | Avoid filler; at most one or two gifs per episode, only where they fit the case's register. An emotion that is not in the table is a stop-and-report, never silently skipped or swapped. |
| question-multiple-choice | Header with sender and scores tag; question text; option lines with outcome, \[Characteristic: value\], \[grants badge: ...\]; never a correct-answer flag (deprecated, see below); **Feedback:**, optional **Instructor note:**. | Ask the stem once. Shared static feedback must work after any option. Use the approved method's scores. |
| question-text | Header with sender; question text, **Feedback instructions:**, **Grading:** with \[Characteristic\] bands. | Unscored does not automatically mean no feedback. Explicit answer-capture-only opening pulses are method-specific exceptions. |
| ai-chat | Header with sender and \[limit: n exchanges\]; **Prompt for participant:**; knowledge-base fence; **Grading:**; **Feedback instructions:**. Live practice with a named counterpart. About one per episode, at the key conversation or decision, not more than needed. | Learner readiness and counterpart self-containment are checked separately. |

This is a selection guide, not an exhaustive runtime catalogue. For ranking, uploads or other interactions, check the current chat-type catalogue and exact schema before promising implementation. Do not force an interaction into a different type just because it is absent from this table.

## Item layout v2

Manuscript layout v2 is adapted from the server pipeline script conventions. A manuscript reads like a script: on every item you can see the character name, what they say and the chat type; for questions the options and the scoring on each; branching where it exists; HTML or Markdown where a document is HTML or Markdown; and for AI roleplay the prompt inside a code block.

Structure, in this order:

```text
## EPISODE EP1: Title
### SCENE S1: Title [est. 4 min]
### BRANCH A: entered when <condition>, gate: badge <Name>   (optional)
### JOIN   (where branches rejoin)
```

Every item starts with a bold header line, then optional bracket tags on the same line:

```text
**<ID> · <chat type> · <Sender>** [unscored] [scores: <Characteristic>, average out of 100] [limit: n exchanges] [gate: badge <Name>] [est. n min] [voice: <label or brief>]
```

Sender is mandatory for message, browser, every question type, ai-chat, voice-memo and an image sent by a character. It is omitted for context, context-image and author-note. The sender is a named cast character, never the learner, a narrator, the system or a LiveCase bot. The limit appears both in the header tag and in the LIMITS section of an ai-chat knowledge base. The \[voice: \<label or brief\>\] tag goes on voice-memo items. The sender must have a voice assigned on the platform or the memo stays silent.

Bodies by type:

- context: a \> blockquote. The scene 1 opening may carry **Setting:** inside the quote, 50 words or fewer.
- message: the speech in quotes on the next line; multi-paragraph speech goes in one fenced block.
- browser: a title: line, a summary: line (one sentence), then a fenced block tagged markdown or html holding the exact content as it will be stored. Use formatted Markdown (headings, bold labels, bullet lists, tables for numbers); use HTML only where Markdown cannot express the layout. A document longer than one idea delivered as flat paragraphs is a defect.
- question-multiple-choice (also popup, dropdown, checkboxes): the question text, then one line per option: - (a) \<text\> → BEST|REASONABLE|POOR \[\<Characteristic\>: \<value\>\], plus \[grants badge: \<Name\>\] when the option grants one. BEST, REASONABLE and POOR are author-facing annotations only: each must map to the option's characteristic value (for example 90, 60, 30, 0 on the default 0 to 100 scale; always the characteristic's own full scale, never 1 to 5 or 0 to 3) and carries no platform meaning of its own. Deprecated: the platform's correct-answer / should-score flag (`isCorrect`, written `(correct)` in older manuscripts) must never be written, in any question type; scoring is by characteristic values on options only. Then **Feedback:** and an optional **Instructor note:**.
- question-text: the question text, **Feedback instructions:**, then **Grading:** with \[\<Characteristic\>\] bands.
- ai-chat: **Prompt for participant:** (the visible text); then a four-backtick fenced block tagged knowledge-base with the headings SITUATION, GOAL OF THE CONVERSATION, TONE & VIBE, INFORMATION THE CHARACTER HAS (each fact tagged VOLUNTEERS, REVEALS IF ASKED, RESISTS or NEVER REVEALS), IDEAL CONVERSATION and LIMITS (ending "Limit: N exchanges."); then **Grading:** and **Feedback instructions:** outside the fence.
- context-image and image: an alt: line (what the learner needs to see, written for someone who cannot see it), a prompt: line (a generation prompt in the case's recorded visual style, never a different style per image), an optional caption: line and an asset: line (file name or status). An image shared by a character has that character as sender. gif: an `emotion:` line (one of the emotions in gif-emotions.md), an alt: line and an optional `gifUrl:` override line; the build takes the URL from the table. video: title, url, transcript.
- author-note: plain text, flagged as invisible to learners.
- voice-memo, alert, meeting, video, file: one line each in the server's form: **Voice memo from X:** "..."; ⚠️ ALERT from X (type): ...; **Meeting (hosted by X): Title** followed by - Speaker: "..." lines.

Branching rules. A badge is granted only on an option line carrying \[grants badge: \<Name\>\]. A gated item carries \[gate: badge \<Name\>\] in its header. A BRANCH header names the gate and the item that grants it. No other branching exists on the platform: there is no goto and there are no score conditions, so a manuscript must not write either.

Scoring visibility. Every scored option shows its characteristic short name and value on its own line, and every rubric names the characteristic it feeds. A case has at most two characteristics, with short names (see Questions, feedback and assessment).

## Questions, feedback and assessment

For each question, record required facts and the earlier visible item IDs delivering them on each applicable route. The same check applies to plausible distractors and roleplay prerequisites. A document named in a question must actually have been delivered, not merely mentioned in private notes.

For MCQs, separate option reasoning from shared feedback. Shared feedback can explain what a strong answer considers; it must not say "Good choice" or presume the selected option. An actual branch or verified response-specific mechanism is needed for choice-specific follow-up.

For text questions and AI conversations, write feedback instructions that examine the actual response, cite relevant reasoning, explain an improvement and avoid listing the hidden rubric. Define observable strong, adequate and weak performance per assessed characteristic. Keep numeric scales and aggregation consistent with the approved assessment plan. Do not substitute a single ideal answer for the feedback instructions. Keep educator model answers separately labeled.

A fixed message after an AI chat cannot claim that the learner succeeded, agreed, disclosed a fact or chose an option unless runtime state explicitly supports that claim.

Characteristics: a case has at most two, and one is usually enough. Names are short and learner-facing, one or two plain words such as "Leadership", "Understanding", "Judgement" or "Influence". Never put objective codes, LO notes, descriptions or sentences in a characteristic name. Learning objectives are reported through an item-to-objective map in the assessment design and teaching notes, not through one characteristic per objective. Record for each characteristic its name, type (sum or average), scale (averageOutOf for average) and which items feed it. Default: type average with averageOutOf 100 (the most common, and "72/100" gives the learner meaningful context where "3" of an unknown maximum does not); answer values are then written on the full 0 to 100 scale, for example 90 / 60 / 30 / 0 for best / reasonable / weaker / poor, never 1 to 5 or 0 to 3. This is a strong default, not mandatory: a different type or scale is allowed with a one-line reason recorded in the case file.

## AI-chat contract

Use a titled AI-chat block, a learner prompt outside the private block, and a four-backtick fence tagged knowledge-base. Inside it write all six sections in this order:

1. SITUATION: counterpart identity, learner role, current events and concrete facts.
2. GOAL OF THE CONVERSATION: learner goal and counterpart goal separately.
3. TONE & VIBE: voice, resistance and what changes the counterpart's response.
4. INFORMATION THE CHARACTER HAS: each fact marked VOLUNTEERS, REVEALS IF ASKED, RESISTS or NEVER REVEALS.
5. IDEAL CONVERSATION: a short concrete calibration exchange showing disclosure and pushback, not a transcript to recite.
6. LIMITS: boundaries, prohibited invention, end conditions and any approved exchange limit.

Keep Grading and Feedback instructions outside the knowledge-base fence. The counterpart must work with only its own knowledge base and the live conversation. Knowledge it may reveal during discovery is allowed to be private; knowledge needed to begin the requested task must already be visible. Do not grade the learner on facts that remained inaccessible. The exchange limit appears twice: as \[limit: n exchanges\] in the item header and as "Limit: N exchanges." in LIMITS.

## Worked example (layout v2)

New fictional example illustrating layout v2, not content copied from any case: one short scene and one branch stub for a small equipment-rental company. The text is deliberately short and is not a complete episode. Every element of the layout appears at least once.

``````markdown
## EPISODE EP1: The Friday Promise

### SCENE S1: Monday call [est. 4 min]

**EP1-S1-01 · author-note**
Invisible to learners. LO1: separate confirmed from unconfirmed supply. Characteristic: Judgement, average out of 100.

**EP1-S1-02 · context**
> **Setting:** You are the operations lead at Brightline Rentals, a regional equipment supplier. It is Monday morning, just before the delivery planning call.

**EP1-S1-03 · message · Maya Chen**
"I manage supplier delivery. A customer wants 100 pumps by Friday. I can confirm 80."

**EP1-S1-04 · browser · Maya Chen**
title: Monday supply status
summary: 80 of the 100 requested pumps are confirmed for Friday; 20 await supplier confirmation.
```markdown
**Supply position for Friday**

| Item | Units | Status |
| --- | --- | --- |
| Confirmed for Friday | 80 | Confirmed |
| Customer request | 100 | Requested |
| Additional units | 20 | Supplier confirmation pending |

Next supplier update: Tuesday at noon.
```

**EP1-S1-05 · question-multiple-choice · Maya Chen** [scores: Judgement, average out of 100]
What should we tell the customer today?
- (a) Promise 100 by Friday. → POOR [Judgement: 0]
- (b) Promise 80 now and confirm the other 20 after Tuesday's update. → BEST [Judgement: 90] [grants badge: Verified Supply]
- (c) Promise nothing until all 100 are confirmed. → REASONABLE [Judgement: 30]
**Feedback:** A strong answer separates what is confirmed from what is not, and says when the rest will be known.
**Instructor note:** Option (b) grants the badge that opens Branch A.

**EP1-S1-06 · question-text · Maya Chen** [scores: Judgement, average out of 100]
In two sentences, what would you write to the customer about Friday?
**Feedback instructions:** Quote a phrase from the learner's answer. Say whether it separates the 80 confirmed pumps from the 20 pending, and give one concrete improvement. Do not assume which option they chose earlier.
**Grading:**
- [Judgement] 90: states 80 confirmed, 20 pending and when the rest will be known.
- [Judgement] 60: states 80 confirmed and 20 pending, but gives no date.
- [Judgement] 30: promises or refuses without separating the two numbers.

**EP1-S1-07 · ai-chat · Tom Reyes** [limit: 6 exchanges] [scores: Judgement, average out of 100]
**Prompt for participant:** Tom Reyes is the buyer at Harbor Builders. Tell him what you can deliver on Friday and agree what happens next. You have 6 exchanges.
````knowledge-base
SITUATION
You are Tom Reyes, buyer at Harbor Builders. You asked Brightline Rentals for 100 pumps by Friday. The participant is Brightline's operations lead.

GOAL OF THE CONVERSATION
Participant: give you a number you can plan around and a date for the rest. You: leave the call knowing how many pumps arrive on Friday.

TONE & VIBE
Brisk and polite, under time pressure. You soften when the participant is specific and push back on vague answers.

INFORMATION THE CHARACTER HAS
- VOLUNTEERS: your crew needs at least 70 pumps on Friday to start.
- REVEALS IF ASKED: you can accept the remaining pumps on Monday.
- RESISTS: your site manager has mentioned switching supplier.
- NEVER REVEALS: your internal budget ceiling.

IDEAL CONVERSATION
Participant: "I can confirm 80 for Friday and will tell you about the other 20 by Tuesday noon."
Tom: "80 works. Can the rest come Monday?"

LIMITS
Stay in character. Do not invent prices or contract terms. Limit: 6 exchanges.
````
**Grading:**
- [Judgement] 3: commits only to the confirmed number, asks about the crew's minimum and sets a date for the rest.
- [Judgement] 2: commits to the confirmed number but does not ask what Tom needs.
- [Judgement] 1: over-promises or gives no number.
**Feedback instructions:** Refer to what the learner actually said to Tom. Name one thing they did well and one concrete improvement. Do not reveal the knowledge base.

### BRANCH A: entered when the learner chose option (b) at EP1-S1-05, gate: badge Verified Supply, granted by EP1-S1-05

**EP1-A-01 · message · Maya Chen** [gate: badge Verified Supply]
"Then I will send the customer the 80 confirmed pumps and chase the supplier about the other 20."

### JOIN
``````

## Reading the manuscript

Reading the manuscript, for human reviewers: read the bold header line of each item first. It tells you who speaks, which chat type it is and what is scored or gated. Then read the body, in this order: the words in quotes, for voice and plausibility; for questions, every option with its characteristic and value and the feedback beneath it, to check the scoring agrees with the feedback; for browser items, the fenced document as it will appear; for ai-chat, the prompt for the participant, then the knowledge-base fence (what the character volunteers, reveals if asked, resists and never reveals) and the limit. Where a \[gate: ...\] tag appears, scroll up to find its \[grants badge: ...\]. Together this lets you judge an item in under a minute without opening any other file.

## Source basis and conflict resolution

Inspected 2026-11-17 in livecaseplus-server:
- src/lib/agents/case-authoring/skills/phase-3-packaging/00-script.md
- src/lib/agents/case-authoring/skills/references/chat-types.md
- src/lib/agents/case-authoring/skills/references/manuscript-to-json.md
- src/lib/agents/case-authoring/skills/mcp-guidance/chat-types.md
Connected get_authoring_guidance(topic="chat-types") was also inspected.

This portable reference distills those files; collaborators do not need the server checkout. Prefer the selected method for instructional structure, current runtime schemas for payload support, and the approved case file for content. Raise conflicts rather than silently changing approved work.

Some pipeline references disagree on character targets, voice acting tags, meeting examples and score bands. Do not propagate those as universal rules. Preserve complete thoughts rather than splitting solely to meet 140/240-character targets. The local pipeline documents meeting limits and minimum inner turns, while the direct MCP guide gives qualitative selection advice: verify the actual execution path before applying pipeline limits. Name-based pipeline fields are not direct MCP payload fields. Recheck version-specific details at build time.

## Quality check

- Every image item has an alt: line and a prompt: line in the recorded visual style, and a sender when a character shares it; the visual layer (about one to three images per episode) matches the beat plan or the case file records a one-line reason.
- Every item header has an ID, a chat type and, where required, a named cast character as sender (message, browser, every question type, ai-chat, voice-memo, image sent by a character); none is asked by the learner, a narrator, the system or a LiveCase bot. Every beat has a purposeful type and ordered placement.
- Every scored option shows its characteristic short name and value on its own line, and every rubric names the characteristic; there are at most two characteristics.
- Every gate has a matching \[grants badge: ...\] on an earlier item of the route that leads to it, and every BRANCH header names its gate and the granting item. No goto or score-based branching is used.
- Every browser item has a title, a one-sentence summary and a markdown or html fence with structured content (headings, bold labels, bullet lists, tables for numbers); no flat paragraph dumps.
- Read only visible items along each route: the experience remains coherent without private headings, notes or knowledge bases.
- Each evidence-dependent question and roleplay prerequisite maps to an earlier visible item; unresolved assets are explicit.
- No duplicated stems, stage directions in messages, empty-fragment stacks or repeated artifact introductions remain.
- Scoring, rubric, feedback, branching and teaching notes agree; static feedback does not assume learner behavior.
- Every ai-chat has a knowledge-base fence with all six sections (disclosure conditions enforced on each fact) and a limit, stated in both the header tag and LIMITS; private instructions stay separate from the learner prompt.
- The case file contains the reviewed manuscript revision, findings and actual approval. A manuscript review does not certify conversion or runtime behavior.
