# AI Tool Marketplace

A private, client-neutral home for reusable AI tools. The initial catalog contains
an example agent skill; it can grow to include prompts, MCP servers, and other
integrations as their installation and compatibility details are documented.

## Browse the catalog

See [`catalog.json`](catalog.json) for the machine-readable index. Each entry
points to the tool's source in this repository. The catalog is a simple
repository-specific format, not a standardized marketplace API.

| Tool | Type | Description |
| --- | --- | --- |
| [summarize-changes](skills/summarize-changes/SKILL.md) | Agent skill | Summarize changes in a working tree or a specified comparison. |

## Use a skill

Clone this private repository using an account with access:

```sh
git clone https://github.com/dalton-hare-lr/ai-tool-marketplace.git
```

Copy the entire skill directory into a supported location in the project where
you want to use it. For example, from that project's root, replace
`/path/to/ai-tool-marketplace` with the clone's path:

```sh
mkdir -p .agents/skills
cp -R /path/to/ai-tool-marketplace/skills/summarize-changes .agents/skills/
```

Use this example only if the destination does not already exist; copying over an
existing skill may overwrite files. VS Code's local Copilot agent, Cursor, and
Codex recognize `.agents/skills/` in supported configurations. For Claude Code,
copy the skill to `.claude/skills/` instead. Consult the current client
documentation for discovery, enablement, and any differences between local and
cloud sessions:

- [VS Code agent skills](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Cursor skills](https://cursor.com/help/customization/skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenAI Codex skills](https://developers.openai.com/codex/skills)

Ask the agent to summarize your changes, or invoke the skill using the client's
own interface if supported. Skills are instructions, not executable installers,
and clients decide when and how to use them. A copied skill is a snapshot: pull
updates in the marketplace clone, review them, and update the installed copy.
Check for obsolete files as well as additions when updating.

ChatGPT and other GPT-based products are separate clients from Codex. This
repository does not automatically connect to them; their integrations, access
requirements, and available tool formats depend on the product.

## Add tools

See [Adding tools](docs/adding-tools.md) for the catalog format and contribution
guidelines. Review tool instructions and code before installing or running them.
Keep credentials out of this repository, including MCP configuration examples.

This starter does not yet provide a package registry, marketplace website,
automatic updates, MCP hosting, or IDE extensions.
