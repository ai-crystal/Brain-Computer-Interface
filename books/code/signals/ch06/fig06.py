import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 2, 18, 20, 14, "编码器\n放电序列→隐状态", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.0)
S.box(ax, 32, 18, 20, 14, "生成器\n隐状态按动力学演化", fc=S.GOLD_L, ec=S.GOLD, fs=7.0)
S.box(ax, 62, 18, 20, 14, "解码器\n隐状态→放电率", fc=S.GREEN_L, ec=S.GREEN, fs=7.0)
S.arrow(ax, (22, 25), (32, 25))
S.arrow(ax, (52, 25), (62, 25))
S.box(ax, 86, 18, 12, 14, "重建\n序列", fc=S.BG, ec=S.GRAY, fs=6.6)
S.arrow(ax, (82, 25), (86, 25))
S.save(fig, "signals", "ch06", "fig06-1.png")

fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 2, 20, 18, 12, "多通道\n神经信号", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 26, 20, 18, 12, "卷积层\n局部波形", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 50, 20, 18, 12, "注意力层\n长程关系", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 74, 20, 22, 12, "输出\n类别 / 轨迹 / 文本", fc=S.GREEN_L, ec=S.GREEN, fs=7.0)
for a, b in [(20, 26), (44, 50), (68, 74)]:
    S.arrow(ax, (a, 26), (b, 26))
S.save(fig, "signals", "ch06", "fig06-2.png")
