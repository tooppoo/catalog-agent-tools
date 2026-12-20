# Blinded ablation protocol

Use this protocol to evaluate optional agent-facing instructions, not to determine the validity of requirements or policy. It is independent of the agent host; no particular subagent API, runner, or transcript format is required.

## Feasibility

Proceed only if the available environment can run independent fresh agent sessions, restrict each session to its assigned inputs, capture sufficient execution records to detect contamination, and evaluate the resulting artifacts. Do not start external paid runs or disclose private code, prompts, or logs beyond the authorized scope. If these prerequisites are missing, mark the evaluation as not run and retain the affected guidance.

## Preregister

Freeze the source revision, exact text variants, representative tasks, model and settings, replicate count, deterministic checks, subjective rubric if needed, exclusion criteria, and decision rule before running. Identify the claims to which a decision may apply. Include a negative-control task where extra guidance could impair unrelated work.

Use one or two representative real tasks as a starting point. Compare the full instructions against a domain-only or minimal variant as appropriate; a three-arm full/domain-only/minimal comparison is useful when it isolates the intended effects. Keep protected requirements and task inputs equivalent across arms. Never infer the value of individual claims from a combined removal unless the design isolates those claims. Run at least three fresh replicates per condition for the initial comparison; increase replication when variability makes the decision inconclusive.

Define an acceptable degradation margin, required probe outcomes, and uncertainty handling before execution. A lack of detected improvement is not evidence of equivalence. Only remove optional guidance when the results support the preregistered removal rule, including no material regression on required checks.

## Execute

- Use isolated environments from the same source snapshot, with identical tools, task prompts, settings, and permissions apart from the assigned text. Prevent access to sibling variants, other runs, and history that would reveal the omitted text.
- Give each candidate an organic task prompt without revealing the experiment, other candidates, rubric, or condition. Sanitize identifiers and paths.
- Capture the assigned variant, model/version, execution records, artifact identifiers, and actual file accesses where observable. Check for leaks, unintended extra context, incomplete runs, and manipulation adherence. Record all assigned runs and the reasons for exclusions.
- Grade deterministic behavior first using checks unavailable to candidates. Where subjective assessment matters, use a separate blinded judge, preferably from another model vendor when permitted. Remove condition and model identifiers, counterbalance presentation order, and check verbosity and position bias. Do not substitute an unblinded self-assessment for a blinded judgment.

## Evidence and decision

Record the frozen plan, source and variant identifiers, assigned and completed runs, contamination and exclusions, per-run scores and probe outcomes, medians and spread, byte sizes, and references to sanitized artifacts or logs. Report the all-assigned results before any compliant-run-only analysis. State the verified scope and remaining limitations.

Apply the preregistered rule only to the optional claims actually tested. Retain claims with inconclusive results. A failed probe or compromised comparison blocks removal under this protocol. Record the decision and its evidence in the designated work or evidence record. No evidence file format or runner implementation is mandated by this skill.
