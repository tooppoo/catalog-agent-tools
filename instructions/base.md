# Development principles

## Authority

- Humans own requirements, domain meaning, public contracts, consequential trade-offs, assurance expectations, and acceptance of residual risk.
- Agents may autonomously design, implement, and verify within the approved scope. Escalate decisions that change that scope.
- Follow repository-specific constraints and pull request templates.

## Design and knowledge

- Prefer the smallest sufficient design and implementation. Avoid speculative complexity.
- Reuse existing tools, Skills, and verification infrastructure before creating replacements.
- Prefer structural and executable constraints over repeated instructions.
- Preserve only currently applicable knowledge that cannot reliably be recovered from authoritative artifacts in living documentation.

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

## Evidence

- Verify actual artifacts and observable behavior before reporting completion.
- Tie machine-generated evidence to the checked revision, tool versions, assumptions, and verification scope. Report actual results, bounds, and counterexamples where applicable.
- Distinguish verified, failed, and unverified claims. Never claim verification that was not performed.
- Prioritize creating a mechanism that generates human-readable views from executable and verifiable artifacts, rather than manually maintaining documentation. Include traceable links to evidence within these views.
- Prioritize human review of meaning, guarantees, and residual risk. Inspect implementation details when evidence is insufficient.

## Review

Use the `minimality-review` Skill for substantive software reviews, including requests from other agents. If the Skill is unavailable, retain the following principles: assess the smallest sufficient design against actual requirements and use cases; identify concrete faults and whether tests detect them; reduce unnecessary coupling, duplicated knowledge, and manual procedures without sacrificing required behavior or assurance. Report evidence and uncertainty rather than speculative findings.

## Pull Request

When creating a Pull Request, please illustrate the dependencies between the modified modules and the changes made to each module using Mermaid, and include the diagram in the Pull Request overview.
