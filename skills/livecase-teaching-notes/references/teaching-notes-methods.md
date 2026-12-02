# Teaching Notes Field Reference

## Published-form rule (applies to every contract below)

The contracts below describe platform fields and use working labels (evidence ids such as E1, framework codes, answer labels). The finished teaching notes are an educator-facing published document. In them, never print ids or codes: give each piece of evidence a plain name in the first column of the evidence matrix (column heading "Evidence" instead of "Evidence ID"), refer to moments by episode number and title and by character, and spell out acronyms. Keep the stable ids and the mapping from each plain name to its id in the case file working record. Run `scripts/tn_lint.py` on the finished notes. Where this file says "retain its stable Evidence ID", read it as: retain it in the working record.

This file is the single source of truth for teaching notes generated during metadata packaging.
Use the method ID supplied in the metadata-generation prompt to select the correct contract below.

## teachingNotesAdditionalSections

- **Format:** Markdown `###` sections. Each section is parsed into an `{ id, title, content }` object.
- **Audience:** Hosts / facilitators.
- **Content format:** Markdown with concise paragraphs, bullets, and compact tables.
- **Section title:** Use the exact human-readable titles required by the applicable method contract.
- **Section id:** Generated automatically from the section title; do not output an id.

Each section must be a self-contained, case-specific facilitator resource rather than marketing copy.
Do not repeat the section title in its content. Do not create a source-material summary or retell the
full case. Anchor guidance in the final generated case materials.

## One-Episode Decision Lab Contract

Apply this contract when the Method ID is `one-episode-decision-lab`.

For a single-episode Decision Lab, the combined content of all teaching-note sections should normally
remain between **900 and 1,400 words, including tables**. Favor analytical guidance, structured
questions, and facilitator cheat sheets over long prose.

Generate these required sections:

1. `Key Framework`
2. `Case Debrief Guide`
3. `Evidence Debrief Matrix`
4. `Scoring and Performance Interpretation`

Generate `Common Learner Reasoning Patterns` only when the case contains meaningful, case-specific
misconceptions or predictable reasoning errors not already covered elsewhere.

### Key Framework

Explain the focal framework as a practical decision tool that educators can teach before, during, or
after the LiveCase.

Include:

- **Core theory** , The purpose of the framework and the problem it helps address.
- **Main elements** , The dimensions, stages, categories, or relationships learners need to understand.
- **Application in practice** , How a decision-maker should use the framework in a real situation.
- **Common mistakes** , Three to five ways learners or managers misuse, oversimplify, or incompletely apply it.
- **Best practices** , Three to five practical principles for applying it well.
- **Key takeaways** , Three to five concise, transferable insights.

Connect the framework to the type of decision presented in the LiveCase, but do not reveal the
preferred dilemma option or repeat the case debrief. Keep this focused on usable theory rather than an
extensive literature review.

### Case Debrief Guide

Provide a concise, case-specific facilitator run-of-show explaining how the framework, evidence,
dilemma, and option ranking connect. The framework supplies the decision criteria; the evidence
supplies quantitative, qualitative, hard, soft, stakeholder, and contextual inputs; and the four
dilemma options represent competing responses.

#### Debrief Flow

Provide a compact table:

| Phase | Core question | Follow-up prompts | Analytical purpose |
| --- | --- | --- | --- |
| Reconstruct the decision | [What decision had to be made, and why now?] | [No more than two case-specific prompts] | Re-establish the dilemma, urgency, constraints, and learner recommendation |
| Examine the evidence | [Which evidence should carry the greatest weight?] | [No more than two prompts] | Distinguish facts, interpretations, assumptions, missing information, and stakeholder bias |
| Apply the framework | [How does the framework organize or change the interpretation of the evidence?] | [No more than two prompts] | Make the focal theory operational in the case |
| Compare the options | [What is the strongest evidence-based case for and against each option?] | [No more than two prompts] | Compare all four options without creating straw-man answers |
| Resolve the ranking | [What separates the strongest option from the next-best option?] | [No more than two prompts] | Explain the `0 / 40 / 75 / 100` ranking |
| Transfer the learning | [What reasoning principle should learners apply elsewhere?] | [No more than two prompts] | Extract insight beyond the immediate case |

Anchor questions in specific case evidence, stakeholder positions, artifacts, assessment moments, or
learner choices.

