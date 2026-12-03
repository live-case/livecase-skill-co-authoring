# LiveCase authoring skill suite

Draft v0.8. A suite of agent skills for co-authoring a LiveCase. It is instructions for the AI, not a case manuscript.

## Quick start

Paste this into an AI assistant that can run commands on your computer (Codex, Claude Code or similar):

```text
Read https://raw.githubusercontent.com/live-case/livecase-skill-co-authoring/main/INSTALL.md and follow it to install the LiveCase authoring skills on my computer. Explain each step in plain language before you run it.
```

The assistant clones this repository, links the twelve skills into your skills folder, and confirms they work. After that the skills check for new versions by themselves and tell you when there is one. If your assistant cannot run commands (for example ChatGPT in a browser), see "No terminal" in [INSTALL.md](INSTALL.md).

## For teammates

### What this is

A set of twelve skills that guide an AI assistant through designing, and reviewing, a LiveCase with you: from learning objectives, through story and manuscript, a full manuscript validation, teaching notes, a final validation and an authorized build on the LiveCase platform. One skill runs the whole workflow, nine cover the authoring stages, one standalone skill prepares a Harvard Business Impact submission, and one standalone skill grades and gives feedback on a finished case, including one written without these skills. You can use the whole suite or any one stage on its own.

### The twelve skills

The tree shows the workflow order. Each stage also runs on its own.

```text
livecase-co-authoring/            runs the complete workflow stage by stage with quality gates and checkpoints.
├── livecase-learning-objectives  defines observable learning objectives, audience, scope and success evidence.
├── livecase-framework            selects a learning framework and links it to decisions in the case.
├── livecase-basic-outline        sketches the narrative arc and the key events around a central dilemma.
├── livecase-world-building       builds the setting, characters, evidence and asset plan.
├── livecase-detailed-beats       turns the outline into an ordered beat plan with learner actions, evidence and branches.
├── livecase-manuscript           writes the full learner-facing manuscript, exhibits, questions and feedback.
├── livecase-validate             reviews the case and writes evidence-based findings without changing it. Runs twice: the full manuscript validation (stage 7) and a shorter final validation (stage 9).
├── livecase-teaching-notes       fills in educator teaching notes for the validated manuscript.
├── livecase-platform-build       builds the reviewed case in LiveCase, only after explicit authorization.
├── livecase-hbi-packaging        standalone: prepares the Harvard submission folder and checks its evidence, after the case is built and published.
└── livecase-case-review          standalone: grades a finished case, including one written elsewhere, and reports what is strong and what to change, without changing it.
```

### Where a case lives

- Each case has its own folder.
- The source of truth is `case.md` at the root of that folder, created from the [case template](skills/livecase-co-authoring/assets/case-source-of-truth-template.md).
- The case file is created as soon as the co-authoring skill starts, with every section present and square-bracket placeholders, and the skill gives you its link.
- Everything generated for the case (images, documents, audio, reviews, build output) goes in that folder's subfolders.
- The Progress table is the first thing in `case.md`, inside Document control. It lists every step with its status and skill file, so any chat can see what is done and what is next.
- An author can ask for a different home or format and the skills will follow.

### How to install

**Claude Code.** In Claude Code run:

```
/plugin marketplace add live-case/livecase-skill-co-authoring
/plugin install livecase-authoring@livecase-skills
```

Then open `/plugin`, go to the Marketplaces tab, pick `livecase-skills` and turn on auto-update. Updates then arrive when you start Claude Code. The same install can be done from a shell with `claude plugin marketplace add live-case/livecase-skill-co-authoring` and `claude plugin install livecase-authoring@livecase-skills`.

**Codex.** Add the repository as a plugin marketplace, then install the plugin from the plugin directory in the Codex app:

```
codex plugin marketplace add live-case/livecase-skill-co-authoring
codex plugin marketplace upgrade
```

