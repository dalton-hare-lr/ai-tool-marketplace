---
name: writing-commit-messages
description: Draft a Git commit message describing the staged changes and respecting the repository's commit conventions.
---

# Write a commit message

Use this skill when asked to write or propose a commit message. Inspect Git
status and the staged diff, including enough context to understand the change.
Do not modify the index, create a commit, or push merely to write a message.

1. Follow applicable repository and user instructions for message format,
   trailers, and length. Check relevant recent history for conventions when
   instructions are silent. Include an issue or ticket identifier only when
   supported by the branch, changes, or user instructions; do not invent one.
2. Describe the actual staged change in a concise subject and add a body when
   it clarifies the purpose or important behavior. Do not claim tests passed
   unless there is evidence. If unrelated staged work needs separate commits,
   explain the grouping issue rather than hiding it in one vague message.
3. If nothing is staged, say so. If useful, draft a message for the explicitly
   selected unstaged changes and label it as a preview, not a staged commit.
   Do not assume the eventual staged contents will match.
4. Return the message and a short scope summary. Create a commit only on an
   explicit user request, after checking the actual staged contents and
   required trailers. Never push without explicit user direction and
   confirmation.
