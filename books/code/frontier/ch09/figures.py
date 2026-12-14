# -*- coding: utf-8 -*-
"""第 9 章插图：神经数据风险与保护框架、神经权利五要素。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, RED,
                      RED_L, GREEN, GREEN_L, TEAL, arrow, box, diagram, label,
                      line, rect, save)

# ------------------------------------------------------------------ 图 9-1
fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 50))

box(ax, 2, 24, 22, 14, "神经数据采集", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.2, weight="bold")
label(ax, 13, 26.4, "脑活动本身即可", fs=6.2, color=INK)
label(ax, 13, 22.8, "携带身份与状态", fs=6.2, color=INK)

box(ax, 30, 24, 26, 14, "风险", fc=RED_L, ec=RED, tc=INK, fs=8.2, weight="bold")
label(ax, 43, 27.4, "隐私泄露", fs=6.4, color=INK)
label(ax, 43, 23.6, "身份识别 · 行为预判", fs=6.4, color=INK)
label(ax, 43, 19.8, "潜在的操控风险", fs=6.4, color=INK)

box(ax, 62, 24, 30, 14, "保护措施", fc=GREEN_L, ec=GREEN, tc=INK, fs=8.2, weight="bold")
label(ax, 77, 28.0, "知情同意 · 用途限制", fs=6.4, color=INK)
label(ax, 77, 24.4, "加密存储 · 最小化", fs=6.4, color=INK)
label(ax, 77, 20.8, "删除权 · 可携带", fs=6.4, color=INK)

arrow(ax, (24, 31), (30, 31), color=RED, lw=1.1, mutation=8)
arrow(ax, (56, 31), (62, 31), color=GREEN, lw=1.1, mutation=8)

label(ax, 50, 10.0, "神经数据既是健康数据，又更接近「思想」，比普通生物数据更需要专门规则", fs=6.9, color=GRAY)
label(ax, 50, 5.4, "保护从采集前就开始：用途透明、默认最小化、给用户删除权", fs=6.9, color=GRAY)

save(fig, "frontier", "ch09", "fig09-1.png")

# ------------------------------------------------------------------ 图 9-2
fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 50))

items = [
    ("心智隐私", "不读取不应读取的内容", DEEP_BG, DEEP_L),
    ("身份认同", "干预不改变自我认同", GOLD_L, GOLD),
    ("自由意志", "决策不被人为操控", GREEN_L, GREEN),
    ("公平获得", "增强不扩大不平等", "#E7DDE8", "#6A4A6E"),
    ("防止偏见", "算法不固化偏见", RED_L, RED),
]
w, h = 17.0, 14.0
xs = [2.0, 21.0, 40.0, 59.0, 78.0]
for (title, sub, fc, ec), x in zip(items, xs):
    box(ax, x, 18, w, h, "", fc=fc, ec=ec, lw=0.9)
    label(ax, x + w / 2, 27.6, title, fs=7.2, color=INK, weight="bold")
    label(ax, x + w / 2, 21.4, sub, fs=6.2, color=GRAY)

label(ax, 50, 9.5, "神经权利试图把既有的隐私、自主、平等等原则，落到神经技术的具体场景", fs=6.9, color=GRAY)
label(ax, 50, 5.0, "智利 2021 年成为第一个把神经权利写入宪法的国家", fs=6.9, color=GRAY)

save(fig, "frontier", "ch09", "fig09-2.png")