The Codex files (`.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`) point at the same `skills/` folder. Run `codex plugin marketplace upgrade` to pick up new changes. This path has not been tested end to end yet.

**ChatGPT.** ChatGPT has no automatic install from GitHub. Run `scripts/package.sh` in a clone of this repository. It creates `dist/<skill-name>.zip` for each skill and `dist/livecase-authoring-all.zip` with all twelve. Upload the zips in the Skills area of ChatGPT. After every change to the skills you need to run the script again and upload the zips again by hand.

**Install from a clone with symlinks.** Prefer this if you want to edit the skills and see your edits live, or if your tool has no plugin marketplace. The skills then run straight from your clone.

1. Clone the repository to a permanent location: `git clone https://github.com/live-case/livecase-skill-co-authoring.git`
2. Run `scripts/install-symlinks.sh <skills folder>` from the clone, for example `scripts/install-symlinks.sh ~/.claude/skills`.

| Tool | Skills folder |
| --- | --- |
| Claude Code | `~/.claude/skills` |
| Codex | `~/.codex/skills` |
| Tools that read the shared agent folder | `~/.agents/skills` |

If you are unsure which folder your tool reads, check its documentation. The script creates the folder if it is missing, never touches a real folder that already has a skill's name (it warns and exits with an error at the end), and can be rerun at any time.

A symlink is a small pointer that makes a folder appear in a second place without copying it. If you move or delete the clone, the links break; move the clone, then run the script again.

To link a single skill by hand: `ln -s "/path/to/clone/skills/livecase-co-authoring" ~/.claude/skills/livecase-co-authoring`. Link all twelve skills, because the co-authoring skill calls its sibling skills.

On Windows the script does not run (it is for macOS and Linux). The equivalent is `mklink /D` in an elevated Command Prompt, or running the script inside WSL. This is untested.

To update, run `git pull --ff-only` in the clone. That updates every linked skill at once and there is nothing to reinstall. To uninstall, run `scripts/install-symlinks.sh --remove <skills folder>`; it removes only links that point into this clone.

#### Reminders about new changes

The co-authoring skill checks at the start of a session, at most once a day, whether the shared repository has new commits. If it does, it tells you what changed and the command to update. It never updates anything by itself, and it repeats the reminder each session until you update. If the check cannot run (for example, no network), it says so once.

This only works for clone installs where the assistant can use a shell. It does not work for zip uploads to ChatGPT, which stay manual, and plugin marketplace installs update through the marketplace instead. To check on demand, run `skills/livecase-co-authoring/scripts/check_update.sh --force` from your clone.

### How to contribute

1. Edit the files under `skills/`.
2. Run `scripts/update-checksums.py`, then `scripts/check.sh`. It checks skill headers, the dialogue lint tests, JSON files, local links, that the skills mention no online-document product, and checksums, and fails if anything is wrong.
3. Commit, then push to a branch and open a pull request, or push to main if you have been told you can.

### How updates reach people

The Claude Code plugin has no version number on purpose, so every commit on main counts as a new version. People with auto-update on get it the next time they start Claude Code. Others run `/plugin marketplace update livecase-skills`. Codex users run `codex plugin marketplace upgrade`. ChatGPT users need the zips re-uploaded by hand.

---

# Reference

## Workflow and standalone skills

Use the co-authoring skill to run the complete workflow, or open any individual stage skill for focused work. Each begins with a procedure and ends with a quality check. Standalone use keeps the same prerequisite and validation rules.

### 1. Learning objectives

[Learning objectives](skills/livecase-learning-objectives/SKILL.md)

Define the learner change, audience, prerequisites and scope before designing a story.

Quality gate: For every objective, show what the learner will do and how the result demonstrates it. Challenge vague outcomes, missing prerequisites and objectives that exceed the time budget.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 2. Framework

[Framework](skills/livecase-framework/SKILL.md)

Turn the selected theory into a practical way to reason about the case.

