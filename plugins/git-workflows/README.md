# Git Workflows

Portable skills for reviewing Git changes, staging one coherent group, drafting
a commit message, analyzing merge conflicts, rebasing a feature branch, managing
worktrees, and bisecting regressions. They use the Git CLI; no MCP server, hook,
or additional executable is included.

| Skill | Purpose |
| --- | --- |
| `staging-changes` | Stage one coherent group while preserving other work. |
| `writing-commit-messages` | Draft a message from the actual staged changes. |
| `reviewing-git-changes` | Check selected changes for unintended content and validation gaps. |
| `analyzing-merge-conflicts` | Explain conflicts and propose resolutions. |
| `rebase-current-branch` | Rebase a feature branch after confirmation. |
| `use-worktrees` | Manage approved worktrees without automatic cleanup or pushes. |
| `regression-bisect` | Investigate regressions with approved tests in an isolated environment. |

Git has one index, not separate staging areas for each proposed commit. The
staging skill keeps unrelated changes out of the selected group and explains
what remains. Existing staged work is preserved. The message skill describes the
actual staged diff, or clearly labels an unstaged proposal as a draft.

Staging changes modifies the index. Commit creation requires an explicit user
request; pushing requires explicit user direction and confirmation. A request
to stage, draft a message, or prepare a commit does not authorize either.
Rebasing, worktree creation and cleanup, and running historical tests also
require explicit approval. A worktree is not a security sandbox. Inspect the
skills before using them and review staged changes and messages.

The original Git workflow skills were informed by a review of
[AgentKit's Git plugin](https://github.com/redpop/agentkit/tree/8077c90752c328da2740ec0c39b48e01ba05e41d/plugins/ak-git).
They do not require or automatically update from AgentKit. The
`rebase-current-branch`, `use-worktrees`, and `regression-bisect` skills were
adapted from other repositories; their exact sources, revisions, licenses, and
update policies are recorded in
[`MARKETPLACE-UPSTREAM.md`](MARKETPLACE-UPSTREAM.md).

Install `git-workflows` from this marketplace using a supported client. To
update, use that client's marketplace and plugin update commands; test the
updated skills in the target client. See `docs/compatibility.md` for the
clients and versions actually tested.
