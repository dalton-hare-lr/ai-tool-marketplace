---
name: regression-bisect
description: Investigate which Git commit introduced a reproducible regression using approved tests and an isolated worktree.
---

# Bisect a regression

Use this skill when asked to find the change that introduced a regression.
Bisect checks out historical revisions and may execute historical code. A Git
worktree separates files but shares repository data and is not a security
sandbox; use an appropriately isolated environment for the code and tests.

1. Establish the observed failure, a reproducible test, and candidate
   known-good and known-bad commits. Verify the endpoints with the same test
   when feasible. Do not assume a passing CI run proves this particular
   behavior was good. Explain uncertainty and stop if a reliable distinction
   cannot be established.
2. Inspect the repository state and check for an existing bisect. Propose a
   dedicated temporary worktree and obtain explicit approval before creating
   it. Preserve all existing work and other worktrees. Do not copy credentials
   or configuration into it without separate permission.
3. Review the proposed test command and any scripts, dependencies, hooks,
   network access, and side effects before execution. Show the user the
   revisions, test, environment, and expected cost; obtain explicit approval
   before running historical code or tests. Do not install dependencies or
   connect to services without separate permission.
4. Run bisect only in the approved worktree. Classify a revision as good or bad
   only when the test establishes that result. For `git bisect run`, use exit
   `0` for good, `1` for the confirmed regression, and `125` for a revision
   that cannot be tested. Handle setup failures, timeouts, missing commands,
   and flaky or inconclusive results as skips or stop for user direction; do
   not accidentally mark them bad. Abort on unexpected errors.
5. Inspect the resulting commit and diff and report the evidence, tested
   endpoints, test command, skips, and limitations. A skipped range, unrelated
   failures, flaky tests, or non-monotonic history can leave the result
   uncertain; do not present a candidate as proven in those cases.
6. When finished or interrupted, restore the bisect state in the dedicated
   worktree without touching another worktree. Keep any useful findings and
   report remaining state. Remove the worktree only after explicit approval of
   the exact target, following `use-worktrees` when available.

Do not automatically modify project files, commit, push, open an issue, or
apply a fix. A push always requires explicit user direction and confirmation.
