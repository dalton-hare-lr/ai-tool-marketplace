# Client compatibility

The shared catalog generates marketplace indexes for Copilot, Claude Code, and
OpenAI clients. A generated index is not proof that every client can install or
run every plugin.

| Client | Current status |
| --- | --- |
| GitHub Copilot CLI | Marketplace registration, browsing, and installation of both plugins tested from local and GitHub repositories using CLI 1.0.128. |
| VS Code / GitHub Copilot | Portable plugin and marketplace formats prepared; installation not yet tested in VS Code. |
| Claude Code | Marketplace and management plugin validated; local registration, installation, and discovery of both management skills tested with Claude Code 2.1.353. Validation reported missing marketplace description and plugin authors. Public plugin-directory submission checks also flag the missing license. |
| Cursor | Portable Agent Plugins format prepared; installation and marketplace import not yet tested. Cursor marketplace options may depend on plan and configuration. |
| OpenAI Codex and ChatGPT | Repository-scoped marketplace index prepared from the documented format; discovery and installation not yet tested. Public directory submission is separate. |

Use `copilot plugin marketplace add dalton-hare-lr/ai-tool-marketplace` and
`copilot plugin install summarize-changes@ai-tool-marketplace` to register and
install via Copilot CLI. For VS Code, add the repository in the Agent
Customizations editor or configure `chat.plugins.marketplaces`; then browse the
marketplace in a compatible Copilot session. Availability depends on client
version and configuration.

For Claude Code, register the repository with
`claude plugin marketplace add dalton-hare-lr/ai-tool-marketplace`, then run
`claude plugin install managing-ai-tool-marketplace@ai-tool-marketplace`.
GitHub-source installation has not yet been verified in Claude Code.

The example skill can also be copied manually as described in the README.
Component support is client-specific: the portable Agent Plugins format covers
skills and MCP server configuration, while agents, hooks, and other features
can require client-specific packaging.

References: [VS Code plugin reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference),
[Copilot CLI marketplaces](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-marketplace),
[Claude Code marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace),
[Cursor plugins](https://cursor.com/docs/plugins), and
[OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins).
