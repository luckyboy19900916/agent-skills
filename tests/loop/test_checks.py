import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKS = ROOT / "loop" / "checks"
sys.path.insert(0, str(CHECKS))

import check_one_open
import check_report
import check_scope
from card import read_card

CARD = """---
编号: L1-01
状态: {state}
验收: 甲写信放飞，信进乙的信箱。
只许改:
  - mobile/
  - backend/
---

# 正文
"""

GLOSSARY = """## 可以用的词

| 词 | 意思（一句大白话） |
| --- | --- |
| 信箱 | 每个人自己的信 |
| Web | App 的网页版 |

## 不许用的词

| 词 | 换成 |
| --- | --- |
| 闭环 | 说清楚从哪一步到哪一步 |
"""


class CardTest(unittest.TestCase):
    def test_example_card_is_readable(self):
        card = read_card(ROOT / "loop" / "示例" / "任务书-Letter-01.md")
        self.assertEqual(card["编号"], "L1-01")
        self.assertEqual(card["状态"], "没开始")
        self.assertEqual(card["只许改"], ["mobile/", "backend/"])

    def test_file_without_header_is_not_a_card(self):
        self.assertIsNone(read_card(ROOT / "loop" / "README.md"))


class ScopeTest(unittest.TestCase):
    def test_outside_lists_only_paths_beyond_allowed(self):
        paths = [
            "mobile/src/app.tsx",
            "backend/main.ts",
            "mobilex/a.ts",
            "PRODUCT.md",
            "docs/以后再看.md",
            "docs/规划/任务书/L1-01-卡住.md",
            "docs/规划/任务书/L1-02-卡住.md",
        ]
        bad = check_scope.outside(paths, ["mobile/", "backend/"], "docs/规划/任务书", "L1-01")
        self.assertEqual(bad, ["mobilex/a.ts", "PRODUCT.md", "docs/规划/任务书/L1-02-卡住.md"])

    def test_command_fails_on_change_outside_scope(self):
        env = dict(
            os.environ,
            GIT_AUTHOR_NAME="Project Workspace", GIT_AUTHOR_EMAIL="workspace@example.invalid",
            GIT_COMMITTER_NAME="Project Workspace", GIT_COMMITTER_EMAIL="workspace@example.invalid",
        )
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            cards = repo / "docs" / "规划" / "任务书"
            cards.mkdir(parents=True)
            card = cards / "L1-01-送信.md"
            card.write_text(CARD.format(state="在做"), encoding="utf-8")
            (repo / "PRODUCT.md").write_text("产品\n", encoding="utf-8")
            for args in (["init", "-q"], ["add", "-A"], ["commit", "-q", "--no-verify", "-m", "start"]):
                subprocess.run(["git", "-C", tmp, *args], check=True, env=env)
            run = lambda: subprocess.run(
                [sys.executable, str(CHECKS / "check_scope.py"), str(card)], capture_output=True, text=True
            )

            (repo / "mobile").mkdir()
            (repo / "mobile" / "写信.tsx").write_text("x\n", encoding="utf-8")
            self.assertEqual(run().returncode, 0)

            (repo / "PRODUCT.md").write_text("改了产品\n", encoding="utf-8")
            result = run()
            self.assertEqual(result.returncode, 1)
            self.assertIn("PRODUCT.md", result.stdout)


class ReportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.glossary = Path(self.tmp.name) / "词表.md"
        self.glossary.write_text(GLOSSARY, encoding="utf-8")
        self.allowed, self.banned = check_report.read_glossary(self.glossary)

    def tearDown(self):
        self.tmp.cleanup()

    def test_plain_report_passes(self):
        text = "这一段做到了，请验收。\n在 App 的 Web 版里打开信箱。\n![画面](artifacts/L1-01/a.png)\n"
        self.assertEqual(check_report.problems(text, self.allowed, self.banned), [])

    def test_numbers_unknown_words_and_banned_words_are_reported(self):
        text = "DSK-T06 已完成。\nSTART 时同事务消费。\n形成闭环。\n"
        found = check_report.problems(text, self.allowed, self.banned)
        self.assertEqual(len(found), 3)
        self.assertIn("DSK-T06", found[0])
        self.assertIn("START", found[1])
        self.assertIn("闭环", found[2])


class OneOpenTest(unittest.TestCase):
    def write(self, folder, name, state):
        (Path(folder) / name).write_text(CARD.format(state=state), encoding="utf-8")

    def test_one_open_passes_and_notes_are_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.write(tmp, "L1-01.md", "已验收")
            self.write(tmp, "L1-02.md", "在做")
            (Path(tmp) / "L1-02-卡住.md").write_text("卡在第 3 步\n", encoding="utf-8")
            self.assertEqual(check_one_open.problems(tmp), [])

    def test_two_open_or_unknown_state_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.write(tmp, "L1-01.md", "在做")
            self.write(tmp, "L1-02.md", "在做")
            self.write(tmp, "L1-03.md", "基本完成")
            found = check_one_open.problems(tmp)
            self.assertEqual(len(found), 2)


if __name__ == "__main__":
    unittest.main()
