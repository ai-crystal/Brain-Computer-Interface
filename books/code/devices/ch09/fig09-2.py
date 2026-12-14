# -*- coding: utf-8 -*-
"""第 9 章 图 9-2：高风险植入器械的审批路径。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GRAY, INK, TEAL, WHITE,
                      arrow, box, diagram, label, rect, save)

fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 主流程
steps = [
    ("IDE\n研究性器械豁免", 2.0, DEEP_BG),
    ("可行性研究\n小样本", 26.0, DEEP_BG),
    ("确证试验\n关键临床证据", 50.0, DEEP_BG),
    ("PMA\n上市前批准", 74.0, GOLD),
]
for name, x, fc in steps:
    box(ax, x, 22.0, 20.0, 12.0, name, fc=fc, ec=DEEP_L, tc=INK, fs=6.8)

for x in [2.0, 26.0, 50.0, 74.0]:
    if x < 74.0:
        arrow(ax, (x + 20.4, 28.0), (x + 24.6, 28.0), color=DEEP_L, lw=1.1, mutation=9)

# 上市后随访
box(ax, 30.0, 6.0, 40.0, 10.0, "上市后随访\n持续收集长期安全数据", fc="#DFF0E4", ec=TEAL, tc=INK, fs=6.8)
arrow(ax, (84.0, 22.0), (50.0, 16.5), color=GRAY, lw=0.9, mutation=8)

label(ax, 50.0, 41.0, "风险越高的器械，证据要求越多，周期越长", fs=6.8, color=GRAY)

save(fig, "devices", "ch09", "fig09-2.png")
