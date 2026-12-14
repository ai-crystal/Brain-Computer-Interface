import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

fig, ax = S.canvas(6.4, 3.0)
t = np.linspace(0, 5, 600)
v = np.zeros_like(t)
for i, tt in enumerate(t):
    if tt < 1: v[i] = -0.6
    elif tt < 1.2: v[i] = -0.6 + 9 * (tt - 1)
    elif tt < 1.5: v[i] = 1.2 - 0.8 * (tt - 1.2) / 0.3
    elif tt < 2.0: v[i] = 0.4 - 1.4 * (tt - 1.5) / 0.5
    elif tt < 3.0: v[i] = -1.0 + 0.4 * (tt - 2.0)
    else: v[i] = -0.6
ax.plot(t, v, color=S.DEEP, lw=1.8)
ax.axhline(-0.6, color=S.GRAY, lw=0.6, ls="--")
ax.text(1.7, 0.55, "去极化", fontsize=9, color=S.RED)
ax.text(2.3, -1.05, "复极化与超极化", fontsize=9, color=S.TEAL)
ax.text(0.1, -0.35, "静息 -70 mV", fontsize=8.5, color=S.GRAY)
ax.set_xlim(0, 5); ax.set_ylim(-1.3, 1.4)
ax.set_xlabel("时间（毫秒，示意）"); ax.set_ylabel("膜电位（归一化）")
ax.set_yticks([])
S.save(fig, "signals", "ch01", "fig01-1.png")

fig, ax = S.diagram(6.8, 3.2)
S.box(ax, 2, 28, 22, 12, "神经元\n群体", fc="#F3DCE0", ec=S.RED, fs=7.4)
S.box(ax, 30, 28, 24, 12, "电极\n记录", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.arrow(ax, (24, 34), (30, 34))
for i, (name, val, y) in enumerate([("锋电位", "几十～几百微伏 / 毫秒", 36),
                                    ("局部场电位", "几十微伏 / 百毫秒", 22),
                                    ("头皮脑电", "十微伏 / 秒", 8)]):
    S.box(ax, 60, y, 20, 8, name, fc=S.BG, ec=S.GRAY, fs=7.0)
    S.label(ax, 82, y + 4, val, fs=6.6, color=S.GRAY, ha="left")
    S.arrow(ax, (54, 34), (60, y + 4), color=S.GRAY, lw=0.7, rad=0.05 if i else 0)
S.save(fig, "signals", "ch01", "fig01-2.png")

fig, ax = S.diagram(6.8, 3.2)
rng = np.random.default_rng(3)
x = np.linspace(2, 96, 500)
raw = 0.75 * np.sin(x / 2.5) + 0.5 * np.sin(x / 1.1) + 0.25 * rng.normal(size=x.size)
spike = np.zeros_like(x)
for c in (26, 55, 78):
    spike += 1.6 * np.exp(-((x - c) ** 2) / 0.18)
S.rect(ax, 18, 42, 80, 6, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
S.label(ax, 3, 45, "原始", fs=6.8, ha="left")
ax.plot(20 + x * 0.76, 45 + raw * 1.2, color=S.INK, lw=0.7)
S.rect(ax, 18, 25, 80, 8, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
S.label(ax, 3, 29, "高通", fs=6.8, ha="left")
ax.plot(20 + x * 0.76, 29 + spike * 1.5, color=S.RED, lw=0.7)
S.rect(ax, 18, 8, 80, 8, fc="#FBFCFD", ec=S.LGRAY, lw=0.7)
S.label(ax, 3, 12, "低通", fs=6.8, ha="left")
ax.plot(20 + x * 0.76, 12 + raw * 1.2, color=S.TEAL, lw=0.8)
S.save(fig, "signals", "ch01", "fig01-3.png")
