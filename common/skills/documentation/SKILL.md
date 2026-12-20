---
name: documentation
description: Maintain living repository documentation as an accurate snapshot of the resulting system. Use when creating, updating, reviewing, or removing repository documentation.
---

# Documentation

Living documentation describes the current system, not the history of how it became that system.

## Content

- Record finalized conclusions only. Preserve currently applicable intent, rationale, requirements, constraints, and guarantees that cannot reliably be recovered from authoritative artifacts.
- Use mechanically generated views and references to authoritative code, models, and evidence instead of manually duplicating their contents. If a necessary view does not exist, prioritize implementing the reusable mechanism that generates it from the authoritative artifacts over writing documentation or manually assembling a view. If generation is blocked, report the blocker rather than substituting a manually maintained description.
- Determine behavior status exclusively from authoritative artifacts:
  - Specified: the behavior is defined in the specification model.
  - Implemented: the corresponding implementation code exists in the revision under consideration.
  - Verified: applicable automated tests or formal verification checks have passed for that revision, within their actual scope.
- Do not record these behavior statuses in living documentation, even when they are known. Derive them from the authoritative artifacts and expose them through generated views when needed. The existence of code does not establish correctness or verification; missing evidence must not be treated as a passing result.
- Do not include intermediate decisions, investigation steps, work progress, rejected alternatives, or descriptions of differences from previous revisions. Record the relevant intermediate process in the commit message for the resulting change, not in living documentation.
- Do not include Issue or PR numbers or links in living documentation as change provenance. Record the related references, when they exist, and material change rationale in the commit message that creates or updates the documentation. Do not invent references.
- Keep outstanding work and unresolved decisions in the issue tracker or other designated work records. Use commit messages and version control to recover the process and history of completed changes.

## Updates

1. Identify the authoritative sources, required views, and affected documentation. Implement any missing view-generation mechanism before writing prose that would duplicate those sources.
2. Rewrite affected sections in place to describe only the resulting state. Remove obsolete claims, examples, and references rather than appending corrections to them.
3. Update affected documentation with the change to its source; remove documents that no longer convey useful knowledge.
4. Verify the resulting documentation against its authoritative sources and check for conflicting or superseded statements. Ensure the documentation is understandable without knowing the previous revision.
5. When committing, put the relevant intermediate process, related Issue/PR references, and material change rationale in the commit message, not the documentation. If commit creation is outside the task scope, supply the proposed commit message to the caller.

## Scope

Apply these rules to living documentation, including design and architecture docs, specifications, READMEs, and agent instructions.

Explicitly historical or time-bound artifacts, such as release notes, migration guides, audit records, historical decision records, and verification evidence, retain their own purpose. Do not erase required attribution, legal notices, normative source references, or material evidence. Do not convert an unresolved decision into a finalized claim.
