# -*- coding: utf-8 -*-
"""第 5 章插图：海马记忆假体回路、记忆增强闭环。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, TEAL,
                      arrow, box, diagram, label, line, rect, save)

# ------------------------------------------------------------------ 图 5-1
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 海马内的三突触回路简化：CA3 -> CA1，假体在 CA1 处补上被损伤截断的信号
box(ax, 2, 16, 24, 18, "输入\nCA3", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.4, weight="bold")
box(ax, 42, 16, 24, 18, "假体模型\n预测输出", fc=GOLD_L, ec=GOLD, tc=INK, fs=8.4, weight="bold")
box(ax, 76, 16, 22, 18, "输出\nCA1", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.4, weight="bold")

arrow(ax, (26, 25), (42, 25), color=DEEP_L, lw=1.2)
arrow(ax, (66, 25), (76, 25), color=GOLD, lw=1.2)

label(ax, 14, 39.2, "记录 CA3 的放电", fs=6.8, color=INK)
label(ax, 54, 39.2, "非线性模型算出\nCA1 应有的输出", fs=6.8, color=INK)
label(ax, 87, 39.2, "用电刺激\n补上丢失的输出", fs=6.8, color=INK)

line(ax, (2, 34), (98, 34), color=GRAY, lw=0.6, ls=(0, (2, 2)))
label(ax, 50, 8.5, "思路：记忆在 CA3 与 CA1 之间传递，损伤常截断这一步", fs=7.0, color=GRAY)
label(ax, 50, 4.5, "假体读取输入、预测并重建输出，等于在受损处搭一座桥", fs=7.0, color=GRAY)

save(fig, "frontier", "ch05", "fig05-1.png")

# ------------------------------------------------------------------ 图 5-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

stages = [
    ("记录脑活动", "学习时的神经信号", DEEP_BG, DEEP_L),
    ("判断记忆状态", "预测这次会不会记住", GOLD_L, GOLD),
    ("在编码时刺激", "对易忘时刻补刺激", "#F0DEDA", "#9B4A3F"),
]
w, h = 24.0, 14.0
xs = [2.0, 38.0, 74.0]
for (title, sub, fc, ec), x in zip(stages, xs):
    box(ax, x, 18, w, h, "", fc=fc, ec=ec, lw=0.9)
    label(ax, x + w / 2, 27.4, title, fs=7.4, color=INK, weight="bold")
    label(ax, x + w / 2, 22.0, sub, fs=6.5, color=GRAY)

arrow(ax, (26, 25), (38, 25), color=DEEP_L, lw=1.1, mutation=8)
arrow(ax, (62, 25), (74, 25), color=GOLD, lw=1.1, mutation=8)

label(ax, 50, 10.0, "只对预测「记不住」的时刻干预，而不是时刻都刺激", fs=7.0, color=INK)
label(ax, 50, 5.6, "证据强度仍是争论焦点：早期结果来自少数受试者与小样本", fs=6.8, color=GRAY)

save(fig, "frontier", "ch05", "fig05-2.png")
