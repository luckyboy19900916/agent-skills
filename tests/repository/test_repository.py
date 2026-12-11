#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests" / "task-orchestrator"))


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


installer = load("installer", ROOT / "scripts" / "install.py")
validator = load("validator", ROOT / "scripts" / "validate_repository.py")

class RepositoryValidationTests(unittest.TestCase):
    def test_repository_contract(self):
        validator.validate(ROOT)

    def test_design_entry_is_shared_by_both_clients(self):
        self.assertIn("@AGENTS.md", (ROOT / "CLAUDE.md").read_text().splitlines())
        instructions = (ROOT / "AGENTS.md").read_text()
        self.assertIn("启用设计入口", instructions)
        self.assertIn("[DESIGN.md](DESIGN.md)", instructions)
        entry = (ROOT / "DESIGN.md").read_text()
        for skill in ("ui-draft-pipeline", "reference-video-to-threejs", "screen-motion-qa", "app-design-pipeline", "falsifiable-design-loop",
                      "game-release-playtest", "sprite-animation-pipeline",
                      "tripo-3d-web-pipeline", "game-art-2d-pipeline", "game-audio-soundscape",
                      "game-feel-juice-opt", "game-mechanics-balance-opt", "web-game-perf-mobile-opt",
                      "atmospheric-micro-experience", "concept-to-print"):
            route = Path("skills") / skill / "SKILL.md"
            with self.subTest(skill=skill):
                self.assertIn(f"]({route.as_posix()})", entry)
                self.assertTrue((ROOT / route).is_file())

    def test_product_design_harness_is_reachable_from_the_shared_entry(self):
        entry = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
        self.assertIn("](harnesses/product-design/HARNESS.md)", entry)
        harness = ROOT / "harnesses" / "product-design"
        for relative in ("HARNESS.md", "workflows/functional.md", "workflows/app.md",
                         "workflows/hardware.md", "evaluation.md"):
            with self.subTest(path=relative):
                self.assertTrue((harness / relative).read_text(encoding="utf-8").strip())

    def test_falsifiable_design_loop_is_explicit_only(self):
        skill = (ROOT / "skills" / "falsifiable-design-loop" / "SKILL.md").read_text()
        yaml = (ROOT / "skills" / "falsifiable-design-loop" / "agents" / "openai.yaml").read_text()
        self.assertIn("Do not activate it from topic similarity alone", skill)
        self.assertIn("allow_implicit_invocation: false", yaml)

    def test_ui_draft_pipeline_is_explicit_only_with_references(self):
        skill_dir = ROOT / "skills" / "ui-draft-pipeline"
        skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        yaml = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith('---\nname: ui-draft-pipeline\ndescription: "Explicit-only '))
        self.assertIn("allow_implicit_invocation: false", yaml)
        for ref in ("design-md-template.md", "anti-slop-and-rubric.md", "evidence.md"):
            with self.subTest(reference=ref):
                self.assertTrue((skill_dir / "references" / ref).is_file())

    def test_atmospheric_micro_experience_is_explicit_only_with_evidence(self):
        skill_dir = ROOT / "skills" / "atmospheric-micro-experience"
        skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        yaml = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith('---\nname: atmospheric-micro-experience\ndescription: "Explicit-only '))
        self.assertIn("allow_implicit_invocation: false", yaml)
        self.assertTrue((skill_dir / "references" / "evidence.md").is_file())
        self.assertTrue((ROOT / "skills" / "screen-motion-qa" / "references" / "interaction-a11y-checklist.md").is_file())
        self.assertTrue((ROOT / "skills" / "falsifiable-design-loop" / "references" / "evidence.md").is_file())


