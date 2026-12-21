---
name: analyzing-merge-conflicts
description: Analyze Git merge or rebase conflicts, explain both sides, and propose a safe resolution without changing files.
---

# Analyze Git conflicts

Inspect the Git operation and unmerged paths. For each conflict, identify the
base and both sides when available, explain the intended changes and any
rename, delete, or semantic conflict, and describe uncertainty. During a
rebase, verify what Git means by each side rather than assuming labels.

Recommend a resolution that preserves the relevant intent and identify
decisions needing the user. Do not edit, stage, abort, continue, or conclude
the operation unless explicitly asked. If asked to resolve, preserve unrelated
work, explain material tradeoffs, and run appropriate validation; report
anything unverified. Do not commit automatically or push without explicit user
direction and confirmation.
