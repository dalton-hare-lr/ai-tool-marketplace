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
| CLI | OpenCode | OpenCode v2 documents loading skill directories from configured local paths; v1 documents copying skills into discovery locations. Discovery, execution, and updates have not been tested with this repository. This is skill loading, not marketplace plugin installation. |
| GUI | Microsoft 365 Copilot | Microsoft documents uploading individual skills to Copilot Chat or a declarative agent. This repository's skills and uploads have not been tested; access, plan, administrator policy, and execution capabilities may differ. |
| Model provider | Ollama | Ollama can provide models to OpenCode, which loads skills; neither this integration nor skill execution has been tested. Ollama itself is not a marketplace client in this workflow. |
| GUI | Microsoft Copilot (consumer) | Investigating: direct skill upload or marketplace support for personal accounts has not been established or tested. Microsoft 365 Copilot documentation does not establish consumer support. |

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

### OpenCode and Ollama

Clone this repository and review the desired skills. OpenCode v2 documents local
skill source directories configured in `opencode.json`. For example, merge
these entries into the existing configuration, replacing the paths with the
absolute path to your clone (do not overwrite existing configuration):

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": [
    "/absolute/path/to/ai-tool-marketplace/plugins/summarize-changes/skills",
    "/absolute/path/to/ai-tool-marketplace/plugins/git-workflows/skills",
    "/absolute/path/to/ai-tool-marketplace/plugins/managing-ai-tool-marketplace/skills"
  ]
}
```

OpenCode discovers individual skills, not this repository's plugin bundles.
The paths reference the live clone; updates require pulling and reviewing
changes in that clone. Existing skill sources and permissions still apply, and
other sources may define the same skill name. Alternatively, copy a complete
skill directory into `.opencode/skills/` in your project without overwriting an
existing skill, preserving applicable licenses and notices; a copy must be
updated separately. The documented v1 approach uses discovery locations
such as `.opencode/skills/`, rather than the v2 configuration shown above.
These approaches have not been tested in OpenCode.

Ollama documents `ollama launch opencode` for using an Ollama model with
OpenCode without overwriting its configuration. Configure skill sources in
OpenCode as above; Ollama supplies the model, not skill discovery or plugin
installation. Model capabilities, permissions, and behavior vary. This
combination has not been tested.

### Microsoft Copilot

For Microsoft 365 Copilot, Microsoft documents uploading an individual
`SKILL.md` or skill ZIP to Copilot Chat, and uploading a skill ZIP to an Agent
Builder declarative agent. A ZIP must have `SKILL.md` at its root, with any
required supporting files and notices. Follow Microsoft's current instructions
for plan, policy, file, and size requirements. Review the skill and its license
before upload. These are individual skill imports, not a connection to this
marketplace; updates require a separate reviewed upload. Copilot Chat skill
availability is plan-dependent, and Agent Builder has its own requirements.
Neither path has been tested with this repository.

These Git-oriented and marketplace-management skills assume access to
repositories, Git, files, or tools that a Microsoft Copilot surface may not
provide. Uploading instructions does not grant those capabilities. Consumer
Microsoft Copilot is a separate surface; a compatible upload or marketplace
path for personal accounts has not been confirmed.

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
[OpenCode skills](https://opencode.ai/docs/skills/),
[Ollama with OpenCode](https://docs.ollama.com/integrations/opencode),
[Microsoft 365 Copilot Chat skills](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot),
[Microsoft 365 Agent Builder skills](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-skills),
[ChatGPT skills and plugins](https://learn.chatgpt.com/docs/skills-and-plugins),
[OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), and
[ChatGPT plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).
