import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(6.4, 3.0)
f = np.linspace(0.5, 45, 800)
p = 1.0 / f ** 0.7 + 0.55 * np.exp(-((f - 10) ** 2) / 6) + 0.25 * np.exp(-((f - 22) ** 2) / 20)
ax.plot(f, p, color=S.DEEP, lw=1.5)
bands = [(0.5, 4, "δ", S.DEEP_XL), (4, 8, "θ", S.GOLD_L), (8, 13, "α", S.GREEN_L),
         (13, 30, "β", S.PLUM_L), (30, 45, "γ", S.RED_L)]
for lo, hi, name, col in bands:
    ax.axvspan(lo, hi, color=col, alpha=0.7, zorder=0)
    ax.text((lo + hi) / 2, 2.25, name, ha="center", fontsize=9, color=S.INK)
ax.set_xlim(0.5, 45); ax.set_ylim(0, 2.4)
ax.set_xlabel("频率（赫兹）"); ax.set_ylabel("功率（示意）")
S.save(fig, "signals", "ch04", "fig04-1.png")

fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 3, 31, 40, 12, "原始空间\n两类方差混在一起", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 57, 31, 40, 12, "CSP 空间\n一类方差大、一类方差小", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.0)
S.arrow(ax, (43, 37), (57, 37))
x = np.linspace(0, 10, 200)
S.rect(ax, 5, 7, 36, 16, fc="#FBFCFD", ec=S.LGRAY, lw=0.6)
for i, (mu, sig, col) in enumerate([(5, 1.6, S.DEEP), (6.2, 1.6, S.GOLD)]):
    ax.plot(5 + x * 3.6 / 10, 15 + 5 * np.exp(-((x - mu) ** 2) / (2 * sig ** 2)), color=col, lw=1.3)
S.label(ax, 23, 5, "投影前：分布重叠", fs=6.8, color=S.GRAY)
S.rect(ax, 59, 7, 36, 16, fc="#FBFCFD", ec=S.LGRAY, lw=0.6)
for mu, sig, col in [(2.6, 0.9, S.DEEP), (7.4, 0.9, S.GOLD)]:
    ax.plot(59 + x * 3.6 / 10, 15 + 5 * np.exp(-((x - mu) ** 2) / (2 * sig ** 2)), color=col, lw=1.3)
S.label(ax, 77, 5, "投影后：两类分开", fs=6.8, color=S.GRAY)
S.save(fig, "signals", "ch04", "fig04-2.png")
