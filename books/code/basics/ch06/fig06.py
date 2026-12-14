import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.2)
names = ["预处理", "分窗", "特征提取", "解码", "后处理"]
subs = ["去噪、去伪迹", "20～500 ms", "频段、放电率", "分类或回归", "平滑、纠错"]
xs = [2, 22, 42, 62, 82]
for x, n, s in zip(xs, names, subs):
    S.box(ax, x, 24, 16, 12, n, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
    if x == 2:
        S.label(ax, 13, 19, "去噪", fs=6.6, color=S.GRAY, ha="left")
    else:
        S.label(ax, x + 8, 19, s, fs=6.6, color=S.GRAY)
for x in (18, 38, 58, 78):
    S.arrow(ax, (x, 30), (x + 4, 30))
S.arrow(ax, (90, 24), (90, 10), color=S.GOLD, lw=0.9)
S.arrow(ax, (90, 10), (10, 10), color=S.GOLD, lw=0.9)
S.arrow(ax, (10, 10), (10, 24), color=S.GOLD, lw=0.9, shrinkB=5)
S.label(ax, 50, 6.5, "执行结果与反馈回到使用者，也用于更新解码器", fs=6.9, color=S.GOLD)
S.save(fig, "basics", "ch06", "fig06-1.png")

fig, ax = S.diagram(6.8, 3.6)
S.box(ax, 2, 27, 46, 16, "生成式模型\n先建模状态，再反推\n代表：卡尔曼滤波", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 52, 27, 46, 16, "判别式模型\n直接学分类边界\n代表：LDA、SVM", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 2, 6, 46, 16, "回归模型\n拟合连续输出\n代表：Wiener 滤波", fc=S.GREEN_L, ec=S.GREEN, fs=7.2)
S.box(ax, 52, 6, 46, 16, "深度网络\n从数据学表示\n代表：CNN、Transformer", fc=S.PLUM_L, ec=S.PLUM, fs=7.2)
S.label(ax, 50, 48, "四类解码思路", fs=7.4, color=S.GRAY)
S.save(fig, "basics", "ch06", "fig06-2.png")
