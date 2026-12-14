# -*- coding: utf-8 -*-
"""第 2 章 图 2-1：神经电极材料杨氏模量对比（对数坐标）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
from figstyle import DEEP, DEEP_L, GOLD, GRAY, INK, PLUM, canvas, save

fig, ax = canvas(6.6, 3.6)
names = ["脑组织", "PDMS", "聚对二甲苯", "聚酰亚胺", "硅", "铂", "钨"]
values = [1e3, 2e6, 3e9, 4e9, 1.65e11, 1.68e11, 4.0e11]
colors = [GOLD, PLUM, DEEP_L, DEEP_L, DEEP, DEEP, DEEP]
y = np.arange(len(names))[::-1]

ax.barh(y, values, color=colors, height=0.55, edgecolor="none")
ax.set_xscale("log")
ax.set_xlim(1e2, 1e13)
ax.set_yticks(y)
ax.set_yticklabels(names, fontsize=10.5)
ax.set_xlabel("杨氏模量（Pa，对数坐标）")
ax.grid(True, which="both", axis="x", color="#E3E6EA", linewidth=0.5)

for yi, v in zip(y, values):
    text = "≈1 kPa" if v == 1e3 else ("≈2 MPa" if v == 2e6 else "≈%g GPa" % (v / 1e9))
    ax.text(v * 1.5, yi, text, va="center", ha="left", fontsize=9, color=INK)

save(fig, "devices", "ch02", "fig02-1.png")
