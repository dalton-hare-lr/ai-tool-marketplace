# Client compatibility

The shared catalog generates marketplace indexes for Copilot, Claude Code,
Cursor, and OpenAI clients. A generated index is not proof that every client
can install or run every plugin.

When updating these statuses, also update the marketplace site's
[`compatibility.html`](../site/compatibility.html).

| Interface | Client | Current status |
| --- | --- | --- |
| CLI | GitHub Copilot CLI | Marketplace registration, browsing, and installation of the original two plugins tested from local and GitHub repositories using CLI 1.0.128. Management plugin 0.6.0 and Git Workflows 0.3.0 were installed from a local live source, reporting six and seven skills respectively. |
| CLI | Claude Code CLI | Marketplace and management plugin validated; local and GitHub registration, installation, and discovery of the two management skills then available tested with Claude Code 2.1.353. The newer ChatGPT and Cursor skills have not been tested. Directory-profile validation passes with MIT licenses; warnings remain for the marketplace description, plugin authors, and icons. |
| CLI | OpenAI Codex CLI | Repository-scoped marketplace index prepared from the documented format; discovery and installation have not yet been tested in Codex CLI. |
| CLI | Cursor CLI | Portable plugins and a Cursor marketplace index are prepared; local loading and skill discovery have not been tested in Cursor CLI. |
| GUI | VS Code / GitHub Copilot | Portable plugin and marketplace formats prepared; installation not yet tested in VS Code. |
| GUI | Claude desktop / web | Planned: marketplace registration, plugin installation, skill discovery and updates have not been tested in Claude Code desktop, Cowork, or web chat. Component support and access differ by surface. |
| GUI | Cursor editor | Portable plugins and a Cursor marketplace index are prepared; local loading and team marketplace import have not been tested. Marketplace options may depend on plan and configuration. |
| GUI | ChatGPT desktop / web | Repository-scoped marketplace index and portable plugin manifests prepared for the documented desktop format. Discovery, installation, skill use, and updates have not been tested in ChatGPT; web uploads are also untested. Public directory submission is separate. |

A CLI can also be interactive. Status applies to the specific interface and
version tested, not automatically to other surfaces of the same product. The
creation and import skills have not been tested by carrying out their
workflows. Git Workflows 0.3.0 and management plugin 0.6.0 have not been tested
in other clients, and the Git workflows have not been exercised. Git Workflows
0.3.1 and management plugin 0.7.0 have not yet been tested in a client.

## Compatibility roadmap: Claude GUI

- Check account, plan, workspace policy, and current plugin requirements for
  Claude Code desktop, Claude Cowork, and web chat separately.
- For each available surface, test adding this marketplace, installing a
  plugin, discovering and using its skills, and updating it. Record the client
  version or surface, plugin version, account conditions, and results.
- Document component limitations and update the status above and on the
  website only for the surfaces actually verified. A Claude Code CLI test does
  not establish GUI compatibility.

## Installation

Use `copilot plugin marketplace add dalton-hare-lr/ai-tool-marketplace` and
`copilot plugin install summarize-changes@ai-tool-marketplace` to register and
install via Copilot CLI. For VS Code, add the repository in the Agent
Customizations editor or configure `chat.plugins.marketplaces`; then browse the
marketplace in a compatible Copilot session. Availability depends on client
version and configuration.

For Claude Code, register the repository with
`claude plugin marketplace add dalton-hare-lr/ai-tool-marketplace`, then run
`claude plugin install managing-ai-tool-marketplace@ai-tool-marketplace`.

For ChatGPT desktop, clone this repository and make it available as a project.
OpenAI documents restarting the app and selecting a repository marketplace in the
Plugins Directory; try **AI Tool Marketplace** there. This path remains
unverified for this repository and may depend on the client and account. Web
plugin or skill uploads are separate options and have not been tested here.
Plugin skills do not grant access to local repositories, Git, or Python.

For Cursor, eligible teams can try importing this repository from **Dashboard →
Plugins & MCPs → Team Marketplaces → Add Marketplace → Import from Repo**.
Cursor also documents copying a complete plugin directory to
`~/.cursor/plugins/local/<plugin-name>/` and reloading the editor. For example,
copy `plugins/summarize-changes/` from a clone to
`~/.cursor/plugins/local/summarize-changes/`. Do not overwrite an existing
installation. Local imports may be restricted by organization policy, and
neither path has been tested with this repository.
Cursor's public marketplace requires a separate submission and review.

The example skill can also be copied manually as described in the README.
Component support is client-specific: the portable Agent Plugins format covers
skills and MCP server configuration, while agents, hooks, and other features
can require client-specific packaging.

Installation references: [VS Code agent plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins),
[Copilot CLI marketplaces and plugins](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing),
[Claude Code plugins](https://code.claude.com/docs/en/plugins/install),
[Claude plugins on desktop and web](https://support.claude.com/en/articles/13837440-use-plugins-in-claude),
[Claude Code desktop](https://code.claude.com/docs/en/desktop),
[Cursor plugins](https://cursor.com/docs/plugins),
[Codex plugin installation example](https://developers.openai.com/learn/developers-codex-plugin),
[ChatGPT skills and plugins](https://learn.chatgpt.com/docs/skills-and-plugins),
[OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), and
[ChatGPT plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).
