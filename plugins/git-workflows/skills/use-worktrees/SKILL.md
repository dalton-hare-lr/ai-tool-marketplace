---
name: use-worktrees
description: Plan and manage isolated Git worktrees for requested tasks while preserving existing work and requiring approval for cleanup.
---

# Use Git worktrees

Use this skill when a user requests a separate Git worktree or asks about an
existing one. A worktree separates checked-out files, but shares repository
data with other worktrees; it is not a security sandbox.

1. Inspect the repository, current branch and status, and `git worktree list`.
   Identify the purpose, base ref, branch, and destination. Follow the user's
   and repository's conventions; do not assume a location outside the
   workspace is permitted. If a location, base, or branch is ambiguous, ask.
2. Before creating a worktree or branch, show the proposed path and refs and
   obtain explicit user approval. Review any Git hooks that creation can run
   and obtain separate permission before running them. Ensure the path is
   available and the branch is not checked out elsewhere. Create only the
   approved worktree. Verify its path, branch, and status before working in it.
3. Do not copy `.env` files, credentials, or ignored configuration, install
   dependencies, or run hooks or setup scripts without separate permission and
   review. A worktree does not isolate shared services or deployment state.
4. For synchronization, inspect the target refs and both worktrees first.
   Explain whether a merge or rebase is proposed and obtain explicit approval
   before changing history or merging. Do not stash, overwrite, or discard
   work. Pause for user direction on conflicts.
5. Before cleanup, inspect the exact worktree and branch for staged, unstaged,
   untracked, and unpushed work. Report anything at risk. Remove a worktree or
   branch only after the user explicitly approves the specific target; never
   force removal, delete user files, or prune other worktrees. Do not remove the
   current worktree from within it.

Do not commit, push, open a pull request, or merge merely because worktree
work is complete. A push requires explicit user direction and confirmation.
Report the worktree location, branch, remaining changes, and checks performed.
