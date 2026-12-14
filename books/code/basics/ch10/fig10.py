import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.4)
S.box(ax, 8, 30, 30, 12, "持续记录\n皮层活动", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 62, 30, 30, 12, "检测算法\n识别前兆", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 62, 8, 30, 12, "刺激脉冲\n打断放电", fc=S.RED_L, ec=S.RED, fs=7.4)
S.box(ax, 8, 8, 30, 12, "异常网络\n恢复", fc=S.GREEN_L, ec=S.GREEN, fs=7.4)
S.arrow(ax, (38, 36), (62, 36))
S.arrow(ax, (77, 30), (77, 20))
S.arrow(ax, (62, 14), (38, 14))
S.arrow(ax, (23, 20), (23, 30))
S.label(ax, 50, 22, "闭环", fs=8.0, color=S.GRAY)
S.label(ax, 50, 46, "记录、判断、刺激在几百毫秒内完成", fs=7.2, color=S.GRAY)
S.save(fig, "basics", "ch10", "fig10-1.png")