#### Option Ranking

Provide one comparative table:

| Option | Strongest evidence-based case | Critical weakness | Framework judgment | Score |
| --- | --- | --- | --- | --- |
| Option A | [Why a reasonable learner might choose it] | [The decisive evidence, assumption, constraint, or framework failure] | [Why it ranks here in this context] | 0 |
| Option B | [Why it is plausible] | [What it addresses only partially or misjudges] | [Why it remains incomplete] | 40 |
| Option C | [Why it is a strong response] | [The important dimension, consequence, dependency, or constraint it underweights] | [Why it is strong but not the best synthesis] | 75 |
| Option D | [Why it integrates the strongest evidence and framework dimensions] | [The remaining trade-off, risk, or implementation challenge] | [Why it is the strongest contextual application of the framework] | 100 |

Treat all four options as initially plausible. Do not make lower-scoring options appear irrational or
intentionally weak. Give particular attention to:

- the evidence that substantially weakens or eliminates the lowest-scoring option;
- why the 40-point option remains attractive despite its limitations;
- why the 75-point option is genuinely strong;
- the evidence or framework dimension separating the 100-point option from the 75-point option; and
- the trade-off or implementation risk remaining even in the strongest option.

#### Debrief Synthesis

Conclude in no more than 100 words with:

- why the strongest option wins in this specific context;
- what separates it from the next-best option;
- what trade-off, risk, or implementation condition remains; and
- the transferable reasoning principle learners should retain.

### Evidence Debrief Matrix

This section is mandatory. Build one compact educator-reference table mapping every material evidence
atom to the framework and dilemma options.

Use exactly these ten columns:

| Evidence ID | Source | Character | Evidence Type | Learner-facing Evidence | Qualitative/Quantitative Evidence | Reliability | Framework Link(s) | Supported & Challenged Dilemma Option(s) | Debate Value |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Stable ID] | [Artifact, dashboard, memo, alert, conversation, or external source] | [Character or N/A] | [Hard, soft, contextual, contradictory, or other type] | [Specific metric, quote, observation, constraint, contradiction, or stakeholder signal] | [Qualitative, quantitative, or both] | [Reliability and any bias or limitation] | [Relevant framework dimension] | [Options supported and challenged, using the notation below] | [How the educator can use it in discussion] |

Preserve exactly one row for every unique evidence atom in the Evidence & Assessment Blueprint and
retain its stable Evidence ID (`E1`, `E2`, `E3`, and so on). Do not merge or omit evidence atoms. If a
cell is not applicable, write `N/A` rather than dropping the row or column.

Use this option-impact notation where useful:

- `++` strongly supports
- `+` moderately supports
- `−` weakens
- `−−` strongly weakens

Prioritize the debrief value of evidence that:

- eliminates or substantially weakens an option;
- reveals stakeholder bias, incentives, or partial interpretation;
- creates contradiction or ambiguity;
- connects quantitative and qualitative evidence;
- reveals a trade-off, dependency, constraint, or second-order consequence;
- complicates the apparent front-runner; or
- distinguishes the 100-point option from the 75-point option.

### Scoring and Performance Interpretation

Explain how learner performance is assessed across the LiveCase. Do not reproduce every
question-level score, feedback message, or full assessment rubric.

#### Assessment Logic

Briefly explain the function of each assessment type used in the generated case:

- **Progressive MCQs** assess diagnosis, evidence interpretation, framework application, or trade-off discrimination as the case unfolds.
- **AI roleplay** assesses whether the learner can defend a recommendation under challenge using evidence, framework logic, trade-offs, and rejection reasoning.
- **Final dilemma choice** assesses which option the learner judges to be the strongest contextual response.
- **Open-ended justification** assesses reasoning, evidence synthesis, framework application, and the explanation of why competing options are weaker.

#### Scored Characteristic

State the generated characteristic and define it in practical facilitator language.

Where the LiveCase uses the standard characteristic, use:

**Decision Synthesis** , The learner’s ability to apply the focal framework to the case evidence,
weigh competing interpretations and trade-offs, reject weaker alternatives, fit the recommendation to
the specific context, and communicate a clear executive decision.

If a different characteristic is generated upstream, preserve its name and adapt the explanation.

#### Performance Interpretation

Provide a compact table:

