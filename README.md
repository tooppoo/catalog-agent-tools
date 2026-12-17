# catalog-agent-tools

An opt-in catalog of AI-agent Skills, agents, and development instructions. It complements upstream [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) rather than reimplementing their workflows.

Use [enozunu/base.kdl](enozunu/base.kdl) as a starting manifest. The manifest enables shared default Skills (`grilling`, `cli-design`, `property-based-testing`, and `reportage`) and root instructions for Claude and Codex. Adapt the selection to each project with [enozunu](https://github.com/tooppoo/enozunu); the catalog is not an install-all bundle. Coupled pstack workflows require their upstream dependencies and host integration.

The [development principles](instructions/base.md) describe the optional approach: minimal design and prose, formal and executable verification, and human review of meaning and assurance.

Existing consumers should migrate `cli-output-design` to `cli-design`, `test-writing` to `property-based-testing` where applicable, and remove selections for retired Skills before updating their source lock. Remove stale generated artifacts explicitly; deselection does not prune them.
