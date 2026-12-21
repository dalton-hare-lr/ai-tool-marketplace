# Imported skills

## rebase-current-branch

- **Source repository:** https://github.com/github/awesome-copilot
- **Source path:** `skills/rebase-current-branch/SKILL.md`
- **Local path:** `skills/rebase-current-branch/SKILL.md`
- **Imported commit:** `ff621dadd3b03a0494ee6cc1ed6a51972288839f`
- **Version:** Upstream does not declare a skill version; the commit above is
  the source version.
- **Local package version at import:** 0.2.0; see `plugin.json` for the current
  package version.
- **Tracking policy:** `main` branch; no release or tag selected.
- **License:** MIT, copyright GitHub, Inc.; the upstream license is included at
  `skills/rebase-current-branch/LICENSE`.
- **Upstream license path:** `LICENSE` at the source repository root.
- **Local changes:** Require explicit confirmation before rebasing and before
  resolving, staging, continuing, or aborting conflicts; clarify that the
  quick path is available only after inspection and confirmation.

To check for updates, resolve upstream `main` and compare it with the imported
commit, including changes to the skill path and applicable license. Report
whether the skill itself changed and ask before importing a new revision.
Review the new source, license, local adaptations, and client compatibility;
record the new commit only after the update is complete. Checks are on request
or during import, not scheduled.

## use-worktrees

- **Source repository:** https://github.com/maxedapps/agent-skills
- **Source path:** `skills/use-worktrees/SKILL.md`
- **Local path:** `skills/use-worktrees/SKILL.md`
- **Imported commit:** `469637126b43f66a8b314251c6240bb78a0335b5`
- **Version:** Upstream does not declare a skill version; the commit above is
  the source version.
- **Local package version at import:** 0.3.0; see `plugin.json` for the current
  package version.
- **Tracking policy:** `main` branch; no release or tag selected.
- **License:** MIT, copyright Maximilian Schwarzmüller; the upstream license
  is included at `skills/use-worktrees/LICENSE`.
- **Upstream license path:** `LICENSE` at the source repository root.
- **Local changes:** Rewritten for user-selected locations and explicit approval
  of creation, synchronization, and cleanup. Removed automatic pushes, PR
  creation, environment-file copying, tool-specific pane setup, and cleanup.

## regression-bisect

- **Source repository:** https://github.com/jmagly/aiwg
- **Source path:** `agentic/code/frameworks/sdlc-complete/skills/regression-bisect/SKILL.md`
- **Local path:** `skills/regression-bisect/SKILL.md`
- **Imported commit:** `a2d16f0199c0a96dd76a622e96d32677d4805654`
- **Version:** Upstream does not declare a skill version; the commit above is
  the source version.
- **Local package version at import:** 0.3.0; see `plugin.json` for the current
  package version.
- **Tracking policy:** `main` branch; no release or tag selected.
- **License:** MIT, copyright Joe Magly; the upstream license is included at
  `skills/regression-bisect/LICENSE`.
- **Upstream license path:** `LICENSE` at the source repository root.
- **Local changes:** Rewritten without framework-specific agents, paths, or
  automatic reports. Added approval and isolation guidance, explicit handling
  of inconclusive revisions, and `125` skip semantics for bisect tests.

For either skill, use the same on-request update procedure above, checking its
own repository, tracked branch, source path, and license. Preserve and review
the local adaptations before importing a new revision.
