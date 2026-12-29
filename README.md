# catalog-agent-tools

An opt-in catalog of AI-agent Skills, agents, and development instructions. It complements and selectively adapts upstream [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) workflows.

## Compose a project manifest

Requires [enozunu 0.10.0](https://github.com/tooppoo/enozunu/releases/tag/0.10.0) or later. Select independent sets through one `extends` block rather than copying provider and consumer declarations.

| Manifest | Purpose |
| --- | --- |
| [enozunu/base.kdl](enozunu/base.kdl) | Project-independent collaboration Skills |
| [enozunu/software.kdl](enozunu/software.kdl) | Software development Skills and principles |
| [enozunu/tools/git-kura.kdl](enozunu/tools/git-kura.kdl) | git-kura integration |
| [enozunu/tools/reportage.kdl](enozunu/tools/reportage.kdl) | reportage integration |
| [enozunu/instructions.kdl](enozunu/instructions.kdl) | Optional shared development instructions |
| [enozunu/feedback/cli.kdl](enozunu/feedback/cli.kdl) | Optional CLI feedback collection |
| [enozunu/feedback/skill.kdl](enozunu/feedback/skill.kdl) | Optional Skill feedback collection |

For example, a software project using reportage can declare:

```kdl
enozunu config-version=1 {
  extends {
    git {
      url "https://github.com/tooppoo/catalog-agent-tools"
      branch "main"
      path "enozunu/base.kdl"
    }
    git {
      url "https://github.com/tooppoo/catalog-agent-tools"
      branch "main"
      path "enozunu/software.kdl"
    }
    git {
      url "https://github.com/tooppoo/catalog-agent-tools"
      branch "main"
      path "enozunu/tools/reportage.kdl"
    }
    git {
      url "https://github.com/tooppoo/catalog-agent-tools"
      branch "main"
      path "enozunu/instructions.kdl"
    }
  }
}
```

Each Skill set declares its own providers, selections and usage rules for Claude and Codex. Sets do not implicitly select other sets. The `when` rules require root instruction sources for both targets in the composed manifest. To use only your own instructions, omit `enozunu/instructions.kdl` and declare `provider.instructions` in your project manifest:

```kdl
provider {
  instructions {
    claude {
      local { path "instructions/project.md" }
    }
    codex {
      use-same-instruction "claude"
    }
  }
}
```

The same declaration appends project instructions if the shared instructions are also inherited. Move existing hand-written root instructions into source documents before adoption: enozunu owns the generated files. Commit the root lock file and generated root instructions; use `enozunu summon --update` to refresh mutable sources. Catalog-local references resolve relative to the declaring manifest in its resolved revision.

### Migration

The former monolithic `enozunu/base.kdl` is now a collaboration-only set, with no instruction sources. To retain the former complete selection, extend all seven manifests above, including both tool and feedback manifests. Omit either or both feedback manifests when the consuming environment does not collect those observations. For existing copied or customized manifests, remove the declarations and selections that will be inherited before adding `extends`; inherited definitions cannot be replaced or removed. Select only the tool sets actually used. Replace any direct pstack no-comments provider with the catalog Skill (or inherit the software set). Deselecting a Skill does not prune its generated directory; remove stale artifacts explicitly. Run summon after updating the manifest and source lock; committed provenance is rewritten in version 2.

The [instruction preview workflow](.github/workflows/preview-instructions.yml) validates and materializes representative combinations against the checked-out catalog. Claude removes the upstream `why` and eight pstack principles' `disable-model-invocation: true` setting so they can be selected directly without `poteto-mode`; Codex uses native invocation metadata. Host-level invocation and adherence remain to be evaluated.

The [documentation Skill](common/skills/documentation/SKILL.md) maintains living documentation as a current snapshot. Upstream `why` retrieves historical rationale from the record. The [no-prose Skill](common/skills/no-prose/SKILL.md) is an MIT-licensed adaptation of pstack for agent-facing prose audits and host-independent ablation. It is installed for explicit invocation only; ablation requires an appropriate isolated runner.

The [no-comments Skill](common/skills/no-comments/SKILL.md) is a self-contained MIT-licensed adaptation of pstack for source-code comment review, structural simplification, and constraint enforcement. It replaces the upstream no-comments workflow without requiring pstack agents or other Skills. Existing customized manifests should switch its provider to this catalog.

The [development principles](instructions/base.md) describe the optional approach: minimal design and prose, formal and executable verification, and human review of meaning and assurance.

Existing consumers should migrate `cli-output-design` to `cli-design`, `test-writing` to `property-based-testing` where applicable, and remove selections for retired Skills before updating their source lock. Remove stale generated artifacts explicitly; deselection does not prune them.

The [cli-feedback Skill](common/skills/cli-feedback/SKILL.md) records observations about CLIs themselves, regardless of Skill use; [skill-feedback](common/skills/skill-feedback/SKILL.md) independently records observations about Skill instructions and workflows. Neither is selected by the base set. Extend `enozunu/feedback/cli.kdl` and/or `enozunu/feedback/skill.kdl` independently when feedback collection is wanted and supported by the consuming environment. Both write locally, and have no target registry or external posting. Consuming environments collect against the independent [CLI version 2](common/skills/cli-feedback/references/outbox.md) and [Skill version 1](common/skills/skill-feedback/references/outbox.md) contracts. Legacy CLI-outbox version 1 observations must not be relabeled as CLI observations. Existing consumers should update their source lock, regenerate instructions, explicitly select each desired feedback manifest (or its Skill in customized manifests), and remove stale cli-feedback target registries. Update collectors to distinguish both directories and schemas before enabling ingestion.

The [model-exploration Skill](common/skills/model-exploration/SKILL.md) is opt-in and explicitly invoked only. It uses Alloy and Quint to challenge existing knowledge (incorrect, excessive, or insufficient), with read-only XML/ITF result filters. Select the Skill from `common/skills/model-exploration` in a project manifest; it is not part of the shared default selection. No exploration runs in CI and findings require human decisions before changing authoritative models.
