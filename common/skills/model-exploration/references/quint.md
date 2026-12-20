# Quint exploration

Use the project's Quint version, backend, module, initial action, step action, and bounds. Read the actual transition system; a missing transition or state may prevent an important scenario from being explored at all.

- Seek an unwanted reachable state: introduce a scratch invariant negating the target state and ask for a counterexample. For sampling, an observation may also be useful. Interpret the result according to the question, not simply as pass/fail.
- Seek broken invariants, deadlocks, races, failed operations, or recovery paths. Add only the actors, failure choices, and interleavings needed to test the hypothesis, recording the changed assumptions.
- Ask whether one state component is derivable from others: seek two reachable states with equal proposed sources but different target values. Sampled traces can refute derivability; finding no such pair in samples cannot establish it. A bounded two-execution model must allow independently reachable states, including paths of different lengths.
- For simplification, compare relevant behavior and observations, not merely the number of fields or the same set of passing checks.

Example (check local help/version first):

```sh
quint --version
quint verify "$model" --invariant=notTarget --max-steps=10 --out-itf="$out/trace.itf.json"
quint run "$model" --max-samples=10 --max-steps=10 --seed=123 --out-itf="$out/trace_{seq}.itf.json"
python3 "$SKILL_DIR/scripts/quint-result.py" "$trace" --select /s/body --select /s/revision --changes-only
```

Set `SKILL_DIR` to this Skill's directory, `model` to the scratch model defining the query, `out` to a fresh scratch directory, and `trace` to a generated ITF file. Use native flags as supported by the project's version; include explicit module/init/step and backend flags where needed. Keep the native logs, exit status, backend, bounds, seed, and raw traces. A violation of `notTarget` is a witness to the target; parse/type errors, timeouts, and absent traces are not witnesses. Simulation is sampling, not exhaustive verification.

The read-only helper selects state values by JSON Pointer (e.g. `/s/body`, or `/x` for a top-level variable; use `~1` for slash and `~0` for tilde in names). Repeat `--select` for multiple paths. With no selectors, it projects the top-level state variables, excluding `#meta`. Use `--changes-only` to show the first state and subsequent changed selected values, retaining original step positions; unchanged steps are omitted. Equality here is raw JSON-value equality, not semantic equality of ITF sets, maps, or other encoded values. Invalid or missing paths are errors. A native state index is preserved when available; operation names are not inferred. Raw ITF values remain encoded, and raw traces remain unchanged.

Use `jq` or the native trace viewer instead when sufficient. Compare traces by explicitly corresponding states or observations rather than assuming equal step numbers mean equal operations.

Reference: [Quint CLI](https://quint.sh/docs/quint).
