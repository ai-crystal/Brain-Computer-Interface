# -*- coding: utf-8 -*-
"""第 3 章 图 3-1：Utah 阵列结构。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, WHITE,
                      box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

# 左：顶视图（10×10 网格）
label(ax, 22.0, 47.0, "顶视：10×10 针床", fs=7.6, color=DEEP, weight="bold")
rect(ax, 4.0, 12.0, 36.0, 32.0, fc=WHITE, ec=GRAY, lw=0.8)
for i in range(10):
    for j in range(10):
        cx = 7.5 + i * 3.5
        cy = 15.0 + j * 2.8
        rect(ax, cx, cy, 2.6, 2.0, fc=DEEP_BG, ec=DEEP_L, lw=0.5)
# 标注 96 记录 + 4 参考
label(ax, 22.0, 8.5, "100 根针：96 记录 + 4 参考", fs=6.6, color=GRAY)

# 右：侧视图
label(ax, 76.0, 47.0, "侧视：1 mm 尖针", fs=7.6, color=DEEP, weight="bold")
rect(ax, 56.0, 12.0, 40.0, 32.0, fc="#FBFCFD", ec=GRAY, lw=0.8)
# 基底
rect(ax, 60.0, 38.0, 32.0, 4.0, fc="#9AA5B1", ec=GRAY, lw=0.8)
label(ax, 76.0, 40.0, "硅基底 4.2 mm", fs=6.6, color=INK)
# 一排针（示意若干根）
for i in range(9):
    x = 62.0 + i * 3.9
    line(ax, (x, 38.0), (x, 20.0), color=DEEP_L, lw=1.2)
    line(ax, (x, 20.0), (x + 1.2, 14.5), color=GOLD, lw=1.2)
    line(ax, (x, 20.0), (x - 1.2, 14.5), color=GOLD, lw=1.2)
label(ax, 76.0, 16.5, "针尖镀铂铱，针身聚对二甲苯绝缘", fs=6.4, color=GRAY)
label(ax, 76.0, 13.8, "针长约 1 mm", fs=6.4, color=GRAY)

save(fig, "devices", "ch03", "fig03-1.png")
