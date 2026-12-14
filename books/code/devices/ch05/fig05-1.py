# -*- coding: utf-8 -*-
"""第 5 章 图 5-1：植入式脑机接口的无线链路。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, TEAL, WHITE,
                      arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 52))

# 皮肤分隔线
line(ax, (4.0, 27.0), (96.0, 27.0), color=GRAY, lw=1.0, ls=(0, (4, 3)))
label(ax, 4.0, 25.5, "皮肤", fs=6.6, color=GRAY, ha="left")

# 体外
label(ax, 12.0, 47.0, "体外", fs=7.0, color=GRAY)
box(ax, 8.0, 33.0, 16.0, 10.0, "发射线圈", fc=DEEP_BG, ec=DEEP_L, fs=6.8)
box(ax, 60.0, 33.0, 16.0, 10.0, "处理器\n解调", fc=DEEP_BG, ec=DEEP_L, fs=6.8)

# 体内
label(ax, 12.0, 20.0, "体内", fs=7.0, color=GRAY)
box(ax, 8.0, 6.0, 16.0, 10.0, "接收线圈", fc=GOLD, ec=GOLD, tc=WHITE, fs=6.8)
box(ax, 60.0, 6.0, 16.0, 10.0, "射频发射", fc=TEAL, ec=TEAL, tc=WHITE, fs=6.8)

# 感应耦合
arrow(ax, (16.0, 33.0), (16.0, 16.5), color=GOLD, lw=1.4, mutation=10)
label(ax, 32.0, 30.5, "感应耦合供电", fs=6.6, color=GOLD)
# 射频上传
arrow(ax, (68.0, 16.0), (68.0, 32.5), color=TEAL, lw=1.4, mutation=10)
label(ax, 86.0, 24.0, "射频遥测", fs=6.6, color=TEAL)

# 电池方案（右下角小图）
box(ax, 82.0, 6.0, 14.0, 10.0, "电池\n（备选）", fc="#F0EAD6", ec=GOLD, fs=6.4)
label(ax, 89.0, 2.8, "自带电源", fs=6.0, color=GRAY)

save(fig, "devices", "ch05", "fig05-1.png")
