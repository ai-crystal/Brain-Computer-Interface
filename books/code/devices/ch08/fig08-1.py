# -*- coding: utf-8 -*-
"""第 8 章 图 8-1：双相电荷平衡脉冲与单向脉冲。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
from figstyle import DEEP, DEEP_L, GOLD, GRAY, INK, RED, TEAL, canvas, save

fig, ax = canvas(6.6, 3.8)

t = np.array([0, 1, 1.5, 2, 2.5, 3.5, 4.0])      # 双相
b = np.array([0, 1, 0, -1, 0, 0, 0])
ax.step(t, b, where="post", color=DEEP, lw=1.8, label="双相脉冲")
ax.fill_between(t, b, step="post", color=DEEP, alpha=0.12)

# 单向脉冲对比
t2 = np.array([0, 1, 2.5, 4.0])
b2 = np.array([0, 1, 0, 0])
ax.step(t2, b2, where="post", color=RED, lw=1.6, ls="--", label="单向脉冲（对照）")

ax.axhline(0, color=GRAY, lw=0.7)
ax.set_xlabel("时间")
ax.set_ylabel("电流")
ax.set_ylim(-1.4, 1.5)
ax.set_yticks([-1, 0, 1])
ax.set_yticklabels(["−I", "0", "+I"])
ax.set_xticks([])
ax.grid(True, axis="y", color="#E3E6EA", linewidth=0.5)
ax.legend(loc="lower right", frameon=False)

ax.annotate("正向相位", xy=(1.2, 0.95), xytext=(1.6, 1.2),
            fontsize=8.8, color=DEEP, arrowprops=dict(arrowstyle="->", color=DEEP, lw=0.8))
ax.annotate("反向相位\n（等面积平衡）", xy=(1.8, -0.95), xytext=(2.3, -1.2),
            fontsize=8.8, color=DEEP, arrowprops=dict(arrowstyle="->", color=DEEP, lw=0.8))
ax.text(3.0, 0.5, "净电荷为零", fontsize=8.6, color=DEEP)

save(fig, "devices", "ch08", "fig08-1.png")
