# -*- coding: utf-8 -*-
"""第 9 章 图 9-1：器械制造流程主线。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, TEAL, WHITE,
                      arrow, box, diagram, label, rect, save)

fig, ax = diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 48))

stages = ["设计", "原材料", "加工", "封装", "灭菌", "出厂检验"]
w = 14.0
h = 12.0
xs = [2.0, 18.0, 34.0, 50.0, 66.0, 82.0]
for name, x in zip(stages, xs):
    fc = DEEP_BG if name != "出厂检验" else GOLD
    tc = INK if name != "出厂检验" else INK
    box(ax, x, 20.0, w, h, name, fc=fc, ec=DEEP_L, tc=tc, fs=7.2)

for x in xs[:-1]:
    arrow(ax, (x + w + 0.4, 26.0), (x + w + 4.6, 26.0), color=DEEP_L, lw=1.1, mutation=9)

# 下方质量记录带
rect(ax, 2.0, 6.0, 94.0, 8.0, fc="#F0EAD6", ec=GOLD, lw=0.8)
label(ax, 49.0, 10.0, "每一步都有质量记录，任何一批产品都能追溯来源", fs=6.8, color=GOLD)

for x in xs:
    arrow(ax, (x + w / 2, 20.0), (x + w / 2, 14.5), color=GOLD, lw=0.7, mutation=7)

label(ax, 49.0, 36.0, "环节越多，良率越关键；任何一步波动都要能被发现", fs=6.8, color=GRAY)

save(fig, "devices", "ch09", "fig09-1.png")
