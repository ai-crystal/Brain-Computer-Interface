# -*- coding: utf-8 -*-
"""第 4 章 图 4-2：前端指标与功耗预算的约束。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, RED, TEAL, WHITE,
                      arrow, box, diagram, label, rect, save)

fig, ax = diagram(6.8, 3.3, xlim=(0, 100), ylim=(0, 48))

# 顶部三个"要功耗"的指标
items = [
    ("低噪声", "加大电流", 4.0),
    ("高增益带宽", "加大电流", 38.0),
    ("高速 ADC", "加大电流", 72.0),
]
for name, sub, x in items:
    box(ax, x, 30.0, 24.0, 10.0, name + "\n" + sub, fc=DEEP_BG, ec=DEEP_L, fs=7.0)

# 三条箭头汇入下方预算池
for x in (16.0, 50.0, 84.0):
    arrow(ax, (x, 30.0), (x, 20.0), color=DEEP_L, lw=1.1, mutation=9)

# 功耗预算池
box(ax, 28.0, 8.0, 44.0, 12.0, "总功耗预算\n毫瓦级", fc="#F5E5E2", ec=RED, fs=7.4, weight="bold")
label(ax, 50.0, 3.5, "被组织温升死死卡住：每通道只剩几十微瓦", fs=6.6, color=RED)

label(ax, 50.0, 44.0, "每一项指标都要拿功耗换，池子却几乎见底", fs=6.8, color=GRAY)

save(fig, "devices", "ch04", "fig04-2.png")
