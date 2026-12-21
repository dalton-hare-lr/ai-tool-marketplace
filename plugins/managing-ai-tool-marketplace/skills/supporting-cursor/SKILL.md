---
name: supporting-cursor
description: Maintain Cursor marketplace and plugin compatibility for the AI Tool Marketplace, including portable packaging, setup guidance, and validation.
---

# Support Cursor

Use this skill when adding or maintaining Cursor compatibility for the AI Tool
Marketplace. Check the current repository and Cursor documentation before
making changes.

## Current scope

The repository generates a Cursor marketplace index and portable Agent Plugin
manifests. Cursor marketplace import, local plugin loading, skill discovery,
and updates have not been tested with this repository. A generated index or
manifest is not proof of installation or runtime compatibility. Record the
client version, surface, plan, test scope, and observed results in
`docs/compatibility.md` and `site/compatibility.html`.

## Packaging

- `catalog.json` is the maintained source for `.cursor-plugin/marketplace.json`
  and the portable plugin manifests. Edit the catalog and plugin source, then
  run `python3 scripts/sync_catalog.py`; do not edit generated files directly.
- The Cursor index lists plugin names, descriptions, and sources relative to
  the repository root. Each plugin's root `plugin.json` is an Agent Plugins
  manifest and its skills live under `skills/<skill-name>/SKILL.md`. Plugin and
  skill names can differ.
- Agent Plugins and Cursor Plugins are distinct formats. Cursor Plugins use
  `.cursor-plugin/plugin.json` inside each plugin and can provide Cursor-specific
  features such as rules and hooks. Do not claim those components are portable
  or add client-specific packaging without verifying the current requirements.
- Cursor documents that it does not expand the standard `${PLUGIN_ROOT}` or
  `${PLUGIN_DATA}` variables in `mcp.json`; consult its current reference
  before configuring a server. MCP servers and hooks can execute code or use
  credentials; review them and never commit secrets.
- Increment a plugin's version when publishing a change, then regenerate and
  validate from the repository root:

  ```sh
  python3 scripts/sync_catalog.py
  python3 scripts/sync_catalog.py --check
  python3 -m unittest discover -s tests
  ```

## Installation and verification

Cursor documents local plugins under `~/.cursor/plugins/local/<plugin-name>/`:
copy the entire plugin folder, including its root `plugin.json`, skills, and
license, then restart Cursor or use **Developer: Reload Window**. Do not
overwrite an existing installation without permission. Local imports may be
restricted by organization policy. Cursor documents local plugins for the
editor and CLI where permitted, but test each surface separately.

For eligible team plans, Cursor documents **Dashboard → Plugins & MCPs →
Team Marketplaces → Add Marketplace → Import from Repo**. Import
`https://github.com/dalton-hare-lr/ai-tool-marketplace`, then follow Cursor's
review and access settings. Import availability and permissions depend on the
plan and organization; this repository's import has not been tested. Cursor's
public marketplace is separate and requires submission and review.

Test marketplace import or local loading, plugin installation, skill discovery,
an appropriate task, and updates in the actual target client. Report failures
and limitations without treating schema validation as a runtime test. Use an
isolated test environment where practical. Do not modify the user's installed
plugins, team settings, or credentials without permission.

## References

- [Cursor plugins and team marketplaces](https://cursor.com/docs/plugins)
- [Cursor marketplace](https://cursor.com/marketplace)
- [Cursor marketplace index schema](https://github.com/cursor/plugins/blob/main/schemas/marketplace.schema.json)
- [Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec)
