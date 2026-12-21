# AI Tool Marketplace

A client-neutral home for reusable AI tools. The initial catalog contains
an example agent skill; it can grow to include prompts, MCP servers, and other
integrations as their installation and compatibility details are documented.

This repository and its contents are public. Do not commit secrets or private
information.

The repository is licensed under the [MIT License](LICENSE).

## Browse the catalog

See [`catalog.json`](catalog.json) for the source of the website catalog and
generated client marketplace indexes. Each entry points to an installable plugin
in this repository. The source catalog is repository-specific; client indexes
and plugin manifests use the respective client formats.

| Tool | Type | Description |
| --- | --- | --- |
| [summarize-changes](plugins/summarize-changes/) | Agent skill | Summarize changes in a working tree or a specified comparison. |
| [git-workflows](plugins/git-workflows/) | Agent skills | Review and stage Git changes, draft commit messages, manage worktrees, and investigate regressions. |
| [managing-ai-tool-marketplace](plugins/managing-ai-tool-marketplace/) | Agent skills | Create and import plugins and skills and maintain marketplace client compatibility. |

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

- **Clients:** VS Code/GitHub Copilot, Cursor, Claude Code, OpenAI Codex,
  ChatGPT, OpenCode, Microsoft 365 Copilot, and consumer Microsoft Copilot.
  Ollama can supply models to a compatible client such as OpenCode. See
  [client compatibility](docs/compatibility.md) for limitations and what has
  actually been tested.
- **Roadmap:** Verify marketplace and plugin support in Claude's desktop and web
  interfaces; see the [Claude GUI compatibility roadmap](docs/compatibility.md#compatibility-roadmap-claude-gui).
- **Formats:** Agent skills, prompts and instructions, MCP servers, and IDE
  extensions. The example skill is available above; the others are candidates.

## Marketplace website

The static website lives in `site/` and reads the root `catalog.json`. It includes
a [client compatibility page](https://dalton-hare-lr.github.io/ai-tool-marketplace/compatibility.html)
and a [glossary of marketplace concepts](https://dalton-hare-lr.github.io/ai-tool-marketplace/glossary.html).
The [architecture page](https://dalton-hare-lr.github.io/ai-tool-marketplace/architecture.html)
explains how the repository's catalog, plugins, and components fit together.
The [workflows page](https://dalton-hare-lr.github.io/ai-tool-marketplace/workflows.html)
illustrates how new and imported plugins reach the marketplace.
To preview the site locally from the repository root, stage the public files in
a temporary directory and serve them:

```sh
site_dir="$(mktemp -d)"
cp -R site/. "$site_dir/"
cp catalog.json "$site_dir/catalog.json"
cp LICENSE "$site_dir/LICENSE"
python3 -m http.server 8000 --directory "$site_dir"
```

Open `http://localhost:8000/`. Stop the server with Ctrl+C and remove the
temporary directory when finished.

The GitHub Pages workflow publishes only `site/`, `catalog.json`, and `LICENSE`.
The entire repository is also publicly accessible on GitHub. Pages must be
configured to use GitHub Actions.
To enable deployment, select **GitHub Actions** under **Settings → Pages →
Build and deployment → Source**. If the initial workflow ran before Pages was
configured, run **Publish marketplace** from the repository's Actions tab.

## Install a plugin

For GitHub Copilot CLI, register the marketplace and install the plugins you
need:

```sh
copilot plugin marketplace add dalton-hare-lr/ai-tool-marketplace
copilot plugin install summarize-changes@ai-tool-marketplace
copilot plugin install git-workflows@ai-tool-marketplace
copilot plugin install managing-ai-tool-marketplace@ai-tool-marketplace
```

For Claude Code:

```sh
claude plugin marketplace add dalton-hare-lr/ai-tool-marketplace
claude plugin install git-workflows@ai-tool-marketplace
claude plugin install managing-ai-tool-marketplace@ai-tool-marketplace
```

In VS Code, add `dalton-hare-lr/ai-tool-marketplace` in the Agent
Customizations editor's marketplace settings, then browse for
`summarize-changes`. Plugin availability depends on the selected agent and
client configuration. See [client compatibility](docs/compatibility.md) for
other clients and testing status.

For ChatGPT desktop, OpenAI documents repository-scoped marketplaces. Clone
this repository, make it available as a project in a supported desktop client,
restart the app, and look for **AI Tool Marketplace** in the Plugins Directory.
Browse and install the desired plugin. This flow has not yet been tested with
this repository, and availability may depend on the client and account. See
[OpenAI's packaging guide](https://developers.openai.com/plugins/build/plugins).
This local marketplace is separate from ChatGPT's public plugin directory.

For Cursor, the repository provides a Cursor marketplace index and portable
plugins. Eligible teams can try importing this repository from **Dashboard →
Plugins & MCPs → Team Marketplaces → Add Marketplace → Import from Repo**.
Alternatively, Cursor documents copying an entire plugin into
`~/.cursor/plugins/local/<plugin-name>/` and reloading the editor. For example,
copy `plugins/summarize-changes/` from a clone to
`~/.cursor/plugins/local/summarize-changes/`. Do not overwrite an existing
plugin; local imports may be restricted by policy.
Neither method has been tested with this repository. Cursor's public
marketplace is separate and requires submission and review.
See [Cursor's plugin documentation](https://cursor.com/docs/plugins).

OpenCode v2 can be configured to load individual skills directly from a clone;
v1 documents copying skills to discovery locations.
Ollama can provide a model to OpenCode. Microsoft 365 Copilot documents
uploading individual skills rather than connecting this marketplace. These
paths have not been tested; consumer Microsoft Copilot support remains
unconfirmed. See [client compatibility](docs/compatibility.md) for setup,
permissions, and limitations.

## Copy the skill manually

Clone the repository:

```sh
git clone https://github.com/dalton-hare-lr/ai-tool-marketplace.git
```

Copy the entire skill directory into a supported location in the project where
you want to use it. For example, from that project's root, replace
`/path/to/ai-tool-marketplace` with the clone's path:

```sh
mkdir -p .agents/skills
cp -R /path/to/ai-tool-marketplace/plugins/summarize-changes/skills/summarize-changes .agents/skills/
cp /path/to/ai-tool-marketplace/plugins/summarize-changes/LICENSE .agents/skills/summarize-changes/LICENSE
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
guidelines. The management plugin includes `creating-plugins` and
`importing-plugins` skills for new and upstream-sourced plugins respectively.
Review tool instructions and code before installing or running them.
Keep credentials out of this repository, including MCP configuration examples.

This starter does not provide automatic updates, MCP hosting, or IDE extensions.
