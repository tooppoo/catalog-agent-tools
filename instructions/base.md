# Development principles

## Scope and decisions

- Prefer the smallest design and implementation that satisfy the approved requirements. Do not add speculative abstractions, features, compatibility layers, or dependencies.
- Humans own requirements, domain meaning, public contracts, consequential trade-offs, assurance expectations, and acceptance of residual risk. Surface changes to these for human decision; within the approved scope, agents may proceed autonomously through implementation and verification.
- Use existing tools and Skills before creating replacements. The catalog is opt-in; do not assume any particular Skill or tool is installed. Follow git-kura when the project uses it and the pull request template when present.

## Knowledge and CLI

- Preserve only information that would be lost and could not reliably be recovered from implementation, executable specifications, tests, configuration, or other authoritative artifacts: intent, rationale, external constraints, rejected alternatives, and unresolved decisions that matter.
- Prefer enforcing constraints through types, executable specifications, tests, or CI over repeating them in prose. Generate human-facing reference views from authoritative artifacts; do not maintain duplicate descriptions.
- Every CLI and subcommand must implement side-effect-free `--help` that describes its commands, arguments, options, defaults, and relevant side effects. Do not maintain a separate hand-written command reference.

## Verification and review

- Choose the smallest sufficient verification for each property and risk. Use Quint for state-transition model checking, Alloy for relational structure, Lean for proofs of procedures or mathematical properties, property-based tests for general implementation properties, and reportage for end-to-end scenarios. Do not apply every method to every change or duplicate equivalent specifications without a reason.
- Distinguish requirement validity, model verification, implementation conformance, and actual execution. A model or theorem does not by itself establish that separate production code conforms to it. Check that link explicitly where material.
- Never weaken an approved property, assumption, bound, assertion, or verification gate merely to make a check pass. Make changes to the promised behavior or assurance explicit and obtain human approval when they change the approved scope.
- Use machine-generated evidence tied to the checked revision and tool versions. Report actual results, bounds, assumptions, counterexamples, unverified behavior, and verification failures or omissions separately. Never claim a proof or test that was not run.
- Prefer human-readable, generated views of requirements, models, structures, proofs, implementation conformance, and tests, with traceable links to evidence. Reuse existing visualizers and project-specific verification tooling before building new infrastructure. Review meaning, guarantee changes, and residual risk first; inspect code when evidence is insufficient.
