import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.diagram(6.8, 3.4)
rng = np.random.default_rng(12)
# 左：判别式
S.rect(ax, 2, 6, 44, 36, fc="#FBFCFD", ec=S.LGRAY, lw=0.6)
for mu, col in [((18, 28), S.DEEP), ((30, 18), S.GOLD)]:
    ax.scatter(rng.normal(mu[0], 4, 40), rng.normal(mu[1], 3.2, 40), s=10, color=col, alpha=0.7)
ax.plot([8, 44], [40, 8], color=S.RED, lw=1.2)
S.label(ax, 24, 4, "判别式：直接画边界", fs=7.0, color=S.GRAY)
# 右：生成式
S.rect(ax, 52, 6, 44, 36, fc="#FBFCFD", ec=S.LGRAY, lw=0.6)
for (cx, cy), col in [((62, 28), S.DEEP), ((86, 16), S.GOLD)]:
    for r in (8, 5.5, 3):
        ax.add_patch(S.plt.Circle((cx, cy), r, fill=False, ec=col, lw=0.6, alpha=0.8))
S.label(ax, 76, 4, "生成式：先拟合分布", fs=7.0, color=S.GRAY)
S.save(fig, "signals", "ch05", "fig05-1.png")

fig, ax = S.diagram(6.8, 3.4)
S.box(ax, 4, 32, 26, 10, "运动模型\n预测下一状态", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 37, 32, 26, 10, "神经观测\n似然", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 70, 32, 26, 10, "贝叶斯更新\n得到估计", fc=S.GREEN_L, ec=S.GREEN, fs=7.2)
S.box(ax, 70, 10, 26, 10, "输出\n控制指令", fc=S.BG, ec=S.GRAY, fs=7.2)
S.arrow(ax, (30, 37), (37, 37))
S.arrow(ax, (63, 37), (70, 37))
S.arrow(ax, (83, 32), (83, 20))
S.arrow(ax, (70, 15), (4, 15), color=S.GRAY, lw=0.8)
S.arrow(ax, (4, 15), (4, 32), color=S.GRAY, lw=0.8)
S.label(ax, 36, 12, "下一时刻的预测先验", fs=6.8, color=S.GRAY)
S.save(fig, "signals", "ch05", "fig05-2.png")
