import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.diagram(6.8, 3.2)
panels = [(2, "第 1 天", 13), (36, "第 10 天", 49), (70, "第 30 天", 83)]
for x0, day, cx in panels:
    S.rect(ax, x0, 8, 26, 30, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
    S.label(ax, x0 + 13, 40, day, fs=7.2, color=S.GRAY)
    ax.plot([x0 + 13, x0 + 13], [10, 36], color=S.GRAY, lw=0.6, ls="--")
    ax.plot(x0 + 13, 10, "v", color=S.INK, ms=5)
    S.label(ax, x0 + 13, 5.5, "电极", fs=6.6, color=S.INK)
    ax.add_patch(S.plt.Circle((cx, 26 - (cx - x0 - 13) * 0.4), 1.8, fc=S.RED, ec="none", alpha=0.8))
    S.label(ax, 50, 1, "电极与神经元的相对位置随组织反应缓慢变化", fs=6.8, color=S.GRAY)
S.save(fig, "signals", "ch08", "fig08-1.png")
