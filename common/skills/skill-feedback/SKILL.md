---
name: skill-feedback
description: Record noteworthy feedback about the instructions, knowledge, and workflows of Skills from actual use.
---

During ordinary use of another Skill, notice concrete aspects of its instructions, examples, reference material, workflow, or integration with other Skills that materially help or hinder the task. At task completion, if another Skill was used, check whether there is useful feedback to record.

Describe what was useful or unclear, the concrete consequence, and any improvement suggested by actual use. Distinguish observations from suspected causes. Evaluate the Skill itself, including Skills that use no CLI. Feedback about a CLI's own interface or behavior belongs separately to cli-feedback when available.

Record noteworthy observations only; do not invent feedback, investigate solely to produce it, or record routine use with nothing noteworthy. The check is required when applicable, but producing a record is conditional. Do not include secrets, sensitive task data, raw logs, or identifying details of the source project.

Use the actual Skill name being evaluated. The script does not maintain a list of targets.

```sh
sh scripts/feedback record git-kura "The Skill omitted the procedure for verifying worktree removal."
```

Resolve the script relative to this Skill directory. The script requires Python 3 and writes one JSON record to the local outbox. It performs no network communication or authentication. Collection, delivery, retention, and analysis belong to the consuming environment.

See [the outbox contract](references/outbox.md). Do not inspect previous observations merely to deduplicate them.
