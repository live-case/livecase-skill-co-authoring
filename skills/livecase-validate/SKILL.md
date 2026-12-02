---
name: livecase-validate
description: Review a LiveCase manuscript or saved case against its learning objectives, answerability, interactions and teaching notes. Produces evidence-based findings without mutating the case.
---

# Validation

Goal: Establish whether the reviewed case is ready for the next step through evidence-backed findings, verified repairs and explicit limits. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Declare the review scope and artifact revision: excerpt, full manuscript or saved case. Gather objectives, audience, framework, all relevant branches, teaching notes and required assets.

3. For a manuscript, review the actual ordered text. For a saved case, list and select the intended case, call check_case_quality and retrieve every page and relevant full payload. Its rubric is not an automated verdict. Record missing branches or media.

4. Map each learning objective to actions, feedback and reflection. Build a preparation table for every question and roleplay, citing earlier learner-visible evidence on the reachable route. Test whether evidence distinguishes credible choices.

5. Evaluate six dimensions: objective implementation; answerability/preparation; meaningful interactions; opening hook/payoff; emotional arc; difficulty/calibration. Include agency, feedback, voice, pacing, coherence, accessibility and fairness where relevant.

6. Cross-check teaching notes, scoring definitions, names, quantities, timelines and asset placement. Distinguish confirmed defects from design hypotheses, and distinguish planned, linked, accessible and actually inspected assets.

7. Report findings with severity, beat/chat IDs, short evidence, learner impact, smallest useful repair and how to verify it. Use blocker, major or minor. Report strengths with evidence as well. A question or browser item without a character sender is a blocker. More than two characteristics, objective-coded characteristic names, and a multi-idea browser document in flat paragraphs are majors.

8. Conclude Needs revision if blockers or major weaknesses remain; Needs verification for material unchecked dependencies; Ready for pilot only when no material problem is found in the reviewed scope. This is not proof of learner effectiveness, live AI behavior or runtime correctness.

9. Save the report for discussion. Review alone does not authorize changes. When repairs are authorized, send them to the responsible stage and recheck the affected sequence and dependencies. After two unsuccessful repair attempts, report the unresolved cause rather than loop indefinitely.

## Stage design requirements

Record separate results for: document consistency; visible-only walkthrough of every role/route; saved-platform fidelity after build; and runtime behavior or learner pilot. Pre-build review cannot pass checks that require an implementation.
For each finding save the artifact revision, exact item/evidence IDs, learner or educator impact, severity, owner, repair and retest result in the case file. Check missing evidence, type/interaction fit, repeated stems, hidden-content leaks, unsupported AI-response assumptions and inconsistencies between prompt, rubric, feedback and teaching notes.

Add five explicit checkpoints to the manuscript review and the saved-platform fidelity review. (i) Sender: list every question item and browser document whose sender is missing or is not a cast character (the learner, a narrator, "the system" or a LiveCase bot); any hit is a blocker, and on a saved case read from_id on every question and browser chat. (ii) Characteristics: count them (more than two is a major), check each name is one or two plain words with no objective codes, LO notes or sentences (a violation is a major), and check that an item-to-objective map exists. (iii) Browser documents: every browser item has a title, a one-sentence summary and structured Markdown (a heading, list or table, with decision-critical numbers in tables); a multi-idea document in flat paragraphs is a major. (iv) Voices: every character who sends a voice memo has a voice assigned and every voice memo has generated audio; a silent memo is a major. On a saved case read get_series_characters for aiVoice and get_series_chats for each voice memo's audioPath; a speaking character without aiVoice is a major, a voice memo without audio is a major, and a build report that records a manual web-app assignment without the owner's acceptance is a major. (v) Images: on a saved case, a case without a cover image is a major, a character without an avatar is a major, and an approved character image in the case folder that was not the one attached is a major.

## Quality scorecard

Purpose: a fixed 24-criterion score of the case, so the owner reads one table per revision instead of the manuscript. It is produced at every validation and re-scored on every rerun.

Scale 1 to 5 per criterion, maximum 120 across 24 criteria. The owner stage is the stage that fixes a finding on that criterion; this skill scores all 24.

