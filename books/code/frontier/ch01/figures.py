# -*- coding: utf-8 -*-
"""第 1 章插图：闭环回路与延迟预算。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, RED,
                      RED_L, arrow, box, diagram, label, line, save)

# ------------------------------------------------------------------ 图 1-1
fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

# 四个环节构成一个循环：大脑 -> 采集 -> 判断 -> 刺激 -> 回到大脑
box(ax, 4, 33, 22, 12, "大脑", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=9.0, weight="bold")
label(ax, 15, 35.6, "异常活动", fs=7.0, color=INK)

box(ax, 44, 33, 22, 12, "采集", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=9.0, weight="bold")
label(ax, 55, 35.6, "电极记录信号", fs=7.0, color=INK)

box(ax, 44, 8, 22, 12, "判断", fc=GOLD_L, ec=GOLD, tc=INK, fs=9.0, weight="bold")
label(ax, 55, 10.6, "算法决定是否刺激", fs=7.0, color=INK)

box(ax, 4, 8, 22, 12, "刺激", fc=RED_L, ec=RED, tc=INK, fs=9.0, weight="bold")
label(ax, 15, 10.6, "脉冲干预", fs=7.0, color=INK)

arrow(ax, (26, 39), (44, 39), color=DEEP_L, lw=1.2)
arrow(ax, (55, 33), (55, 20), color=DEEP_L, lw=1.2)
arrow(ax, (44, 14), (26, 14), color=RED, lw=1.2)
arrow(ax, (15, 8), (15, 33), color=RED, lw=1.2)

label(ax, 15, 45.2, "记录", fs=7.4, color=DEEP, weight="bold")
label(ax, 55, 45.2, "判断", fs=7.4, color=GOLD, weight="bold")
label(ax, 15, 3.2, "刺激", fs=7.4, color=RED, weight="bold")
label(ax, 50, 25.6, "回路总延迟决定\n能否在扩散前干预", fs=7.0, color=GRAY, ha="center")

save(fig, "frontier", "ch01", "fig01-1.png")

# ------------------------------------------------------------------ 图 1-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

stages = [
    ("采集与放大", "模拟前端", DEEP_BG, DEEP_L),
    ("模数转换", "连续信号变离散", DEEP_BG, DEEP_L),
    ("特征计算", "提取判据", GOLD_L, GOLD),
    ("分类判断", "决定是否干预", GOLD_L, GOLD),
    ("刺激输出", "电流脉冲", RED_L, RED),
]
w, h = 17.0, 10.0
xs = [2.0, 21.5, 41.0, 60.5, 80.0]
for (title, sub, fc, ec), x in zip(stages, xs):
    box(ax, x, 20, w, h, "", fc=fc, ec=ec, lw=0.9)
    label(ax, x + w / 2, 26.6, title, fs=7.0, color=INK, weight="bold")
    label(ax, x + w / 2, 22.4, sub, fs=6.3, color=GRAY)

for x in xs[:-1]:
    arrow(ax, (x + w + 0.4, 25), (x + w + 3.2, 25), color=DEEP_L, lw=1.0, mutation=8)

label(ax, 50, 36.6, "采集与计算通常比刺激本身更慢，是延迟的主要来源", fs=6.8, color=GRAY)
line(ax, (2, 14), (97, 14), color=GRAY, lw=0.6, ls=(0, (2, 2)))
label(ax, 50, 10.6, "回路总延迟 = 各环节延迟之和", fs=7.0, color=INK, weight="bold")
label(ax, 50, 6.4, "延迟越短，越能在异常活动扩散前完成干预", fs=6.8, color=GRAY)

save(fig, "frontier", "ch01", "fig01-2.png")
