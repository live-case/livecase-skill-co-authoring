# AGENTS.md

Guide for AI agents working in this repository.

## What this is

The LiveCase authoring skill suite: twelve agent skills for co-authoring and reviewing a LiveCase (a wrapper skill plus nine stage skills, a standalone HBI packaging skill and a standalone case review skill). It is packaged as a Claude Code plugin, a Codex plugin, and zip files for manual upload to ChatGPT.

## Layout

- `skills/<skill-name>/SKILL.md` plus `references/`, `assets/`, `scripts/`: the skills. This is where all skill text lives.
- `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`: Claude Code plugin and marketplace.
- `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`: Codex plugin and marketplace. They point at the same `skills/` folder.
- `scripts/check.sh`: pre-commit checks (it also runs the unit tests of the skill scripts). `scripts/package.sh`: builds `dist/` zips for ChatGPT. `scripts/update-checksums.py`: regenerates `checksums.json`.
- `scripts/install-symlinks.sh <skills folder>`: links every `skills/livecase-*` folder into an agent skills folder (`--remove` undoes it). `skills/livecase-co-authoring/scripts/check_update.sh`: read-only update reminder (never pulls; `--force` skips the 24 hour throttle). Keep it silent-safe: it must always exit 0 and print only `UPDATE_CHECK:` lines.
- `checksums.json`: hashes of skills, README.md and EXAMPLES.md. `tests/`: test cases and results. `EXAMPLES.md`: section examples. `CHANGELOG.md`: this repository's history plus the revision notes from before it. `SOURCES.md`: provenance links to internal reference material.

## Rules

- This git repository is the single source of truth for the skills.
- Make skill text changes under `skills/`.
- Never mention Google Docs, Google Drive or any online-document product in the skills. A case's source of truth is the local Markdown case file.
- `scripts/check.sh` enforces this.
- Run `scripts/check.sh` before committing. After changing skills, README.md or EXAMPLES.md, run `scripts/update-checksums.py` first so the checksum check passes.
- Never add a `version` field to `.claude-plugin/plugin.json`. Without it, every commit counts as an update for auto-updating installs.
- Never commit `dist/`. It is gitignored and rebuilt by `scripts/package.sh`.
- Keep skill folder names equal to the `name` in each SKILL.md frontmatter.