| # | Criterion | Reference anchor (internal) | Owner stage |
| :-: | --- | :-: | :-: |
| 1 | Role and constraint: a clear role, a meaningful limit on the learner's power, and something consequential to accomplish. | 5 | 03 |
| 2 | Evidence before checks: every question can be answered from items the learner has already seen, so no check depends on hidden or optional evidence. | 4 | 05 |
| 3 | Distinct people: each character has their own reasons and voice, and no two are interchangeable. | 4 | 04, 06 |
| 4 | Respond to the person: what a character says changes with the learner's own messages, and agreement cannot be won with one fixed script. | 4 | 06 |
| 5 | Earned support: strong, moderate and weak endings are all reachable within the available exchanges and differ from each other. | 4 | 05 |
| 6 | Preparation and expectations: preparation and practice are separate from graded work, and the learner is told what will be assessed. | 5 | 05 |
| 7 | Later development: a new event complicates the earlier move and tests transfer under pressure. | 5 | 03 |
| 8 | Revise after evidence: the learner can revise a decision once new evidence arrives. | 4 | 03 |
| 9 | Feedback on behaviour: feedback rates the behaviour the learner showed, not whether a character agreed. | 3 | 06 |
| 10 | Consequences and continuity: earlier choices and records carry consequences into later chats and endings. | 3 | 03, 05 |
| 11 | Variation and pacing: item types, media and pacing vary, with no long runs of the same format. | 4 | 06 |
| 12 | Exhibits and imagery: exhibits and images are readable and purposeful, with decision-critical numbers in tables. | 4 | 06 |
| 13 | Assessment discriminates: scoring separates strong from weak responses and cannot be won by guessing or by picking the longest option. | 3 | 05 |
| 14 | Opening hook: the learner meets the dilemma before long briefing material. | 3 | 03, 06 |
| 15 | Educator usability: an educator can run the case from the teaching notes, with objectives, timing, keys and misconceptions. | 4 | 07 |
| 16 | Natural dialogue: lines read as speech, with few AI tells and no exposition in dialogue. | none yet | 06 |
| 17 | Distinct voices, blind test: unlabelled lines are attributed to the right character from the cards alone. | none yet | 04, 06 |
| 18 | Signature texture and fillers: each main character has 2 to 3 distinct habits, used sparsely and never shared. | none yet | 04, 06 |
| 19 | Rebuttal and turn-taking: disagreeing replies engage the previous line and speakers alternate. | none yet | 06 |
| 20 | Reaction to the learner: the next character line reacts to each learner choice or typed answer. | none yet | 05 |
| 21 | Message length hygiene: chat bubbles stay short, with documents as separate items. | none yet | 06 |
| 22 | Emotional arc per character: each main character's temperature shifts at least once, for a cause. | none yet | 06 |
| 23 | Learner agency density: a learner decision or typed input at least every four items. | none yet | 05 |
| 24 | Length variance and cadence: bubbles vary in length like real talk, with one-liners, a few long ones and no run of same-length bubbles. | none yet | 06 (co 05) |
| | Total (scale 1 to 5 each, 24 criteria, max 120) | 59 of 75 (criteria 1 to 15 only) |   |

Group A, Experience, is criteria 1 to 15 above. Group B, Dialogue and interaction, is criteria 16 to 24. Each Group B criterion has a measurable procedure and 1, 3 and 5 anchors (2 and 4 sit between them). Ownership: 06 Manuscript owns 16, 17, 18, 19, 21, 22 and 24; 05 Detailed beats owns 20 and 23 and co-owns 24, because it plans where the short beats land; 04 World building co-owns 17 and 18, because the cards must define the habits.

**16 Natural dialogue.** Lines read as speech: contractions where the character would use them, fragments, interruptions, and no exposition in dialogue ("As you know", "Let me explain", recapping facts both speakers know). Procedure: the dialogue lint counts AI tells per 100 message lines (banned openers and phrases, exclamation marks, lines ending in a question, stacked adjectives, "not X but Y" constructions); the reviewer reads 10 random lines aloud. Anchors: 5 = under 3 tells per 100 lines and all 10 read as speech; 3 = 3 to 8 tells; 1 = over 8 or exposition in dialogue.

**17 Distinct voices, blind test.** Procedure: strip the speaker names from 20 sampled message lines (at least 4 per main character); a fresh-context model attributes each line to a character using only the character cards; score the hit rate. Anchors: 5 = 80 percent or more correct; 3 = 60 to 79 percent; 1 = at or below chance plus 10 points.

