# -*- coding: utf-8 -*-
"""第 1 章 图 1-2：电极植入后周围组织随时间的反应。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from matplotlib.patches import Circle
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, LGRAY, PLUM,
                      RED, RED_L, TEAL, WHITE, arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 52))

# 三个时间面板
panels = [("植入当天", 2.0, "#FBF4F0"), ("数日内", 36.0, "#F4F6F8"), ("数周后", 70.0, "#F0F4F2")]
for name, px, fc in panels:
    rect(ax, px, 4.0, 28.0, 40.0, fc=fc, ec=GRAY, lw=0.8)
    label(ax, px + 14.0, 42.8, name, fs=7.6, color=DEEP, weight="bold")

# 电极（中央竖条）
def electrode(cx, top=16.0):
    rect(ax, cx - 2.4, 6.0, 4.8, top - 6.0, fc="#9AA5B1", ec=GRAY, lw=0.8)
    label(ax, cx, 2.2, "电极", fs=6.4, color=GRAY)

# 面板1：血管破裂、细胞死亡
electrode(16.0)
for x, y in [(10.0, 14.0), (13.0, 20.0), (21.0, 12.0), (22.5, 22.0)]:
    ax.add_patch(Circle((x, y), 1.1, facecolor=RED_L, edgecolor=RED, lw=0.7, zorder=4))
label(ax, 16.0, 34.0, "血管破裂", fs=6.6, color=RED)
label(ax, 16.0, 31.0, "局部出血与细胞死亡", fs=6.2, color=GRAY)

# 面板2：小胶质细胞激活迁移
electrode(50.0)
for x, y in [(44.0, 10.0), (46.5, 16.0), (56.0, 9.0), (54.0, 18.0), (44.5, 26.0), (55.5, 28.0)]:
    ax.add_patch(Circle((x, y), 0.9, facecolor=PLUM, edgecolor=DEEP_L, lw=0.6, zorder=4))
arrow(ax, (46.0, 14.0), (48.0, 13.0), color=PLUM, lw=0.8, mutation=7)
label(ax, 50.0, 34.0, "小胶质细胞", fs=6.6, color=PLUM)
label(ax, 50.0, 31.0, "被激活并向电极迁移", fs=6.2, color=GRAY)

# 面板3：胶质瘢痕
electrode(84.0)
rect(ax, 79.0, 6.0, 10.0, 28.0, fc="#E7DDE8", ec=PLUM, lw=0.9, alpha=0.9, zorder=2)
label(ax, 84.0, 32.2, "胶质瘢痕", fs=6.6, color=PLUM)
for x, y in [(76.0, 20.0), (90.5, 14.0), (75.5, 10.0), (91.0, 24.0)]:
    ax.add_patch(Circle((x, y), 0.7, facecolor=DEEP_L, edgecolor=DEEP, lw=0.5, zorder=5))
label(ax, 84.0, 39.2, "星形胶质细胞增殖", fs=5.8, color=GRAY)
label(ax, 84.0, 37.2, "把电极与健康神经元隔开", fs=5.8, color=GRAY)


save(fig, "devices", "ch01", "fig01-2.png")
