import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.6)
S.box(ax, 2, 30, 26, 12, "运动皮层", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 36, 30, 26, 12, "解码器", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 70, 30, 26, 12, "机械臂", fc=S.GOLD_L, ec=S.GOLD, fs=7.6)
S.box(ax, 70, 8, 26, 12, "视觉与触觉", fc=S.GREEN_L, ec=S.GREEN, fs=7.6)
S.box(ax, 36, 8, 26, 12, "使用者判断", fc=S.PLUM_L, ec=S.PLUM, fs=7.6)
S.arrow(ax, (28, 36), (36, 36))
S.arrow(ax, (62, 36), (70, 36))
S.arrow(ax, (83, 30), (83, 20), color=S.GREEN)
S.arrow(ax, (70, 14), (62, 14), color=S.GREEN)
S.line(ax, (36, 14), (15, 14), color=S.PLUM, lw=0.9)
S.arrow(ax, (15, 14), (15, 30), color=S.PLUM)
S.label(ax, 50, 46, "运动意图与执行", fs=7.2, color=S.GRAY)
S.label(ax, 50, 3, "看到结果、感到接触，再修正下一步", fs=7.0, color=S.GREEN)
S.save(fig, "basics", "ch08", "fig08-1.png")

fig, ax = S.diagram(6.8, 3.2)
names = ["尝试说话", "皮层记录", "音素解码", "语言模型", "文本与语音"]
subs = ["嘴唇与发声器官不动", "运动皮层活动", "概率序列", "纠正成句", "屏幕或合成器"]
xs = [2, 22, 42, 62, 82]
for x, n, s in zip(xs, names, subs):
    S.box(ax, x, 24, 16, 12, n, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
    S.label(ax, x + 8, 19, s, fs=6.5, color=S.GRAY)
for x in (18, 38, 58, 78):
    S.arrow(ax, (x, 30), (x + 4, 30))
S.label(ax, 50, 40, "从意图到句子：每一步都可能丢信息，也可能补信息", fs=7.0, color=S.GRAY)
S.save(fig, "basics", "ch08", "fig08-2.png")
