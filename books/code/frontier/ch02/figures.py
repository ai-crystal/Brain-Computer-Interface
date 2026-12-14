# -*- coding: utf-8 -*-
"""第 2 章插图：开环与自适应 DBS、beta 阈值调控。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, GREEN,
                      GREEN_L, RED, RED_L, arrow, box, diagram, label, line,
                      save)

# ------------------------------------------------------------------ 图 2-1
fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

label(ax, 26, 46.5, "开环 DBS", fs=9.0, color=DEEP, weight="bold")
box(ax, 6, 20, 18, 14, "刺激器", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.6, weight="bold")
box(ax, 34, 20, 18, 14, "电极", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.6, weight="bold")
arrow(ax, (24, 27), (34, 27), color=DEEP_L, lw=1.2)
label(ax, 26, 10.5, "固定频率、固定幅度，一直刺激", fs=6.8, color=GRAY)
label(ax, 26, 6.5, "不看大脑当下的状态", fs=6.8, color=GRAY)

label(ax, 74, 46.5, "自适应 DBS", fs=9.0, color=GOLD, weight="bold")
box(ax, 56, 32, 18, 14, "感知电极", fc=GOLD_L, ec=GOLD, tc=INK, fs=8.0, weight="bold")
box(ax, 82, 32, 18, 14, "处理器", fc=GOLD_L, ec=GOLD, tc=INK, fs=8.0, weight="bold")
box(ax, 82, 8, 18, 14, "刺激电极", fc=RED_L, ec=RED, tc=INK, fs=8.0, weight="bold")
arrow(ax, (74, 39), (82, 39), color=GOLD, lw=1.2)
arrow(ax, (91, 32), (91, 22), color=GOLD, lw=1.2)
arrow(ax, (82, 15), (74, 15), color=RED, lw=1.2)
arrow(ax, (65, 32), (65, 15), color=RED, lw=1.2, ls=(0, (2, 2)))
label(ax, 91, 41.6, "读到标志物", fs=6.6, color=GOLD)
label(ax, 74, 11.2, "只在需要时刺激", fs=6.6, color=RED)
label(ax, 74, 6.5, "刺激强度随标志物变化", fs=6.8, color=GRAY)

save(fig, "frontier", "ch02", "fig02-1.png")

# ------------------------------------------------------------------ 图 2-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 示意：STN 的 beta 功率升高对应运动迟缓，超过阈值即触发刺激
line(ax, (8, 8), (8, 42), color=GRAY, lw=0.8)
line(ax, (8, 8), (96, 8), color=GRAY, lw=0.8)
label(ax, 4.5, 40.5, "beta\n功率", fs=6.6, color=GRAY, ha="center")
label(ax, 88, 5.2, "时间", fs=6.6, color=GRAY, ha="center")

# 阈值线
line(ax, (8, 30), (96, 30), color=RED, lw=0.9, ls=(0, (4, 3)))
label(ax, 96, 31.6, "阈值", fs=6.6, color=RED, ha="right")

# beta 功率起伏曲线（示意，非真实数据）
xs = [8 + i * 8 for i in range(12)]
ys = [12, 13, 16, 20, 26, 33, 36, 34, 27, 20, 15, 12]
ax.plot(xs, ys, color=DEEP, lw=1.5, zorder=2)
for x, y in zip(xs, ys):
    ax.plot([x], [y], "o", color=DEEP, ms=2.2, zorder=3)

# 超过阈值区间加阴影
ax.fill_between([40, 64], 8, 30, color=RED, alpha=0.10, zorder=1)
label(ax, 52, 24.4, "超过阈值", fs=6.8, color=RED)
label(ax, 52, 20.8, "触发刺激", fs=6.8, color=RED)
label(ax, 20, 36.4, "症状轻时\nbeta 低", fs=6.6, color=DEEP)
label(ax, 86, 36.4, "症状缓解后\nbeta 回落", fs=6.6, color=DEEP)

label(ax, 50, 45.5, "自适应 DBS：以生物标志物幅度决定刺激时机与强度（示意）", fs=7.0, color=INK)

save(fig, "frontier", "ch02", "fig02-2.png")
