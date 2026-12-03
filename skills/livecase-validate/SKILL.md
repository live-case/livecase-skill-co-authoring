---
name: livecase-validate
description: Review a LiveCase manuscript or saved case against its learning objectives, answerability, interactions and teaching notes. Produces evidence-based findings without mutating the case.
---

# Validation

Goal: Establish whether the reviewed case is ready for the next step through evidence-backed findings, verified repairs and explicit limits. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Two runs in the co-authoring workflow

In the co-authoring workflow this skill runs twice. Standalone use is unchanged: run it once on whatever artifact you are given.

- **Manuscript validation (stage 7), the full review.** Run it right after the manuscript is written, before any teaching notes exist. It does everything below for the manuscript: all routes and essential assets, findings, objective-to-interaction map, answerability table, repair record, and the scorecard v3 with its delta. Teaching-note checks (teaching-note cross-check, debrief and scoring-description consistency, educator dry-run) are marked not applicable at this pass, with the reason that the notes do not exist yet; their absence never blocks this run. Repairs are made in the manuscript and the affected checks re-run. Needs revision or material Needs verification blocks the teaching notes.
- **Final validation (stage 9), the shorter pass.** Run it after the teaching notes. Cross-check the notes against the manuscript (objectives, facts, choices, scores, roles, timing, resources) and say whether the manuscript changed since the stage 7 approval. If it did not, reuse the stage 7 scorecard and record that; if it did, re-run the affected checks and scorecard rows and add a new scorecard column with its delta. Confirm every stage 7 finding is closed or explicitly accepted by the author, run the confidence procedure before any external share, and give the build-readiness verdict. Needs revision or material Needs verification blocks the build.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Declare the review scope and artifact revision: excerpt, full manuscript or saved case. Gather objectives, audience, framework, all relevant branches, required assets and, where they exist, teaching notes. Teaching notes are not a prerequisite: when none exist yet (the stage 7 manuscript validation), mark the teaching-note checks not applicable with that reason and continue.

3. For a manuscript, review the actual ordered text. For a saved case, list and select the intended case, call check_case_quality and retrieve every page and relevant full payload. Its rubric is not an automated verdict. Record missing branches or media.

4. Map each learning objective to actions, feedback and reflection. Build a preparation table for every question and roleplay, citing earlier learner-visible evidence on the reachable route. Test whether evidence distinguishes credible choices.

5. Rate the six qualities (Q1 hook and open loops, Q2 one decision with a clock, Q3 something changes every episode, Q4 the framework is a tool, Q5 characters who want something from you, Q6 something real to carry into class) and the visual layer check (V) with quoted evidence, check hygiene, and report the craft signals, as described in the quality scorecard below. Also check objective implementation, answerability/preparation and difficulty/calibration as described in references/quality-review.md. Include agency, feedback, voice, pacing, coherence, accessibility and fairness where relevant.

6. Cross-check teaching notes (when they exist), scoring definitions, names, quantities, timelines and asset placement. Distinguish confirmed defects from design hypotheses, and distinguish planned, linked, accessible and actually inspected assets.

7. Report findings with severity, beat/chat IDs, short evidence, learner impact, smallest useful repair and how to verify it. Use blocker, major or minor. Report strengths with evidence as well. A question or browser item without a character sender is a blocker. More than two characteristics, objective-coded characteristic names, and a multi-idea browser document in flat paragraphs are majors.

8. Conclude Needs revision if blockers or major weaknesses remain, or if any of Q1 to Q4 is below 2, V is 0 or hygiene fails; Needs verification for material unchecked dependencies; Ready for pilot only when Q1 to Q4 are all 2, V is at least 1, hygiene passes and no material problem is found in the reviewed scope. This is not proof of learner effectiveness, live AI behavior or runtime correctness.

9. Save the report for discussion. Review alone does not authorize changes. When repairs are authorized, send them to the responsible stage and recheck the affected sequence and dependencies. After two unsuccessful repair attempts, report the unresolved cause rather than loop indefinitely.

## Stage design requirements

Record separate results for: document consistency; visible-only walkthrough of every role/route; saved-platform fidelity after build; and runtime behavior or learner pilot. Pre-build review cannot pass checks that require an implementation.
For each finding save the artifact revision, exact item/evidence IDs, learner or educator impact, severity, owner, repair and retest result in the case file. Check missing evidence, type/interaction fit, repeated stems, hidden-content leaks, unsupported AI-response assumptions and inconsistencies between prompt, rubric, feedback and teaching notes.