**18 Signature texture and fillers.** Each main character has 2 to 3 signature habits in the card (a filler word, an idiom, a sentence shape, a punctuation habit) and uses them in the manuscript. Fillers are sparse (present in at most 30 percent of that character's lines) and never shared across characters. Procedure: the lint counts filler and signature-phrase frequency per character. Anchors: 5 = every main character has distinct, used, sparse habits; 3 = habits exist but are rare or shared; 1 = none, or everyone uses the same ones.

**19 Rebuttal and turn-taking.** When characters disagree, each reply engages the previous line: it names or quotes it, pushes back on a specific point, or concedes something specific. No two consecutive messages come from the same character. Procedure: the lint reports consecutive-speaker violations; the reviewer checks every disagreement exchange. Anchors: 5 = every disagreement exchange engages and zero consecutive-speaker violations; 3 = about half engage or one to three violations; 1 = position restating or four or more violations.

**20 Reaction to the learner.** After each learner choice or typed answer, the next character line reacts to it, through a badge-gated variant, a reported-outcome reference or the AI chat's opening. Procedure: count the learner inputs followed by a reaction within two items. Anchors: 5 = 80 percent or more; 3 = 50 to 79 percent; 1 = under 50 percent.

**21 Message length hygiene.** Chat bubbles: median at most 40 words, maximum 90; documents are separate items. Procedure: the lint reports the distribution per type. Anchors: 5 = both limits met; 3 = median met, up to three bubbles over 90; 1 = median over 55 or many walls of text.

**22 Emotional arc per character.** Each main character's temperature changes at least once across the episode in response to the learner or to events, and the arc in the card is visible in the lines. Procedure: the reviewer tags each main character's lines by scene as warmer, cooler or same; at least one shift per main character. Anchors: 5 = every main character shifts for a cause; 3 = some do; 1 = flat.

**23 Learner agency density.** A learner decision or typed input at least every 4 items and at least 2 per 10 minutes of estimated play, with no stretch of more than 4 consecutive non-interactive items. Procedure: the lint works from the item sequence. Anchors: 5 = both met; 3 = one met; 1 = neither.

**24 Length variance and cadence.** Owner stage 06 (co-owned by 05 for where short beats land). Bubbles vary in length like real talk: some one-liners, a few long ones, no stretch of same-length bubbles. Procedure: the dialogue lint's cadence block reports the word-length histogram (under 10, 10 to 25, 26 to 45, 46 to 70, over 70), the estimated lines per bubble, the coefficient of variation overall and per character, the sameness share (bubbles within 25 percent of the median), the longest run of same-length bubbles, and a per-scene rhythm string. Anchors: 5 = CV at or above 0.6, at least 15 percent of bubbles under 10 words, at least 10 percent over 45 words, no run of four or more same-length bubbles; 3 = CV 0.45 to 0.59, or one of those conditions missed; 1 = CV under 0.45, or sameness share over 60 percent, or any run of six or more.

**Reference anchors:** the 15 values in the Reference anchor column of the table are the FormFab v63 scores (a total of 59 on criteria 1 to 15). They are internal calibration for reviewers, showing what a 5 and a 3 look like, and they stay in this skill only. Criteria 16 to 24 have no reference scores yet. The case file's scorecard shows only this case's own revisions as columns (Rev 1, Rev 2, ...), never another case's name, and no share of benchmark.

Procedure: a fresh-context reviewer who did not write the case scores all 24 criteria, with one line of evidence per criterion citing item ids. The dialogue lint output is attached as evidence for 16, 18, 19, 21, 23 and 24, and the blind attribution test transcript is attached for 17. The reviewer computes the total out of 120; lists the three largest gaps and the single highest-leverage change; names five item ids an owner should read as a learner in twenty minutes; and records the delta against the previous revision's column. Save the scorecard in the case file's Quality scorecard section (with the full scorecard also kept as a file under `reviews/` in the case folder), after the Manuscript, as a running table with one column per revision of this case (Rev 1, Rev 2, ...), and never overwrite earlier columns. Hand each criterion scoring 2 or less to its owner stage as a finding, routed by the owner stage column: 16, 19, 21, 22 and 24 to 06 Manuscript (24 co-owned by 05 for where short beats land); 20 and 23 to 05 Detailed beats; 17 and 18 to 06 for the lines and to 04 World building for the card habits.

Gate rule: any owned criterion scoring 2 or less is a major finding, and the verdict cannot be Ready for pilot while one remains unless the user explicitly accepts it in the case file.

### Dialogue lint

The validation stage runs the deterministic dialogue lint script over the layout v2 manuscript export. The script lives at scripts/dialogue_lint.py in this skill folder (see scripts/README.md for its metric definitions). Run it from this skill folder with `python3 -I scripts/dialogue_lint.py --input manuscript.txt --out-json lint.json --out-md lint.md --minutes N`; add `--tells`, `--signatures` or `--variant-suffixes` as described in scripts/README.md. Input: the plain-text export of the Manuscript section. Output: a JSON file and a Markdown summary with messages per character, words per message (median and max by type), consecutive-speaker violations, AI-tell counts per 100 lines with the matched phrases, filler and signature-phrase counts per character, learner-input gaps and reaction-to-learner coverage, plus a cadence block: the word-length histogram (under 10, 10 to 25, 26 to 45, 46 to 70, over 70), the estimated lines per bubble, the coefficient of variation overall and per character, the sameness share (bubbles within 25 percent of the median), the longest run of same-length bubbles, and a per-scene rhythm string.

The numbers go into the scorecard evidence column: 16 from the AI-tell count, 18 from the filler and signature counts, 19 from the consecutive-speaker violations, 21 from the length distribution by type, 24 from the cadence block, 23 from the learner-input gaps and 20 from the reaction coverage. The lint is evidence, not the verdict: the reviewer still reads the flagged lines and scores the criterion. If the script is missing or fails, say so in the evidence column; never score 16, 18, 19, 21, 23 or 24 from impression alone.

### Confidence procedure

A case is shared outside the team only when these independent checks all agree. Record each one in the case file's Quality scorecard section; lint output, blind-test results and validation reports are saved as files under `reviews/` in the case folder and summarised or linked there.

1.  Two fresh reviewers score all 24 criteria independently. A disagreement of 2 or more points on any criterion is resolved by a third read with the evidence.
2.  The blind attribution test (criterion 17) is run and its transcript attached.
3.  The dialogue lint is run and its numbers attached (criteria 16, 18, 19, 21, 23 and 24).
4.  Three simulated learners (dismissive, thoughtful and gaming) run every roleplay and the branch, and their paths and outcomes are recorded.
5.  An educator dry-run from the teaching notes only: the educator plans the session without seeing the manuscript and lists what the notes left out.
6.  A learner-side cold read of the first five items by a reviewer who has not seen the brief, who is asked to state the learner's role, the stakes and the first decision.
7.  A pilot with at least three real learners and a five-question form before any external share. The form's results are recorded in the case file.

Until check 7 exists, the scorecard is an internal estimate. It can show that a draft got worse or better, not that learners will find it good. Say so wherever the score is reported.

## Player transcript fidelity and pacing gate

Before scoring, read the manuscript's player transcript as one learner on each materially different path. Exclude hidden records and unselected branches. Count required inputs, visible items and the longest consecutive run of input items by scene. Feedback attached to an input stays inside that item. Report roleplay exchanges separately. Mark repeated message/question cycles even when the longest input run is one. Cite the exact stretch, the dramatic change between decisions, and whether each request merits interrupting the scene. A missing transcript, ambiguous item boundaries or repetitive questioning without a narrative purpose requires revision regardless of aggregate score.

For a saved case, compare each visible platform item and its feedback placement to the approved route in order. Report missing, merged, split or additional items and changed sender, wording, visibility or control. Withhold fidelity approval until material differences are corrected or the revised transcript is approved. Record separately whether the comparison used saved records or an actual player walkthrough.

## Inputs

Artifact to review, intended objectives/audience, source and asset evidence, and teaching notes where applicable.

## Output

Save this stage's deliverable in Validation and revisions in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the verdict, the counts by severity, the scorecard total out of 120 and against the previous revision, the top three repairs. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

Scoped review, objective-to-interaction map, question preparation table, prioritized findings and readiness judgment.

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

Worked finding from the research: FormFab, Tasks, p. 15; Game Scores, p. 24; and Appendix B, p. 36. The task and scoring tables label stakeholder sequencing and the strategic decision as unscored, while other passages describe highest scores or partial credit for those choices.
Why useful: a document can be a strong teaching example and still contain an unresolved implementation claim. This is a concrete cross-section consistency check, not evidence of a runtime defect.
Example review entry, newly written: finding QC-01; scope: published teaching-note wording; evidence: pp. 15, 24, 36; issue: numeric scoring versus explanatory ranking is ambiguous; impact: educators may misinterpret performance; proposed repair: compare the exact deployed tasks with the approved manuscript, then align all descriptions; status: unresolved, platform not inspected. Treat as major if it affects the new case's assessment claims.
Save comparable findings with severity, evidence, owner, repair and retest status in the Review log of the case file. Proof check: do not mark a finding resolved until the relevant artifact has been reread; distinguish document review, runtime checks and learning-effectiveness evidence.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file.

- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- Every conclusion cites actual content, and whole-case verdicts cover every page and branch.
- Unverified assets or missing learner evidence are visible; hidden author context is not counted as preparation.
- All blocker and major findings have a repair and verification path.
- Every question and browser item has a character sender, characteristics are at most two with short names and an item-to-objective map, and browser documents are structured Markdown.
- Manuscript quality, saved-content fidelity, runtime testing and learning effectiveness remain separate claims.
- Scorecard produced by a fresh reviewer, all 24 scored with evidence, the dialogue lint output attached for 16, 18, 19, 21, 23 and 24 and the blind attribution transcript for 17, delta against the previous revision recorded, findings routed to owner stages.
- No platform writes occur during this review.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
