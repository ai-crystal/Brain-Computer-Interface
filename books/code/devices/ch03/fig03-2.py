# -*- coding: utf-8 -*-
"""第 3 章 图 3-2：通道密度与组织损伤的权衡。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, RED, TEAL, WHITE,
                      arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 坐标轴示意
line(ax, (18.0, 8.0), (18.0, 44.0), color=GRAY, lw=1.0)
line(ax, (18.0, 8.0), (92.0, 8.0), color=GRAY, lw=1.0)
label(ax, 9.0, 26.0, "记录密度", fs=7.0, color=GRAY, rotation=90)
label(ax, 55.0, 4.5, "组织损伤", fs=7.0, color=GRAY)

# 三个区域的器件示意
box(ax, 26.0, 12.0, 14.0, 8.0, "稀疏", fc=DEEP_BG, ec=DEEP_L, fs=7.2)
box(ax, 48.0, 20.0, 14.0, 8.0, "折中", fc="#F0EAD6", ec=GOLD, fs=7.2)
box(ax, 70.0, 32.0, 14.0, 8.0, "密集", fc="#F5E5E2", ec=RED, fs=7.2)

# 权衡曲线
line(ax, (33.0, 16.0), (55.0, 24.0), color=DEEP_L, lw=1.2)
line(ax, (55.0, 24.0), (77.0, 36.0), color=RED, lw=1.2)

label(ax, 33.0, 13.0, "信号少但创伤小", fs=6.4, color=TEAL)
label(ax, 77.0, 40.0, "信号多但创伤大", fs=6.4, color=RED)
label(ax, 55.0, 30.0, "真正的上限由组织\n能容忍的损伤决定", fs=6.6, color=GRAY, ha="left")

# 右上"损伤主导"与左下"信息不足"
label(ax, 84.0, 42.0, "损伤主导区", fs=6.6, color=RED)
label(ax, 24.0, 22.0, "信息不足区", fs=6.6, color=TEAL)

save(fig, "devices", "ch03", "fig03-2.png")
