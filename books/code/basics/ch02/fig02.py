import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

# 图 2-1 神经元与动作电位
fig, ax = S.diagram(6.8, 3.4)
cx, cy = 22, 25
ax.add_patch(S.plt.Circle((cx, cy), 5.2, fc=S.DEEP_BG, ec=S.DEEP, lw=1.2, zorder=3))
for x, y in [(8, 36), (7, 27), (8, 16), (14, 41), (14, 9), (18, 43)]:
    S.line(ax, (cx - 3.2, cy + 2.8), (x, y), color=S.DEEP_L, lw=1.0)
    ax.plot(x, y, "o", color=S.DEEP_L, ms=2.6)
S.line(ax, (cx + 5.2, cy), (48, cy), color=S.DEEP, lw=1.6)
for dy in (-3, 0, 3):
    S.line(ax, (48, cy), (54, cy + dy), color=S.DEEP, lw=1.0)
    ax.plot(54, cy + dy, "o", color=S.GOLD, ms=3)
S.label(ax, 3, 45, "树突", fs=7.2, ha="left")
S.label(ax, 22, 17.5, "胞体", fs=7.2)
S.label(ax, 36, 28.5, "轴突", fs=7.2)
S.label(ax, 56, 31, "突触末梢", fs=7.2, ha="left")

# 动作电位波形
x0, y0 = 64, 15
t = np.array([0, 2, 4, 6, 8, 10, 12, 14, 18, 22, 30, 40])
v = np.array([0, 0, 1, 12, 19, -4, -7, -2, 0, 0, 0, 0])
ax.plot(x0 + t * 0.65, y0 + v * 0.62, color=S.RED, lw=1.6)
S.arrow(ax, (x0 - 2, y0 - 4), (x0 - 2, y0 + 15), color=S.GRAY, lw=0.8)
S.arrow(ax, (x0 - 2, y0 - 4), (x0 + 28, y0 - 4), color=S.GRAY, lw=0.8)
S.label(ax, x0 + 14, y0 + 17, "膜电位", fs=7.0, color=S.GRAY)
S.label(ax, x0 + 20, y0 - 7.5, "时间", fs=7.0, color=S.GRAY)
S.label(ax, x0 + 16, y0 + 8, "1～2 ms", fs=7.0, color=S.RED)
S.save(fig, "basics", "ch02", "fig02-1.png")

# 图 2-2 三种尺度
fig, ax = S.diagram(6.8, 3.6)
rng = np.random.default_rng(7)
S.rect(ax, 19, 34, 79, 13, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
for x in np.sort(rng.uniform(24, 94, 26)):
    S.line(ax, (x, 36), (x, 45), color=S.DEEP, lw=0.9)
S.label(ax, 3, 41.0, "单细胞尖峰", fs=7.4, ha="left")
S.label(ax, 3, 36.5, "毫秒，微伏", fs=6.8, color=S.GRAY, ha="left")

S.rect(ax, 19, 19, 79, 12, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
x = np.linspace(21, 96, 400)
y = 25 + 2.0 * np.sin(x / 4.2) + 1.0 * np.sin(x / 1.7 + 1) + 0.5 * rng.normal(size=x.size)
ax.plot(x, y, color=S.TEAL, lw=1.1)
S.label(ax, 3, 26.5, "局部场电位", fs=7.4, ha="left")
S.label(ax, 3, 21.8, "百毫秒，微伏", fs=6.8, color=S.GRAY, ha="left")

S.rect(ax, 19, 3, 79, 13, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
y2 = 9.5 + 1.6 * np.sin(x / 9.0) + 0.7 * np.sin(x / 3.0 + 2)
ax.plot(x, y2, color=S.GOLD, lw=1.3)
S.label(ax, 3, 10.8, "头皮脑电", fs=7.4, ha="left")
S.label(ax, 3, 5.8, "秒，十微伏", fs=6.8, color=S.GRAY, ha="left")
S.arrow(ax, (22, 1.5), (95, 1.5), color=S.GRAY, lw=0.8)
S.label(ax, 55, -1.4, "时间尺度逐级放大", fs=7.2, color=S.GRAY)
S.save(fig, "basics", "ch02", "fig02-2.png")