class InstallerTests(unittest.TestCase):
    def test_install_preflight_preserves_unmanaged_target_and_accepts_default_depth(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory); target = home / "skills" / "task-orchestrator"
            target.mkdir(parents=True); (target / "SKILL.md").write_text("user owned\n")
            with self.assertRaisesRegex(ValueError, "unmanaged targets"):
                installer.install(ROOT, home)
            self.assertEqual((target / "SKILL.md").read_text(), "user owned\n")
            self.assertFalse(installer.manifest_path(home).exists())

    def test_install_can_explicitly_adopt_existing_skill_with_backup(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory); target = home / "skills" / "falsifiable-design-loop"
            target.mkdir(parents=True); (target / "SKILL.md").write_text("user owned\n")
            installer.install(ROOT, home, adopt_existing=True)
            backups = list((home / "skill-installations" / "backups").glob("adopted-*/skills/falsifiable-design-loop/SKILL.md"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(), "user owned\n")
            self.assertIn("Explicit-only", (target / "SKILL.md").read_text())

    def test_install_uninstall_restore_preserves_unowned(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "agents").mkdir()
            (home / "agents" / "user.toml").write_text("name='user'\n")
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            additions = {"product-concept-design", "industrial-concept-design"}
            previous_skills = tuple(name for name in installer.SKILLS if name not in additions)
            with patch.object(installer, "SKILLS", previous_skills):
                installer.install(ROOT, home)
                installer.check(ROOT, home)
            for name in additions:
                self.assertFalse((home / "skills" / name).exists())
            installer.install(ROOT, home)
            installer.check(ROOT, home)
            self.assertEqual(set(installer.read_manifest(home)["skills"]) - set(previous_skills), additions)
            self.assertFalse((home / "harnesses").exists())
            installer.uninstall(home)
            installer.check_uninstalled(home)
            state = installer.read_manifest(home)
            backup = Path(state["backup_path"])
            self.assertTrue((home / "agents" / "user.toml").exists())
            installer.restore(home, backup)
            installer.check(ROOT, home)
            self.assertTrue((home / "agents" / "user.toml").exists())
            for name in additions:
                self.assertTrue((home / "skills" / name / "SKILL.md").is_file())

    def test_uninstall_rejects_modified_managed_file(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            installer.install(ROOT, home)
            target = home / "skills" / "task-orchestrator" / "SKILL.md"
            target.write_text(target.read_text() + "changed\n")
            with self.assertRaisesRegex(ValueError, "modified managed skill"):
                installer.uninstall(home)

    def test_catalog_upgrade_refuses_managed_drift_without_losing_local_material(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            additions = {"product-concept-design", "industrial-concept-design"}
            previous_skills = tuple(name for name in installer.SKILLS if name not in additions)
            with patch.object(installer, "SKILLS", previous_skills):
                installer.install(ROOT, home)
            target = home / "skills" / "atmospheric-micro-experience"
            entry = target / "SKILL.md"
            entry.write_text(entry.read_text(encoding="utf-8") + "\nLocal design note.\n", encoding="utf-8")
            extra = target / "references" / "local-concept-notes.md"
            extra.write_text("Local material awaiting source review.\n", encoding="utf-8")
            before = installer.digest(home)
            manifest_before = installer.manifest_path(home).read_bytes()
            for adopt_existing in (False, True):
                with self.subTest(adopt_existing=adopt_existing):
                    with self.assertRaisesRegex(ValueError, "modified managed skill: atmospheric-micro-experience"):
                        installer.install(ROOT, home, adopt_existing=adopt_existing)
                    self.assertEqual(installer.digest(home), before)
                    self.assertEqual(installer.manifest_path(home).read_bytes(), manifest_before)
            for name in additions:
                self.assertFalse((home / "skills" / name).exists())

    def test_installed_resolver_carries_offline_toml_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            installer.install(ROOT, home)
            scripts = home / "skills" / "task-orchestrator" / "scripts"
            self.assertTrue((scripts / "_vendor" / "tomli" / "LICENSE").is_file())
            import_probe = subprocess.run(
                [sys.executable, "-c",
                 "import sys; sys.path.insert(0, sys.argv[1]); from _vendor import tomli; "
                 "assert tomli.loads('value = 1')['value'] == 1", str(scripts)],
                text=True, capture_output=True,
            )
            self.assertEqual(import_probe.returncode, 0, import_probe.stderr)
            for name in ("product-concept-design", "industrial-concept-design"):
                validator.validate_markdown_links(home / "skills" / name)
            for role_id in ("evidence_extractor", "product_designer", "industrial_designer"):
                with self.subTest(role_id=role_id):
                    resolver_probe = subprocess.run(
                        [sys.executable, "-B", str(scripts / "resolve_role.py"), role_id],
                        text=True, capture_output=True,
                    )
                    self.assertEqual(resolver_probe.returncode, 0, resolver_probe.stderr)
                    resolved = json.loads(resolver_probe.stdout)
                    self.assertEqual(resolved["role_id"], role_id)
                    self.assertEqual(resolved["write_authority"], "none")
                    self.assertTrue(Path(resolved["prompt_path"]).resolve().is_relative_to(home.resolve()))
                    self.assertIn("# Shared Role Contract", resolved["prompt"])


if __name__ == "__main__":
    unittest.main()
