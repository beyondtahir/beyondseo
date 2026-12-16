"""Public install files must work without local scripts or a source checkout."""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class WorkInstallationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.output = Path(temp.name) / "release files"
        cls.command = [
            sys.executable,
            str(ROOT / "tools/build_release.py"),
            "--out",
            str(cls.output),
        ]
        subprocess.run(cls.command, cwd=temp.name, check=True, capture_output=True)

    def test_marketplaces_resolve_to_the_same_workflow(self):
        for folder in (".agents/plugins", ".claude-plugin"):
            market = json.loads((ROOT / folder / "marketplace.json").read_text(encoding="utf-8"))
            self.assertEqual(market["name"], "beyondtahir")
            (entry,) = market["plugins"]
            source = entry["source"]
            if isinstance(source, dict):
                self.assertEqual(source["source"], "local")
                source = source["path"]
            self.assertEqual(entry["name"], "beyondseo")
            self.assertEqual(ROOT / source, ROOT / "plugins/beyondseo")
            self.assertTrue((ROOT / source / "skills/beyondseo-work/SKILL.md").is_file())

    def test_plugin_root_and_script_free_skill_payloads(self):
        with (
            zipfile.ZipFile(self.output / "beyondseo-plugin.zip") as plugin,
            zipfile.ZipFile(self.output / "beyondseo-work.zip") as skill,
        ):
            self.assertIsNone(plugin.testzip())
            self.assertIsNone(skill.testzip())
            manifests = {"plugin.json", ".minimax-plugin/plugin.json", ".claude-plugin/plugin.json"}
            entry = "skills/beyondseo/SKILL.md"
            self.assertLessEqual(len(plugin.namelist()), 200)
            self.assertLessEqual(len(skill.namelist()), 200)
            self.assertIn(entry, plugin.namelist())
            self.assertEqual(
                {n for n in plugin.namelist() if not n.startswith("skills/beyondseo/")},
                manifests | {"README.md"},
            )
            for name in plugin.namelist():
                self.assertFalse((plugin.getinfo(name).external_attr >> 16) & 0o111)
                if name.endswith(".json"):
                    self.assertIsInstance(json.loads(plugin.read(name)), dict)
            for name in skill.namelist():
                self.assertTrue(name.startswith("beyondseo-work/"))
                self.assertTrue(name.endswith((".md", ".csv", ".json", "/LICENSE")), name)
            mini = json.loads(plugin.read(".minimax-plugin/plugin.json"))
            self.assertEqual(mini["schemaVersion"], 1)
            self.assertEqual(mini["skills"], [entry])
            self.assertEqual(mini["apps"], [])
            self.assertEqual(mini["mcpServers"], [])
            portable = json.loads(plugin.read("plugin.json"))
            self.assertEqual(
                portable["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
            )
            ui = portable["extensions"]["com.openai"]["interface"]
            self.assertLessEqual(len(ui["shortDescription"]), 30)
            self.assertEqual(ui["displayName"], "BeyondSEO")
            self.assertEqual(plugin.read(entry), (ROOT / "SKILL.md").read_bytes())
            text = skill.read("beyondseo-work/SKILL.md")
            self.assertTrue(text.startswith(b"---\nname: beyondseo-work\n"))
            self.assertIn(f'version: "{portable["version"]}"', text.decode())
            self.assertIn(b"current conversation", text)
            single = (self.output / "beyondseo-work.md").read_bytes()
            self.assertTrue(single.startswith(text))
            self.assertIn(skill.read("beyondseo-work/references/posting-sites.md"), single)

    def test_complete_library_and_native_plugin(self):
        with (
            zipfile.ZipFile(self.output / "beyondseo-plugin.zip") as plugin,
            zipfile.ZipFile(self.output / "beyondseo-work.zip") as work,
            zipfile.ZipFile(self.output / "beyondseo-skill.zip") as original,
        ):
            for name in original.namelist():
                path = name.removeprefix("beyondseo/")
                if path.startswith(("playbooks/", "references/", "docs/")):
                    self.assertEqual(work.read("beyondseo-work/" + path), original.read(name))
                if path.endswith("/posting-sites.json"):
                    data = json.loads(plugin.read("skills/" + name))
                    self.assertEqual(data["sites"], json.loads(original.read(name)))
                elif path not in {
                    ".gitignore",
                    "assets/README.md",
                    "scripts/check_release.py",
                    "beyondseo-install.json",
                }:
                    self.assertEqual(plugin.read("skills/" + name), original.read(name))
            with tempfile.TemporaryDirectory() as target:
                plugin.extractall(target)
                script = Path(target) / "skills/beyondseo/scripts/backlink_sources.py"
                proc = subprocess.run(
                    [sys.executable, "-X", "utf8", str(script), "--format", "json"],
                    capture_output=True,
                    check=True,
                )
                self.assertEqual(len(json.loads(proc.stdout)), 206)

    def test_full_skill_and_public_links_remain_usable(self):
        full = self.output / "beyondseo-skill.zip"
        self.assertEqual(full.read_bytes(), (self.output / "beyondseo.skill").read_bytes())
        with zipfile.ZipFile(full) as archive:
            self.assertIn("beyondseo/scripts/run.py", archive.namelist())
            self.assertLessEqual(len(archive.namelist()), 200)
            self.assertFalse(any("plugins/" in name for name in archive.namelist()))
        for page in ("README.md", "docs/agent-installation.md"):
            body = (ROOT / page).read_text(encoding="utf-8")
            links = re.findall(r"releases/latest/download/([\w.-]+)", body)
            self.assertIn("beyondseo-work.zip", links)
            for name in links:
                self.assertTrue((self.output / name).is_file(), name)

    def test_checksums_and_no_overwrite(self):
        sums = (self.output / "SHA256SUMS").read_text(encoding="utf-8")
        for line in sums.splitlines():
            digest, name = line.split("  ")
            self.assertEqual(hashlib.sha256((self.output / name).read_bytes()).hexdigest(), digest)
        retry = subprocess.run(self.command, capture_output=True)
        self.assertNotEqual(retry.returncode, 0)
        self.assertEqual(sums, (self.output / "SHA256SUMS").read_text(encoding="utf-8"))
