# dialogue_lint

Deterministic lint for LiveCase manuscripts (authoring layout and platform export). Python 3 standard library only, no network, no model calls. It reports data and candidates; the reviewer rates the six qualities from quoted evidence (see SKILL.md, Quality scorecard). Nothing here is a pass or fail verdict.

## Usage

```
python3 -I dialogue_lint.py --input manuscript.md --out-json lint.json --out-md lint.md \
    [--tells tells.json] [--signatures signatures.json] [--minutes 47] [--variant-suffixes ABC...Z] \
    [--non-character-senders "LiveCase Bot,Narrator,Bot,CaseBot"]
python3 -I dialogue_lint_test.py      # unit tests
```

Exit code 0 on success. Exit code 2 with a message on stderr if the input cannot be parsed (the first header-like line that does not match is printed, or "No item headers parsed").

- `--tells`: JSON that overrides the defaults. Keys: `phrases` (list, matched case-insensitively at a word start), `patterns` (name to regex), `triple_adjectives` (bool), `multi_exclamation` (bool, default false: house style often uses exclamation marks, set true to count 2+ `!` in one message as a tell), `question_ending_share` (default 0.6), `question_ending_min_lines` (default 5).
- `--signatures`: JSON mapping character name to a list of signature phrases.
- `--minutes N`: running time, enables inputs per 10 minutes.
- `--variant-suffixes`: uppercase id suffix letters that mean "learner-specific variant" (default `A` to `Z`, any uppercase suffix letter).
- `--non-character-senders`: comma-separated sender names treated as not a character (bot, narrator). Default `LiveCase Bot,Narrator,Bot,CaseBot`. An empty or missing sender is always non-character. A sender's role after a comma (`Name, CFO`) and parentheticals are ignored when matching.

## Input

Two formats are read without an adapter.

- Authoring layout: `**EP1-S1-02 · message · Name** [tags]` (asterisks optional), `<ID> · <type>` without a sender, ids with suffixes (`02r`, `03N`, `END-note`), `### SCENE` with `[est. n min]`.
- Platform export: two-part ids such as `EP2-08`, `## EPISODE` headings, `### BRANCH: ...` and `### JOIN` headings, a `## Cast` section with `### Name, Role` headings.

Ignored in both: fenced blocks (including the ai-chat knowledge base), `<!-- ... -->` comments (single or multi-line), and `_Leftover question data ...` lines plus the content after them up to the next blank line or header (not learner-visible). Bodies run to the next header. Text used: `message` speech (quotes stripped); question text and `- (a)` options; ai-chat visible prompt after `Prompt for participant:`. Author-notes are ignored for sequence metrics.

## Metric definitions

1. Per character (messages only): count; words per message median, mean, max, CV; percent of lines with `?`, `!`, ellipsis.
2. Overall messages: median, mean, max words, CV, counts and ids over 90 and over 55 words (reported data).
3. Consecutive same-speaker: two or more `message` items from the same sender with no other visible item between. Sibling `### BRANCH` sections are alternative paths and are never consecutive with each other; ids differing only by an uppercase suffix are alternatives.
4. AI tells: (message, tell) pairs per 100 message lines, with matched phrases and ids. Multiple exclamation marks are not counted by default. Question-ending flags are separate.
5. Fillers per character and signature phrases (if given).
6. Learner agency: inputs are `question-*` and `ai-chat`. Longest run of consecutive non-input items (runs and same-length runs reset at episode boundaries; scene ids repeated across episodes are shown as `EPn/Sn`), runs over 4, inputs per 10 minutes. Branch lengths are not summed.
7. Reaction to learner (HEURISTIC): covered if a badge-gated message or ai-chat, a question that refers to the learner's past action, or a variant-suffix id follows within two items.
8. Scene table (platform export has no scenes: one row, `(none)`).
9. Cadence (messages only): length histogram, estimated lines per bubble, CV overall and per character, sameness share, runs of same-length bubbles, per-scene pattern. Reported data and a craft signal only.
10. Hook (JSON `hook`, Markdown section 10). Indexes are 1-based positions in document order among visible items (author-notes excluded). Branch alternatives are counted in document order, so they can inflate an index slightly. Reports `first_character_message` (first `message` or `voice-memo` whose sender is not a non-character) and `first_learner_input` (first `question-*` or `ai-chat`), each with `index`, `items_before`, `id`, `type`, `sender`; and per episode (taken from the `EPn` id prefix) the item count, first and last item type, and the same two indexes counted inside the episode, plus per-episode counts of voice memos, meetings, AI chats, images (image and context-image), gifs and videos (feature mix and visual layer data; reported, never a verdict).
11. Hygiene (JSON `hygiene`, Markdown section 11), candidates for a human check:
    - `author_note_markers`: in learner-visible text (message, voice memo, question text and options, ai-chat prompt, other bodies): `@name` mentions (an email address is not a mention), `[bracketed notes]` (media renderings such as `[Image: ...]`, `[GIF: ...]`, `[Emoji: ...]`, markdown links and trailing `→ [grants badge: ...]` are skipped), and the uppercase words `TODO`, `TBD`, `YADA`. Repeats within one item are listed once.
    - `near_duplicate_names`: edit distance of at most 2 (at most 1 when the shorter name is 5 letters; names under 5 letters are skipped) between two sender names, between a sender and a cast name, or between a capitalised word mid-sentence in the text and a first or last name of the cast or senders. Hits list the ids. Expect a few false positives; confirm each.
12. Timeline (JSON `timeline`, Markdown section 12), data for the reviewer's learner-visible timeline: every time expression in learner-visible text with item id, episode and context: clock times (`HH:MM`), durations (digits or number words with years, months, weeks, days), weekdays, and relative days (yesterday, tomorrow, tonight, last/next week). Instructor notes are skipped. A clock time counts as a present-time stamp only when it states the current moment ("It is 21:47", a scene header time); times after before/until/by/after/from/at the/for the/call at/meeting at, or followed by call/meeting/deadline, are deadlines or references and are listed as other time references (`present_stamp: false`). `backwards_clock_times` lists present-time stamps that go backwards along one path inside an episode (a drop of under 12 hours, so 22:00 then 08:30 is the next morning and passes, 08:44 then 08:30 is a hit). Sibling BRANCH sections are alternatives and are not compared with each other. Items passed with `--flashback-ids EP1-S2-01,EP1-S2-02` are listed but not checked for order. The reviewer still confirms each hit. The claim list is data; a backwards clock time is a hygiene hit once confirmed.

## Using the numbers

The reviewer quotes the items behind any number. Hook numbers support Q1, hygiene hits support the hygiene pass or fail, and everything else is a craft signal reported with recommendations. No metric sets a rating on its own.
