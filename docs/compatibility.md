# Client compatibility

The shared catalog generates marketplace indexes for Copilot, Claude Code, and
OpenAI clients. A generated index is not proof that every client can install or
run every plugin.

| Client | Current status |
| --- | --- |
| GitHub Copilot CLI | Marketplace registration, browsing, and `summarize-changes` installation tested from local and GitHub repositories; `managing-ai-tool-marketplace` installation tested locally. CLI version 1.0.128. |
| VS Code / GitHub Copilot | Portable plugin and marketplace formats prepared; installation not yet tested in VS Code. |
| Claude Code | Marketplace and compatibility manifests prepared; installation not yet tested. |
| Cursor | Portable Agent Plugins format prepared; installation and marketplace import not yet tested. Cursor marketplace options may depend on plan and configuration. |
| OpenAI Codex and ChatGPT | Repository-scoped marketplace index prepared from the documented format; discovery and installation not yet tested. Public directory submission is separate. |

Use `copilot plugin marketplace add dalton-hare-lr/ai-tool-marketplace` and
`copilot plugin install summarize-changes@ai-tool-marketplace` to register and
install via Copilot CLI. For VS Code, add the repository in the Agent
Customizations editor or configure `chat.plugins.marketplaces`; then browse the
marketplace in a compatible Copilot session. Availability depends on client
version and configuration.

The example skill can also be copied manually as described in the README.
Component support is client-specific: the portable Agent Plugins format covers
skills and MCP server configuration, while agents, hooks, and other features
can require client-specific packaging.

References: [VS Code plugin reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference),
[Copilot CLI marketplaces](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-marketplace),
[Claude Code marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace),
[Cursor plugins](https://cursor.com/docs/plugins), and
[OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins).
