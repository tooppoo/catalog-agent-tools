---
name: cli-feedback
description: Record noteworthy feedback arising from ordinary use of designated CLI tools.
---

Record concrete observations that may help improve a CLI, including useful behavior, confusing behavior, workarounds, and ideas for improvement.

- Do not investigate solely to produce observations.
- Do not record anything if there is nothing noteworthy.
- Do not include secrets or sensitive task data.
- Posting sends data to a GitHub Discussion using the current GitHub identity. Follow the user's authorization and the project's external-posting policy; if not authorized, leave feedback unposted.
- Do not review or deduplicate previous observations.

Use the bundled script:

- `sh scripts/feedback list`
- `sh scripts/feedback record <cli target> "<text>"`

Recording is optional and secondary to the primary task.

Example: `sh scripts/feedback record git-kura "削除完了を確認するために追加操作が必要だった。"`
