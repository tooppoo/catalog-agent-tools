---
name: cli-feedback
description: Record noteworthy feedback from ordinary use of Skills, especially CLI-oriented Skills, in a local outbox.
---

When using another Skill, notice concrete behavior that materially helps or hinders the task. At task completion, if another Skill was used, check whether there is useful feedback to record.

Record observations such as:

- Instructions or CLI behavior that saved work, prevented mistakes, or made verification easier.
- Unclear instructions, confusing output or errors, unexpected behavior, or necessary workarounds.
- Specific improvements suggested by actual use.

Record feedback when there is a noteworthy observation; do not invent feedback, investigate solely to produce it, or record routine use with nothing noteworthy. The check is required when applicable, but producing a record is conditional. Do not include secrets, sensitive task data, raw logs, or identifying details of the source project.

Use the actual name of the Skill being evaluated. The script does not maintain a list of targets.

```sh
sh scripts/feedback record <skill-name> "<feedback>"
```

Resolve the script relative to this Skill directory. Example:

```sh
sh scripts/feedback record git-kura "削除完了を確認するために追加操作が必要だった。"
```

The script requires Python 3 and writes one JSON record to the local outbox. It performs no network communication or authentication. A successful record is local only; collection, delivery, retention, and any subsequent analysis belong to the consuming environment.

See [the outbox contract](references/outbox.md) for integration details. Do not inspect previous observations merely to deduplicate them.
