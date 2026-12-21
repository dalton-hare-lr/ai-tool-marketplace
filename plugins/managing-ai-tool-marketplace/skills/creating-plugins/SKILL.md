---
name: creating-plugins
description: Create a new plugin for the AI Tool Marketplace, from requirements and packaging through catalog registration and validation.
---

# Create a marketplace plugin

Use this skill when asked to write a new plugin for this marketplace. Read
`docs/adding-tools.md`, `catalog.json`, and relevant existing plugins first.
For a plugin copied from another repository, use the `importing-plugins` skill
instead. Work in the marketplace repository; do not assume the client hosting
this skill has access to it.

## Define and build

1. Establish the plugin's purpose, desired components, target client surfaces,
   dependencies, and expected access. Resolve material scope or permission
   decisions with the user. Choose a unique, stable, lowercase, hyphenated ID;
   do not overwrite an existing plugin.
2. Create `plugins/<id>/` and implement only the requested components. Put
   portable skills in `skills/<skill-name>/SKILL.md`, with supporting files
   alongside them. Put portable MCP configuration in root `mcp.json`; a
   configuration does not host a server. Use documented client-specific paths
   for other components and do not assume they work in other clients.
3. Include the applicable license in the distributed plugin. Document what it
   does, dependencies, expected access, configuration, client limitations,
   installation, and updates. Do not include secrets or private information.

## Register and validate

1. Add the plugin to `catalog.json` following `docs/adding-tools.md`. Describe
   requirements and permissions honestly; they are descriptive, not access
   controls. Use the catalog's `extensions` for supported portable manifest
   extensions. Do not hand-edit generated manifests or indexes.
2. From the repository root, run:

   ```sh
   python3 scripts/sync_catalog.py
   python3 scripts/sync_catalog.py --check
   python3 -m unittest discover -s tests
   ```

3. Review the generated changes and test discovery, installation, use, and
   updates in each client before claiming support. Record the client version,
   surface, and results; report untested clients and failures explicitly.
   Update relevant documentation, including the architecture map if the
   repository layout changes.
4. Include source and generated files together when publishing. Do not publish
   or alter the user's installed plugins without permission.
