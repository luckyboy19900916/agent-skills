#!/usr/bin/env python3
"""检查改动是否都在任务书「只许改」之内。

用法：python3 check_scope.py <任务书> [--base <分支或提交>]
在产品仓库里运行。--base 是这一段开始前的位置，默认 HEAD（只看还没提交的改动）。
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from card import read_card

ALWAYS_ALLOWED = ("docs/以后再看.md",)


def outside(paths, allowed, card_dir, number):
    notes = (f"{card_dir}/{number}-卡住", f"{card_dir}/{number}-改设计")
    bad = []
    for path in paths:
        if path in ALWAYS_ALLOWED or path.startswith(notes):
            continue
        if not any(path == a.rstrip("/") or path.startswith(a.rstrip("/") + "/") for a in allowed):
            bad.append(path)
    return bad


def changed_paths(root, base):
    def names(*args):
        out = subprocess.check_output(["git", "-C", root, *args, "-z"])
        return [p for p in out.decode("utf-8").split("\0") if p]

    return sorted(set(names("diff", "--name-only", base) + names("ls-files", "--others", "--exclude-standard")))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("card")
    parser.add_argument("--base", default="HEAD")
    args = parser.parse_args()

    card = read_card(args.card)
    if not card or not isinstance(card.get("只许改"), list) or not card.get("编号"):
        sys.exit(f"{args.card}：开头缺少「编号」或「只许改」，见 loop/格式/任务书.md")

    card_path = Path(args.card).resolve()
    root = subprocess.check_output(
        ["git", "-C", str(card_path.parent), "rev-parse", "--show-toplevel"], text=True
    ).strip()
    card_rel = card_path.relative_to(root).as_posix()
    card_dir = Path(card_rel).parent.as_posix()
    paths = [p for p in changed_paths(root, args.base) if p != card_rel]
    bad = outside(paths, card["只许改"], card_dir, card["编号"])
    if bad:
        print(f"不过：{card['编号']} 只许改 {'、'.join(card['只许改'])}，但下面这些也被改了：")
        for path in bad:
            print(f"  {path}")
        sys.exit(1)
    print(f"过：{len(paths)} 处改动都在「只许改」之内。")


if __name__ == "__main__":
    main()