Quality gate: Check the theory against its source, explain its limits and demonstrate how it changes a decision. Reject a framework that is only named or does not fit the objectives.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 3. Basic outline

[Basic outline](skills/livecase-basic-outline/SKILL.md)

Shape the learner journey around a central dilemma and consequential tentpole events.

Quality gate: Trace every tentpole to an objective, identify credible alternatives and check opening, development and payoff. Test whether the arc fits the audience and available time.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 4. World building

[World building](skills/livecase-world-building/SKILL.md)

Make the setting, people and decision evidence coherent and credible.

Quality gate: Check facts, arithmetic, chronology, incentives and distinct voices. Separate source-supported facts, authorized fiction and assumptions. Verify that evidence can distinguish the proposed choices.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 5. Detailed outline and beats

[Detailed outline and beats](skills/livecase-detailed-beats/SKILL.md)

Specify the ordered experience before writing full dialogue.

Quality gate: Walk each route. Required learner evidence must appear before the dependent question on that route. Check branch joins, pacing, meaningful agency and asset dependencies.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 6. Manuscript

[Manuscript](skills/livecase-manuscript/SKILL.md)

Write the complete experience that learners will actually encounter.

Quality gate: Read every route as a learner. Prove answerability from prior visible evidence, recalculate numbers, inspect feedback and scoring, and check voice and pacing. Resolve essential missing assets before calling it build-ready.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 7. Manuscript validation

[Validation](skills/livecase-validate/SKILL.md), first run

Review the whole manuscript in depth as soon as it is written, and repair it, before any educator material is built on it. This is the most important review in the process.

Quality gate: Review all routes and essential assets. Record findings with beat IDs and learner impact. The scorecard passes only when Q1 to Q4 are all rated 2 and V is at least 1. Needs revision or material Needs verification blocks the teaching notes; recheck repairs and affected dependencies. Teaching-note checks are not applicable at this pass.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 8. Teaching notes

[Teaching notes](skills/livecase-teaching-notes/SKILL.md)

Give educators a reliable way to prepare, facilitate and debrief this specific case, built from the validated manuscript revision.

Quality gate: Cross-check objectives, facts, choices, scores, roles, timing and resources against the manuscript. Verify that debrief guidance uses case evidence, explains trade-offs and supports transfer.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 9. Final validation

[Validation](skills/livecase-validate/SKILL.md), second run

Confirm the whole package (validated manuscript plus teaching notes) is consistent and ready before platform creation.

Quality gate: Cross-check the teaching notes against the manuscript and say whether the manuscript changed since the stage 7 approval. If it did not, reuse the stage 7 scorecard; if it did, re-run the affected checks and scorecard rows. Confirm every stage 7 finding is closed or accepted, and run the confidence procedure before any external share. Needs revision or material Needs verification blocks the build.

After review and approval: save a Resume checkpoint and request context compaction before the next stage.

### 10. Final platform build

[Final platform build](skills/livecase-platform-build/SKILL.md)

Convert the reviewed content into LiveCase only after the final build scope is explicitly authorized. The build sets the cover image and character avatars and reads them back.

Quality gate: Verify target, revision and authorization before writing. Read every saved page back against the manuscript and review the saved experience. Report runtime and pilot checks separately from content fidelity.

After review: save the verified case link, results and closing checkpoint.



