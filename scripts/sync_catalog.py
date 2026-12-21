#!/usr/bin/env python3
"""Generate client marketplace manifests from catalog.json."""

import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
ID_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def required_string(obj, key, context):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError(f"{context}.{key} must be a nonempty string without surrounding whitespace")
    return value


def generated_files(root, catalog):
    if not isinstance(catalog, dict) or type(catalog.get("version")) is not int or catalog["version"] != 1:
        raise ValueError("catalog.version must be 1")
    marketplace = catalog.get("marketplace")
    if not isinstance(marketplace, dict):
        raise ValueError("catalog.marketplace must be an object")
    marketplace_name = required_string(marketplace, "name", "marketplace")
    if not ID_PATTERN.fullmatch(marketplace_name):
        raise ValueError("marketplace.name must be lowercase and hyphenated")
    display_name = required_string(marketplace, "displayName", "marketplace")
    owner = marketplace.get("owner")
    if not isinstance(owner, dict):
        raise ValueError("marketplace.owner must be an object")
    owner_name = required_string(owner, "name", "marketplace.owner")
    tools = catalog.get("tools")
    if not isinstance(tools, list):
        raise ValueError("catalog.tools must be an array")

    entries = []
    openai_entries = []
    cursor_entries = []
    outputs = {}
    seen = set()
    for index, tool in enumerate(tools):
        context = f"tools[{index}]"
        if not isinstance(tool, dict):
            raise ValueError(f"{context} must be an object")
        plugin_id = required_string(tool, "id", context)
        if not ID_PATTERN.fullmatch(plugin_id) or len(plugin_id) > 64 or plugin_id in seen:
            raise ValueError(f"{context}.id must be unique, lowercase, hyphenated, and at most 64 characters")
        seen.add(plugin_id)
        required_string(tool, "name", context)
        description = required_string(tool, "description", context)
        version = required_string(tool, "version", context)
        category = required_string(tool, "category", context)
        required_string(tool, "type", context)
        path = required_string(tool, "path", context)
        if path != f"plugins/{plugin_id}" or not (root / path).is_dir():
            raise ValueError(f"{context}.path must be an existing plugins/{plugin_id} directory")
        plugin_dir = root / path
        plugin_root = (root / "plugins").resolve()
        if not plugin_root.is_relative_to(root.resolve()) or not plugin_dir.resolve().is_relative_to(plugin_root):
            raise ValueError(f"{context}.path must resolve inside plugins/")
        if tool["type"] == "skill" and not any((plugin_dir / "skills").glob("*/SKILL.md")):
            raise ValueError(f"{context} must include a skill under skills/<name>/SKILL.md")

        portable = {
            "$schema": PLUGIN_SCHEMA,
            "name": plugin_id,
            "version": version,
            "description": description,
        }
        for field in ("license", "homepage", "repository"):
            if field in tool:
                portable[field] = required_string(tool, field, context)
        if "extensions" in tool:
            extensions = tool["extensions"]
            if not isinstance(extensions, dict) or any(
                not isinstance(key, str) or "." not in key or not isinstance(value, dict)
                for key, value in extensions.items()
            ):
                raise ValueError(f"{context}.extensions must map client namespaces to objects")
            portable["extensions"] = extensions
        claude = {"name": plugin_id, "version": version, "description": description}
        if "license" in portable:
            claude["license"] = portable["license"]
        outputs[f"{path}/plugin.json"] = portable
        outputs[f"{path}/.claude-plugin/plugin.json"] = claude
        entry = {
            "name": plugin_id,
            "description": description,
            "version": version,
            "source": f"./{path}",
        }
        if "license" in portable:
            entry["license"] = portable["license"]
        entries.append(entry)
        cursor_entries.append({
            "name": plugin_id,
            "source": f"./{path}",
            "description": description,
        })
        openai_entries.append({
            "name": plugin_id,
            "source": {"source": "local", "path": f"./{path}"},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": category,
        })

    marketplace_index = {
        "name": marketplace_name,
        "owner": {"name": owner_name},
        "plugins": entries,
    }
    outputs[".github/plugin/marketplace.json"] = marketplace_index
    outputs[".claude-plugin/marketplace.json"] = marketplace_index
    outputs[".cursor-plugin/marketplace.json"] = {
        "name": marketplace_name,
        "owner": {"name": owner_name},
        "plugins": cursor_entries,
    }
    outputs[".agents/plugins/marketplace.json"] = {
        "name": marketplace_name,
        "interface": {"displayName": display_name},
        "plugins": openai_entries,
    }
    return {
        path: json.dumps(content, indent=2, ensure_ascii=False) + "\n"
        for path, content in outputs.items()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated files are out of date")
    args = parser.parse_args()
    try:
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        outputs = generated_files(ROOT, catalog)
        stale = []
        for relative_path in outputs:
            path = ROOT / relative_path
            if not path.resolve().is_relative_to(ROOT.resolve()):
                raise ValueError(f"Generated path escapes repository: {relative_path}")
        for relative_path, content in outputs.items():
            path = ROOT / relative_path
            if args.check:
                if not path.is_file() or path.read_text(encoding="utf-8") != content:
                    stale.append(relative_path)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
        if stale:
            print("Generated files are out of date: " + ", ".join(stale), file=sys.stderr)
            print("Run python3 scripts/sync_catalog.py and commit the results.", file=sys.stderr)
            return 1
        print("Marketplace files are up to date." if args.check else "Generated marketplace files.")
        return 0
    except (OSError, ValueError) as error:
        print(f"Catalog error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
