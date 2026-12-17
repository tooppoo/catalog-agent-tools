# Development principles

## Authority

- Humans own requirements, domain meaning, public contracts, consequential trade-offs, assurance expectations, and acceptance of residual risk.
- Agents may autonomously design, implement, and verify within the approved scope. Escalate decisions that change that scope.
- Follow repository-specific constraints and pull request templates.

## Design and knowledge

- Prefer the smallest sufficient design and implementation. Avoid speculative complexity.
- Reuse existing tools, Skills, and verification infrastructure before creating replacements.
- Prefer structural and executable constraints over repeated instructions.
- Preserve only knowledge that cannot reliably be recovered from authoritative artifacts: intent, rationale, external constraints, rejected alternatives, and unresolved decisions.

## Verification

- Choose the smallest sufficient verification according to the property, risk, and required assurance:
  - Quint for state transitions and behavioral models.
  - Alloy for relational structures and structural invariants.
  - Lean for mathematical properties and procedure correctness.
  - Property-based testing for general implementation properties and model conformance.
  - Reportage for end-to-end behavior.
- Do not apply every method to every change or duplicate equivalent specifications without a reason.
- Distinguish requirement validity, model verification, implementation conformance, and actual execution. Verify the links between them where material.
- Never weaken approved requirements, properties, assumptions, bounds, or verification gates merely to pass a check.

## Evidence and review

- Verify actual artifacts and observable behavior before reporting completion.
- Tie machine-generated evidence to the checked revision, tool versions, assumptions, and verification scope. Report actual results, bounds, and counterexamples where applicable.
- Distinguish verified, failed, and unverified claims. Never claim verification that was not performed.
- Prefer human-readable views generated from authoritative artifacts over manually maintained descriptions, with traceable links to evidence.
- Prioritize human review of meaning, guarantees, and residual risk. Inspect implementation details when evidence is insufficient.
