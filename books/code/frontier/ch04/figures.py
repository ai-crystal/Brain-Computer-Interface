# -*- coding: utf-8 -*-
"""第 4 章插图：视觉假体植入位置、像素数与分辨率的关系。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from matplotlib.patches import Circle
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, RED,
                      RED_L, TEAL, arrow, box, diagram, label, line, rect,
                      save)

# ------------------------------------------------------------------ 图 4-1
fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

# 光线从左进入眼球，经视网膜换能后沿视神经传到视觉皮层
box(ax, 2, 14, 24, 22, "眼球与视网膜", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.6, weight="bold")
label(ax, 14, 30.4, "视网膜上电极", fs=6.8, color=GOLD, weight="bold")
label(ax, 14, 26.8, "放在视网膜内表面（眼内）", fs=6.2, color=GRAY)
label(ax, 14, 22.0, "视网膜下电极", fs=6.8, color=TEAL, weight="bold")
label(ax, 14, 18.4, "放在视网膜下方（眼内）", fs=6.2, color=GRAY)

box(ax, 32, 18, 13, 14, "视神经", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=7.6, weight="bold")

box(ax, 74, 14, 24, 22, "视觉皮层 V1", fc=RED_L, ec=RED, tc=INK, fs=8.6, weight="bold")
label(ax, 86, 30.4, "皮层电极", fs=6.8, color=RED, weight="bold")
label(ax, 86, 26.8, "直接刺激视觉皮层", fs=6.2, color=GRAY)
label(ax, 86, 22.0, "绕过眼睛与视神经", fs=6.2, color=GRAY)

arrow(ax, (26, 25), (32, 25), color=DEEP_L, lw=1.2)
arrow(ax, (45, 25), (74, 25), color=DEEP_L, lw=1.2)

label(ax, 50, 40.5, "视网膜假体（眼内）与皮层假体（颅内）是两条不同路线", fs=7.2, color=DEEP)
label(ax, 50, 6.5, "眼内假体依赖残存的视网膜细胞与视神经，皮层假体绕过整条视路", fs=6.8, color=GRAY)

save(fig, "frontier", "ch04", "fig04-1.png")

# ------------------------------------------------------------------ 图 4-2
fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

label(ax, 25, 46.0, "电极只产生稀疏光点", fs=8.2, color=DEEP, weight="bold")
# 左：6x10 电极阵列，只有少数点亮，形成稀疏光点
rect(ax, 6, 12, 38, 30, fc="white", ec=GRAY, lw=0.8)
rows, cols = 6, 10
lit = [(0, 2), (1, 5), (1, 8), (2, 1), (2, 6), (3, 3), (3, 9), (4, 4), (4, 7), (5, 2), (5, 8)]
for r in range(rows):
    for c in range(cols):
        x = 8.4 + c * 3.4
        y = 37.5 - r * 4.6
        if (r, c) in lit:
            ax.add_patch(Circle((x, y), 1.35, facecolor=GOLD, edgecolor=GOLD, lw=0.6, alpha=0.9, zorder=4))
        else:
            ax.add_patch(Circle((x, y), 0.7, facecolor="#E3E7EB", edgecolor="none", zorder=3))
label(ax, 25, 6.5, "60 个电极产生少数光点（光幻视）", fs=6.8, color=GRAY)

label(ax, 72, 46.0, "像素数是另一回事", fs=8.2, color=RED, weight="bold")
rect(ax, 56, 12, 38, 30, fc="white", ec=GRAY, lw=0.8)
for r in range(6):
    for c in range(10):
        x = 58.4 + c * 3.4
        y = 37.5 - r * 4.6
        ax.add_patch(Circle((x, y), 1.0, facecolor=DEEP, edgecolor="none", alpha=0.75, zorder=3))
label(ax, 72, 6.5, "像素均匀、规则、覆盖整个视野", fs=6.8, color=GRAY)

label(ax, 50, 47.8, "电极数（光点数）多，不等于能拼出清晰图像", fs=7.2, color=INK, weight="bold")

save(fig, "frontier", "ch04", "fig04-2.png")
