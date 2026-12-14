# -*- coding: utf-8 -*-
"""第 6 章 图 6-1：植入物封装剖面。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, TEAL, WHITE,
                      arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 钛壳
rect(ax, 12.0, 14.0, 56.0, 26.0, fc="#E8ECEF", ec=GRAY, lw=1.0)
label(ax, 68.5, 34.0, "钛壳", fs=6.8, color=DEEP, ha="left", weight="bold")

# 内部电子系统
rect(ax, 18.0, 20.0, 40.0, 12.0, fc=DEEP_BG, ec=DEEP_L, lw=0.8)
label(ax, 38.0, 26.0, "电子系统", fs=7.2, color=DEEP, weight="bold")

# 馈通（右端穿出）
rect(ax, 58.0, 22.0, 10.0, 8.0, fc=GOLD, ec=GOLD, lw=0.8)
label(ax, 63.0, 26.0, "馈通", fs=6.6, color=WHITE)
# 电极引线从馈通伸出
line(ax, (68.0, 26.0), (86.0, 26.0), color=DEEP_L, lw=1.6)
label(ax, 86.0, 28.5, "电极引线", fs=6.6, color=DEEP_L, ha="left")

# 熔封标注
arrow(ax, (63.0, 30.0), (63.0, 40.0), color=GRAY, lw=0.8, mutation=7)

# 涂层
rect(ax, 10.0, 40.0, 60.0, 3.0, fc="#DFF0E4", ec=TEAL, lw=0.7)
label(ax, 40.0, 45.0, "生物相容涂层", fs=6.4, color=TEAL)

label(ax, 40.0, 8.0, "水汽、离子被挡在壳外，电信号经馈通进出", fs=6.8, color=GRAY)

save(fig, "devices", "ch06", "fig06-1.png")
