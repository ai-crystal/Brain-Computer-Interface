import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.0)
names = ["尝试说话", "皮层记录", "音素/字素", "词序列", "语言模型", "文本/语音"]
xs = [1, 17, 33, 49, 65, 81]
for x, n in zip(xs, names):
    S.box(ax, x, 22, 15, 12, n, fc=S.DEEP_BG, ec=S.DEEP_L, fs=6.9)
for x in (16, 32, 48, 64, 80):
    S.arrow(ax, (x, 28), (x + 1, 28))
S.save(fig, "signals", "ch07", "fig07-1.png")

S.setup()
fig, axes = S.plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw={"width_ratios": [1, 2.2]})
ax1, ax2 = axes
ax1.bar(["手写"], [90], color=S.DEEP, width=0.45)
ax1.text(0, 92, "94.1% 字符准确率", ha="center", fontsize=8, color=S.GRAY)
ax1.set_ylim(0, 105); ax1.set_ylabel("字符 / 分钟")
labels = ["2023\nWillett", "2023\nMetzger", "2024\nCard"]
vals = [62, 78, 32]
errs = ["23.8% WER", "25% WER", "2.5% WER"]
bars = ax2.bar(labels, vals, color=[S.GOLD, S.TEAL, S.GREEN], width=0.55)
for b, e in zip(bars, errs):
    ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 2, e, ha="center", fontsize=8, color=S.GRAY)
ax2.set_ylim(0, 95); ax2.set_ylabel("词 / 分钟")
fig.tight_layout()
S.save(fig, "signals", "ch07", "fig07-2.png")
