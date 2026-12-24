#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path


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
                      "game-release-playtest", "game-polish-pipeline", "app-polish-pipeline", "sprite-animation-pipeline",
                      "tripo-3d-web-pipeline", "game-art-2d-pipeline", "game-audio-soundscape",
                      "game-feel-juice-opt", "game-mechanics-balance-opt", "web-game-perf-mobile-opt",
                      "atmospheric-micro-experience", "interactive-picture-book", "concept-to-print",
                      "product-loop", "decision-flow", "capability-delivery",
                      "on-contradiction", "on-practice", "design-translator", "task-orchestrator",
                      "devin-test-machine"):
            route = Path("skills") / skill / "SKILL.md"
            with self.subTest(skill=skill):
                self.assertIn(f"]({route.as_posix()})", entry)
                self.assertTrue((ROOT / route).is_file())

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

    def test_interactive_picture_book_is_explicit_only_with_font_check(self):
        skill_dir = ROOT / "skills" / "interactive-picture-book"
        skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        yaml = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith('---\nname: interactive-picture-book\ndescription: "Explicit-only '))
        self.assertIn("allow_implicit_invocation: false", yaml)
        self.assertTrue((skill_dir / "references" / "evidence.md").is_file())
        self.assertTrue((skill_dir / "scripts" / "check-font.mjs").is_file())

    def test_atmospheric_micro_experience_is_explicit_only_with_evidence(self):
        skill_dir = ROOT / "skills" / "atmospheric-micro-experience"
        skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        yaml = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith('---\nname: atmospheric-micro-experience\ndescription: "Explicit-only '))
        self.assertIn("allow_implicit_invocation: false", yaml)
        self.assertTrue((skill_dir / "references" / "evidence.md").is_file())
        self.assertTrue((ROOT / "skills" / "screen-motion-qa" / "references" / "interaction-a11y-checklist.md").is_file())
        self.assertTrue((ROOT / "skills" / "falsifiable-design-loop" / "references" / "evidence.md").is_file())

    def test_game_polish_pipeline_is_explicit_only_with_routing_and_evidence(self):
        skill_dir = ROOT / "skills" / "game-polish-pipeline"
        skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        yaml = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith('---\nname: game-polish-pipeline\ndescription: "Explicit-only '))
        self.assertIn("allow_implicit_invocation: false", yaml)
        self.assertTrue((skill_dir / "references" / "11-categories-routing.md").is_file())
        self.assertTrue((skill_dir / "references" / "evidence.md").is_file())
        self.assertEqual(len(installer.SKILLS), 26)

    def test_app_polish_pipeline_is_explicit_only_with_routing_template_and_evidence(self):
        skill_dir = ROOT / "skills" / "app-polish-pipeline"
        skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        yaml = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith('---\nname: app-polish-pipeline\ndescription: "Explicit-only '))
        self.assertIn("allow_implicit_invocation: false", yaml)
        self.assertTrue((skill_dir / "references" / "12-categories-routing.md").is_file())
        self.assertTrue((skill_dir / "references" / "repo-table-template.md").is_file())
        self.assertTrue((skill_dir / "references" / "evidence.md").is_file())


    def test_polish_profiles_define_direction_and_separate_implementation(self):
        for profile, count in (("game", 11), ("app", 12)):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as directory:
                home = Path(directory)
                target = home / "installed"
                installer.install(ROOT, home, profile=profile, target_dir=target)
                installer.check(ROOT, home, target_dir=target)
                skill = target / f"{profile}-polish-pipeline"
                text = (skill / "SKILL.md").read_text(encoding="utf-8")
                routing = f"references/{count}-categories-routing.md"
                self.assertTrue((skill / routing).is_file())
                sections = [s for s in text.split("\n## ")[1:] if s[:1].isdigit()]
                self.assertEqual([s[:2] for s in sections], ["1.", "2.", "3.", "4.", "5."])
                _, selection, planning, handoff, verification = sections
                self.assertIn(routing, selection)
                for doc in ("CONSTITUTION.md", "OVERVIEW.md"):
                    template = f"references/templates/{doc}"
                    self.assertIn(f"({template})", handoff if profile == "app" else sections[0])
                    self.assertTrue((skill / template).is_file())
                scorecard = (skill / "references/repo-table-template.md").read_text(encoding="utf-8")
                route_text = (skill / routing).read_text(encoding="utf-8")
                categories = re.findall(r"^\| \*\*(\d{2})\*\* \| \*\*(.*?)\*\*", route_text, re.M)
                if profile == "game":
                    categories = [(n.zfill(2), title) for n, title in
                                  re.findall(r"^\| (\d+) \| \*\*(.*?)\*\*", route_text, re.M)]
                    prompts = {int(n): q for n, q in re.findall(
                        r"^\| (\d+) \| \*\*.*?\*\* \| ([^|]+) \|", route_text, re.M)}
                    for n in range(2, count + 1):
                        self.assertEqual(prompts[n].count("？"), 2, f"game {n:02d}")
                    for n in ("03", "04"):
                        self.assertRegex(selection, rf"\*\*{n} [^\n]+只答两问")
                    self.assertIn("每类定方向先判断 AI 能否改变竞争力", selection)
                    self.assertIn("分别给方向分和最强反例", verification)
                    for question in ("为什么好玩", "为什么喜欢", "为什么持续玩"):
                        self.assertIn(question, scorecard)
                self.assertEqual([n for n, _ in categories], [f"{i:02d}" for i in range(1, count + 1)])
                summary, details = scorecard.split("## 分评分表\n")
                rows = re.findall(r"^\| (\d{2}) \| \[(.*?)\]", summary, re.M)
                self.assertEqual(rows, categories)
                cards = details.split("\n### ")[1:]
                self.assertEqual([c.splitlines()[0] for c in cards], [f"{n} {title}" for n, title in rows])
                for card in cards:
                    for field in ("评价维度", "目标标准", "目标分", "当前分"):
                        self.assertIn(field, card)
                    if profile == "app":
                        for field in ("核心能力", "核心设计", "本类结论"):
                            self.assertIn(field, card)
                    if profile == "app" and card.startswith("05 "):
                        for field in ("素材与参照库", "X 原帖直链", "演示、源码及许可", "迁移限制"):
                            self.assertIn(field, card)
                    else:
                        self.assertIn("品质参考", card)
                self.assertIn("分评分表", verification)
                self.assertIn("总评分表", verification)
                if profile == "game":
                    self.assertIn("本类结论", summary)
                    self.assert_game_deliverables(text, route_text, summary, cards)
                if profile == "app":
                    for topic in ("画风与美术风格", "视觉表现与品质", "优秀动态壁纸", "传统 App", "AI"):
                        self.assertIn(topic, selection)
                        self.assertIn(topic, cards[7])
                    self.assertIn("低亮", selection)
                    self.assertIn("跨媒介", route_text)
                    module = "product-positioning.md"
                    self.assertIn(f"(references/{module})", planning)
                    self.assertIn(f"({module})", (skill / routing).read_text(encoding="utf-8"))
                    questions = (skill / "references" / module).read_text(encoding="utf-8")
                    self.assertEqual(sum(line.startswith("## ") for line in questions.splitlines()), 3)
                role_card = cards[9 if profile == "app" else 2]
                for question in ("**人设**", "**如何表现**"):
                    self.assertIn(question, selection)
                    self.assertIn(question, role_card)
                if profile == "game":
                    for topic in ("角色主动做了什么", "人设魅力与表现"):
                        self.assertIn(topic, selection)
                        self.assertIn(topic, role_card)
                    self.assertIn("误读", role_card)
                self.assertIn("等用户选择", selection)
                self.assertIn("制定目标", planning)
                self.assertIn("交付方向与评价标准", handoff)
                self.assertIn("推荐下一类", verification)
                self.assertNotIn("自动推进", text)
                self.assertIn("只要求第 2 步", selection)
                self.assertIn("(references/implementation.md)", text)
                guide = (skill / "references/implementation.md").read_text(encoding="utf-8")
                self.assertIn("已获具体实施授权", guide)
                if profile == "game":
                    self.assertIn("参考与技术建议", handoff)
                    self.assertIn("实施授权", verification)
                    self.assertIn("分表不授予实施权限", guide)
                    self.assertNotIn("依据对应分表自主完成详细设计", guide)
                    self.assertNotIn("对照来源与现版完整循环", route_text)
                self.assertIn("返修", guide)
                prompt = (skill / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn(f"${profile}-polish-pipeline", prompt)
                self.assertNotIn("100%", prompt)

    def assert_game_deliverables(self, text, routing, summary, cards):
        # Check the installed files together. A reference-only card must not
        # force a design decision that the main workflow leaves open.
        guidance = {"01", "02", "03", "07"}
        routes = {num.zfill(2): kind for num, kind in re.findall(
            r"^\| (\d+) \| \*\*[^|]+\*\* \| [^|]+ \| ([^|]+) \|", routing, re.M)}
        overview = dict(re.findall(r"^\| (\d{2}) \| \[[^|]+ \| ([^|]+) \|", summary, re.M))
        self.assertEqual(set(routes), {card[:2] for card in cards})
        self.assertEqual(routes, overview)
        entries = {label: set(re.findall(r"\b(\d{2}) ", row))
                   for label, row in re.findall(r"^\| \*\*([^|]+)\*\* \| ([^|]+) \|", text, re.M)}
        for card in cards:
            num = card[:2]
            with self.subTest(category=num):
                self.assertEqual(routes[num], "指导思想" if num in guidance else "案例与 AI 技术参照")
                self.assertIn("方向分", card)
                self.assertIn("最强反例", card)
                self.assertEqual(len(re.findall(r"^\| [^|]+ \| 待评 \|", card, re.M)), 4 if num == "01" else 2)
                for field in ("核心能力", "核心设计"):
                    self.assertEqual(field in card, num in guidance)
                if num not in guidance:
                    self.assertIn("AI 技术参照", card)
        self.assertEqual(entries["指导思想"], guidance)
        self.assertEqual(entries["优秀案例与 AI 技术参照"], routes.keys() - guidance)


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
            installer.install(ROOT, home)
            installer.check(ROOT, home)
            installer.uninstall(home)
            installer.check_uninstalled(home)
            state = installer.read_manifest(home)
            backup = Path(state["backup_path"])
            self.assertTrue((home / "agents" / "user.toml").exists())
            installer.restore(home, backup)
            installer.check(ROOT, home)
            self.assertTrue((home / "agents" / "user.toml").exists())

    def test_uninstall_rejects_modified_managed_file(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            installer.install(ROOT, home)
            target = home / "skills" / "task-orchestrator" / "SKILL.md"
            target.write_text(target.read_text() + "changed\n")
            with self.assertRaisesRegex(ValueError, "modified managed skill"):
                installer.uninstall(home)

    def test_installed_roles_receive_current_shared_and_specific_instructions(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory).resolve()
            installer.install(ROOT, home)
            installed = home / "skills" / "task-orchestrator"
            source = ROOT / "skills" / "task-orchestrator"
            resolver = load("installed_resolver", installed / "scripts" / "resolve_role.py")
            shared = Path("prompts/_shared.md")
            for name, role in resolver.load_roles().items():
                with self.subTest(role=name):
                    result = resolver.resolve(name)
                    parts = [shared, Path(role["prompt"])]
                    self.assertEqual(result["prompt_parts"], [str(installed / part) for part in parts])
                    for part in parts:
                        self.assertIn((source / part).read_text().strip(), result["prompt"])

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
            resolver_probe = subprocess.run(
                [sys.executable, str(scripts / "resolve_role.py"), "evidence_extractor", "--without-prompt"],
                text=True, capture_output=True,
            )
            self.assertEqual(resolver_probe.returncode, 0, resolver_probe.stderr)
            self.assertEqual(json.loads(resolver_probe.stdout)["role_id"], "evidence_extractor")

    def test_profile_and_with_resolution_counts(self):
        expected_counts = {
            "all": 26,
            "core": 3,
            "game": 8,
            "game-2d": 10,
            "game-3d": 9,
            "game-full": 12,
            "app": 7,
            "hardware": 4,
            "ambient": 5,
            "storybook": 4,
            "reconstruction": 4,
        }
        for profile, count in expected_counts.items():
            with self.subTest(profile=profile):
                self.assertEqual(len(installer.resolve_skills(profile)), count)
        self.assertIn("screen-motion-qa", installer.resolve_skills("ambient"))
        game_combo = installer.resolve_skills("game-full", ("planning", "validation", "collab", "delivery"))
        self.assertEqual(len(game_combo), 17)
        self.assertNotIn("concept-to-print", game_combo)
        with self.assertRaisesRegex(ValueError, "unknown profile"):
            installer.resolve_skills("nonexistent")
        with self.assertRaisesRegex(ValueError, "unknown package"):
            installer.resolve_skills("core", ("nonexistent",))

    def test_target_dir_profile_install_preserves_unmanaged_dirs_and_checks(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory) / "codex-home"
            target_dir = Path(directory) / "agents-skills"
            personal = target_dir / "agent-reach"
            personal.mkdir(parents=True)
            (personal / "SKILL.md").write_text("personal skill\n", encoding="utf-8")

            installer.install(
                ROOT,
                home,
                profile="game-full",
                extra_packages=("planning", "validation", "collab", "delivery"),
                target_dir=target_dir,
            )
            installer.check(ROOT, home, target_dir=target_dir)
            self.assertTrue((target_dir / ".agent-skills-manifest.json").is_file())
            self.assertFalse(installer.manifest_path(home).exists())
            self.assertEqual((personal / "SKILL.md").read_text(encoding="utf-8"), "personal skill\n")
            self.assertTrue((target_dir / "game-polish-pipeline" / "SKILL.md").is_file())
            self.assertTrue(
                (target_dir / "game-polish-pipeline" / "references" / "repo-table-template.md").is_file()
            )
            self.assertFalse((target_dir / "concept-to-print").exists())

            # Switching to a smaller profile prunes previously managed skills without touching personal dirs
            installer.install(ROOT, home, profile="core", target_dir=target_dir)
            installer.check(ROOT, home, profile="core", extra_packages=(), target_dir=target_dir)
            self.assertFalse((target_dir / "game-polish-pipeline").exists())
            self.assertTrue((target_dir / "design-translator" / "SKILL.md").is_file())
            self.assertEqual((personal / "SKILL.md").read_text(encoding="utf-8"), "personal skill\n")

            installer.uninstall(home, target_dir=target_dir)
            installer.check_uninstalled(home, target_dir=target_dir)
            self.assertEqual((personal / "SKILL.md").read_text(encoding="utf-8"), "personal skill\n")


if __name__ == "__main__":
    unittest.main()
