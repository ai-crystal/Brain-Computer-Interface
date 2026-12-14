# -*- coding: utf-8 -*-
"""第 7 章插图：非侵入式技术的分辨率-深度量级示意、聚焦超声。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from matplotlib.patches import Ellipse, Circle
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, TEAL,
                      RED, arrow, box, diagram, label, line, rect, save)

# ------------------------------------------------------------------ 图 7-1
fig, ax = diagram(6.8, 3.8, xlim=(0, 100), ylim=(0, 50))

# 定性坐标：横轴为空间分辨率（左粗右细），纵轴为可达深度（下浅上深）
arrow(ax, (8, 8), (96, 8), color=GRAY, lw=1.0)
arrow(ax, (8, 8), (8, 46), color=GRAY, lw=1.0)
label(ax, 92, 4.5, "空间分辨率 → 越细", fs=6.6, color=GRAY)
label(ax, 4.0, 44.5, "深度 ↑", fs=6.6, color=GRAY)

# 各技术的量级位置（示意椭圆，非精确坐标）
def blob(cx, cy, rw, rh, text, fc, ec):
    ax.add_patch(Ellipse((cx, cy), rw, rh, facecolor=fc, edgecolor=ec, lw=0.9, alpha=0.9, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=7.2, color=INK, zorder=4, linespacing=1.25)

blob(24, 11, 20, 8, "耳道 EEG", "#EDF2F7", DEEP_L)
blob(38, 17, 22, 8, "高密度 EEG", "#EDF2F7", DEEP_L)
blob(56, 32, 22, 9, "OPM-MEG", "#E7DDE8", "#6A4A6E")
blob(74, 43, 22, 9, "功能超声 fUS", "#DCE8DE", "#4F7A5B")
blob(84, 24, 24, 9, "经颅聚焦超声", "#F0DEDA", "#9B4A3F")

label(ax, 50, 49.0, "不同非侵入式路线在分辨率与深度之间各有取舍（量级示意）", fs=7.0, color=INK)

save(fig, "frontier", "ch07", "fig07-1.png")

# ------------------------------------------------------------------ 图 7-2
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

# 换能器阵列聚焦超声到脑内一点
box(ax, 30, 38, 40, 8, "超声换能器阵列", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.0, weight="bold")
for x in (36, 44, 52, 60):
    line(ax, (x, 38), (50, 22), color=DEEP_L, lw=0.7, alpha=0.6)
    line(ax, (x, 38), (50, 24), color=DEEP_L, lw=0.7, alpha=0.35)

# 颅骨层
rect(ax, 18, 34, 64, 2.4, fc="#E8E2D6", ec=GRAY, lw=0.7)
label(ax, 88, 35.2, "颅骨", fs=6.6, color=GRAY, ha="left")

# 脑组织
rect(ax, 20, 12, 60, 22, fc="#FBFCFD", ec=GRAY, lw=0.7)
label(ax, 85, 16, "脑组织", fs=6.6, color=GRAY, ha="left")

# 聚焦点
ax.add_patch(Circle((50, 22), 2.6, facecolor=RED, edgecolor="#9B4A3F", lw=0.8, alpha=0.85, zorder=4))
label(ax, 50, 22, "焦点", fs=6.4, color="white", zorder=5, weight="bold")
label(ax, 58, 28.6, "毫米级焦点", fs=6.8, color=RED, ha="left")

label(ax, 50, 5.5, "多路超声在目标点叠加增强，实现毫米级、可逆的神经调控", fs=7.0, color=GRAY)

save(fig, "frontier", "ch07", "fig07-2.png")
