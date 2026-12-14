import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 2, 28, 20, 12, "眼\n视网膜", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 28, 28, 20, 12, "视神经", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 54, 28, 20, 12, "外侧膝状体", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 80, 28, 18, 12, "初级视皮层", fc="#F3DCE0", ec=S.RED, fs=7.2)
S.arrow(ax, (22, 34), (28, 34))
S.arrow(ax, (48, 34), (54, 34))
S.arrow(ax, (74, 34), (80, 34))
S.label(ax, 12, 22, "视网膜假体", fs=7.2, color=S.GOLD)
S.label(ax, 89, 22, "皮层假体", fs=7.2, color=S.RED)
S.label(ax, 50, 10, "刺激位置越靠前，保留的神经通路越多；越靠后，越能绕过受损的视网膜或视神经", fs=6.6, color=S.GRAY)
S.save(fig, "basics", "ch09", "fig09-1.png")

fig, ax = S.diagram(6.8, 3.0)
names = ["麦克风", "语音处理", "发射线圈", "植入刺激器", "电极阵列"]
subs = ["采集声音", "分频段提包络", "无线传能量", "解码成脉冲", "刺激听神经"]
xs = [2, 22, 42, 62, 82]
for x, n, s in zip(xs, names, subs):
    S.box(ax, x, 24, 16, 12, n, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.3)
    S.label(ax, x + 8, 19, s, fs=6.6, color=S.GRAY)
for x in (18, 38, 58, 78):
    S.arrow(ax, (x, 30), (x + 4, 30))
S.label(ax, 50, 40, "人工耳蜗把声音拆成频段，按耳蜗的频率地图送回去", fs=7.0, color=S.GRAY)
S.save(fig, "basics", "ch09", "fig09-2.png")