Add five explicit checkpoints to the manuscript review and the saved-platform fidelity review. (i) Sender: list every question item and browser document whose sender is missing or is not a cast character (the learner, a narrator, "the system" or a LiveCase bot); any hit is a blocker, and on a saved case read from_id on every question and browser chat. (ii) Characteristics: count them (more than two is a major), check each name is one or two plain words with no objective codes, LO notes or sentences (a violation is a major), and check that an item-to-objective map exists. (iii) Browser documents: every browser item has a title, a one-sentence summary and structured Markdown (a heading, list or table, with decision-critical numbers in tables); a multi-idea document in flat paragraphs is a major. (iv) Voices: every character who sends a voice memo has a voice assigned and every voice memo has generated audio; a silent memo is a major. On a saved case read get_series_characters for aiVoice and get_series_chats for each voice memo's audioPath; a speaking character without aiVoice is a major, a voice memo without audio is a major, and a build report that records a manual web-app assignment without the owner's acceptance is a major. (v) Images: on a saved case, a case without a cover image is a major, a character without an avatar is a major, and an approved character image in the case folder that was not the one attached is a major.

## Quality scorecard (v3: the six qualities)

Purpose: tell the owner, with quoted evidence, whether the case has what makes learners stay and professors teach it, and what to fix first. This is a creative work, so every check is a question answered with evidence, never a quota or a point total. It is produced at every validation and re-run on every revision.

Each quality, and the visual layer check V, is rated 0 (missing), 1 (partial) or 2 (strong). Every rating needs **required evidence**: item ids plus a short verbatim quote for each claim. A rating without a quote is not accepted; say "no evidence found" and rate 0 or 1. There is no total score.

| Quality | Guiding question | What counts as 2 |
| --- | --- | --- |
| Q1 Hook and open loops | Does the case open in the middle of the action and keep the learner curious? | 2: the first character speaks within the first 3 items and the dilemma is felt within about 5 items; onboarding comes after the hook. Each episode plants a curiosity question and ends on an unresolved one, and every loop opened is paid off later (open-loop ledger below). Beats inside episodes are linked by but or therefore, with no run of two or more "and then" beats, and every episode after the first opens by picking up the previous cliffhanger. 1: hook positions met and episode-level loops present and paid off, but episodes have flat "and then" runs, vague loops, or a later episode opens with recap. 0: orientation before the hook, or no loops planted, or loops left dangling without a stated reason. |
| Q2 One decision with a clock | Can the central decision be stated as one question by the end of episode 1, and is there pressure? | One contested professional decision, statable as one question, with a deadline or other pressure, where two sensible experts would answer differently. |
| Q3 Something changes every episode | What new information, twist or rising stake forces a re-think in each episode? | Every episode changes the situation or the stakes. An episode that changes nothing is a lecture. |
| Q4 The framework is a tool, not a lecture | Does the learner use each key concept to act or decide? | Every key concept appears as something the learner applies to a choice, not as an explanation delivered to them. |
| Q5 Characters who want something from you | What does each character want from the learner, and which plausible mistake do they pull toward? | Each main character has an agenda and pulls the learner toward a plausible mistake. Agenda matters more than voice polish. |
| Q6 Something real to carry into class | What does the professor get to run live from each episode? | Each episode leaves a position, number, role play, negotiation or debate to run in class. |
| V Visual layer | Does the case show things, not only tell them? | About 1 to 3 images per episode, an establishing image after the first character lines, evidence shown rather than told, one consistent visual style, alt text on every image. 1: some images but gaps (an episode without any, no establishing image, evidence only told, mixed styles). 0: no images beyond the cover and avatars. Quote the image items (id, type, alt or caption) per episode; the lint report lists image, gif and video counts per episode. Missing alt text is also a hygiene finding. A deviation from the per-episode rule of thumb is allowed with a reason recorded in the case file, but a case with zero images is a 0 and blocks. |

**Open-loop ledger (Q1).** Rebuild the ledger independently, with columns Loop | Size (scene, episode or case) | Planted in | Paid off in | Payoff | Cliffhanger (yes or no), using item ids and a quote for each plant and payoff. List every question, secret, threat or promise the case opens. A plant without a payoff is a dangling loop; a payoff with no plant is a surprise, which is fine. Judge each payoff: it must be worth the wait (evidence, a decision or a consequence that changes how the learner sees the main decision or makes an earlier choice matter); a payoff that only confirms the obvious, or answers a different question from the one planted, is a weak payoff and a finding. Read the written items of each episode in order, classify each consecutive pair with the swap test (if two neighbouring items could change places without the learner noticing or losing anything, the link is "and then", whatever it is labelled) and flag any run of two or more "and then" links. Q1 cannot be 2 while a loop is dangling without a stated reason.

