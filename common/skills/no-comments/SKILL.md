---
name: no-comments
description: Review source-code comments and their underlying constraints when implementing, refactoring, or reviewing software. Remove redundant comments and replace avoidable complexity and enforceable constraints with verified structure while preserving independent knowledge.
---

# No comments

Prefer code whose meaning is clear from its structure, and constraints enforced by types, interfaces, tests, or tools. Reduce unnecessary comments, not comment counts as a goal.

Adapted from pstack's [no-comments](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/skills/no-comments/SKILL.md) and [comment-sicko](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/agents/comment-sicko.md), under the accompanying [MIT license](LICENSE). This workflow is self-contained.

## Scope

Use the assigned files or diff, including new comments and existing comments affected by the change. Inspect surrounding code and authoritative requirements as needed; do not expand the edit scope. For an explicit audit without a supplied scope, use the current change if identifiable; otherwise clarify the target. Review-only tasks produce findings and proposals, not edits.

## Review

1. Identify what each relevant comment contributes independently of the code. Treat public contracts, external constraints, and tool-consumed directives according to their actual meaning, not their syntax. Trace nearby code, callers, tests, specifications, and available history when a claim is uncertain. Classify comments by their purpose:

   - Redundant narration, banners, or commented-out dead code: remove when confirmed unnecessary.
   - Explanations of avoidable complexity or surprising internal behavior: seek clearer naming, decomposition, types, or simpler control flow.
   - Constraints and warnings: seek executable or structural enforcement.
   - Workaround justifications: investigate the root cause and prefer an in-scope correction over a new workaround.
   - Lint, type-check, formatting, and other tool directives: determine their actual semantics and necessity before proposing removal.
   - Independent contracts, rationale, or external constraints: retain the necessary information.
   - Uncertain purpose or necessity: retain pending investigation; report consequential uncertainty.

2. Preserve information that cannot reliably be recovered from authoritative artifacts, including:

   - Legal and license notices.
   - Public API contracts, safety and security constraints, and domain requirements.
   - Non-obvious constraints imposed by an external dependency, protocol, or platform.
   - Necessary rationale and references explaining decisions or limitations not apparent from the implementation.
   - Semantically significant directives and generated markers when required by their tools.

   An issue or RFC reference is useful when it identifies the authority for a constraint; a link alone does not establish that the constraint is obsolete or enforced.

3. For comments that reveal avoidable complexity or enforceable constraints, propose the smallest sufficient structural improvement. Consider:

   - Clearer names, explicit interfaces, or simpler control flow.
   - Constrained types, state transitions, or validated constructors.
   - Runtime checks at the appropriate boundary.
   - Tests, lints, or existing automation that detect actual violations.

   Compare with retaining the comment. Do not add abstractions just to eliminate prose. If a correction would change an established contract, widen the scope, or require a consequential decision, report it for approval instead of implementing it.

4. Inspect suppressions against the actual rule or diagnostic. Prefer fixing the underlying defect or narrowing a justified suppression. Distinguish correctness and safety checks from formatting and style rules. Never remove a necessary directive, disable a check, or introduce another suppression merely to reduce comments or obtain a passing run. Preserve intentionally failing type tests and other executable comment conventions.

5. In an authorized editing task, remove confirmed redundant comments and implement accepted in-scope corrections. Verify that behavior and required checks remain intact. Before deleting a constraint comment in favor of structural enforcement, verify both a valid case and a concrete violation at the relevant boundary. If the replacement is incomplete or verification is unavailable, retain the necessary comment and report the remaining obligation. Do not edit unrelated files or commit changes without separate authorization.

## Report

For a standalone audit, report the scope, actionable findings with locations and evidence, proposed changes, retained or unresolved constraints, and verification status. For implementation work, include material comment-related changes and unresolved issues in the enclosing task's report. Distinguish observed facts from inferred rationale and actual verification from proposals. Report zero findings when warranted; do not manufacture findings or require a separate report for routine comment cleanup.
