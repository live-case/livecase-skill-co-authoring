---
name: livecase-world-building
description: Build a coherent setting, character ensemble, evidence ledger and asset plan for a LiveCase. Can run independently from an existing brief or outline.
---

# World building

Goal: Build a credible, internally consistent world with distinct characters and sufficient evidence for meaningful learner decisions. The deliverable is the World section in a fixed structure: setting and time, organisation, learner role in the world, cast, numeric model and data, evidence ledger and assets. Maintain this work in the case file, the case's source of truth.

Source of truth: the case file, a Markdown file named `case.md` in the folder of the specific LiveCase being created. It holds or links the current case artifacts, decisions, reviews and approvals. The reusable skills describe the process; they are not the case's source of truth. Use the same case file across all stages and standalone runs.

## Procedure

1. Open the case file and record its path and current revision before drafting. Read this stage's relevant sections and prior decisions. If no case file is identified, ask whether one exists; if not, create it from the case template as described in the working contract and give the user its link. Do not start a second case file for the same case. Read the Progress table in Document control first and set this stage to In progress; if the table is missing, add it as described in the working contract.

2. Read references/working-contract.md. Establish whether the case is factual, fictional or a disclosed composite, and read the approved objectives, framework and basic outline.

3. Define the setting and time: place (country, city, site), period, factual or fictional status, a dated chronology of events before and during the episode, and scene locations with one line of atmosphere each. Then one block per organisation: name, type and size, industry and what is shifting in it, life stage, mission as stated versus the actual work, culture, structure and reporting lines, decision rights (who approves what, in a short table), measures and incentives people are held to, constraints (budget, policy, law), recent events shaping politics, the dominant dysfunction and what is worth saving, stake in the outcome, external parties and, with more than one organisation, the relationship between them. For factual cases, link claims to sources; for fiction, label invented facts and maintain a consistent numerical model.

4. Define the learner role in the world, in second person with no name: identity (title, seniority, team), who gives the task, authority scope as three to five can and cannot bullets, resources, what the learner sees and when, pressures, stakes in three layers (institutional, human, personal) and the small first action before any backstory lands.

5. Build a purposeful cast. First the ensemble overview: size (three to seven, set by the template and time budget), roles covered (authority, ally or guide, blocker or skeptic, numbers person, people person, wildcard; at least one ally and at least one person with a hidden agenda or competing measure), diversity across coping style, power position, change posture and emotional temperature, fresh plausible names, avatar variety, and the LiveCase bot never a narrator. Then one character card per character with eight groups: identity, agenda (what they want from the learner and why giving in is a plausible mistake), wants and fears, knowledge (with disclosure rules and timeline boundaries), behaviour (voice, optional signature habits, temperature and arc, coping style, triggers, what persuades and backfires, typical learner errors, concession pattern), relationships, function (teaching function, AI-unlocked items) and appearance and voice (avatar brief, visual tells, voice brief). Add backstory only when it shapes behavior. Characteristics are named in the next stage; make the chosen characteristic observable in behaviour. Run the contrast check: hide the names and confirm each line can be attributed to its speaker.

6. Map relationships and credible disagreements. Avoid assigning beliefs, abilities or behavior by nationality, gender or other demographic stereotypes. Test voices with a short response to the same event.

7. Build the numeric model and data. Record baseline numbers with units, periods and precision exactly as sourced; never round, rescale or silently reconcile. Show the arithmetic for derived values, state what each number means to each character, check consistency across scenes, define the baseline dashboard the learner sees first and list the communication formats in play (documents, alerts, voice memos).

8. Create an evidence ledger with stable IDs, source or fiction status, reliability, framework link, options supported or challenged, who knows it and when learners can access it. Add at most two or three learner-facing documents, each with what it reveals and what it hides.

9. Create an asset register with purpose, evidence IDs, owner, planned/provided/access-checked/inspected status and text equivalent for essential visual or audio information, plus a cover image brief for the case (one thematic focal point from the setting or dilemma, no text, not a headshot). Keep private character knowledge separate from learner prerequisites.

