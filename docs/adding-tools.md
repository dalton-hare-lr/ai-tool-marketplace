# Adding plugins

For an original plugin, use the management plugin's
[`creating-plugins`](../plugins/managing-ai-tool-marketplace/skills/creating-plugins/SKILL.md)
skill. For a plugin copied from another GitHub repository, use
[`importing-plugins`](../plugins/managing-ai-tool-marketplace/skills/importing-plugins/SKILL.md).
An import is a reviewed snapshot: verify redistribution rights and preserve
licenses and notices; document each imported plugin or skill's name, source
repository and path, local path, full commit SHA, upstream version if any,
local plugin version at import, upstream and local license paths, tracking
branch or latest-release policy, local adaptations, and update procedure in
`MARKETPLACE-UPSTREAM.md` within the plugin. Preserve existing source entries
when adding another skill. Preserve any existing
file with that name and document an alternative if needed. On import or a
requested update check, compare the pinned commit with the tracked upstream
revision and ask before importing changes. Checks are not scheduled. Review
upstream content and adaptations against user approval requirements before
running them. Update the plugin README for each component. For each claimed
client, check the actual imported component end to end, including safe use and
an update check; obtain permission for client installation and code execution.
Report unavailable or incomplete checks, and seek user direction before
publishing if they cannot be completed. The shared packaging and validation
steps below apply to both.

Each installable plugin lives under `plugins/<id>/`. Put portable skills in
`skills/<skill-name>/SKILL.md` within that directory, following the
[Agent Skills specification](https://agentskills.io/specification). Portable
MCP server configuration belongs in the plugin's root `mcp.json`, following the
[Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md).
Add client-specific components only in locations supported by the target client.

`catalog.json` is the maintained source for the website, client marketplace
indexes, and basic plugin manifests. Add a plugin to its `tools` array:

```json
{
  "id": "example-skill",
  "name": "Example Skill",
  "type": "skill",
  "version": "0.1.0",
  "category": "Productivity",
  "description": "Explain what the plugin does and when to use it.",
  "requirements": ["List any required software or services"],
  "permissions": ["Describe the access the plugin needs"],
  "path": "plugins/example-skill"
}
```

Use a unique, stable, lowercase, hyphenated `id` and an existing directory at
`plugins/<id>`. `type` describes the plugin's primary capability; a plugin may
contain multiple components. `category` is used in the OpenAI marketplace index;
check that client's supported categories before choosing one. Add a `license`
only when the plugin has an actual license, and document dependencies, requested
access, supported clients, and installation or update steps alongside its
source. Catalog requirements and permissions describe expected access; they do
not enforce a sandbox or grant permissions. `version` at the catalog's top level
is the catalog format version; each entry's `version` is the plugin version.

For client-specific Agent Plugins configuration, an optional `extensions` object
in the catalog entry is copied to the portable plugin manifest. Use the
client's documented reverse-domain namespace. Client-specific configuration
outside that manifest is not generated; extend the generator and tests when
needed. MCP configuration and client-specific components are not automatically
portable just because they are listed.

After changes, generate and verify the tracked manifests and indexes:

```sh
python3 scripts/sync_catalog.py
python3 scripts/sync_catalog.py --check
python3 -m unittest discover -s tests
```

Commit the generated files with the source change. The generator updates
`.github/plugin/marketplace.json`, `.claude-plugin/marketplace.json`,
`.cursor-plugin/marketplace.json`, `.agents/plugins/marketplace.json`, and each
listed plugin's `plugin.json` and `.claude-plugin/plugin.json`. Do not edit those
generated files directly.
Removing a catalog entry does not remove its old directory; review and remove
obsolete files deliberately.

When changing the repository layout or generation process, update the website's
[`architecture.html`](../site/architecture.html) to match.

Test discovery, installation, and updates in each claimed client before marking
it supported; document the client version and limitations. Increment plugin
versions when publishing updates. Review code and hooks, and never commit
credentials or secrets. This repository is MIT-licensed; include the applicable
license text in each separately distributed plugin, and verify any third-party
material's licensing before adding it.
