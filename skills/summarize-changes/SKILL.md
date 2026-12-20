---
name: summarize-changes
description: Summarize changes in a Git working tree or a user-specified comparison, including important behavior changes and validation.
---

# Summarize changes

1. Determine the requested scope. If none is specified, inspect Git status and
   include staged, unstaged, and untracked changes.
2. Read the relevant diffs, untracked files, and enough surrounding context to
   understand the changes. Do not modify files.
3. Summarize the meaningful behavior changes and any relevant validation
   evidence. Distinguish tests that were run from tests that were not run.
4. Flag important uncertainty or limitations. Do not invent intent, results, or
   changes that are not supported by the evidence.
