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

When reviewing code at the request of another AI agent, please focus on the following perspectives:

- Minimality of the design and implementation relative to the requirements and use cases, and suppression of over-engineering or over-implementation.
- Searching for error cases that can actually be detected through boundary values, decision tables, and mutation testing, as well as the presence of test implementations capable of detecting them.
- Eliminating duplication between documentation and implementation. Prioritize the implementation and include only references in the documentation.
- Proposing scripts or commands for procedure manuals.
- Searching for edge cases and corner cases based on actual requirements and use cases, rather than assumptions.
- Considering structuring when there are multiple conditional branches or combinations:
  - Table Driven Design
  - Strategy Pattern
  - Composite Pattern
  - Decorator Pattern
  - Visitor Pattern
  - Bridge Pattern
  - Lazy Binding
    - Changing from function calls to method calls
    - Ad hoc polymorphism
- Considering structuring when dependencies or calls between modules are complex:
  - Mediator Pattern
  - Facade Pattern
- Checking for duplication with surrounding implementations and considering countermeasures:
  - Creating common helpers
  - Automatic and bulk generation by implementing code generators
  - Building internal DSLs

## Pull Request

When creating a Pull Request, please illustrate the dependencies between the modified modules and the changes made to each module using Mermaid, and include the diagram in the Pull Request overview.
