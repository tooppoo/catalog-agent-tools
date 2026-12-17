---
name: property-based-testing
description: Design, implement, and review property-based tests for implementation behavior, stateful operation sequences, and conformance to independent specifications; reproduce and explain counterexamples.
---

# Property-based testing

Prefer property-based tests when a meaningful property holds over a range of inputs or operation sequences. Use the project's existing language-native framework; add a dependency only when necessary and within the approved scope.

1. Identify the requirement or authoritative specification and the public behavior under test. State the property, input domain, preconditions, expected result, and exclusions. Use example-based tests when they express a specific requirement or regression more clearly.
2. Choose an independent oracle: a simple reference model, a formal specification, a mathematical invariant, or a metamorphic relation such as round-trip, idempotence, or ordering. Do not compute expected results by duplicating the implementation under test. If a reference model is used, identify the projection between model and implementation.
3. Generate meaningful valid and invalid inputs, boundary values, and stateful sequences when appropriate. Avoid excessive filtering, vacuous implications, and generators that never reach the relevant state. Check important cases are reachable.
4. Exercise the actual implementation at a meaningful interface. Isolate persistent or external side effects. Keep the harness small and avoid mocks that hide the behavior being verified.
5. Run the tests. Establish that the property can fail by reproducing a known defect or checking a deliberate, isolated violation when practical. Restore the original implementation after the check. Do not weaken properties to achieve a passing result.
6. Preserve reproducibility: record framework/version, generation configuration, seed or replay data when available, the minimized counterexample, and the run outcome. Report actual run counts when available, not intended counts.

## Review evidence

Link each property to its requirement/specification and implementation target. State the property in domain terms, the checked input domain and assumptions, the actual result, counterexamples, and exclusions. Prefer existing machine-readable test reports or generate evidence from the runner, not from manually asserted success. A passing property-based test is finite evidence, not a mathematical proof. A model-based test is evidence of conformance only for the exercised cases and the stated projection.
