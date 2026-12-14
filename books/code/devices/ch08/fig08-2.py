# -*- coding: utf-8 -*-
"""第 8 章 图 8-2：香农安全准则示意（双对数）。

log(D) = k - log(Q)，k≈1.85，D 为电荷密度（μC/cm²），Q 为每相电荷（μC）。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
from figstyle import DEEP, DEEP_L, GOLD, GRAY, INK, RED, canvas, save

fig, ax = canvas(6.6, 3.7)

Q = np.logspace(-2, 1, 200)          # 0.01 ~ 10 μC
k = 1.85
D = 10 ** k / Q                      # 安全边界：log D = k - log Q

ax.loglog(Q, D, color=DEEP, lw=1.8)
ax.fill_between(Q, D, 1e5, color=RED, alpha=0.10)
ax.fill_between(Q, D, 1e-2, color="#DFF0E4", alpha=0.5)

ax.text(0.03, 2e4, "危险区", fontsize=10, color=RED)
ax.text(3.0, 0.2, "安全区", fontsize=10, color=DEEP)
ax.text(0.5, 500, "log D = k − log Q\nk≈1.85", fontsize=9.5, color=DEEP)

ax.set_xlabel("每相电荷 Q（μC）")
ax.set_ylabel("电荷密度 D（μC/cm²）")
ax.set_ylim(1e-2, 1e5)
ax.grid(True, which="both", color="#E3E6EA", linewidth=0.5)

save(fig, "devices", "ch08", "fig08-2.png")
