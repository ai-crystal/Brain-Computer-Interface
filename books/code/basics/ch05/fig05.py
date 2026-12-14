import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 电极-组织界面
fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 8, 14, 24, 22, "金属电极", fc="#D9DEE5", ec=S.GRAY, fs=8.0)
S.box(ax, 32, 14, 34, 22, "电解质溶液", fc="#E8F1F5", ec=S.TEAL, fs=8.0)
S.line(ax, (32, 14), (32, 36), color=S.RED, lw=1.6)
for y in (18, 23, 28, 33):
    S.label(ax, 29.5, y, "＋", fs=9, color=S.RED)
    S.label(ax, 34.5, y, "－", fs=9, color=S.DEEP)
S.label(ax, 32, 39, "双电层", fs=7.4, color=S.RED)
S.label(ax, 20, 9, "电子导电", fs=7.0, color=S.GRAY)
S.label(ax, 49, 9, "离子导电", fs=7.0, color=S.TEAL)
ax.add_patch(S.plt.Circle((78, 25), 7, fc="#F3DCE0", ec=S.RED, lw=1.0))
S.label(ax, 78, 25, "神经元", fs=7.2)
S.arrow(ax, (78, 18), (78, 12), color=S.GRAY, lw=0.8)
S.label(ax, 78, 9, "动作电位", fs=6.8, color=S.GRAY)
S.save(fig, "basics", "ch05", "fig05-1.png")

# 图 5-2 前端链路
fig, ax = S.diagram(6.8, 3.0)
names = ["电极", "差分放大", "滤波", "多路复用\n与 ADC", "数字处理"]
subs = ["微伏信号", "提高信噪比", "去漂移与工频", "串行化、量化", "压缩与特征"]
xs = [2, 22, 42, 62, 82]
for x, n, s in zip(xs, names, subs):
    S.box(ax, x, 22, 16, 12, n, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
    S.label(ax, x + 8, 17, s, fs=6.7, color=S.GRAY)
for x in (18, 38, 58, 78):
    S.arrow(ax, (x, 28), (x + 4, 28))
S.label(ax, 50, 40, "从组织到数字：每一段都在和噪声、功耗、体积较劲", fs=7.2, color=S.GRAY)
S.save(fig, "basics", "ch05", "fig05-2.png")
