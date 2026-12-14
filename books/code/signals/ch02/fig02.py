import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(6.4, 3.0)
rng = np.random.default_rng(4)
t = np.linspace(0, 10, 800)
v = 0.045 * rng.normal(size=t.size)
for c in [1.2, 2.9, 4.1, 6.0, 7.8, 8.9]:
    v += -0.55 * np.exp(-((t - c) ** 2) / 0.004)
ax.plot(t, v, color=S.INK, lw=0.7)
ax.axhline(-0.22, color=S.RED, ls="--", lw=0.9)
ax.text(0.15, -0.18, "阈值", color=S.RED, fontsize=8)
for c in [1.2, 2.9, 4.1, 6.0, 7.8, 8.9]:
    ax.axvspan(c - 0.08, c + 0.08, color=S.GOLD_L, alpha=0.55)
ax.set_xlim(0, 10); ax.set_ylim(-0.65, 0.18)
ax.set_xlabel("时间（毫秒，示意）"); ax.set_ylabel("电压（归一化）")
ax.set_yticks([])
S.save(fig, "signals", "ch02", "fig02-1.png")

fig, ax = S.canvas(6.0, 3.2)
rng = np.random.default_rng(8)
centers = [(0.8, 2.2, "单元 A"), (2.6, 3.4, "单元 B"), (1.7, 0.9, "单元 C")]
colors = [S.DEEP, S.GOLD, S.TEAL]
for (cx, cy, name), col in zip(centers, colors):
    x = rng.normal(cx, 0.22, 40); y = rng.normal(cy, 0.22, 40)
    ax.scatter(x, y, s=14, color=col, alpha=0.75, edgecolors="none")
    ax.text(cx, cy + 0.38, name, ha="center", fontsize=8.5, color=col)
ax.set_xlim(0, 3.4); ax.set_ylim(0, 4.2)
ax.set_xlabel("特征 1"); ax.set_ylabel("特征 2")
S.save(fig, "signals", "ch02", "fig02-2.png")

fig, ax = S.canvas(6.0, 3.2)
rng = np.random.default_rng(9)
for (cx, cy, col, name) in [(1.0, 2.6, S.DEEP, "第 1 天"), (1.4, 2.6, S.DEEP_L, "第 3 天")]:
    ax.scatter(rng.normal(cx, 0.18, 30), rng.normal(cy, 0.18, 30), s=14, color=col, alpha=0.7)
for (cx, cy, col, name) in [(2.6, 2.6, S.GOLD, "第 1 天"), (3.0, 2.6, S.GOLD_L, "第 3 天")]:
    ax.scatter(rng.normal(cx, 0.18, 30), rng.normal(cy, 0.18, 30), s=14, color=col, alpha=0.7)
S.arrow(ax, (1.4, 3.15), (1.8, 3.15), color=S.DEEP_L, lw=0.8)
S.arrow(ax, (3.0, 3.15), (3.4, 3.15), color=S.GOLD, lw=0.8)
ax.text(1.05, 3.35, "单元 A 漂移", fontsize=8, color=S.DEEP)
ax.text(2.55, 3.35, "单元 B 漂移", fontsize=8, color=S.GOLD)
ax.set_xlim(0, 4.2); ax.set_ylim(0, 4.0)
ax.set_xlabel("特征 1"); ax.set_ylabel("特征 2")
S.save(fig, "signals", "ch02", "fig02-3.png")
