---
name: staging-changes
description: Organize and stage an explicitly requested coherent group of Git changes while preserving existing staged and unrelated work.
---

# Stage a coherent change

Use this skill when asked to organize or stage changes for a commit. Git has
one index: separate proposed groups cannot coexist there as separate stages.
Stage one coherent group at a time; leave other groups unstaged and describe
them for later. Do not commit unless explicitly requested, and never push
without explicit user direction and confirmation.

1. Inspect the repository state, staged and unstaged diffs, untracked files,
   and relevant surrounding context. Identify any merge, rebase, or other
   operation in progress and any unresolved entries. Do not stage during an
   unresolved operation; explain the situation and ask how to proceed.
2. Identify related changes and propose a meaningful group and commit subject.
   If the intended group is ambiguous, ask before staging. Respect the user's
   scope and project conventions. Treat existing staged work as the user's:
   if it is unrelated to the requested group, stop and ask how to proceed.
   Never unstage, replace, or commit it without explicit permission.
3. Check for secrets, generated files, unrelated edits, and other unexpected
   content before staging; report concerns without exposing sensitive values.
   If a file contains staged and unstaged changes, do not stage the whole file
   over its existing index content without explicit permission. For mixed
   files, stage only the intended hunks when this can be done safely; otherwise
   leave them unchanged and ask the user. Account for renames and deletions.
4. When staging was requested and the intended group is clear, stage only the
   selected paths or hunks. Do not use blanket staging commands. Reinspect the
   staged diff and status; verify the group contains only the intended changes,
   existing staged work is intact, and unrelated work remains untouched.
   If verification fails, report it and do not silently alter the user's index.
5. Summarize the staged group, remaining groups, checks and limitations.
   Provide a draft message based on the actual staged diff, using the
   `writing-commit-messages` skill when available. Do not imply unstaged
   changes are included.