9a. Add a short "Visual world" part to the assets (a strong default that validation rates as V; a deviation gets a one-line reason in the case file, but a case with zero images blocks Ready). It holds: the visual style (one consistent style for every generated image and avatar: medium, palette, lighting, camera feel, negative cues), the key places that can be shown, the key objects or evidence that can be shown (a photo of the object, a screenshot, a chart, a dashboard, a stage or progress graphic), and an image list (ID, what it shows, where it appears, what it reveals, sender if a character shares it, status). Images are separate from the two or three learner-facing documents limit. Essential facts also exist as text (alt text and the evidence ledger); the image carries atmosphere and proof, not the only copy of a decision-critical number.

10. Check names, facts, dates, arithmetic and incentives; record any proposed outline changes for review.

## Stage design requirements

Give every character an explicit teaching function, incentives, knowledge boundaries, voice, resistance triggers and conditions that change their response. Separate virtual characters, learner roles and educator responsibilities.

Record which evidence each role may receive and when. The World section and the evidence ledger in the case file must explain differences in perspective without allowing characters to know future events or inaccessible facts.

## Inputs

Objectives, framework, basic outline or equivalent brief, real/fictional decision and source materials.

## Output

Save this stage's deliverable in World, Evidence and sources, and Assets in the case file. A companion file must sit in the case folder and be linked there with its revision. Record quality findings and actual approval status, read back the update, and return the link to the case file. If saving is unavailable, label the result provisional and saving pending.

Open the section with a TLDR of three to six bullets, written after the section is complete and updated when it changes, giving counts and names before detail: the cast (name and role, one line each), the organisations, the place and period, the counts of evidence atoms and assets, the factual or fictional status. Format the section in Markdown: a heading for each part and for each entity such as a character card or a scene, Markdown tables for registers, bold labels for fields, and paragraphs of at most four lines.

The World section, in this fixed structure:

- Setting and time: place (country, city, site), period, factual or fictional status, scene locations with one line of atmosphere each.
- Timeline: one table, part of the world skeleton, with columns When (a date or a relative marker such as "four years ago"), Event or fact, Who it concerns and Learner sees it where (item or none yet). It holds who joined or was promoted when, tenure in each role and on each account, when each key event happened, and the case's present moment (date and clock time at the first item). Example rows: "four years ago: Marta trained the learner", "six weeks ago: the learner was promoted internally", "eleven years: Marta's tenure on the Harlow account", "now: Wednesday 21:47".
- Organisation (one block per organisation): name, type and size, industry and what is shifting in it, life stage (scaling, crisis, succession, steady), mission as stated versus the actual work, culture (spoken and unspoken norms), structure and reporting lines, decision rights (who approves what, in a short table), measures and incentives people are held to (targets, bonuses, review dates), constraints (budget, policy, law), recent events shaping politics, the dominant dysfunction and what is worth saving, stake in the outcome, external parties (customers, regulators, partners, media) and, where there is more than one organisation, the relationship between them (dependency, power asymmetry, history, friction).
- Learner role in the world: identity (title, seniority, team), who gives the task, authority scope as three to five can and cannot bullets, resources, what the learner sees and when, pressures, stakes in three layers (institutional, human, personal), the small first action before any backstory lands. Second person, no name, so any learner can step in.
- Cast.

  - Ensemble overview: size (three to seven, set by the template and time budget); ensemble roles covered (authority, ally or guide, blocker or skeptic, numbers person, people person, wildcard; at least one ally and at least one person with a hidden agenda or competing measure); diversity across coping style, power position, change posture and emotional temperature; contrast check (hide the names and tell who is speaking); fresh plausible names; no demographic stereotypes; the LiveCase bot is never a narrator; avatar variety across the cast.
  - One character card per character, with eight groups:

    - Identity: name, gender, age band, formal role and title, informal role (voice of dissent, barometer, executor), one to three sentence description, three to five adjectives.
    - Agenda (Q5, required for every character who speaks to the learner): what this character wants from the learner (a decision, a signature, a number, silence, an ally) and why giving it to them would be a plausible mistake. Write it as two short lines, "Wants from you" and "Why giving in is plausible". Agenda matters more than voice polish: a character with no agenda is a delivery mechanism, so give the character one or fold them into someone who has one.
    - Wants and fears: goal, stakes, the measures and incentives they are held to, hidden need or inner wound only if it shapes behaviour, red lines.
    - Knowledge: expertise, information held, what is open, blind and hidden about them, disclosure rules tagged VOLUNTEERS, REVEALS IF ASKED, RESISTS or NEVER REVEALS, knowledge boundaries by timeline (they never know future events).
    - Behaviour: voice (vocabulary, sentence rhythm, directness, response under pressure, verbal tells), emotional temperature and arc across the episode, coping style, resistance triggers, what persuades them and what backfires, typical learner errors with them, concession pattern for any counterpart. Signature habits are optional craft: one or two (a filler, an idiom, a sentence shape) can help when they come naturally, used sparingly; never pad a card with them or add them to every character.
    - Relationships: to the learner (ally, mirror, shadow, rival, authority), to each other character (trust, resentment, fear, protection, old debts), status and power.
    - Function: teaching function, what they surface in the learner, potential for change and what unlocks it, whether they are AI-unlocked and in which items, colour.
    - Appearance and voice: avatar brief (medium, gender and age, wardrobe, lighting, composition, mood, negative cues), visual tells. Voice (TTS): the voice to select or design for this character in the platform's character editor, as a one-line voice brief (gender, age, accent or region, pace, warmth, register) plus the chosen voice's label once set. Required for every character who sends a voice memo, speaks in an AI roleplay with voice, or appears in a video avatar; recommended for all speaking characters.