**Hygiene (pass or fail, mostly scriptable).** Credibility and continuity: every image has alt text (missing alt text is a hygiene finding); no contradictions between items, no author notes, @mentions or [bracket notes] in learner-visible text, consistent character names, and business detail that holds up. The lint's hygiene block lists candidates; the reviewer confirms each against the text and records pass or fail with the item ids. Case title: a title missing the teaching topic (not in the format `<Story name> | <Teaching topic>`, for example "Before the 9:00 Call" alone, or a subtitle sentence) is a hygiene finding, not a blocker, unless the case file records a reason for deviating; for a saved case check get_series_overview. Episode title prefix: a section or episode title that starts with a number or episode prefix (EP1, Episode 1, E1, Part 1, 1.) is a hygiene hit, because the platform already numbers episodes and learners would see "E1: EP1: Two Stories"; for a saved case check get_series_sections. Timeline: the reviewer builds a timeline from learner-visible text only (ignoring World and instructor notes), lists every time claim with its item id, and flags contradictions, impossible sequences, clock times going backwards, and claims that only make sense with information the learner never sees. Hygiene fails on any such hit. Unsupported question type: a question type outside the supported list, such as question-allocated-balance, is a blocker (the lint lists it as "unsupported question type"). Scale mismatch: an option value that does not fit its characteristic's scale (for example 3 on an average out of 100, or any value above the maximum) is a blocker; for a saved case compare answers' characteristic values with the characteristic's averageOutOf. Deprecated scoring flag: a question option carrying the correct-answer / should-score flag (`(correct)` in the manuscript, `isCorrect: true`, `shouldScore`, `correct` in saved data) is a blocker in any question type, because scoring is by characteristic values only; the lint's hygiene block lists such items as "deprecated correct flag" with item ids, and for a saved case the reviewer also checks each question's answers in the platform data. The lint's timeline block lists the learner-visible time expressions to start from.

**Craft signals (reported, never gating).** Report these with evidence and recommendations, but they do not change the verdict: consequence of choices and branching, reaction to learner input, distinct voices, pacing and length variety, AI-tell phrasing, engineered hooks (teasers, repeated dramatic fragments), and feature mix (meeting or voice memo used for context delivery at least once; about one AI roleplay per episode; deviations explained in the case file; the lint report lists voice-memo, meeting and ai-chat counts per episode). The optional blind attribution test (strip speaker names from sampled lines and ask a fresh reader to attribute them from the character notes) can be run as one more craft signal for distinct voices; it is not a gate, and its result must not decide Q5. Characteristic scale: a characteristic that is not an average out of 100 without a one-line reason recorded in the case file is a finding (not a blocker).

**Verdict.** Ready when Q1, Q2, Q3 and Q4 are all 2, V is 1 or 2 and hygiene passes. Otherwise name what blocks, one line per blocking quality: the rating, the quote that shows the gap and the smallest repair. A V of 0 blocks; a V of 1 is a reported finding with a recommendation. Q5, Q6 and the craft signals are reported with recommendations, whatever their rating. Ready here is the quality verdict; the overall stage verdict (below) also needs the stage design requirements met.

**Comparison step.** Instead of an absolute score, the reviewer compares the case side by side with a reference case the author nominates, one the author considers at least as strong. Both cases are read in full by the reviewer, in the same form (manuscript or export). For each quality, answer pairwise: is the case at least as strong as the reference on this quality, yes or no, with a quote from each case that supports the answer. Run the lint on both and compare the hook blocks and hygiene hits as data, not as a target. A "no" on Q1 to Q4 is a finding. Do not copy reference-case content into this skill, the case file or the report beyond the short quotes the comparison needs. If the author nominates no reference case, say the comparison was skipped and why.

**Reviewer independence.** Two fresh reviewers who did not write the case rate the qualities independently, each with their own quotes, before seeing each other's ratings. Report the ratings side by side and report every disagreement (a different rating on any quality) with both quotes. A disagreement is resolved by a third read of the quoted items, and if it cannot be resolved the lower rating stands for the verdict. Agreement between two reviewers is still a hypothesis about learners, not proof.

**Where it is saved.** Save the scorecard in the case file's Quality scorecard section, with the full version also kept as a file under `reviews/` in the case folder, as a running table with one column per revision of this case (Rev 1, Rev 2, ...). Never overwrite earlier columns, never name another case in it, and record the change against the previous revision. Name the three highest-leverage changes and five item ids an owner should read as a learner in twenty minutes. Hand each quality rated 0 or 1 to the stage that owns the fix: Q1 to 03 Basic outline (the loop plan), 05 Detailed beats (opening beats) and 06 Manuscript; Q2 to 03 Basic outline and 02 Learning objectives; Q3 to 03 Basic outline and 05 Detailed beats; Q4 to 02 Framework and 05 Detailed beats; Q5 to 04 World building and 06 Manuscript; Q6 to 05 Detailed beats and 08 Teaching notes. Hygiene failures go to 06 Manuscript.

