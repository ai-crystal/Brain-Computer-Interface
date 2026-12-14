import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.8)
nodes = [
    ("1924", "首段人脑电", 36), ("1969", "神经活动操作\n性条件反射", 20),
    ("1973", "提出脑机接口", 36), ("1987", "深部脑刺激", 20),
    ("1998", "人脑植入记录", 36), ("2004", "BrainGate\n人体试验", 20),
    ("2017", "高密度硅探针", 36), ("2020", "血管内支架电极", 20),
    ("2023", "语音神经解码", 36), ("2024", "千通道植入", 20),
]
S.arrow(ax, (2, 28), (98, 28), color=S.GRAY, lw=1.0)
for i, (year, name, row) in enumerate(nodes):
    x = 7 + i * 9.3
    ax.plot(x, 28, "o", color=S.DEEP, ms=5, zorder=5)
    if row > 28:
        S.line(ax, (x, 28), (x, 35), color=S.LGRAY, lw=0.8)
        S.label(ax, x, 36.2, year, fs=7.0, color=S.DEEP, weight="bold")
        S.label(ax, x, 43, name, fs=6.9, color=S.INK)
    else:
        S.line(ax, (x, 28), (x, 21), color=S.LGRAY, lw=0.8)
        S.label(ax, x, 19.2, year, fs=7.0, color=S.DEEP, weight="bold")
        S.label(ax, x, 11, name, fs=6.9, color=S.INK)
S.label(ax, 50, 3, "时间轴不按年份等比例，节点按首次公开报告排列", fs=6.8, color=S.GRAY)
S.save(fig, "basics", "ch03", "fig03-1.png")
