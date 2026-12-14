import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.diagram(6.8, 3.4)
x = np.linspace(0, 8, 600)
clean = 0.5 * np.sin(2 * np.pi * 1.2 * x) + 0.25 * np.sin(2 * np.pi * 3.0 * x)
line = 1.1 * np.sin(2 * np.pi * 50 * x / 8 * 8)
for i, (label, sig, y, col) in enumerate([("神经信号", clean, 38, S.TEAL),
                                          ("50 Hz 工频", line, 24, S.GOLD),
                                          ("叠加后", clean + line * 0.55, 8, S.RED)]):
    S.rect(ax, 18, y - 4, 80, 8, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
    S.label(ax, 3, y + 1.5, label, fs=7.0, ha="left")
    S.label(ax, 3, y - 2.5, "时间 →", fs=6.2, color=S.GRAY, ha="left")
    ax.plot(20 + x * 9.6, y + sig * 2.6, color=col, lw=0.9)
S.save(fig, "signals", "ch03", "fig03-1.png")

fig, ax = S.diagram(6.8, 3.4)
S.box(ax, 2, 20, 18, 12, "多通道\n混合信号", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 28, 20, 16, 12, "ICA\n分解", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 52, 30, 20, 8, "神经成分", fc=S.GREEN_L, ec=S.GREEN, fs=7.0)
S.box(ax, 52, 20, 20, 8, "眼电成分", fc=S.RED_L, ec=S.RED, fs=7.0)
S.box(ax, 52, 10, 20, 8, "肌电成分", fc=S.GOLD_L, ec=S.GOLD, fs=7.0)
S.box(ax, 80, 20, 18, 12, "去伪迹\n重建", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.arrow(ax, (20, 26), (28, 26))
for y in (34, 24, 14):
    S.arrow(ax, (44, 26), (52, y), color=S.GRAY, lw=0.7)
S.arrow(ax, (72, 34), (80, 28), color=S.GREEN, lw=0.8)
S.arrow(ax, (72, 24), (80, 26), color=S.GRAY, lw=0.7, ls="--")
S.arrow(ax, (72, 14), (80, 24), color=S.GRAY, lw=0.7, ls="--")
S.label(ax, 50, 45, "只保留神经成分，其余丢弃", fs=7.0, color=S.GRAY)
S.save(fig, "signals", "ch03", "fig03-2.png")