Gate rule: a rating below 2 on Q1 to Q4, a V of 0, or a hygiene failure, blocks Ready for pilot unless the user explicitly accepts it in the case file.

### Dialogue lint

The validation stage runs the deterministic lint script over the manuscript. The script lives at scripts/dialogue_lint.py in this skill folder (see scripts/README.md for metric definitions). Run it from this skill folder with `python3 -I scripts/dialogue_lint.py --input manuscript.md --out-json lint.json --out-md lint.md --minutes N`; add `--tells`, `--signatures`, `--variant-suffixes` or `--non-character-senders` as described in scripts/README.md. It reads both the authoring layout (`EP1-S1-02` ids) and the platform export (`EP2-08` ids, BRANCH/JOIN headings, comments and leftover question data ignored).

The lint is evidence, not the verdict. Where it feeds the scorecard:

- **Q1:** the hook block gives the index of the first character message and the first learner input, the number of items before each, and each episode's first and last item type. The reviewer reads those items and quotes them.
- **Hygiene:** the hygiene block lists author-note markers and near-duplicate names and deprecated correct flags (blockers) with item ids; the reviewer confirms or dismisses each. The timeline block lists every learner-visible time claim (clock times, durations, weekdays, relative days) with item ids and flags clock times that go backwards within an episode (flashbacks can be passed with `--flashback-ids`); the reviewer builds the timeline from it and confirms or dismisses each hit.
- **Craft signals:** AI-tell rate (exclamation marks are not counted by default, because house style often uses them), consecutive-speaker hits, fillers, reaction coverage, agency runs and the cadence block are reported data. They are never a pass or fail verdict and never set a rating on their own; a short bubble is not a fault and a long one is not a fault if it carries one complete thought.

If the script is missing or fails, say so in the report and rate from the text with quotes; never rate a quality from the lint alone.

### Confidence procedure

A case is shared outside the team only when these independent checks agree. Record each one in the case file's Quality scorecard section; lint output and review reports are saved as files under `reviews/` in the case folder and summarised or linked there.

1.  Two fresh reviewers rate Q1 to Q6, V and hygiene independently with quoted evidence; disagreements are reported and resolved as above.
2.  The comparison against the nominated reference case is done, with a quote from each case per quality.
3.  The dialogue lint is run and its hook and hygiene blocks attached.
4.  Three simulated learners (dismissive, thoughtful and gaming) run every roleplay and the branch, and their paths and outcomes are recorded.
5.  An educator dry-run from the teaching notes only: the educator plans the session without seeing the manuscript and lists what the notes left out (this tests Q6).
6.  A learner-side cold read of the first five items by a reviewer who has not seen the brief, who is asked to state the learner's role, the stakes and the first decision (this tests Q1 and Q2).
7.  A pilot with at least three real learners and a five-question form before any external share. The form's results are recorded in the case file.

Until check 7 exists, the scorecard is an internal estimate. It can show that a draft got better or worse, not that learners will find it good. Say so wherever it is reported.

## Player transcript fidelity and pacing gate

Before rating, read the manuscript's player transcript as one learner on each materially different path. Exclude hidden records and unselected branches. Count required inputs, visible items and the longest consecutive run of input items by scene. Feedback attached to an input stays inside that item. Report roleplay exchanges separately. Mark repeated message/question cycles even when the longest input run is one. Cite the exact stretch, the dramatic change between decisions, and whether each request merits interrupting the scene. A missing transcript, ambiguous item boundaries or repetitive questioning without a narrative purpose requires revision regardless of the ratings.

For a saved case, compare each visible platform item and its feedback placement to the approved route in order. Report missing, merged, split or additional items and changed sender, wording, visibility or control. Withhold fidelity approval until material differences are corrected or the revised transcript is approved. Record separately whether the comparison used saved records or an actual player walkthrough.

## Inputs

Artifact to review, intended objectives/audience, source and asset evidence, and teaching notes where applicable.

## Output

Save this stage's deliverable in Manuscript validation (stage 7) or Final validation (stage 9) in the case file, whichever run this is. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the verdict, the counts by severity, the ratings for Q1 to Q6, V and hygiene with the change against the previous revision, the top three repairs. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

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
- Scorecard v3 produced by a fresh reviewer: Q1 to Q6 and V each rated 0, 1 or 2 with item ids and verbatim quotes, the open-loop ledger, hygiene pass or fail, craft signals reported without gating, the comparison against the nominated reference case (or its skip stated), the lint hook and hygiene blocks attached, the change against the previous revision recorded, and findings routed to owner stages.
- No platform writes occur during this review.
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
