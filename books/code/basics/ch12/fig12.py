import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.8)
rows = [("技术标准与安全边界", S.DEEP_BG, S.DEEP_L),
        ("临床试验与伦理审查", S.GOLD_L, S.GOLD),
        ("上市审批", S.GREEN_L, S.GREEN),
        ("医保支付与可及性", S.PLUM_L, S.PLUM),
        ("隐私保护与长期随访", S.RED_L, S.RED)]
y = 38
for name, fc, ec in rows:
    S.box(ax, 8, y, 84, 6.4, name, fc=fc, ec=ec, fs=7.6)
    y -= 8.0
for i in range(4):
    yy = 38 - i * 8.0
    S.arrow(ax, (50, yy), (50, yy - 1.4), color=S.GRAY, lw=0.8)
S.label(ax, 50, 2.5, "任何一层缺失，技术都难以真正落地", fs=7.0, color=S.GRAY)
S.save(fig, "basics", "ch12", "fig12-1.png")
