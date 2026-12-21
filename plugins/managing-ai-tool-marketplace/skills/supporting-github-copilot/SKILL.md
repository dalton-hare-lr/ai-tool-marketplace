---
name: supporting-github-copilot
description: Maintain GitHub Copilot plugin compatibility for the AI Tool Marketplace, including catalog generation, marketplace installation, validation, and deployment.
---

# Support GitHub Copilot

Use this skill when adding or maintaining GitHub Copilot compatibility for the
AI Tool Marketplace. Work in the marketplace repository and check its current
files and client documentation before making changes.

## What is supported

- Agent plugins bundle related components; they are not VS Code extensions.
  Portable Agent Plugins use a root `plugin.json`, discover skills in
  `skills/<name>/SKILL.md`, and discover MCP configuration in root `mcp.json`.
  Copilot-specific components belong in the documented `com.github.copilot`
  namespace. Do not assume every client supports every component.
- Copilot CLI 1.0.128 has registered and browsed this marketplace and installed
  `summarize-changes` and `managing-ai-tool-marketplace` from local and GitHub
  sources. Version 0.6.0 of the management plugin was installed from a local
  live source and reported six skills. The new creation and import workflows
  have not been exercised. This is evidence for those plugins and that CLI
  version, not for other plugins or clients.
- VS Code / GitHub Copilot has documented plugin and marketplace support, but
  installation from this repository has not been verified there. Consult
  `docs/compatibility.md` and record new results with the client version and
  scope tested. Do not claim VS Code support solely from a CLI test.

## Maintain the marketplace

1. Read `catalog.json`, `docs/adding-tools.md`, and the target plugin. The
   catalog is the maintained source for the public website, client marketplace
   indexes, and basic plugin manifests.
2. Keep each plugin in `plugins/<plugin-id>/` and each skill in that plugin's
   `skills/<skill-name>/SKILL.md`. Plugin and skill names can differ. Use a
   unique, stable, lowercase, hyphenated plugin ID and document its requirements
   and expected access. Catalog permissions describe access; they do not enforce
   a sandbox.
3. Edit catalog metadata and plugin source, not generated manifests. For
   Copilot-specific manifest settings, use the `com.github.copilot` entry under
   the catalog's `extensions` object. Review the current client reference before
   adding agents, hooks, MCP servers, or other executable integrations.
4. From the repository root, regenerate and check the outputs:

   ```sh
   python3 scripts/sync_catalog.py
   python3 scripts/sync_catalog.py --check
   python3 -m unittest discover -s tests
   ```

   Include the resulting indexes and manifests with the source changes.
   `.github/plugin/marketplace.json` is the Copilot marketplace index; the
   generator also updates the Claude, Cursor, and OpenAI indexes and plugin manifests.
   The website reads `catalog.json`. Increment plugin versions when publishing
   updates, and test discovery, installation, and updates in each claimed client.

## Verify Copilot installation

The marketplace is named `ai-tool-marketplace`; installed plugins use the
`<plugin-id>@ai-tool-marketplace` identity. For a user who wants a persistent
installation, register the marketplace if it is not already registered, then
browse and install the desired plugin. For example:

```sh
copilot plugin marketplace add dalton-hare-lr/ai-tool-marketplace
copilot plugin marketplace browse ai-tool-marketplace
copilot plugin install managing-ai-tool-marketplace@ai-tool-marketplace
```

For automated checks, use an isolated temporary home and set both `COPILOT_HOME`
and `COPILOT_CACHE_HOME` as well as `HOME` and the XDG directories. Otherwise,
the CLI may modify the user's actual plugin configuration. Register the local
repository path to test uncommitted changes; installing from GitHub tests only
the published revision. Clean up only the temporary test directory. Do not
change the user's installed plugins or marketplaces without their permission.

In VS Code, users can add the repository in the Agent Customizations editor or
configure `chat.plugins.marketplaces`, then browse and install in a compatible
Copilot session. Availability depends on the client version, selected agent,
and organization policy. Verify these steps in VS Code before claiming they work
for a particular release.

## Publishing and safety

The repository is public. Do not commit credentials, private data, or sensitive
configuration; review scripts, hooks, and MCP commands before running them.
Catalog metadata does not grant permissions. Do not change repository visibility
or publish a site without the user's approval.

The Pages workflow publishes only `site/`, `catalog.json`, and `LICENSE`,
although all repository files are publicly accessible on GitHub. Verify workflow
and deployment results after publishing. Some earlier runs returned
`action_required` without starting jobs and succeeded after a manual rerun; the
cause was not established. Report a failed or unverified deployment rather than
claiming success.

## References

- [VS Code agent plugin reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference)
- [GitHub Copilot CLI plugin and marketplace reference](https://docs.github.com/en/copilot/reference/plugin-and-marketplace-reference)
- [GitHub Copilot CLI marketplace installation](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)
- [Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md)
