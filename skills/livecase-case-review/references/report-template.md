# Report template

The report is written to the author. Be direct and specific. No flattery, no vague advice such as "consider improving pacing": name the item, quote it and give the change. Every claim carries a chat order and `_id` (or manuscript item id) and a short verbatim quote. Use Markdown with a heading per part, tables for registers and paragraphs of at most four lines. Keep the case's own content out of the report beyond the short quotes the evidence needs.

Save as `review-<YYYY-MM-DD>.md`. A re-review adds a "Change against previous review" section and keeps the earlier review.

## Layout (in this order)

```markdown
# Case review: <case title>

**Reviewed:** <date> · **Input:** <JSON export / saved case via MCP / manuscript>, <file or case id, revision if known>
**Scope:** <whole case or excerpt, number of chats, branches read, media opened or not>

## TLDR

- **Grade: <A/B/C/D> (<Ready for pilot / Close / Needs revision / Needs redesign>).** Rule that fired: <one sentence>.
- **Findings:** <n> blocker, <n> major, <n> minor (<n> confirmed defects, <n> design suggestions).
- **Three changes with the most effect:** 1. ... 2. ... 3. ...
- This is a desk review. It does not show learner effectiveness or live AI behaviour.

## Scorecard

| Area | Rating | Evidence (chat order, `_id`, quote) |
| --- | --- | --- |

Rows: Q1 to Q6 and V (0/1/2); learning objectives and mapping; preparation and answerability; AI roleplay prompts; assessment and feedback; teaching notes and metadata; pacing and agency (Strong / Adequate / Weak / Not checkable); hygiene (Pass / Fail with item ids).

### Open-loop ledger

| Loop | Size (scene, episode, case) | Planted (order, quote) | Paid off (order, quote) | Payoff | Cliffhanger | Status |
| --- | --- | --- | --- | --- | --- | --- |

### Decision question

<One sentence ending in a question mark, its clock and the two defensible answers; or why it cannot be stated.>

## What is strong

<Three to six items: what, where (order, `_id`), short quote, why to keep it.>

## What to change

### Do first

1. **<Title>** (<finding ids>). Location: ... Why: ... Change: <concrete; replacement wording when the fix is wording>.

### Do next

### Polish

## Findings register

| Id | Severity | Type (confirmed defect / design suggestion) | Location | Evidence (verbatim) | Impact | Smallest useful repair | How to verify |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Craft signals (reported, not graded)

## What was not checked

Media not opened (item ids); AI roleplays not run live; missing branches, pages or fields; checks that need people (second reviewer, reference comparison, simulated learners, educator dry run, pilot).

## Read these five items as a learner (about twenty minutes)

1. Order <n>, `_id` <id>: <why this item shows whether the case works>

## Facts used

<Where the export script output is saved; which candidates were confirmed or dismissed.>

## Change against previous review (<previous date>)

| Area | Previous | Now | What changed |
| --- | --- | --- | --- |

Then: grade previous to now; fixed (re-read in the current case); still open; new (including any caused by the changes).
```

## Writing rules

- Every finding has location, quote, impact and repair. If the repair is wording, write the replacement text.
- A finding the author can only act on by guessing is not finished.
- Praise without a quote and a location is dropped.
- Counts from the script are facts. Ratings and the grade are judgments and are labelled as such.
- No em dashes. If the evidence supports 1, write 1.
