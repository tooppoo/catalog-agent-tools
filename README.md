# catalog-agent-tools

An opt-in catalog of AI-agent Skills, agents, and development instructions. It complements upstream [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) rather than reimplementing their workflows.

Use [enozunu/base.kdl](enozunu/base.kdl) as a starting manifest. The manifest enables 14 shared default Skills (six catalog/upstream workflow Skills and eight pstack principles) and root instructions for Claude and Codex. Adapt the selection to each project with [enozunu](https://github.com/tooppoo/enozunu), keeping provider definitions and consumer selections aligned. Coupled pstack workflows require their upstream dependencies and host integration.

The [instruction preview workflow](.github/workflows/preview-instructions.yml) materializes the current configuration and prints both generated root instructions. The base manifest requires enozunu 0.7.0 or later. The Claude consumer removes the eight pstack principles' upstream `disable-model-invocation: true` setting so they can be selected directly without `poteto-mode`; Codex retains its native default invocation policy. Host-level invocation and adherence remain to be evaluated. Core principles are retained in the base instructions during that evaluation.

The [development principles](instructions/base.md) describe the optional approach: minimal design and prose, formal and executable verification, and human review of meaning and assurance.

Existing consumers should migrate `cli-output-design` to `cli-design`, `test-writing` to `property-based-testing` where applicable, and remove selections for retired Skills before updating their source lock. Remove stale generated artifacts explicitly; deselection does not prune them.

The [cli-feedback Skill](common/skills/cli-feedback/SKILL.md) records observations about Skills locally; it does not post externally or maintain a target registry. Consuming environments can implement their own collection and storage against the [version 1 outbox contract](common/skills/cli-feedback/references/outbox.md). Existing consumers should update their source lock, regenerate instructions, and remove any stale cli-feedback target registry from generated artifacts.
