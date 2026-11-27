#!/usr/bin/env python3
"""检查任务书目录：状态只能是三种之一，同一时间只有一段「在做」。

用法：python3 check_one_open.py docs/规划/任务书
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from card import STATES, read_card


def problems(folder):
    found, doing = [], []
    for path in sorted(Path(folder).glob("*.md")):
        card = read_card(path)
        if not card or "编号" not in card:
            continue
        state = card.get("状态")
        if state not in STATES:
            found.append(f"{path.name}：状态是「{state}」，只能是 {'、'.join(STATES)}")
        if state == "在做":
            doing.append(path.name)
    if len(doing) > 1:
        found.append(f"同时有 {len(doing)} 段「在做」：{'、'.join(doing)}。一次只开一段。")
    return found


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    found = problems(sys.argv[1])
    if found:
        print("不过：")
        print("\n".join(f"  {item}" for item in found))
        sys.exit(1)
    print("过：最多只有一段「在做」，状态都在三种之内。")


if __name__ == "__main__":
    main()
