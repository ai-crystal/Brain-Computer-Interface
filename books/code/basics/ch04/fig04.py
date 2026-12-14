import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.8)
# 头部剖面（示意）
S.box(ax, 8, 4, 50, 42, "", fc="#F7F4EF", ec=S.GRAY, rounded=8, lw=1.0)
S.box(ax, 11, 7, 44, 36, "", fc="#EFE9E1", ec=S.LGRAY, rounded=7, lw=0.9)
ax.add_patch(S.plt.Circle((33, 24), 17, fc="#F3DCE0", ec=S.RED, lw=0.9, alpha=0.85, zorder=2))
# 皮层沟回
for yy in (31, 26, 21, 16):
    ax.plot([20, 46], [yy, yy + 1.5], color="#D9AEB5", lw=0.7, zorder=3)
# 电极
for x in (18, 25, 32, 39, 46):
    S.rect(ax, x, 44, 3, 2, fc=S.DEEP, ec="none", zorder=5)
S.line(ax, (22, 40), (46, 40), color=S.GOLD, lw=2.2, zorder=5)
for x in (27, 33, 39):
    S.line(ax, (x, 40), (x, 32), color=S.INK, lw=0.9, zorder=6)
    ax.plot(x, 32, "v", color=S.INK, ms=3, zorder=6)
S.line(ax, (26, 18), (44, 14), color=S.TEAL, lw=2.0, zorder=5)
for x, y in [(29, 17.2), (34, 16.2), (39, 15.2)]:
    ax.plot(x, y, "o", color=S.TEAL, ms=3.2, zorder=6)
# 标注
S.label(ax, 33, 48.6, "头皮脑电", fs=7.2, color=S.DEEP)
S.label(ax, 16, 42.0, "硬膜下电极", fs=7.0, color=S.GOLD, ha="left")
S.label(ax, 12, 29.5, "皮层内电极", fs=7.0, color=S.INK, ha="left")
S.label(ax, 26, 10.5, "血管内电极", fs=7.0, color=S.TEAL, ha="left")
S.arrow(ax, (50, 45), (62, 45), color=S.DEEP, lw=0.7)
S.arrow(ax, (48, 40), (62, 38), color=S.GOLD, lw=0.7)
S.arrow(ax, (40, 31.5), (62, 30), color=S.GRAY, lw=0.7)
S.arrow(ax, (45, 15), (62, 16), color=S.TEAL, lw=0.7)
texts = [(63, 45, "头皮：无创\n厘米级，易受干扰"),
         (63, 38, "硬膜下：开颅\n毫米级，信号干净"),
         (63, 30, "皮层内：穿刺\n单细胞，长期衰减"),
         (63, 16, "血管内：导管\n微创，通道少")]
for x, y, s in texts:
    S.label(ax, x, y, s, fs=6.9, ha="left")
S.save(fig, "basics", "ch04", "fig04-1.png")
