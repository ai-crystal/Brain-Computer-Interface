# -*- coding: utf-8 -*-
"""第 4 章 图 4-1：神经前端信号链。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, TEAL, WHITE,
                      arrow, box, diagram, label, rect, save)

fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 48))

blocks = [
    ("电极", 3.0, 20.0, 14.0, 10.0, DEEP, WHITE),
    ("仪表放大器\n差分放大", 22.0, 20.0, 18.0, 10.0, DEEP_BG, INK),
    ("带通滤波\n去直流除噪声", 45.0, 20.0, 18.0, 10.0, DEEP_BG, INK),
    ("模数转换\nADC", 68.0, 20.0, 15.0, 10.0, GOLD, INK),
    ("复用输出\n串行链路", 87.0, 20.0, 12.0, 10.0, TEAL, WHITE),
]
for name, x, y, w, h, fc, tc in blocks:
    box(ax, x, y, w, h, name, fc=fc, ec=DEEP_L, tc=tc, fs=6.8)

for x0, x1 in [(17.0, 22.0), (40.0, 45.0), (63.0, 68.0), (83.0, 87.0)]:
    arrow(ax, (x0, 25.0), (x1, 25.0), color=DEEP_L, lw=1.1, mutation=9)

# 上方标注
label(ax, 31.0, 35.0, "压共模干扰", fs=6.4, color=GRAY)
label(ax, 54.0, 35.0, "限带宽", fs=6.4, color=GRAY)
label(ax, 75.5, 35.0, "数字化", fs=6.4, color=GRAY)

# 下方微伏信号说明
label(ax, 10.0, 12.0, "输入\n几十微伏", fs=6.4, color=TEAL, ha="center")
arrow(ax, (10.0, 16.0), (10.0, 20.0), color=GRAY, lw=0.9, mutation=8)
label(ax, 55.0, 12.0, "差分信号经放大、滤波、量化后，多路轮流共用 ADC", fs=6.6, color=GRAY)

save(fig, "devices", "ch04", "fig04-1.png")
