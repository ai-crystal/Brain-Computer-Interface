import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

# 图 7-1 双相脉冲
fig, ax = S.canvas(6.4, 3.0)
t = np.array([0, 0.2, 0.2, 0.5, 0.5, 0.8, 0.8, 1.2])
v = np.array([0, 0, -0.6, -0.6, 0.6, 0.6, 0, 0])
ax.plot(t, v, color=S.DEEP, lw=2.0)
ax.axhline(0, color=S.GRAY, lw=0.8)
ax.set_xlim(-0.05, 1.3)
ax.set_ylim(-1.0, 1.0)
ax.set_xlabel("时间（毫秒，示意）")
ax.set_ylabel("电流")
ax.set_yticks([-0.6, 0, 0.6])
ax.set_yticklabels(["负相", "0", "正相"])
ax.annotate("注入电荷", xy=(0.35, -0.6), xytext=(0.35, -0.88),
            ha="center", fontsize=8.5, color=S.RED,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.8))
ax.annotate("回收电荷", xy=(0.65, 0.6), xytext=(0.65, 0.86),
            ha="center", fontsize=8.5, color=S.GREEN,
            arrowprops=dict(arrowstyle="-|>", color=S.GREEN, lw=0.8))
ax.annotate("两相面积相等", xy=(0.42, 0.05), xytext=(0.95, 0.25),
            fontsize=8.5, color=S.GRAY,
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.7))
S.save(fig, "basics", "ch07", "fig07-1.png")

# 图 7-2 双向闭环
fig, ax = S.diagram(6.8, 3.6)
S.box(ax, 2, 30, 26, 12, "运动皮层", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 36, 30, 26, 12, "解码器", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 70, 30, 26, 12, "机械手", fc=S.GOLD_L, ec=S.GOLD, fs=7.6)
S.box(ax, 70, 8, 26, 12, "传感器", fc=S.GREEN_L, ec=S.GREEN, fs=7.6)
S.box(ax, 36, 8, 26, 12, "刺激器", fc=S.PLUM_L, ec=S.PLUM, fs=7.6)
S.box(ax, 2, 8, 26, 12, "感觉皮层", fc=S.PLUM_L, ec=S.PLUM, fs=7.6)
S.arrow(ax, (28, 36), (36, 36))
S.arrow(ax, (62, 36), (70, 36))
S.arrow(ax, (83, 30), (83, 20), color=S.GREEN)
S.arrow(ax, (70, 14), (62, 14), color=S.GREEN)
S.arrow(ax, (36, 14), (28, 14), color=S.PLUM)
S.arrow(ax, (15, 20), (15, 30), color=S.PLUM)
S.label(ax, 50, 46, "运动意图", fs=7.2, color=S.GRAY)
S.label(ax, 50, 3, "触觉与压力反馈", fs=7.2, color=S.GREEN)
S.label(ax, 20, 24, "皮层整合", fs=6.8, color=S.PLUM)
S.save(fig, "basics", "ch07", "fig07-2.png")
