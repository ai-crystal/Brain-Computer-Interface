# -*- coding: utf-8 -*-
"""单册正文快速体检（不检查站点文件），供写作阶段使用。

用法：python books/build/check_text.py basics
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"
BAN = ["首先，", "其次，", "总而言之", "值得注意的是", "不难发现", "让我们一起",
       "在当今时代", "本章将", "本章小结", "要点回顾", "综上所述", "众所周知",
       "随着科技的", "随着技术", "总的来说", "综上可见", "接下来我们",
       "我们可以看到", "在当今", "不得不说", "值得一提的是", "需要注意的是",
       "换句话说", "事实上", "毫无疑问", "赋能", "抓手", "本章将", "本节将",
       "我们将看到", "让我们", "一起来看"]


def han(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def main() -> None:
    name = sys.argv[1]
    book = BOOKS / name
    struct = json.loads((book / "structure.json").read_text(encoding="utf-8"))
    chs = []
    for part in struct.get("parts", []):
        for ch in part.get("chapters", []):
            chs.append(book / "chapters" / (ch if ch.endswith(".md") else ch + ".md"))
    probs = []
    total = 0
    for n, p in enumerate(chs, 1):
        if not p.exists() or not p.read_text(encoding="utf-8").strip():
            probs.append("缺章 %s" % p.name)
            continue
        text = p.read_text(encoding="utf-8")
        c = han(text)
        total += c
        if c < 2800:
            probs.append("%s 字数偏少：%d" % (p.name, c))
        m = re.match(r"^#\s+第\s*(\d+)\s*章", text)
        if not m:
            probs.append("%s 缺少“# 第 N 章”标题" % p.name)
        elif int(m.group(1)) != n:
            probs.append("%s 章号不符：%s" % (p.name, m.group(1)))
        for w in BAN:
            if w in text:
                probs.append("%s 出现套话“%s”" % (p.name, w))
        for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
            if img.startswith("http"):
                continue
            if not (p.parent / img).resolve().exists():
                probs.append("%s 图片缺失：%s" % (p.name, img))
        if text.count(":::") % 2:
            probs.append("%s 的 ::: 数量为奇数" % p.name)
        heads = re.findall(r"^##\s+(.+)$", text, re.M)
        if len(heads) < 4:
            probs.append("%s 小节数偏少（%d）" % (p.name, len(heads)))
        for h in heads:
            if not re.match(r"^\d+\.\d+\s", h):
                probs.append("%s 二级标题缺少编号：%s" % (p.name, h))
        if len(re.findall(r"^\s*```", text, re.M)) % 2:
            probs.append("%s 代码围栏数量为奇数" % p.name)
        for cap in re.findall(r"!\[图\s*(\d+)-", text):
            if int(cap) != n:
                probs.append("%s 图号章号不符：图 %s" % (p.name, cap))
    for part in struct.get("parts", []):
        pf = book / part["file"]
        if not pf.exists() or not pf.read_text(encoding="utf-8").strip():
            probs.append("缺分编导语 " + part["file"])
    print("== %s：正文 %d 字，%d 个问题" % (name, total, len(probs)))
    for x in probs:
        print("   -", x)
    if probs:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
