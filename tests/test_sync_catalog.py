import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SOURCE_ROOT = Path(__file__).resolve().parent.parent


class SyncCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "scripts").mkdir()
        shutil.copy(SOURCE_ROOT / "scripts/sync_catalog.py", self.root / "scripts")
        self.catalog = json.loads((SOURCE_ROOT / "catalog.json").read_text())
        self.catalog["tools"] = [
            tool for tool in self.catalog["tools"] if tool["id"] == "summarize-changes"
        ]
        self.skill = self.root / "plugins/summarize-changes/skills/summarize-changes/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text("---\nname: summarize-changes\n---\n")
        self.save_catalog()

    def save_catalog(self):
        (self.root / "catalog.json").write_text(json.dumps(self.catalog))

    def sync(self, *args):
        return subprocess.run(
            [sys.executable, str(self.root / "scripts/sync_catalog.py"), *args],
            capture_output=True,
            text=True,
        )

    def read_json(self, path):
        return json.loads((self.root / path).read_text())

    def test_generates_consistent_client_indexes_and_manifests(self):
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        tool = self.catalog["tools"][0]
        for path in (".github/plugin/marketplace.json", ".claude-plugin/marketplace.json"):
            index = self.read_json(path)
            self.assertEqual(index["plugins"][0]["source"], "./" + tool["path"])
            self.assertEqual(index["plugins"][0]["version"], tool["version"])
            self.assertEqual(index["plugins"][0]["license"], tool["license"])
        openai = self.read_json(".agents/plugins/marketplace.json")
        self.assertEqual(openai["plugins"][0]["source"]["path"], "./" + tool["path"])
        self.assertEqual(openai["interface"]["displayName"], self.catalog["marketplace"]["displayName"])
        for suffix in ("plugin.json", ".claude-plugin/plugin.json"):
            manifest = self.read_json(f"{tool['path']}/{suffix}")
            self.assertEqual(manifest["name"], tool["id"])
            self.assertEqual(manifest["description"], tool["description"])
            self.assertEqual(manifest["version"], tool["version"])
            self.assertEqual(manifest["license"], tool["license"])
        self.assertEqual(self.sync("--check").returncode, 0)

    def test_chatgpt_skill_is_packaged_in_the_openai_marketplace(self):
        index = json.loads((SOURCE_ROOT / ".agents/plugins/marketplace.json").read_text())
        plugin = next(entry for entry in index["plugins"] if entry["name"] == "managing-ai-tool-marketplace")
        self.assertEqual(plugin["source"]["source"], "local")
        plugin_dir = SOURCE_ROOT / plugin["source"]["path"]
        manifest = json.loads((plugin_dir / "plugin.json").read_text())
        self.assertEqual(manifest["name"], plugin["name"])
        skill = (plugin_dir / "skills/supporting-chatgpt/SKILL.md").read_text()
        self.assertTrue(skill.startswith("---\nname: supporting-chatgpt\n"))
        self.assertIn("\ndescription: ", skill.split("---", 2)[1])

    def test_plugin_authoring_skills_are_packaged_for_discovery(self):
        catalog = json.loads((SOURCE_ROOT / "catalog.json").read_text())
        plugin = next(tool for tool in catalog["tools"] if tool["id"] == "managing-ai-tool-marketplace")
        for name in ("creating-plugins", "importing-plugins"):
            with self.subTest(skill=name):
                skill = (SOURCE_ROOT / plugin["path"] / "skills" / name / "SKILL.md").read_text()
                self.assertTrue(skill.startswith(f"---\nname: {name}\n"))
                self.assertIn("\ndescription: ", skill.split("---", 2)[1])

    def test_git_workflow_skills_are_in_all_marketplaces(self):
        plugin_path = "plugins/git-workflows"
        for index_path in (".github/plugin/marketplace.json", ".claude-plugin/marketplace.json",
                           ".cursor-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            with self.subTest(index=index_path):
                index = json.loads((SOURCE_ROOT / index_path).read_text())
                plugin = next(entry for entry in index["plugins"] if entry["name"] == "git-workflows")
                source = plugin["source"]
                self.assertEqual(source["path"] if isinstance(source, dict) else source, "./" + plugin_path)
        for name in ("staging-changes", "writing-commit-messages", "reviewing-git-changes",
                     "analyzing-merge-conflicts", "rebase-current-branch",
                     "use-worktrees", "regression-bisect"):
            with self.subTest(skill=name):
                skill = (SOURCE_ROOT / plugin_path / "skills" / name / "SKILL.md").read_text()
                self.assertTrue(skill.startswith(f"---\nname: {name}\n"))
                self.assertIn("\ndescription: ", skill.split("---", 2)[1])

    def test_imported_git_skill_retains_its_license_and_provenance(self):
        plugin = SOURCE_ROOT / "plugins/git-workflows"
        provenance = (plugin / "MARKETPLACE-UPSTREAM.md").read_text()
        for name, owner, copyright_holder in (
            ("rebase-current-branch", "github/awesome-copilot", "GitHub, Inc."),
            ("use-worktrees", "maxedapps/agent-skills", "Maximilian Schwarzmüller"),
            ("regression-bisect", "jmagly/aiwg", "Joe Magly"),
        ):
            with self.subTest(skill=name):
                license_text = (plugin / "skills" / name / "LICENSE").read_text()
                section = provenance.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]
                self.assertIn(copyright_holder, license_text)
                self.assertIn(f"skills/{name}/SKILL.md", section)
                self.assertIn(owner, section)
                self.assertRegex(section, r"\b[0-9a-f]{40}\b")
                self.assertIn("**Upstream license path:**", section)
                self.assertRegex(section, r"\*\*Local package version at import:\*\* \d+\.\d+\.\d+")

    def test_generates_cursor_marketplace_and_detects_drift(self):
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        tool = self.catalog["tools"][0]
        index = self.read_json(".cursor-plugin/marketplace.json")
        self.assertEqual(index, {
            "name": self.catalog["marketplace"]["name"],
            "owner": {"name": self.catalog["marketplace"]["owner"]["name"]},
            "plugins": [{
                "name": tool["id"],
                "source": "./" + tool["path"],
                "description": tool["description"],
            }],
        })
        (self.root / ".cursor-plugin/marketplace.json").write_text("{}\n")
        result = self.sync("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(".cursor-plugin/marketplace.json", result.stderr)

    def test_does_not_invent_license_for_other_plugins(self):
        del self.catalog["tools"][0]["license"]
        self.save_catalog()
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        for path in (".github/plugin/marketplace.json", ".claude-plugin/marketplace.json"):
            self.assertNotIn("license", self.read_json(path)["plugins"][0])
        for suffix in ("plugin.json", ".claude-plugin/plugin.json"):
            self.assertNotIn("license", self.read_json(f"plugins/summarize-changes/{suffix}"))

    def test_licensed_plugins_include_license_text(self):
        catalog = json.loads((SOURCE_ROOT / "catalog.json").read_text())
        for tool in catalog["tools"]:
            if "license" in tool:
                with self.subTest(plugin=tool["id"]):
                    self.assertTrue((SOURCE_ROOT / tool["path"] / "LICENSE").read_text().strip())

    def test_check_reports_drift(self):
        self.assertEqual(self.sync().returncode, 0)
        (self.root / ".github/plugin/marketplace.json").write_text("{}\n")
        result = self.sync("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(".github/plugin/marketplace.json", result.stderr)

    def test_client_extensions_are_kept_in_the_portable_manifest(self):
        extensions = {"com.github.copilot": {"automations": {"paths": ["./automations/"]}}}
        self.catalog["tools"][0]["extensions"] = extensions
        self.save_catalog()
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = self.read_json("plugins/summarize-changes/plugin.json")
        self.assertEqual(manifest["extensions"], extensions)

    def test_plugin_can_contain_multiple_differently_named_skills(self):
        skill = self.root / "plugins/marketplace-manager/skills/supporting-copilot/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("---\nname: supporting-copilot\n---\n")
        second_skill = self.root / "plugins/marketplace-manager/skills/supporting-claude-code/SKILL.md"
        second_skill.parent.mkdir(parents=True)
        second_skill.write_text("---\nname: supporting-claude-code\n---\n")
        self.catalog["tools"].append({
            "id": "marketplace-manager",
            "name": "Marketplace Manager",
            "type": "skill",
            "version": "0.1.0",
            "category": "Productivity",
            "description": "Maintain a marketplace.",
            "path": "plugins/marketplace-manager",
        })
        self.save_catalog()
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        index = self.read_json(".github/plugin/marketplace.json")
        self.assertEqual(index["plugins"][1]["source"], "./plugins/marketplace-manager")
        self.assertEqual(len(index["plugins"]), 2)
        cursor = self.read_json(".cursor-plugin/marketplace.json")
        self.assertEqual([entry["name"] for entry in cursor["plugins"]],
                         ["summarize-changes", "marketplace-manager"])
        self.assertEqual(cursor["plugins"][1]["source"], "./plugins/marketplace-manager")

    def test_rejects_invalid_catalog_before_writing(self):
        self.catalog["tools"].append(dict(self.catalog["tools"][0]))
        self.save_catalog()
        result = self.sync()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unique", result.stderr)
        self.assertFalse((self.root / ".github/plugin/marketplace.json").exists())

    def test_rejects_missing_skill_and_unsafe_path(self):
        self.skill.unlink()
        result = self.sync()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must include a skill", result.stderr)
        self.catalog["tools"][0]["path"] = "../outside"
        self.save_catalog()
        result = self.sync()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must be an existing", result.stderr)

    def test_rejects_generated_manifest_symlink_outside_repository(self):
        outside = self.root.parent / (self.root.name + "-outside")
        outside.mkdir()
        self.addCleanup(outside.rmdir)
        (self.root / ".github").symlink_to(outside, target_is_directory=True)
        result = self.sync()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Generated path escapes repository", result.stderr)
        self.assertFalse((self.root / "plugins/summarize-changes/plugin.json").exists())


if __name__ == "__main__":
    unittest.main()
