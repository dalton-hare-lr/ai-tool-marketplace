# Adding tools

Keep the tool's source and installation instructions together. For a portable
agent skill, create `skills/<id>/SKILL.md` using the
[Agent Skills specification](https://agentskills.io/specification). Include any
supporting files in that skill's directory.

Add an entry to the `tools` array in `catalog.json`:

```json
{
  "id": "example-skill",
  "name": "Example Skill",
  "type": "skill",
  "description": "Explain what the skill does and when to use it.",
  "path": "skills/example-skill"
}
```

Use a unique, stable, lowercase hyphenated `id`. The path is relative to the
repository root and must point to the tool's source. `version` at the top level
is the catalog format version, not a tool version.

For each new type, document its prerequisites, installation, supported clients,
and update process alongside its source. MCP servers and IDE extensions have
their own packaging and client configuration requirements; a catalog entry
alone does not make them installable. Do not commit credentials or secrets.