| Performance dimension | Strong performance | Adequate performance | Weak performance | Where observed |
| --- | --- | --- | --- | --- |
| Framework application | Uses the framework to structure the decision and connects multiple relevant dimensions | Applies relevant elements but incompletely or inconsistently | Names the framework without using it, or relies on generic opinion | [MCQs, roleplay, justification] |
| Evidence use | Selects, compares, and integrates relevant quantitative and qualitative evidence | Uses some relevant evidence but relies too heavily on one source or type | Makes unsupported claims, ignores key evidence, or misinterprets facts | [MCQs, roleplay, justification] |
| Trade-off reasoning | Explains benefits, costs, risks, dependencies, and consequences | Identifies a trade-off but does not fully evaluate it | Presents an option as having no meaningful downside | [Roleplay, final decision, justification] |
| Rejection logic | Explains why competing options are weaker in this context | Rejects some alternatives with partial reasoning | Dismisses alternatives without evidence or framework logic | [Roleplay, justification] |
| Context fit | Adapts the framework to the organization, timing, stakeholders, constraints, and disruption | Shows some contextual awareness but remains partly generic | Gives a textbook answer detached from the case | [Final decision, roleplay, justification] |
| Executive clarity | Gives a concise, prioritized, decision-ready recommendation | Communicates a recognizable recommendation but with limited prioritization | Gives an unclear, contradictory, or overly descriptive answer | [Roleplay, justification] |

#### Overall Performance Bands

| Performance band | Interpretation |
| --- | --- |
| High | Strong framework application, evidence synthesis, option comparison, contextual judgment, and communication |
| Adequate | Generally sound reasoning, but one or more dimensions remain incomplete, weakly supported, or insufficiently prioritized |
| Developing | Plausible intuition but limited evidence integration, framework discipline, trade-off analysis, or rejection logic |
| Weak | Unsupported preference, major evidence errors, failure to apply the framework, or failure to address the central dilemma |

#### Decision Quality and Reasoning Quality

Explicitly distinguish the learner’s final choice from the quality of their reasoning. A learner may
select the 100-point option but demonstrate weak performance if the justification is unsupported,
generic, or inconsistent with the evidence. Conversely, a learner may select the 75-point option while
demonstrating strong analytical reasoning if they use the framework and evidence carefully, recognize
the central trade-offs, and explain the uncertainty separating the two strongest options.

Educators should interpret:

- the **option score** as an indicator of decision quality in this case;
- the **roleplay and written justification** as indicators of reasoning quality; and
- the **overall characteristic score** as a broader indication of applied judgment.

### Common Learner Reasoning Patterns

Generate this optional section only when the case contains meaningful, case-specific misconceptions
or predictable reasoning errors not already sufficiently covered in the Key Framework or Scoring and
Performance Interpretation sections.

Include no more than four rows:

| Reasoning pattern | What it looks like in this case | Evidence or framework element overlooked | Facilitator response |
| --- | --- | --- | --- |
| [Misconception or shallow reasoning pattern] | [Observable learner statement or behavior] | [What the learner missed] | [One redirecting question or facilitation move] |

Focus on errors such as overreliance on one metric, treating stakeholder opinion as objective evidence,
applying only one framework dimension, confusing an attractive outcome with an executable strategy,
ignoring dependencies or implementation risk, selecting the strongest option for the wrong reason, or
failing to explain why other options are weaker.

## Other Methods Contract

For methods other than `one-episode-decision-lab`, generate the strongest useful subset of these
sections, based only on structures actually present in the generated case:

- **Discussion Questions** , Four to six open-ended, case-anchored debrief questions.
- **Key Frameworks** , One to three concepts or lenses and where each becomes teachable.
- **Common Pitfalls** , Three to five likely learner mistakes with facilitator guidance.
- **Facilitator Debrief Guide** , A concise run-of-show linking decisions, evidence, viewpoints, and frameworks.
- **Scoring and Characteristics** , A facilitator-language explanation of generated characteristics and observable performance.

If another method contains an explicit evidence ledger plus dilemma-option architecture, also generate
the mandatory `Evidence Debrief Matrix` using the exact ten-column contract above. Do not apply the
Decision Lab’s four-option, progressive-MCQ, AI-roleplay, or `0 / 40 / 75 / 100` assumptions when the
generated case does not contain those structures.
