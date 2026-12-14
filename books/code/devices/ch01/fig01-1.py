# -*- coding: utf-8 -*-
"""第 1 章 图 1-1：电极与电解质界面的双电层。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, LGRAY, TEAL,
                      WHITE, arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.7, xlim=(0, 100), ylim=(0, 54))

# 金属电极
box(ax, 3.0, 30.0, 24.0, 20.0, "金属电极", fc=DEEP, ec=DEEP, tc=WHITE, fs=8.6, weight="bold")
# 金属一侧的电子
for i in range(7):
    y = 31.5 + i * 2.7
    label(ax, 25.6, y, "−", fs=9.5, color=GOLD, weight="bold")

# 界面缝隙（水分子壳）
rect(ax, 27.0, 30.0, 6.0, 20.0, fc="#EAF1F7", ec=DEEP_L, lw=0.8)
label(ax, 30.0, 40.0, "水分子壳", fs=6.6, color=DEEP, rotation=90, ha="center", va="center")

# 溶液一侧的阳离子（致密层 + 扩散层）
for i in range(7):
    y = 31.5 + i * 2.7
    label(ax, 33.8, y, "+", fs=9.0, color=DEEP_L, weight="bold")
for i in range(7):
    y = 31.5 + i * 2.7
    label(ax, 37.2, y, "+", fs=8.0, color="#8FA9C4", weight="bold")

# 溶液本体
box(ax, 40.0, 30.0, 30.0, 20.0, "溶液（盐水）\nNa+  Cl−", fc=DEEP_BG, ec=DEEP_L, fs=7.8)
# 溶液里的离子示意
for i in range(4):
    label(ax, 52.0 + i * 5.0, 35.2, "+", fs=7.0, color=DEEP_L)
    label(ax, 54.5 + i * 5.0, 40.0, "−", fs=7.0, color=GOLD)

label(ax, 15.0, 47.0, "电子堆积", fs=6.8, color=GRAY)
label(ax, 55.0, 47.0, "离子排列", fs=6.8, color=GRAY)

# 下方等效电路
box(ax, 6.0, 6.0, 34.0, 16.0, "", fc=WHITE, ec=GRAY, lw=0.8, zorder=1)
label(ax, 23.0, 19.6, "界面等效电路", fs=7.0, color=DEEP, weight="bold")
# 电容 Cd（两条平行线）
line(ax, (10.0, 9.0), (10.0, 14.0), color=DEEP, lw=1.6)
line(ax, (13.0, 9.0), (13.0, 14.0), color=DEEP, lw=1.6)
label(ax, 11.5, 7.2, "Cd", fs=7.0, color=DEEP)
# 法拉第电阻 Rf
line(ax, (20.0, 9.0), (20.0, 14.0), color=GOLD, lw=1.4)
line(ax, (20.0, 9.0), (26.0, 9.0), color=GOLD, lw=1.4)
line(ax, (26.0, 9.0), (26.0, 11.5), color=GOLD, lw=1.4)
line(ax, (26.0, 11.5), (20.0, 11.5), color=GOLD, lw=1.4)
line(ax, (20.0, 11.5), (20.0, 14.0), color=GOLD, lw=1.4)
label(ax, 28.0, 11.5, "Rf", fs=7.0, color=GOLD)

# 从上方界面指向下方电路的箭头
arrow(ax, (30.0, 29.0), (23.0, 22.2), color=GRAY, lw=0.9, mutation=8)

save(fig, "devices", "ch01", "fig01-1.png")
