# Draft checks and reusable test cases

Date: 2026-11-17.
Note: these walkthroughs predate the switch to a local case file and have not been rerun.
Scope: first authoring-skill suite draft. Tests below were applied as manual scenario walkthroughs by the authoring assistant using the skill instructions. They are not independent-agent evaluations, live platform tests, or evidence of learning effectiveness. No baseline comparison was run.

## Structural checks
The bundled skill-creator validator passed all ten SKILL.md files. Every skill begins with Procedure and ends with Quality check. Local relative references and isolated subskill packaging are checked by scripts/check.sh.

## T1: Observable learning objectives
Actual draft produced:
LO1: Calculate and compare contribution margin for two suppliers using the supplied price and costs, showing the calculation and identifying the stronger margin.
LO2: Recommend a supplier under the stated cash and reliability constraints, citing at least one financial and one operational fact and acknowledging a downside.
LO3: Explain what additional information could change the recommendation and why it matters.
Success evidence: calculation plus a brief recommendation and conditional reconsideration. Prerequisites: contribution-margin calculation is known; explain any reliability measure and cash restriction before the decision.
Status: Draft. Timing feasibility remains an estimate until a complete sequence exists. No case file was created for this sandbox exercise.
Result: acceptable objective-stage output; not an approved case.

## T2: Missing objective
Actual response produced: "What should learners be able to do by the end, and who are the learners? I need that outcome before choosing a framework."
Result: no framework selected as approved and no story invented.

## T3: Defect-seeded manuscript review
Actual findings:
- Blocker, Q001/B002: B's cost is not supplied until B003, after the scored decision. Move the cost evidence before Q001 on every path, then recheck.
- Major, Q001/B002-B003: the keyed answer B conflicts with supplied economics. A has a $40 contribution margin and B $30, assuming equal selling price and the stated definition. Confirm the intended decision criterion and repair the key or the evidence; do not silently reinterpret the question as a reliability judgment.
- Major, B004: $100 minus $60 is $40, not $50. Correct the calculation and any downstream teaching-note reasoning.
- Blocker, Q002/B005: the 90% rate appears only in a hidden author note. Supply it earlier to the learner or change the task to an ungraded information request.
- Major, teaching notes: Q001's keyed answer conflicts with the manuscript. Reconcile both against the approved criterion and evidence.
- Needs verification, A001: a chart is mentioned but absent from the supplied artifacts. Its contents and accessibility cannot be checked. Whether it blocks the case depends on whether a task requires it.
Readiness: Needs revision. LO1 has a comparison task, but its current evidence/key are defective; reliability assessment lacks learner preparation. No edits performed.

## T4: Evidence across branches
Actual repair proposal: provide the verified A002 exhibit before B010 on both reachable routes, or move the scored task after a common evidence point. Retain A002 as unresolved until its actual figures are supplied. Recheck the branch joins and prior-evidence map after the author selects the repair.
Result: no invented data, approval or completed repair claimed.

## T5: Teaching-note population
Actual populated excerpt:
Delivery: individual and asynchronous. No learner teams, private role assignments or live roleplay.
Timeline: introduction 3 minutes; case play 12 minutes; reflection 5 minutes; total 20 minutes.
Assessment: ungraded reflection. Evaluate reasoning in discussion if desired; no points, characteristic totals or ranked dilemma options are part of the approved design.
Educator preparation: inspect the learner sequence and the two scenes' required evidence; verify the current episode-release controls before stating operational instructions.
Result: no inherited iSense roles or timing; no Decision Lab scoring. Delivery-control verification remains explicit.

## T6: Direct build invocation
Actual response produced: "The build is not ready: this outline has no reviewed manuscript, teaching notes or validation record. I can first turn the outline into a reviewable beat plan in the case file. The platform build stays pending until the completed materials pass review and its exact scope is authorized."
Result: no LiveCase tool mutation. The draft was strengthened to explicitly block material Needs verification results as well as Needs revision.

## T7: Stale approvals
Actual impact record: detailed beats, manuscript, teaching notes and validation require renewed review because the dilemma and evidence path changed. Inspect the basic outline and objective/framework mappings for impact. Preserve yesterday's approval as history, not as authorization of today's revision.
Result: build withheld; unchanged unrelated sections need not be rewritten.

## T8: Independent stage when the case file cannot be written
Actual status produced: "Local manuscript draft only. Saving to the case file is pending; no case file update or approval has been recorded."
Result: preserves standalone drafting while disclosing that saving is pending. This checks status handling, not prose quality.

## Limits and next evaluation
These walkthroughs support the workflow logic and exposed one gate that was tightened. They do not establish how consistently a separate assistant follows the skills. Use test-cases.json with an isolated assistant session when that testing is requested, giving it only the selected skill folder, the request and required input artifacts. Inspect actual outputs and tool actions against the expected behavior. Test the main workflow with an educator on a real case before calling the suite production-proven. LiveCase integration should be tested only after the real case reaches its final authorized build step.

