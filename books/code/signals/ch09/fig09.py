import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 2.8)
for row, (name, mode) in enumerate([("随机切分", "random"), ("按时间块切分", "block")]):
    y = 34 - row * 16
    S.label(ax, 2, y + 5, name, fs=7.0, ha="left")
    for i in range(10):
        x = 22 + i * 7
        if mode == "random":
            col = S.DEEP if i % 3 else S.GOLD
        else:
            col = S.DEEP if i < 7 else S.GOLD
        S.rect(ax, x, y, 6, 8, fc=col, ec="none", alpha=0.85)
    S.label(ax, 22, y - 3, "训练", fs=6.4, color=S.DEEP, ha="left")
    S.label(ax, 70, y - 3, "测试", fs=6.4, color=S.GOLD, ha="left")
S.label(ax, 50, 3, "随机切分让相邻样本跨过边界，造成信息泄漏", fs=6.8, color=S.GRAY)
S.save(fig, "signals", "ch09", "fig09-1.png")

fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 4, 30, 26, 10, "解码器", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 37, 30, 26, 10, "输出与执行", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 70, 30, 26, 10, "用户感知", fc=S.GREEN_L, ec=S.GREEN, fs=7.4)
S.box(ax, 37, 10, 26, 10, "神经活动改变", fc=S.PLUM_L, ec=S.PLUM, fs=7.2)
S.arrow(ax, (30, 35), (37, 35))
S.arrow(ax, (63, 35), (70, 35))
S.arrow(ax, (83, 30), (83, 20), color=S.GREEN)
S.arrow(ax, (70, 15), (63, 15), color=S.GREEN)
S.arrow(ax, (37, 15), (30, 15), color=S.PLUM)
S.arrow(ax, (17, 20), (17, 30), color=S.PLUM)
S.label(ax, 50, 3, "评价必须放在这个闭环里，离线数据看不到反馈", fs=6.8, color=S.GRAY)
S.save(fig, "signals", "ch09", "fig09-2.png")
