# -*- coding: utf-8 -*-
"""第 2 章 图 2-2：刚性电极与柔性电极的机械失配对比。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from matplotlib.patches import Circle
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, RED, TEAL, WHITE,
                      arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 左：刚性电极
label(ax, 24.0, 46.5, "刚性电极：组织动，电极不动", fs=7.6, color=DEEP, weight="bold")
rect(ax, 4.0, 6.0, 42.0, 34.0, fc="#FBF4F0", ec=GRAY, lw=0.8)
# 组织基底（带波浪微动箭头）
for x in (10.0, 18.0, 26.0, 34.0):
    line(ax, (x, 8.0), (x + 3.0, 8.0), color=TEAL, lw=1.0)
label(ax, 25.0, 10.5, "组织随呼吸心跳微动", fs=6.4, color=TEAL)
# 刚性电极竖在中间
rect(ax, 22.0, 14.0, 6.0, 22.0, fc="#9AA5B1", ec=GRAY, lw=0.8)
label(ax, 25.0, 40.0, "硬电极", fs=7.0, color=INK)
# 摩擦处
ax.add_patch(Circle((25.0, 18.0), 1.4, facecolor=RED, edgecolor="none", alpha=0.55, zorder=5))
label(ax, 25.0, 12.2, "界面持续摩擦", fs=6.4, color=RED)
arrow(ax, (30.0, 34.0), (34.0, 34.0), color=TEAL, lw=1.0, mutation=8)
arrow(ax, (20.0, 20.0), (16.0, 20.0), color=TEAL, lw=1.0, mutation=8)

# 右：柔性电极
label(ax, 76.0, 46.5, "柔性电极：随组织一起弯折", fs=7.6, color=DEEP, weight="bold")
rect(ax, 56.0, 6.0, 42.0, 34.0, fc="#F0F4F2", ec=GRAY, lw=0.8)
for x in (62.0, 70.0, 78.0, 86.0):
    line(ax, (x, 8.0), (x + 3.0, 8.0), color=TEAL, lw=1.0)
label(ax, 77.0, 10.5, "组织同样在微动", fs=6.4, color=TEAL)
# 柔性电极（弯折）
line(ax, (74.0, 14.0), (74.0, 20.0), color=GRAY, lw=2.0)
line(ax, (74.0, 20.0), (76.0, 26.0), color=GRAY, lw=2.0)
line(ax, (76.0, 26.0), (74.0, 32.0), color=GRAY, lw=2.0)
line(ax, (74.0, 32.0), (75.0, 38.0), color=GRAY, lw=2.0)
label(ax, 82.0, 34.0, "软电极随组织弯曲", fs=7.0, color=INK)
label(ax, 77.0, 40.0, "界面相对位移小", fs=6.4, color=TEAL)
label(ax, 77.0, 36.8, "免疫反应更轻", fs=6.4, color=TEAL)

label(ax, 50.0, 3.5, "失配越小，摩擦越小，长期记录越稳", fs=6.8, color=GRAY)

save(fig, "devices", "ch02", "fig02-2.png")
