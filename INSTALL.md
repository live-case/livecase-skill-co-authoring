# Install guide for AI assistants

You are helping a person install the LiveCase authoring skills on their computer. They may not be technical. Explain each step in one plain sentence before you run it, show what happened, and stop and ask if anything looks different from what this guide describes. Never delete or overwrite an existing folder without asking.

The result: a copy of this repository on their computer, with its twelve skills linked into the skills folder of their AI assistant. Because the skills are links, updating the copy updates every skill at once.

## 0. Can you run commands on their computer?

If you can run shell commands on the person's own computer (Codex, Claude Code and similar tools), continue with step 1.

If you cannot (for example a chat assistant in a browser), say so plainly and go to "No terminal" at the end. Do not pretend to have installed anything.

## 1. Check git

Run `git --version`. If git is missing:

- macOS: running `git --version` offers to install the command line tools. Ask the person to accept, then continue.
- Windows: use WSL or Git Bash for the commands below. The link script is written for macOS and Linux and is untested on Windows.
- Linux: install git with the system package manager.

## 2. Get the repository

Use a permanent location. The default is the person's home folder.

```bash
git clone https://github.com/live-case/livecase-skill-co-authoring.git ~/livecase-skill-co-authoring
```

If the folder already exists, update it instead:

```bash
git -C ~/livecase-skill-co-authoring pull --ff-only
```

## 3. Find the skills folder

| Assistant | Skills folder |
| --- | --- |
| Codex | `~/.codex/skills` |
| Claude Code | `~/.claude/skills` |
| Tools that read the shared agent folder | `~/.agents/skills` |

If you are not sure which one applies, check the assistant's own documentation or ask the person which tool they use. If they use more than one, repeat step 4 for each folder.

## 4. Link the skills

```bash
~/livecase-skill-co-authoring/scripts/install-symlinks.sh ~/.codex/skills
```

Replace the folder with the one from step 3. Expect a summary of 11 skills linked. If the script warns that a real folder with the same name already exists, it has left that folder alone: show the person the warning and ask what they want to do.

## 5. Check and hand over

1. List the links: `ls -l ~/.codex/skills | grep livecase-` should show twelve entries pointing into `~/livecase-skill-co-authoring/skills/`.
2. Tell the person to start a new session in their assistant, because skills are loaded when a session starts.
3. Tell them how to begin: "Use the livecase-co-authoring skill to start a new case about [topic]." The skill creates a case folder with a `case.md` file and gives a link to it.

Building the finished case on the LiveCase platform also needs the LiveCase connector in their assistant. The writing stages work without it.

## 6. Staying up to date

- The co-authoring skill checks for a newer version at the start of a session, at most once a day. When there is one it says what changed and shows the update command. It never updates by itself.
- To update: `git -C ~/livecase-skill-co-authoring pull --ff-only`. Nothing needs reinstalling.
- To check on demand: `~/livecase-skill-co-authoring/skills/livecase-co-authoring/scripts/check_update.sh --force`.
- If the person moves or deletes the folder, the links break. Run step 4 again from the new location.

## To remove

```bash
~/livecase-skill-co-authoring/scripts/install-symlinks.sh --remove ~/.codex/skills
```

This removes only the links. The repository folder and any cases stay where they are.

## No terminal

If the assistant cannot run commands on the person's computer, the skills can be uploaded by hand:

1. Open the latest release at https://github.com/live-case/livecase-skill-co-authoring/releases and download the skill zip files. There is one zip per skill; upload all of them. The co-authoring skill calls the nine stage skills, and HBI packaging and case review are standalone.
2. Upload them in the assistant's Skills area.
3. This kind of install does not update by itself. After a new release, download and upload the zips again.

This route has not been tested in every assistant. If an upload is refused, tell the person what the error says instead of working around it.