- Numeric model and data: baseline numbers with units, periods and precision exactly as sourced (never round, rescale or silently reconcile), derived values with the arithmetic shown, what each number means to each character, consistency checks across scenes, the baseline dashboard the learner sees first, and the communication formats in play (documents, alerts, voice memos).
- Evidence ledger: stable IDs, provenance, reliability, framework link, who knows it and when learners can access it.
- Assets: asset register with readiness and text equivalents (voice memos list the sender and "voice assigned: yes/no"), plus at most two or three learner-facing documents, each with what it reveals and what it hides.
- Visual world (feeds the rated check V in validation; a case with zero images blocks Ready): the one visual style, key places, key objects or evidence that can be shown, and an image list (what, where it appears, what it reveals); images are not counted in the two or three documents.

Characteristics are named in the next stage, not here; the world must make the chosen characteristic observable in behaviour. Also return the stage check answers for Q5 (Characters who want something from you), each with quoted evidence from the cards.

## Working rules and references

Read [Working contract](references/working-contract.md) for independent use, the case file, review records and revision handling. Read [Source basis](references/source-basis.md) when checking provenance or resolving old guidance.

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

Primary example: FormFab, Virtual Characters, pp. 16-17; use Company Context and the Meridian situation, pp. 8-9, for the surrounding factual constraints.
What to learn: the character profiles specify mindset, values, resistance triggers, what persuades the person, and typical learner errors. Max responds to feasibility and explicit trade-offs, while Lila engages through concrete user experience. These differences change the learner's approach, rather than serving as decorative personality traits. Max's profile also limits coalition claims to conversations that could already have occurred.
Adaptation: create a character card with role, incentives, knowledge, what is withheld, release conditions, voice, and plausible responses to different learner approaches. Separate learner-visible facts from private character instructions. Store cards and the evidence ledger in World in the case file.
Proof check: can the same learner message elicit meaningfully different, justified responses from two characters? Does each character know only what the timeline permits? Do not transplant names, roles or delivery rules to another case.

