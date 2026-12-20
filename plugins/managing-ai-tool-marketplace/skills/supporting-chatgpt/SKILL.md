---
name: supporting-chatgpt
description: Maintain ChatGPT plugin and marketplace compatibility for the AI Tool Marketplace, including portable packaging, installation guidance, and validation.
---

# Support ChatGPT

Use this skill when adding or maintaining ChatGPT compatibility for the AI Tool
Marketplace. Check the current repository and OpenAI documentation before
making changes. ChatGPT and Codex are distinct clients, even though they share
plugin formats and a public plugin directory.

## Current scope

The repository has a generated OpenAI marketplace index and portable plugin
manifests, but installation, skill discovery, and updates have not been tested
in ChatGPT. A matching file layout is not evidence that a particular version,
surface, or plugin works. Record actual results in `docs/compatibility.md` and
the website's `site/compatibility.html`; do not infer ChatGPT results from
Codex tests.

## Packaging

- `catalog.json` is the maintained source for `.agents/plugins/marketplace.json`
  and the portable plugin manifests. Edit the catalog and plugin source, then
  run `python3 scripts/sync_catalog.py`; do not edit generated files directly.
- The OpenAI marketplace index has a display name and local plugin sources
  relative to the repository root, such as `./plugins/summarize-changes`.
  Each plugin's root `plugin.json` is a portable Agent Plugins manifest. Skills
  live under `skills/<skill-name>/SKILL.md` within the plugin. A skill needs a
  name, description, and task instructions; plugin and skill names can differ.
- OpenAI-specific settings can go under `extensions.com.openai` in the portable
  manifest using the catalog's `extensions` field. Do not add a compatibility
  overlay, MCP server, hooks, or authentication configuration unless needed
  and supported by the target surface. Never commit credentials.
- Increment the plugin version when publishing a change. From the repository
  root, generate and check the files:

  ```sh
  python3 scripts/sync_catalog.py
  python3 scripts/sync_catalog.py --check
  python3 -m unittest discover -s tests
  ```

## Test and install

OpenAI documents repository-scoped marketplaces at
`$REPO_ROOT/.agents/plugins/marketplace.json` for the ChatGPT desktop app.
With a local clone available to a supported desktop client, restart the app,
open the Plugins Directory, select the marketplace, and try installing the
desired plugin. Follow the current OpenAI instructions for selecting a project
and for troubleshooting if the marketplace does not appear.

Test plugin discovery, installation, skill discovery, an appropriate task, and
updates in the actual ChatGPT surface. Record the client version, operating
system, plugin version, access requirements, and observed results. Installation
may use a cached copy; follow current client update instructions when retesting.
Use an isolated test environment where practical and do not modify a user's
installed plugins, marketplace settings, or credentials without permission.

The ChatGPT web interface may offer separate plugin ZIP or skill upload options
subject to account and workspace permissions. This repository has not tested
those upload formats; do not assume that a repository clone or arbitrary ZIP
will import successfully. Local marketplaces are not automatic public directory
listings. Public submission and review are separate.

Skills provide instructions, not access to a user's local files or commands.
These management workflows require appropriate repository, Git, and Python
access; explain any unavailable capability rather than claiming it ran. Review
plugins, MCP servers, scripts, and hooks before use.

## References

- [ChatGPT skills and plugins](https://learn.chatgpt.com/docs/skills-and-plugins)
- [Package a plugin and configure marketplaces](https://developers.openai.com/plugins/build/plugins)
- [Build skills](https://developers.openai.com/plugins/build/skills)
- [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Public plugin submission](https://developers.openai.com/plugins/deploy/submission)
