#!/usr/bin/env python3
"""检查给用户的汇报：不出现编号、词表以外的英文词、不许用的词。

用法：python3 check_report.py <汇报> --词表 docs/词表.md
"""
import argparse
import re
import sys
from pathlib import Path

BUILT_IN = {"app", "ios", "android", "expo", "letter", "focus", "sleep", "owl", "dot"}
NUMBER = re.compile(r"(?<![A-Za-z0-9])[A-Z]{1,6}\d*-[A-Z]{0,4}\d+(?![A-Za-z0-9])")
WORD = re.compile(r"[A-Za-z][A-Za-z0-9_.+/-]*[A-Za-z0-9]|[A-Za-z]{2,}")
LINK_TARGET = re.compile(r"\]\([^)]*\)|https?://\S+")


def read_glossary(path):
    allowed, banned, section = set(), {}, None
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = "allowed" if "可以用的词" in line else "banned" if "不许用的词" in line else None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not section or not line.startswith("|") or len(cells) < 2 or set(cells[0]) <= {"-", " ", ":"}:
            continue
        if cells[0] in ("词",):
            continue
        if section == "allowed":
            allowed.add(cells[0].lower())
        else:
            banned[cells[0]] = cells[1]
    return allowed, banned


def problems(text, allowed, banned):
    found = []
    for number, raw in enumerate(text.splitlines(), 1):
        line = LINK_TARGET.sub("]", raw)
        for word, instead in banned.items():
            if word in line:
                found.append(f"第 {number} 行：不许用「{word}」，换成：{instead}")
        for match in NUMBER.finditer(line):
            found.append(f"第 {number} 行：出现编号「{match.group()}」，请把这件事直接说出来")
        for match in WORD.finditer(NUMBER.sub(" ", line)):
            word = match.group()
            if word.lower() not in allowed and word.lower() not in BUILT_IN:
                found.append(f"第 {number} 行：「{word}」不在词表里，换成大白话，或先加进词表")
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("report")
    parser.add_argument("--词表", dest="glossary", required=True)
    args = parser.parse_args()

    allowed, banned = read_glossary(args.glossary)
    found = problems(Path(args.report).read_text(encoding="utf-8"), allowed, banned)
    if found:
        print(f"不过：{args.report} 有 {len(found)} 处要改：")
        print("\n".join(f"  {item}" for item in found))
        sys.exit(1)
    print("过：汇报里没有编号、词表以外的英文词和不许用的词。")


if __name__ == "__main__":
    main()
