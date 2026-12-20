# catalog-agent-tools

An opt-in catalog of AI-agent Skills, agents, and development instructions. It complements and selectively adapts upstream [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) workflows.

Use [enozunu/base.kdl](enozunu/base.kdl) as a starting manifest. The manifest enables 17 shared default Skills (nine catalog/upstream workflow Skills and eight pstack principles) and root instructions for Claude and Codex. Adapt the selection to each project with [enozunu](https://github.com/tooppoo/enozunu), keeping provider definitions and consumer selections aligned. Coupled pstack workflows require their upstream dependencies and host integration.

The [instruction preview workflow](.github/workflows/preview-instructions.yml) materializes the current configuration and prints both generated root instructions. The base manifest requires enozunu 0.7.0 or later. The Claude consumer removes the upstream `why` and eight pstack principles' `disable-model-invocation: true` setting so they can be selected directly without `poteto-mode`; Codex uses native invocation metadata. Host-level invocation and adherence remain to be evaluated. Core principles are retained in the base instructions during that evaluation.

The [documentation Skill](common/skills/documentation/SKILL.md) maintains living documentation as a current snapshot. Upstream `why` retrieves historical rationale from the record. The [no-prose Skill](common/skills/no-prose/SKILL.md) is an MIT-licensed adaptation of pstack for agent-facing prose audits and host-independent ablation. It is installed for explicit invocation only; ablation requires an appropriate isolated runner.

The [development principles](instructions/base.md) describe the optional approach: minimal design and prose, formal and executable verification, and human review of meaning and assurance.

Existing consumers should migrate `cli-output-design` to `cli-design`, `test-writing` to `property-based-testing` where applicable, and remove selections for retired Skills before updating their source lock. Remove stale generated artifacts explicitly; deselection does not prune them.

The [cli-feedback Skill](common/skills/cli-feedback/SKILL.md) records observations about Skills locally; it does not post externally or maintain a target registry. Consuming environments can implement their own collection and storage against the [version 1 outbox contract](common/skills/cli-feedback/references/outbox.md). Existing consumers should update their source lock, regenerate instructions, and remove any stale cli-feedback target registry from generated artifacts.

The [model-exploration Skill](common/skills/model-exploration/SKILL.md) is opt-in and explicitly invoked only. It uses Alloy and Quint to challenge existing knowledge (incorrect, excessive, or insufficient), with read-only XML/ITF result filters. Select the Skill from `common/skills/model-exploration` in a project manifest; it is not part of the shared default selection. No exploration runs in CI and findings require human decisions before changing authoritative models.
