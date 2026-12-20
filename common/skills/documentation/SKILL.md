---
name: documentation
description: Maintain living repository documentation as an accurate snapshot of the resulting system. Use when creating, updating, reviewing, or removing repository documentation.
---

# Documentation

Living documentation describes the current system, not the history of how it became that system.

## Content

- Record finalized conclusions only. Preserve currently applicable intent, rationale, requirements, constraints, and guarantees that cannot reliably be recovered from authoritative artifacts.
- Prefer generated views and references to authoritative code, models, and evidence over manually duplicating their contents.
- Distinguish specified behavior, implemented behavior, and verified behavior. Never present a future or unverified capability as implemented or verified.
- Do not include intermediate decisions, work progress, rejected alternatives, or descriptions of differences from previous revisions.
- Do not include Issue or PR numbers or links in living documentation as change provenance. Record the related references, when they exist, and material change rationale in the commit message that creates or updates the documentation. Do not invent references.
- Keep unresolved work and deliberation in the issue tracker or other designated work records. Use version control to recover historical context.

## Updates

1. Identify the authoritative sources and the affected documentation.
2. Rewrite affected sections in place to describe only the resulting state. Remove obsolete claims, examples, and references rather than appending corrections to them.
3. Update affected documentation with the change to its source; remove documents that no longer convey useful knowledge.
4. Verify the resulting documentation against its authoritative sources and check for conflicting or superseded statements. Ensure the documentation is understandable without knowing the previous revision.
5. When committing, put related Issue/PR references and material change rationale in the commit message, not the documentation. If commit creation is outside the task scope, supply the proposed commit message to the caller.

## Scope

Apply these rules to living documentation, including design and architecture docs, specifications, READMEs, and agent instructions.

Explicitly historical or time-bound artifacts, such as release notes, migration guides, audit records, historical decision records, and verification evidence, retain their own purpose. Do not erase required attribution, legal notices, normative source references, or material evidence. Do not convert an unresolved decision into a finalized claim.
