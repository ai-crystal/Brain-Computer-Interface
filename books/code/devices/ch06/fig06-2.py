# -*- coding: utf-8 -*-
"""第 6 章 图 6-2：加速老化外推（阿伦尼乌斯示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
from figstyle import DEEP, DEEP_L, GOLD, GRAY, INK, RED, canvas, save

fig, ax = canvas(6.6, 3.5)

# 横轴 1/T（10^-3 K^-1），从高温到低温
inv_T = np.linspace(2.4, 3.4, 100)   # 约 294K(21C) 到 417K(144C)
# 失效时间对数与 1/T 成正比：ln t = a*(1/T) + b，取 a=10, b=-10
a, b = 11.0, -12.0
ln_t = a * inv_T + b
ax.plot(inv_T, ln_t, color=DEEP, lw=1.6)

# 高温实测点（示意落在直线上）
meas_x = np.array([2.55, 2.70, 2.85, 3.00])
meas_y = a * meas_x + b
ax.scatter(meas_x, meas_y, color=GOLD, zorder=5, s=28)
for xi, yi in zip(meas_x, meas_y):
    ax.plot([xi, xi], [yi, -18], color=GRAY, lw=0.5, ls=(0, (2, 3)), zorder=1)

# 体温点（310K，1/T=3.23）
body_x = 3.23
body_y = a * body_x + b
ax.scatter([body_x], [body_y], color=RED, zorder=6, s=40)
ax.annotate("体温外推点", xy=(body_x, body_y), xytext=(body_x - 0.42, body_y - 2.2),
            fontsize=9, color=RED, arrowprops=dict(arrowstyle="->", color=RED, lw=0.9))

ax.set_xlabel("1/T（10⁻³ K⁻¹）")
ax.set_ylabel("失效时间对数")
ax.set_ylim(-18, 8)
ax.set_xticks([2.4, 2.6, 2.8, 3.0, 3.2, 3.4])
ax.grid(True, color="#E3E6EA", linewidth=0.5)
ax.text(3.02, 4.0, "高温区外推", fontsize=8.6, color=DEEP, rotation=0)
ax.text(2.5, 6.0, "温度过高曲线偏离直线\n（新失效机制）", fontsize=8.2, color=GRAY, ha="left")

save(fig, "devices", "ch06", "fig06-2.png")
