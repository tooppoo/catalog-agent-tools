# Alloy exploration

Use the project's Alloy version and native CLI. Inspect the model's signatures, facts, predicates, assertions, and bounds. Do not use an assertion implied by a fact as independent evidence that the fact is desirable.

- Ask whether an unwanted structure is allowed: add a scratch `run` predicate describing it.
- Ask whether a wanted structure is excluded: search for it, then relax specific constraints to identify what excludes it.
- Ask whether a constraint is redundant: remove only that constraint in a scratch copy and search for a model satisfying the remaining constraints and violating the removed expression. UNSAT supports redundancy only within the specified scope (and check that the remaining constraints are satisfiable).
- Compare candidate structures against the same approved requirements and scope. Distinguish genuinely different structures from atom renaming.

Example for Alloy 6.2 (check local help/version first). Use a new output directory and a scratch model, not the original:

```sh
java -jar "$ALLOY_JAR" version
java -jar "$ALLOY_JAR" exec -c Explore -r 3 -t xml -o "$out" "$model"
python3 "$SKILL_DIR/scripts/alloy-result.py" "$instance_xml" --sig this/Review --field owner
```

Set `SKILL_DIR` to this Skill's directory, `out` to a fresh scratch output path, and `model` to the scratch model. Set `instance_xml` to one of the generated XML solution files. Keep the native command's log, exit status, receipt.json and solution files. Check the command, scope, solver, and actual native outcome before interpreting an instance or the absence of one. A missing XML file alone is not UNSAT.

The read-only helper emits JSON for each instance in an Alloy XML document. Use repeated `--sig`, `--field`, or `--skolem` options with exact XML labels to select relevant atoms and tuples; without selectors it emits all three kinds. With any selector, unselected kinds are omitted from the view. IDs and parent IDs distinguish same-named fields, and each instance has its own index and native attributes. An unknown selection is an error, not an empty relation. Empty relations, if present, remain visible. This is a projection, not a structural equivalence test, solver wrapper, or verdict parser. Keep raw XML for omitted information and type details.

Use the native CLI or direct XML/JSON inspection when that is sufficient.

Reference: [Alloy 6.2 CLI](https://alloytools.discourse.group/t/how-do-i-specify-options-to-alloy-6-2-cli-exec-command/538).
