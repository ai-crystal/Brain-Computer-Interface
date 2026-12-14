# -*- coding: utf-8 -*-
"""第 7 章 图 7-2：三种植入路径的创伤与信号权衡。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, RED, TEAL, WHITE,
                      box, diagram, label, line, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 坐标示意
line(ax, (16.0, 8.0), (16.0, 44.0), color=GRAY, lw=1.0)
line(ax, (16.0, 8.0), (92.0, 8.0), color=GRAY, lw=1.0)
label(ax, 8.0, 26.0, "信号质量", fs=7.0, color=GRAY, rotation=90)
label(ax, 54.0, 4.0, "创伤大小", fs=7.0, color=GRAY)

# 三个方案
box(ax, 24.0, 36.0, 18.0, 8.0, "开颅皮层植入\n信号最好创伤最大", fc="#F5E5E2", ec=RED, fs=6.4)
box(ax, 46.0, 20.0, 18.0, 8.0, "深部电极\n居中", fc="#F0EAD6", ec=GOLD, fs=6.8)
box(ax, 68.0, 10.0, 18.0, 8.0, "血管内植入\n创伤最小信号受限", fc="#DFF0E4", ec=TEAL, fs=6.4)

# 趋势线
line(ax, (33.0, 40.0), (55.0, 24.0), color=DEEP_L, lw=1.2)
line(ax, (55.0, 24.0), (77.0, 14.0), color=TEAL, lw=1.2)

label(ax, 40.0, 46.0, "创伤越小，能到的位置越受限", fs=6.6, color=GRAY)

save(fig, "devices", "ch07", "fig07-2.png")
