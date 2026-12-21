---
name: cli-feedback
description: Record noteworthy feedback about command-line interfaces from actual CLI use, with or without a Skill.
---

During ordinary CLI use, notice concrete behavior that materially helps or hinders the task. At task completion, if a CLI was used, check whether there is useful feedback to record. This applies to any CLI, including one used without a Skill.

Consider discoverability, consistency, predictability, composability, machine-readable output, observability, verifiability, recoverability, expressiveness, efficiency, and safety. These are prompts for observation, not mandatory categories or ratings.

Describe what happened, what was useful or problematic, and the concrete consequence for the task. Distinguish observed behavior from suspected causes and optional improvements. Evaluate the CLI itself, not instructions supplied by a Skill or problems attributable only to the environment. If there is also feedback about a Skill, record that separately with skill-feedback when available.

Record noteworthy observations only; do not invent feedback, investigate solely to produce it, or record routine use with nothing noteworthy. The check is required when applicable, but producing a record is conditional. Do not include secrets, sensitive task data, raw logs, command arguments containing project data, or identifying details of the source project.

Use the actual CLI name, not the Skill name. Use the version actually used if already known; do not run extra commands just to obtain it. Optional operation and context describe the generic command/subcommand (without sensitive arguments) and task purpose. Omit unknown or irrelevant values.

```sh
sh scripts/feedback record git-kura "Additional commands were needed to verify removal." --operation "worktree remove" --context "worktree cleanup"
```

Usage: `sh scripts/feedback record [--version VERSION] [--operation OPERATION] [--context CONTEXT] <cli-name> <feedback>`. Resolve the script relative to this Skill directory. Use `--` before positional values if necessary to prevent option parsing.

The script requires Python 3 and writes one JSON record to the local outbox. It performs no network communication or authentication, and has no target registry. Collection, delivery, retention, and analysis belong to the consuming environment.

See [the outbox contract](references/outbox.md). Do not inspect previous observations merely to deduplicate them.