## Skills and cases
This git repository is the single source of truth for the skills. Each LiveCase has a separate case file containing its objectives, framework, outline, world, beats, manuscript, teaching notes, sources, reviews and build record. The co-authoring skill asks for that file or offers to create it. This skill library must not become the manuscript for a particular case.
## Templates
[Case template](skills/livecase-co-authoring/assets/case-source-of-truth-template.md)
[Teaching-note template](skills/livecase-teaching-notes/assets/teaching-notes-template.md)
The teaching-note template provides sections for preparation, facilitation, evidence-based debriefing, assessment, delivery and learner instructions. Populate it from the reviewed manuscript for the specific case.
Copy the templates for each new case. The case file links to the case-specific teaching notes if those are kept as a companion file in the case folder.
## Review and build gates
Draft each stage, run its quality check, save the actual artifact and discuss the decisions before recording approval. Reuse applicable approvals. Mark affected downstream reviews stale after material changes.
The final platform build requires the approved manuscript with its manuscript validation, the teaching notes, a complete final validation, resolved material dependencies and explicit authorization of the target and revision. Directly calling the build subskill does not skip those prerequisites.
Platform creation is the last step. Publication, distribution, invitations and unrelated changes are separate actions.
## Source basis
The draft draws on the existing Writing Guide, Authoring Framework and Authoring Playbook sections for learning ambition, theory and practice, tentpoles, characters, detailed outlines, debrief and peer review. The source list is in [SOURCES.md](SOURCES.md).
Current LiveCase MCP authoring and quality guidance informs the design. Old numerical chat quotas are treated as examples; runtime fields must be checked against current schemas. The requested stage order and review process take precedence over a generic shortcut to case creation.
## Tests and current limits
All eleven local skills passed the skill-creator format validator.
Earlier v0.1.0 manual scenario walkthroughs covered observable objectives, missing objectives, a defect-seeded manuscript, evidence on branches, teaching-note population, direct build invocation, stale approvals and an unwritable case file. They exposed a build-gate ambiguity that was corrected to block material unverified dependencies.
These are author self-checks, not independent-agent tests or proof of learning effectiveness. No LiveCase was created or changed. A real educator-led trial and authorized platform integration test remain to be done.
## Project files and sharing
The `skills/` folder holds twelve skill folders with SKILL.md files, portable supporting references and templates. The root also has reusable test cases with results, [CHANGELOG.md](CHANGELOG.md) (revision history from before this repository) and [SOURCES.md](SOURCES.md) (source provenance). The co-authoring skill needs its sibling skills; an individual subskill folder includes its own required local references.
[SOURCES.md](SOURCES.md) records where the source material came from; it is provenance only and the skills do not need it to run.

## Local entry points

- [LiveCase co-authoring](skills/livecase-co-authoring/SKILL.md)
- [Learning objectives](skills/livecase-learning-objectives/SKILL.md)
- [Framework](skills/livecase-framework/SKILL.md)
- [Basic outline](skills/livecase-basic-outline/SKILL.md)
- [World building](skills/livecase-world-building/SKILL.md)
- [Detailed outline and beats](skills/livecase-detailed-beats/SKILL.md)
- [Manuscript](skills/livecase-manuscript/SKILL.md)
- [Teaching notes](skills/livecase-teaching-notes/SKILL.md)
- [Validation](skills/livecase-validate/SKILL.md)
- [HBI submission packaging](skills/livecase-hbi-packaging/SKILL.md)
- [Case review](skills/livecase-case-review/SKILL.md)
- [Final platform build](skills/livecase-platform-build/SKILL.md)

[Test cases](tests/test-cases.json) and [manual walkthrough results](tests/RESULTS.md).

The v0.2.0 revision adds per-stage proof checks, compaction requests, Resume checkpoints and Appendices. All ten skill formats and links were rechecked. Actual host compaction was not executed.

Every skill explicitly uses the case file in its goal, opening procedure, output, handoff and quality check.

## Section examples

The [example library](EXAMPLES.md) maps selected teaching-note sections to each stage and template section. Each standalone skill carries its own relevant example and proof check. Source inconsistencies and missing manuscript/build evidence are explicit.

Preferred examples are now FormFab and The AI Ultimatum. Their selected published notes supply section examples; later-edited editable sources remain separately identified.

The manuscript chat types and script contract defines the typed manuscript, private roleplay blocks and conversion checks. Read the portable reference [manuscript-chat-types.md](skills/livecase-manuscript/references/manuscript-chat-types.md) inside the manuscript skill when drafting.
