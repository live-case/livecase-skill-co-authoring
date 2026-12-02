# dialogue_lint

Deterministic dialogue lint for LiveCase layout v2 manuscripts. Python 3 standard library only, no network, no model calls.

## Usage

```
python3 -I dialogue_lint.py --input manuscript.txt --out-json lint.json --out-md lint.md \
    [--tells tells.json] [--signatures signatures.json] [--minutes 47] [--variant-suffixes YONAB]
python3 -I dialogue_lint_test.py      # unit tests
```

Exit code 0 on success. Exit code 2 with a message on stderr if the input cannot be parsed (the first header-like line that does not match is printed, or "No item headers parsed").

- `--tells`: JSON that overrides the defaults. Keys: `phrases` (list, matched case-insensitively at a word start), `patterns` (name to regex), `triple_adjectives` (bool), `multi_exclamation` (bool), `question_ending_share` (default 0.6), `question_ending_min_lines` (default 5).
- `--signatures`: JSON mapping character name to a list of signature phrases.
- `--minutes N`: running time, enables inputs per 10 minutes.
- `--variant-suffixes`: uppercase id suffix letters that mean "learner-specific variant" (default `YONAB`). Widen it (for example `YONABP`) if the manuscript uses other variant letters.

## Input

Item headers `**<ID> · <type> · <Sender>** [tags]`, with or without asterisks, or `<ID> · <type>` without a sender. IDs may carry suffixes (`02r`, `03N`, `00img`, `END-note`). Bodies run to the next header. Fenced blocks (including the ai-chat knowledge base) are never parsed. `### SCENE`, `### BRANCH`, `### JOIN` mark structure; `[est. n min]` in a scene header is recorded. Text used: `message` speech (quotes stripped); question text and `- (a)` options; ai-chat visible prompt after `Prompt for participant:`. Author-notes are ignored for sequence metrics.

## Metric definitions

1. Per character (messages only): count; words per message median, mean, max, CV (population standard deviation / mean); percent of lines with `?`, `!`, ellipsis (`...` or the ellipsis character). One message item is one line.
2. Overall messages: median, mean, max words, CV, counts and ids over 90 and over 55 words.
3. Consecutive same-speaker: two or more `message` items from the same sender with no other visible item between. Sibling `### BRANCH` sections are alternative paths (never consecutive with each other); a branch message followed by a JOIN message from the same sender is flagged. Ids differing only by an uppercase suffix (`02Y`/`02N`) are treated as alternatives.
4. AI tells: hits are (message, tell) pairs; rate is hits per 100 message lines. Matched phrases and ids are listed. Triple adjectives is a heuristic (three comma-separated words that look like adjectives by suffix or a small word list). Characters with at least 5 lines and more than 60 percent of lines ending in a question are flagged separately and not in the rate.
5. Fillers: per character count, lines containing any filler, share, which fillers; fillers used by two or more characters. Signatures (if given): lines per phrase, share, and use by other characters.
6. Learner agency: inputs are `question-*` and `ai-chat`. Longest run of consecutive non-input items, runs longer than 4 (start and end ids), inputs per 10 minutes. Sibling branches are alternatives, so branch lengths are not summed.
7. Reaction to learner (HEURISTIC): an input is covered if, within the next two items in document order, there is a badge-gated message or ai-chat, a question whose text has "you"/"your" plus a past-tense verb or "your answer", or an item whose id ends in a variant suffix. Coverage percent and uncovered ids are listed.
8. Scene table: items (without author-notes), inputs, messages, speakers (message, voice-memo, ai-chat senders), per scene including its branches.

9. Cadence (messages only; JSON key `cadence`, Markdown section 9):
   - Length histogram in words with shares: under 10, 10 to 25, 26 to 45, 46 to 70, over 70; plus share over 45.
   - Estimated lines per bubble = ceil(words / 12), minimum 1; shares at 1, 2, 3, 4, 5+ lines.
   - Overall CV and per-character CV; sameness share = percent of all bubbles within +-25 percent of the overall median.
   - Runs: adjacent message items (non-message items between them are ignored) whose word counts are all within +-25 percent of the first in the run, greedy and non-overlapping. Reports the longest run and every run of 4 or more with ids and word counts.
   - Scene cadence pattern: estimated lines per bubble in order, for example `2 2 3 2 1 4 2`. A scene with at least 3 bubbles and a single repeated value is flagged flat.
   - Verdict mapped to criterion 24 (5, 3 or 1) with the failing conditions named.

## From numbers to scorecard criteria

The JSON also has `scorecard_hints`, mechanical anchors only. The reviewer scores.

- 16 AI tells: under 3 per 100 lines = 5; 3 to 8 = 3; over 8 = 1. Open the hit list and drop false positives before scoring (a tell in a quoted source is not a tell).
- 18 Fillers: 5 if every main character has a sparse, distinct filler profile: `share_pct` low (roughly under 25 percent), each character's fillers differ, and `shared_by_two_or_more` is empty or limited to neutral words. Uniformly zero fillers is flat voice, not a pass; compare with the character voice notes and signatures.
- 19 Rebuttal engagement and consecutive-speaker violations: zero consecutive-speaker violations is the mechanical part (check each violation is a real back-to-back bubble pair for some learner path); rebuttal engagement is reviewer judgement. CV no longer feeds 19.
- 21 Bubble length: median at most 40 words and max at most 90 = 5. Use the over-55 and over-90 lists for the fixes.
- 23 Agency: no non-input run over 4 and at least 2 inputs per 10 minutes = 5. Needs `--minutes`. Reaction coverage (metric 7) is supporting evidence, not an anchor.
- 24 Variance and cadence (`cadence` block, message items only): 5 = CV at or above 0.6 AND at least 15 percent of bubbles under 10 words AND at least 10 percent over 45 words AND no run of 4 or more same-length bubbles; 3 = CV 0.45 to 0.59, or one of the three other conditions missed; 1 = CV under 0.45, or sameness share over 60 percent, or any run of 6 or more. The verdict names the failing conditions.
