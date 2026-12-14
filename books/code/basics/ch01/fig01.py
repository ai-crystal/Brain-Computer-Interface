import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 三段结构
fig, ax = S.diagram(6.8, 3.0)
S.box(ax, 4, 22, 24, 12, "采集\n电极与前端", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 38, 22, 24, 12, "解码\n特征与模型", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 72, 22, 24, 12, "执行\n机械臂 / 光标", fc=S.GOLD_L, ec=S.GOLD, fs=8.0)
S.arrow(ax, (28, 28), (38, 28))
S.arrow(ax, (62, 28), (72, 28))
S.arrow(ax, (84, 22), (84, 9), color=S.GOLD, rad=0)
S.arrow(ax, (84, 9), (16, 9), color=S.GOLD, rad=0)
S.arrow(ax, (16, 9), (16, 22), color=S.GOLD, rad=0)
S.label(ax, 50, 6, "视觉、听觉与电刺激反馈", fs=7.6, color=S.GOLD)
S.label(ax, 8.5, 17, "大脑", fs=7.4, color=S.GRAY)
S.label(ax, 50, 40, "意图 → 指令 → 动作 → 感觉", fs=7.6, color=S.GRAY)
S.save(fig, "basics", "ch01", "fig01-1.png")

# 图 1-2 记录路线
fig, ax = S.diagram(6.8, 3.8)
rows = [
    ("头皮脑电", 28, "无创", S.DEEP_L),
    ("近红外", 20, "无创", S.DEEP_L),
    ("脑磁图", 42, "无创，设备昂贵", S.DEEP_L),
    ("血管内电极", 52, "导管手术", S.TEAL),
    ("硬膜下电极", 70, "开颅", S.GOLD),
    ("皮层内记录", 88, "开颅穿刺", S.RED),
]
y = 40
for name, width, risk, color in rows:
    S.label(ax, 2, y, name, fs=7.6, ha="left")
    S.rect(ax, 27, y - 2.2, 62, 4.4, fc=S.BG, ec="none", zorder=1)
    S.rect(ax, 27, y - 2.2, width * 0.62, 4.4, fc=color, ec="none", zorder=2, alpha=0.85)
    S.label(ax, 91, y, risk, fs=7.0, color=S.GRAY, ha="left")
    y -= 6.2
S.label(ax, 27, 46, "信息量与分辨率（示意）", fs=7.4, color=S.GRAY, ha="left")
S.label(ax, 91, 46, "代价", fs=7.4, color=S.GRAY, ha="left")
S.save(fig, "basics", "ch01", "fig01-2.png")
