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

## Running candidate list

This is a discovery list, not a list of tools already available for installation.
Add candidates as they come up; move a tool into the catalog only when its
source, requirements, and usage are documented.

### Capabilities used in creating this repository

| Capability | Tools used | Candidate to explore |
| --- | --- | --- |
| GitHub operations | Repository creation, reference display, `gh`, `git` | Repository management and publishing |
| Local development | Bash, `apply_patch`, Python | File editing, commands, and validation |
| Research | Web search; web fetch attempts failed | Search and page retrieval |
| Agent interaction | User questions, tool discovery, parallel tool calls | Interactive workflows and orchestration |

These are capabilities observed in this conversation, not necessarily
standalone tools that can be downloaded or redistributed. Some depend on the
host environment.

### Clients and tool formats to investigate

- **Clients:** VS Code/GitHub Copilot, Cursor, Claude Code, OpenAI Codex, and
  ChatGPT. These were discussed, not run as part of setting up this repository.
- **Formats:** Agent skills, prompts and instructions, MCP servers, and IDE
  extensions. The example skill is available above; the others are candidates.

## Marketplace website

The static website lives in `site/` and reads the root `catalog.json`. To preview
it locally from the repository root, stage the public files in a temporary
directory and serve them:

```sh
site_dir="$(mktemp -d)"
cp -R site/. "$site_dir/"
cp catalog.json "$site_dir/catalog.json"
python3 -m http.server 8000 --directory "$site_dir"
```

Open `http://localhost:8000/`. Stop the server with Ctrl+C and remove the
temporary directory when finished.

The GitHub Pages workflow publishes only `site/` and `catalog.json`; both are
public on the published site even while this repository is private. Never put
secrets or private information in either. Links to the repository require the
viewer to have GitHub access. Publishing from a private repository requires an
eligible GitHub plan and Pages configured to use GitHub Actions.
To enable deployment, select **GitHub Actions** under **Settings → Pages →
Build and deployment → Source**. If the initial workflow ran before Pages was
configured, run **Publish marketplace** from the repository's Actions tab.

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
