# -*- coding: utf-8 -*-
"""第 5 章 图 5-2：经皮导线与无线植入的对照。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from matplotlib.patches import Circle
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, RED, TEAL, WHITE,
                      arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

# 左：经皮导线
label(ax, 24.0, 46.5, "经皮导线：皮肤留下永久开口", fs=7.4, color=DEEP, weight="bold")
# 皮肤（中间有洞）
rect(ax, 4.0, 26.0, 42.0, 6.0, fc="#EDE0D6", ec=GRAY, lw=0.8)
label(ax, 25.0, 29.0, "皮肤", fs=6.6, color=INK)
# 导线穿过
rect(ax, 23.5, 6.0, 3.0, 20.0, fc="#9AA5B1", ec=GRAY, lw=0.8)
rect(ax, 23.5, 32.0, 3.0, 12.0, fc="#9AA5B1", ec=GRAY, lw=0.8)
label(ax, 27.0, 40.0, "导线", fs=6.4, color=GRAY, ha="left")
# 洞
rect(ax, 22.0, 26.0, 6.0, 6.0, fc=WHITE, ec=RED, lw=1.0)
# 细菌沿导线进入
for x, y in [(19.0, 38.0), (20.5, 34.0), (21.0, 30.0)]:
    ax.add_patch(Circle((x, y), 0.8, facecolor=RED, edgecolor="none", alpha=0.7, zorder=5))
arrow(ax, (19.0, 38.0), (20.0, 34.0), color=RED, lw=0.8, mutation=7)
label(ax, 12.0, 41.0, "细菌沿导线进入颅腔", fs=6.4, color=RED, ha="left")

# 右：无线植入
label(ax, 76.0, 46.5, "无线植入：皮肤完整闭合", fs=7.4, color=DEEP, weight="bold")
rect(ax, 56.0, 26.0, 42.0, 6.0, fc="#EDE0D6", ec=GRAY, lw=0.8)
label(ax, 77.0, 29.0, "皮肤（完整）", fs=6.6, color=INK)
# 皮下植入物
box(ax, 70.0, 8.0, 14.0, 10.0, "植入物", fc=TEAL, ec=TEAL, tc=WHITE, fs=7.0)
# 无线信号弧线
arrow(ax, (60.0, 33.0), (72.0, 18.5), color=TEAL, lw=1.2, mutation=9)
label(ax, 58.0, 41.0, "供电与数据穿透皮肤", fs=6.4, color=TEAL, ha="left")

label(ax, 50.0, 3.5, "少一根线，感染的通道就少一条", fs=6.8, color=GRAY)

save(fig, "devices", "ch05", "fig05-2.png")
