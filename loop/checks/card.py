"""读任务书开头几行（两条 --- 之间的内容）。"""
from pathlib import Path

STATES = ("没开始", "在做", "已验收")


def read_card(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    card, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            return card
        if line.startswith("  - ") and key:
            card[key].append(line[4:].strip())
        elif ":" in line:
            key, value = line.split(":", 1)
            key, value = key.strip(), value.strip()
            card[key] = value if value else []
    return None
