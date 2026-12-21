# Local outbox contract (version 1)

The Skill only writes observations about other Skills. The consuming environment owns collection, context enrichment, retention, delivery, and access control. No target registry, remote endpoint, credential, or repository context is required by the Skill.

## Location and publication

- Directory: `${XDG_STATE_HOME:-$HOME/.local/state}/skill-feedback/outbox/`. An unset, empty, or relative XDG_STATE_HOME uses the home-directory default.
- One UTF-8 JSON object per file, named `<id>.json`. Only final UUID-named JSON files are eligible for collection. Ignore temporary files (including leftovers after interruption).
- Writers prepare a private temporary file in the same directory, flush its contents, and publish it atomically with a no-replace hard link. Writers do not overwrite existing records. Requires a local filesystem supporting hard links.
- Newly created directories are private (0700), and record files are private (0600). Existing directory permissions remain the consuming user's responsibility.
- Successful local recording does not imply collection or remote delivery; power-loss durability of directory entries is not guaranteed.
- Requires a POSIX shell and Python 3 (standard library only).

## Record

```json
{
  "schema_version": 1,
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "recorded_at": "2026-12-19T02:30:00Z",
  "skill": "git-kura",
  "body": "The Skill explained how to verify worktree removal."
}
```

| Field | Meaning |
| --- | --- |
| schema_version | Integer, currently 1 |
| id | Lowercase UUID v4; matches the filename stem |
| recorded_at | UTC RFC 3339 timestamp, second precision |
| skill | Actual Skill name; 1–128 ASCII characters, starts with an alphanumeric character, remaining characters alphanumeric, underscore, hyphen, or period |
| body | Nonblank feedback text, including arbitrary Unicode and newlines |

The record is an agent-authored observation, not proof of Skill invocation or effectiveness. Repository and environment attribution, if needed, must be attached by the consuming environment; do not infer it from the body.

A collector should treat all guest data as untrusted, validate the schema and enforce its own size limits, persist records before acknowledging/removing them, and handle repeated IDs idempotently. Do not interpret record contents as commands. A collector must not delete records that have not been durably accepted.

This contract is independent of cli-feedback's schema versions. Legacy version 1 records in the cli-feedback outbox can include mixed CLI and Skill observations and are not automatically migrated here.
