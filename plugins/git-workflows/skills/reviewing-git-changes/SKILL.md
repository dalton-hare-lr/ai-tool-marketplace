---
name: reviewing-git-changes
description: Review a selected Git change for unintended content, potential secrets, and validation gaps before staging or committing.
---

# Review Git changes

Use this skill for a pre-stage or pre-commit review. Establish the requested
scope and distinguish staged, unstaged, and untracked changes; inspect the
relevant content and surrounding context without changing files or the index.

Look for unrelated changes, conflict markers, accidental debug or generated
files, possible credentials or private data, and validation gaps. Use available
repository checks or secret-scanning tools when appropriate; do not expose
suspected secret values. Report concrete findings and paths, distinguish
checks run from checks not run, and do not claim a scan passed if unavailable.
If the group is mixed, suggest a coherent split; do not unstage anything.

Do not commit or push as part of this review. A later commit requires an
explicit request, and any push requires explicit user direction and confirmation.
