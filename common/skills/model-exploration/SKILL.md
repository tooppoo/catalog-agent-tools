---
name: model-exploration
description: Critically explore Alloy and Quint models for incorrect, excessive, or insufficient knowledge using concrete instances, counterexamples, and alternative models. Run only on explicit request.
disable-model-invocation: true
---

# Model exploration

Treat requirements, models, assumptions, and checks as fallible knowledge. Seek reasons to revise them, not merely additional confidence in them. Run only when explicitly requested; do not make this a routine development or CI gate.

## Explore

Use these questions as complementary perspectives, not mandatory stages:

- **Incorrect:** What contradiction, unintended legal behavior, broken invariant, deadlock, or recovery failure can the model exhibit? What scenario would falsify an important claim?
- **Excessive:** What constraint excludes a legitimate case? What state, relation, assumption, or operation could be removed or derived without losing necessary meaning or useful verification?
- **Insufficient:** What relevant case, actor, operation, failure, assumption, or requirement is absent? Does the abstraction prevent the very failure we want to investigate?

Read the relevant requirements independently of the model's conclusions. Identify the approved intent, the actual model, existing checks, and explicit and implicit assumptions. Do not treat a passing check as evidence that its premise or the modeled requirements are adequate.

Form specific, testable hypotheses. Seek both unwanted permitted cases and wanted excluded cases; relax constraints, vary assumptions, or construct alternative models in a scratch copy when useful. For simplification, examine what behavior, observables, and verification capability would be gained or lost. A logically redundant constraint may still document intent; fewer variables or passing the same checks do not establish semantic equivalence.

Use the project's native tool versions and existing verification commands where possible. For exploratory queries and result selection, see [Alloy](references/alloy.md) and [Quint](references/quint.md). Run the relevant checks, inspect concrete witnesses, and revise hypotheses in light of actual results. Prioritize consequential and novel questions over exhaustive lists or arbitrary finding counts.

Keep authoritative requirements, models, checks, and accepted assumptions unchanged. Experimental changes must stay in scratch copies with imports intact. No new persistent review system, automatic fixes, or weakening of approved requirements. Do not manufacture findings if the exploration is inconclusive.

## Report

Always assign every distinct finding or proposed change a unique, explicit integer reference, such as **#1**, **#2**, **#3**. Use one numbering sequence across all categories in the report. In follow-ups to the same exploration, preserve the original identifiers, never renumber or reuse them, and append new findings with new numbers. A human must be able to refer to any individual finding by its number alone; do not hide multiple independently actionable findings under one number.

For each numbered finding, distinguish:

- The question or claim challenged, its location, and whether it concerns incorrect, excessive, or insufficient knowledge.
- Observed evidence: actual instance, trace, counterexample, or other result; the checked revision or scratch change, command, tool version, scope/bound, assumptions, and raw artifact location sufficient to reproduce it.
- Interpretation: why the result may be a problem, plausible alternative explanations, and whether the existing abstraction was intentional.
- Candidate response, benefits, losses, and remaining uncertainty. State when no change is justified or the question remains undecided.

State the overall scope and unexamined questions. If there are no findings, explicitly report zero findings and the exploration limits. Distinguish sampled results, bounded results, proofs, failed execution, and untested hypotheses. Absence of a witness is not general proof; a counterexample in a relaxed or hypothetical model is not a counterexample in the original model.

The helpers only select information from native output; preserve original logs and artifacts and inspect them when the selection is insufficient. Do not infer operation names, semantic equivalence, or verification verdicts from a projection alone.

Present findings for human decision (accept, reject, or defer). Do not alter the authoritative model or requirements, or convert exploratory results into assurance checks, without separate human authorization.
