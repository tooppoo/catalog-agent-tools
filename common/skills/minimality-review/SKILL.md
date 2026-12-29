---
name: minimality-review
description: Review requirements, design, implementation, tests, and documentation for the smallest sufficient behavior and verification burden, using concrete evidence. Use for substantive software reviews, including reviews requested by other agents.
---

# Minimality review

Use when explicitly requested or when a substantive software review is part of the assigned task, including agent-to-agent reviews. Do not initiate unrelated reviews merely because code is being edited or tests are being run. Review the supplied PR, diff, files, design, or repository scope; inspect surrounding implementations, callers, tests, and contracts as needed. If no scope is supplied, use the current change when identifiable; otherwise ask for the target. Do not silently expand the review to unrelated work.

## Objective

Minimize required behavior, independent decisions, state, duplicated knowledge, verification obligations, and manual work, while preserving established requirements, public contracts, safety, security, data integrity, and required assurance. Fewer lines, branches, or test cases alone do not establish improvement.

Prefer deletion, reuse, consolidation, and simplification before restructuring or addition. Check whether behavior is necessary before proposing tests for it. Do not invent use cases, impose hypothetical future extensibility, or manufacture findings.

## Review

The numbered steps are review obligations subject to applicability. Nested technique and fault lists are non-exhaustive prompts for consideration, not mandatory patterns or separate reporting requirements. Consider relevant candidates and report only evidence-backed findings.

1. Identify the actual requirements, use cases, constraints, and authoritative sources independently of the implementation. Trace the target to its revision/snapshot. Distinguish confirmed contracts from inferred or unresolved intent; surface consequential ambiguity as a requirement question rather than an implementation defect. Do not assume undocumented behavior can safely be removed.
2. Inspect features, configuration, abstractions, states, dependencies, fallback behavior, and error paths. Identify what can be removed, derived, reused, or constrained structurally without losing required behavior. Compare with keeping the current design.
3. Search surrounding code by purpose and responsibility, not merely syntax. Consolidate duplicated domain rules, knowledge, and operations when they have the same authority and reason to change. Preserve independent contracts, test oracles, legitimate isolation, and distinct responsibilities even if their implementations look alike. Account for added coupling, migration, and interface costs. For repeated authoritative knowledge or recurring domain structure, consider the following candidates. Prefer the simplest sufficient existing mechanism; account for the maintenance and verification burden of any new abstraction or generator and preserve independent test oracles.

   - Shared helpers
   - Declarative data
   - Code generation
   - Internal DSLs

4. For multiple conditions, identify feasible decision-table rows, equivalence classes, invariants, state transitions, and interactions. Seek designs that reduce independent verification obligations. Compare multiple concrete alternatives where useful. Show what becomes impossible or independently verifiable and what dispatch, ordering, composition, and integration checks remain. A pattern or function split alone is not a reduction; do not assume independence or eliminate combinations without justification. Consider:

   - Table-driven design
   - Strategy
   - Composite
   - Decorator
   - Visitor
   - Bridge
   - Polymorphic dispatch (where supported by the language)
     - Method-based dispatch
     - Ad hoc polymorphism
   - State machines
   - Constrained types
   - Normalization
   - Pure functions
   - Simpler direct code

5. Inspect dependency and invocation relationships between modules for unnecessary coupling, circular dependencies, excessive fan-out, duplicated coordination rules, and leaked implementation details. Do not merely relocate complexity behind a new interface; account for coordination, ordering, and integration checks that remain. Consider the following candidates where they reduce independent decisions, change propagation, or verification obligations:

   - Mediator
   - Facade
   - Explicit orchestration
   - Simpler dependency structures

6. Derive concrete fault models from established requirements and reachable scenarios. Identify the trigger and required observable result. For each consequential candidate, inspect the actual assertions, inputs, and exercised behavior to see whether existing tests would distinguish it. Do not equate coverage, a test name, or a passing baseline with fault detection. Unreachable/equivalent faults need a rationale; unknown reachability remains uncertain. Consider:

   - Boundary values (including equality)
   - Decision-table mistakes
   - State/transition errors
   - Removed guards
   - Wrong results
   - Error propagation
   - Missing effects
   - Other meaningful mutations

7. Prefer the project's existing tools and smallest relevant verification. If safe and practical, establish a passing baseline and run targeted mutation or other checks in isolated scratch copies; do not alter the reviewed working tree, install dependencies, contact external systems, or weaken checks without authorization. Record actual command, scope, baseline, outcome, and evidence location. A mutant build failure, unrelated failure, timeout, or failed baseline is inconclusive unless it demonstrably detects the specified fault under the contract. Distinguish an observed defect, an empirically detected/undetected mutation, and a static assessment. Never claim execution that did not occur.
8. Evaluate the minimum sufficient test suite against concrete faults and required assurance. Remove tests of unnecessary behavior only when that behavior can safely go. Compare fault-detection ability, diagnostics, regression value, oracle independence, cost, and residual risk. Retain necessary interface/composition checks. A shared mutation result does not prove two tests equivalent. Do not add PBT or a pattern merely to satisfy a checklist; do not copy the implementation into the oracle. Consider where beneficial:

   - Consolidating overlapping cases
   - Parameterized tests
   - Independent properties
   - Metamorphic relations
   - Property-based testing (PBT) with meaningful generators and shrinking

9. Review documentation and procedures. For facts derivable from implementation, schemas, manifests, help, or executable examples, prefer references or generated views to duplicate prose. Preserve independent requirements, guarantees, rationale, constraints, legal notices, and user-oriented guidance not recoverable from implementation. Replace repeated mechanical steps with existing commands, scripts, or task-runner targets where worthwhile; preserve human decisions and approvals. Do not propose a new wrapper if an existing command suffices.

## Output contract

These rules govern the review deliverable, including when the review is invoked as part of a larger task. In that case, provide the JSON report to the caller as an intermediate result; follow the enclosing task's output contract for its final response.

Read [schemas/review.schema.json](schemas/review.schema.json) before producing the report; [examples/review.json](examples/review.json) is an illustrative example, not observed evidence.

Produce exactly one JSON document conforming to the schema. If the user provides an output path, write the JSON there and report only the path and validation status; do not overwrite an unrelated file. Otherwise return raw JSON without fences, prose, or a duplicate summary. Use the user's requested language for free text; use schema-defined keys and enum values unchanged.

Record every review check's actual status and the reason for incomplete or inapplicable checks. Completed means examined, not proved correct. Report zero findings when warranted. Keep one independently actionable finding per ID; assign short report-local IDs once. Preserve IDs in revisions to the same report and never reuse them for different findings. Resolve every reference, use ordered inclusive line ranges, and identify the actual revision and any dirty/non-Git snapshot limitations. Do not invent locations, commands, results, or requirement sources.

Keep facts, interpretation, proposed change, and uncertainty distinct. Link every finding to relevant requirements or a concrete unresolved requirement question, and to observed evidence. Severity reflects actual consequence, not style. Include alternatives, reductions, fault models, and verification obligations only when informative; omit unused optional fields. For each fault, distinguish static assessment from executed verification, and justify reachability/equivalence claims. Keep the report concise; reference evidence rather than copying code or logs. Do not include secrets.

Use an available existing Draft 2020-12 validator if possible; check unique IDs, reference resolution, line ordering, requirement applicability, and evidence semantics separately. If unavailable, check the structure manually and do not claim schema validation. Fix only invalid output fields. Do not modify the review target, commit, post a review, or create persistent verification infrastructure without separate authorization. Report generation and authorized isolated experiments are the only intended writes. No mandatory runtime, renderer, or external service.
