import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.8)
S.box(ax, 2, 26, 46, 18, "柔性穿刺线\nNeuralink N1\n1024 通道", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 52, 26, 46, 18, "皮层表面薄膜\nPrecision Neuroscience\n1024 通道", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 2, 4, 46, 18, "硬硅微针阵列\nUtah Array\n96 通道", fc=S.GREEN_L, ec=S.GREEN, fs=7.4)
S.box(ax, 52, 4, 46, 18, "血管内支架电极\nSynchron Stentrode\n16 通道", fc=S.PLUM_L, ec=S.PLUM, fs=7.4)
S.label(ax, 50, 48, "四条记录路线：通道数只是其中一项", fs=7.4, color=S.GRAY)
S.save(fig, "basics", "ch11", "fig11-1.png")
