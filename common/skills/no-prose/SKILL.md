---
name: no-prose
description: Audit agent-facing prose, replace enforceable claims with verified structural constraints, and evaluate optional remaining instructions through isolated ablation. Run only on explicit request.
disable-model-invocation: true
---

# No prose

Audit agent-facing text, move enforceable knowledge into verified structure, and evaluate optional instructions rather than accumulating them.

Based on pstack's no-prose skill, distributed under the accompanying [MIT license](LICENSE).

Run this workflow only when explicitly requested. Respect the requested scope and whether the task authorizes edits or only an audit. Default to the repository's agent-facing instructions and documents; exclude unrelated human-facing and historical artifacts.

## 1. Inventory and classify

List agent-facing files in scope, including root instructions, path-scoped rules, skills, and relevant specifications. For multi-file work, record byte sizes before and after. Classify individual claims rather than entire documents:

- Already enforced or reliably recoverable from an authoritative artifact.
- Mechanically enforceable but not yet encoded.
- Irreducible domain knowledge, judgment, or currently applicable intent.
- Optional agent guidance whose utility may be evaluated.

Identify protected requirements, risk and security constraints, acceptance criteria, legal obligations, and information needed for human review. Do not treat these as optional guidance. If classification or authority is uncertain, retain the claim and report the uncertainty.

## 2. Enforce first

Apply the principle of encoding recurring lessons in structure. If the principle-encode-lessons-in-structure skill is available, read and apply it; this workflow is otherwise self-contained.

1. Remove redundant claims only when their meaning remains reliably recoverable, including any discoverability needed to use the authoritative source.
2. Replace enforceable claims with the smallest suitable types, typed interfaces, lints, tests, scripts, or environment controls. Verify the replacement against both a valid case and a real violation at the relevant boundary before removing the prose.
3. Retain the original rule if the replacement is absent, incomplete, or unverified. Never weaken an approved constraint or acceptance criterion to simplify the implementation.
4. Keep irreducible domain knowledge and currently applicable rationale. Move task-specific optional judgment out of always-on instructions into appropriate on-demand or path-scoped resources.

If only protected or irreducible claims remain, stop. If optional prose remains and independent evaluation is feasible within the authorized scope, follow [the ablation protocol](references/ablation.md). Otherwise retain it as unevaluated. An audit-only request produces findings and proposed changes, not edits.

## 3. Decide and report

- Remove optional guidance on the basis of valid, sufficiently informative evidence under a preregistered rule. Inconclusive results, unavailable runners, contamination, and untested claims are not grounds for deletion.
- Preserve protected claims unless equivalent enforcement and human-review information are verified or the responsible human explicitly authorizes a substantive change. Ablation alone cannot justify changing requirements, assurance expectations, or accepted risk.
- Prefer encoding recurring observed failures in structure over adding more instructions.
- Report the scope, classification, edits or proposed edits, enforcement checks, evidence references, retained claims, byte sizes for multi-file work, and any limitations. If ablation ran, report the preregistered decision and actual results; otherwise state why it was not run.
- Keep experiment records in evidence or work-tracking artifacts, not in living documentation. Apply documentation rules to resulting living documents.
