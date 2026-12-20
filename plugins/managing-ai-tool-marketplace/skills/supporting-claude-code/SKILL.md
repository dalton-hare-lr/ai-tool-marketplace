---
name: supporting-claude-code
description: Maintain Claude Code plugin compatibility for the AI Tool Marketplace, including marketplace manifests, installation, validation, and updates.
---

# Support Claude Code

Use this skill when adding or maintaining Claude Code compatibility for the AI
Tool Marketplace. Work in the marketplace repository and check its current
files and Claude Code documentation before making changes.

## Verified scope

Claude Code 2.1.353 validated the marketplace and the management plugin,
registered local and GitHub marketplaces, installed the management plugin, and
listed the two management skills available at the time. Marketplace validation
reported missing marketplace description and plugin author information. Directory-profile
validation passes with the MIT licenses but warns about missing icons. Directory
submission is separate from marketplace installation and may include additional
safety and policy review. Consult `docs/compatibility.md` for current results.

## Marketplace layout

- The marketplace index is `.claude-plugin/marketplace.json` at the repository
  root. It contains a marketplace name, owner, and plugin entries. Relative
  plugin sources such as `./plugins/managing-ai-tool-marketplace` resolve from
  the repository root, not from `.claude-plugin/`.
- Each plugin lives at `plugins/<plugin-id>/`; its Claude manifest is
  `.claude-plugin/plugin.json` inside that directory. Skills live at the plugin
  root under `skills/<skill-name>/SKILL.md`. Plugin and skill names can differ,
  and one plugin can contain multiple skills.
- `catalog.json` is the maintained source for the website, client marketplace
  indexes, and basic plugin manifests. Edit it and the plugin's source, then run
  `python3 scripts/sync_catalog.py`. Do not edit generated marketplace indexes
  or generated plugin manifests directly.
- The portable root `plugin.json` and Claude's `.claude-plugin/plugin.json` serve
  different client formats. A portable plugin or MCP configuration is not proof
  that Claude Code loads every component. Claude-specific manifest settings are
  not currently generated; extend the generator and its tests when needed.

## Maintain and validate

1. Read `docs/adding-tools.md`, `docs/compatibility.md`, and the target plugin.
   Record client versions, test scope, and limitations; do not claim support
   solely because a generated manifest exists.
2. Keep plugin names and marketplace entries consistent. Describe dependencies,
   expected access, and installation or update steps; catalog permissions are
   informational and do not enforce a sandbox. Increment the plugin version when
   publishing an update.
3. From the repository root, regenerate and check the shared metadata:

   ```sh
   python3 scripts/sync_catalog.py
   python3 scripts/sync_catalog.py --check
   python3 -m unittest discover -s tests
   ```

4. With Claude Code installed, validate both the marketplace and the changed
   plugin:

   ```sh
   claude plugin validate .
   claude plugin validate ./plugins/managing-ai-tool-marketplace
   ```

   Report warnings as well as errors. Marketplace validation alone does not
   establish that every source path exists or that components load; also test
   installation and discovery. Check the current reference for validator
   options and client-specific behavior.

## Install and test

The marketplace is named `ai-tool-marketplace`; installed plugins use the
`<plugin-id>@ai-tool-marketplace` identity. For a user who wants a persistent
installation, register the marketplace if needed, then install the plugin:

```sh
claude plugin marketplace add dalton-hare-lr/ai-tool-marketplace
claude plugin install managing-ai-tool-marketplace@ai-tool-marketplace
claude plugin list
```

In an interactive Claude Code session, the corresponding commands begin with
`/plugin`. Verify the management skills appear in the plugin's component
inventory and test the requested behavior before claiming support. Installed
plugins are cached; check Claude Code's update and restart instructions when
testing a new version.

For automated checks, isolate `CLAUDE_CONFIG_DIR`, `HOME`, and XDG directories
in a temporary test location. Use a local marketplace path to test uncommitted
changes; a GitHub source tests only the published revision. Clean up only the
temporary test directory, and do not change the user's configured marketplaces,
installed plugins, or credentials without permission.

## Safety and publishing

This repository is public. Do not commit credentials, private data, or sensitive
configuration. Review skills, hooks, scripts, and MCP commands before installing
or running them. Do not change repository visibility or publish a site without
the user's approval. The Pages workflow publishes `site/`, `catalog.json`, and
`LICENSE`, but all repository files are publicly accessible.

## References

- [Create a Claude Code marketplace](https://code.claude.com/docs/en/plugins/create-marketplace)
- [Claude Code marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference)
- [Claude Code plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference)
- [Install and manage Claude Code plugins](https://code.claude.com/docs/en/plugins/install)
