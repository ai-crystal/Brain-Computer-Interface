# -*- coding: utf-8 -*-
"""书稿体检：结构、字数、插图、格式、链接。

用法：
    python books/build/check_all.py            # 检查全部册
    python books/build/check_all.py basic      # 只检查某一册
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"
SITE = "https://ai-crystal.github.io/Brain-Computer-Interface"

BAN = [
    "首先，", "其次，", "最后一点", "总而言之", "值得注意的是", "不难发现",
    "让我们一起", "在当今时代", "本章将", "本章小结", "要点回顾",
    "综上所述", "众所周知", "随着科技的", "随着技术",
    "总的来说", "综上可见", "接下来我们", "我们可以看到",
    "在当今", "不得不说", "值得一提的是", "需要注意的是", "换句话说",
    "事实上", "毫无疑问", "众所周知", "赋能", "抓手", "闭环生态",
    "本章将", "本节将", "我们将看到", "让我们", "一起来看",
]

CN_NUM = "零一二三四五六七八九十"


def han_count(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def structure(book: Path) -> dict:
    return json.loads((book / "structure.json").read_text(encoding="utf-8"))


def chapters(book: Path) -> list[Path]:
    out = []
    for part in structure(book).get("parts", []):
        for ch in part.get("chapters", []):
            out.append(book / "chapters" / (ch if ch.endswith(".md") else ch + ".md"))
    return out


def check_book(book: Path, min_chars: int = 2800) -> list[str]:
    probs: list[str] = []
    struct = structure(book)
    chs = chapters(book)
    if not chs:
        probs.append("structure.json 没有章节")
    for n, p in enumerate(chs, 1):
        if not p.exists():
            probs.append("缺章 %s" % p.name)
            continue
        text = p.read_text(encoding="utf-8")
        chars = han_count(text)
        if chars < min_chars:
            probs.append("%s 字数偏少：%d" % (p.name, chars))
        m = re.match(r"^#\s+第\s*(\d+)\s*章", text)
        if not m:
            probs.append("%s 缺少“# 第 N 章”标题" % p.name)
        elif int(m.group(1)) != n:
            probs.append("%s 章号不符：标题 %s，应为 %d" % (p.name, m.group(1), n))
        for word in BAN:
            if word in text:
                probs.append("%s 出现套话“%s”" % (p.name, word))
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
        inside, bad_fence = False, False
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                if not inside:
                    if not line.strip()[3:].strip():
                        bad_fence = True
                    inside = True
                else:
                    inside = False
        if bad_fence:
            probs.append("%s 有未标语言的代码块" % p.name)
        if "```" in text:
            if len(re.findall(r"^\s*```", text, re.M)) % 2:
                probs.append("%s 代码围栏数量为奇数" % p.name)
        # 图号与章号是否对齐
        for cap in re.findall(r"!\[图\s*(\d+)-", text):
            if int(cap) != n:
                probs.append("%s 图号章号不符：图 %s" % (p.name, cap))
    for rel in ("front/preface.md", "front/copyright.md", "front/titlepage.md",
                "appendix/glossary.md", "README.md", "_sidebar.md",
                "book.json", "structure.json"):
        if not (book / rel).exists():
            probs.append("缺文件 " + rel)
    for part in struct.get("parts", []):
        if not (book / part["file"]).exists():
            probs.append("缺分卷导语 " + part["file"])
    for back in struct.get("back", []):
        if not (book / back["file"]).exists():
            probs.append("缺后记 " + back["file"])
    if not (book / "images" / "cover.jpg").exists():
        probs.append("缺封面图 images/cover.jpg")
    # 侧栏链接落地
    sb = book / "_sidebar.md"
    if sb.exists():
        for link in re.findall(r"\]\((/[^)\s']+)", sb.read_text(encoding="utf-8")):
            rel = link.strip("/")
            if rel.endswith(".pdf"):
                if not (ROOT / "output" / Path(rel).name).exists():
                    probs.append("侧栏 PDF 不存在：" + link)
                continue
            if not (ROOT / rel).exists() and not (ROOT / rel.replace("books/", "books/")).exists():
                probs.append("侧栏链接失效：" + link)
    return probs


def main() -> None:
    names = sys.argv[1:] or [d.name for d in sorted(BOOKS.iterdir())
                             if (d / "book.json").exists()]
    total = 0
    for name in names:
        book = BOOKS / name
        probs = check_book(book)
        chars = sum(han_count(p.read_text(encoding="utf-8")) for p in chapters(book) if p.exists())
        print("== %-10s 正文 %6d 字，%d 个问题" % (name, chars, len(probs)))
        for x in probs[:60]:
            print("   -", x)
        total += len(probs)
    print("合计问题：", total)
    if total:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