Read [the portable example reference](references/examples.md) for source details and adaptation limits.

## Quality check

- The stage design requirements above have evidence-backed Pass, Needs revision or Needs verification results saved against this revision in the case file. This is a creative process, so the stage check is a set of questions answered by quoting the cards, not a quota. A "no" or an answer that cannot be quoted is a finding to repair, or to accept explicitly with the user.
  - Q5 Characters who want something from you: Quote each speaking character's "Wants from you" line. What does each want from the learner? Why would giving it to them be a plausible mistake rather than an obviously bad idea? Do any two characters want the same thing in the same way, making one redundant? Does the outline's decision question (Q2) put at least two of these agendas in conflict?
- Source-of-truth check: the case file path and reviewed revision are recorded; this stage's output, quality findings and approval status are saved and read back; the Resume checkpoint points to the next stage's current inputs. Unsaved work is explicitly provisional and is not marked complete.
- The Progress table in Document control shows this stage's true status, and Now, Next step and Next skill are current.

- Facts, numbers and chronology are consistent and source-supported or explicitly fictional.
- Each character has a distinct purpose and voice grounded in incentives rather than stereotypes.
- Evidence can distinguish credible choices; decorative background does not substitute for decision evidence.
- Private information, learner-visible evidence and unfinished assets are clearly separated.
- Setting and time: yes or no, does the setting give place (country, city, site), period, factual or fictional status and a dated chronology of events before and during the episode, with scene locations and a line of atmosphere each?
- Organisation: yes or no, does every organisation block state decision rights (who approves what) and the measures and incentives people are held to, so that the conflict comes from the structure and not from personality alone?
- Learner role: yes or no, does it give identity, who sets the task, three to five can and cannot bullets, resources, pressures, stakes in all three layers (institutional, human, personal) and a small first action before any backstory lands, in second person with no name?
- Character cards: yes or no, is every card complete across the eight groups (identity, agenda, wants and fears, knowledge, behaviour, relationships, function, appearance and voice)?
- Every character who sends a voice memo or has a voiced roleplay has a voice brief in their card.
- Ensemble: yes or no, are the ensemble roles covered, with at least one ally and at least one person with a hidden agenda or competing measure, and does the contrast test pass (hide the names and tell who is speaking)?
- Disclosure: yes or no, does every AI-unlocked character have disclosure rules tagged VOLUNTEERS, REVEALS IF ASKED, RESISTS or NEVER REVEALS, and knowledge boundaries by timeline?
- Numeric model and data: yes or no, are baseline numbers kept exactly as sourced with units, periods and precision, derived values shown with their arithmetic, meaning per character stated, consistency across scenes checked and the baseline dashboard defined?
- Visual world: yes or no, is there one recorded visual style for all images and avatars, and an image list of what is shown, where it appears and what it reveals (about one to three images per episode planned later), or a one-line reason in the case file for fewer?
- Evidence ledger and assets: yes or no, do they meet the existing rules above (stable IDs, provenance, reliability, framework link, who knows it and when; asset register with readiness and text equivalents), with at most two or three learner-facing documents that each state what they reveal and what they hide?
- Craft: yes or no, are there no demographic stereotypes, are names fresh and plausible, is there avatar variety across the cast, is the LiveCase bot never a narrator, and is the chosen characteristic observable in behaviour (characteristics are named in the next stage, not here)?
- Section opens with a TLDR that matches the content (counts and names first); registers are Markdown tables; parts and entities have real headings
- Hygiene (credibility and continuity): names, numbers and chronology are consistent across the cards and the evidence ledger, and no author notes sit in anything the learner will read
- Timeline: yes or no, is every duration, tenure and date mentioned anywhere in the World (cards, organisation blocks, ledger, setting) a row on the Timeline, and are the rows consistent with each other and with the present moment? Quote any claim that is not on it.
- Craft signals, reported and not gated: distinct voices (the contrast test above), optional signature habits, avatar variety
