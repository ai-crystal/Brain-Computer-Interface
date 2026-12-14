# -*- coding: utf-8 -*-
"""第 7 章 图 7-1：两种植入路径。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, RED, TEAL, WHITE,
                      arrow, box, diagram, label, line, rect, save)

fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 52))

# 左：开颅路径
label(ax, 24.0, 48.0, "开颅路径：从头骨进", fs=7.4, color=DEEP, weight="bold")
# 颅骨 + 头皮
rect(ax, 4.0, 34.0, 42.0, 4.0, fc="#EDE0D6", ec=GRAY, lw=0.8)
label(ax, 25.0, 36.0, "头皮与颅骨", fs=6.2, color=INK)
# 硬脑膜
rect(ax, 6.0, 31.0, 38.0, 2.5, fc="#E7DDE8", ec=GRAY, lw=0.7)
label(ax, 25.0, 29.0, "硬脑膜", fs=6.2, color=GRAY)
# 皮层
rect(ax, 8.0, 20.0, 34.0, 9.0, fc=DEEP_BG, ec=DEEP_L, lw=0.8)
label(ax, 25.0, 24.5, "大脑皮层", fs=6.6, color=DEEP)
# 电极插入
rect(ax, 23.0, 22.0, 4.0, 12.0, fc="#9AA5B1", ec=GRAY, lw=0.8)
label(ax, 27.5, 30.5, "电极", fs=6.2, color=GRAY, ha="left")
arrow(ax, (25.0, 38.0), (25.0, 34.5), color=RED, lw=1.2, mutation=9)
label(ax, 25.0, 14.0, "创伤大，信号直接", fs=6.4, color=RED)

# 右：血管内路径
label(ax, 76.0, 48.0, "血管内路径：从血管进", fs=7.4, color=DEEP, weight="bold")
# 血管（横向管道）
rect(ax, 56.0, 30.0, 40.0, 5.0, fc="#F0EAD6", ec=GOLD, lw=1.0)
label(ax, 76.0, 32.5, "上矢状窦（血管）", fs=6.2, color=GOLD)
# 支架电极
for x in (62.0, 68.0, 74.0, 80.0, 86.0):
    line(ax, (x, 29.5), (x, 35.5), color=TEAL, lw=1.0)
line(ax, (61.0, 32.0), (87.0, 32.0), color=TEAL, lw=1.0)
label(ax, 76.0, 37.0, "支架电极贴血管内壁", fs=6.4, color=TEAL)
# 皮层（血管旁）
rect(ax, 58.0, 16.0, 36.0, 10.0, fc=DEEP_BG, ec=DEEP_L, lw=0.8)
label(ax, 76.0, 21.0, "皮层（经血管壁感应）", fs=6.4, color=DEEP)
# 导管进入
line(ax, (94.0, 32.5), (88.0, 32.5), color=GOLD, lw=1.6)
arrow(ax, (94.0, 32.5), (89.0, 32.5), color=GOLD, lw=1.2, mutation=9)
label(ax, 76.0, 10.0, "创伤小，信号受位置限制", fs=6.4, color=TEAL)

save(fig, "devices", "ch07", "fig07-1.png")
