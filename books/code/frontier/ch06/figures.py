# -*- coding: utf-8 -*-
"""第 6 章插图：神经基础模型预训练-微调、语义重建流程。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, TEAL,
                      arrow, box, diagram, label, line, rect, save)

# ------------------------------------------------------------------ 图 6-1
fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 50))

label(ax, 28, 47.0, "预训练", fs=8.0, color=DEEP, weight="bold")
box(ax, 4, 30, 22, 13, "海量未标注\n神经数据", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=7.6, weight="bold")
box(ax, 34, 30, 24, 13, "自监督学习\n掩码预测", fc=GOLD_L, ec=GOLD, tc=INK, fs=7.6, weight="bold")
box(ax, 66, 30, 26, 13, "通用表征\n（基础模型）", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=7.6, weight="bold")
arrow(ax, (26, 36.5), (34, 36.5), color=DEEP_L, lw=1.1, mutation=8)
arrow(ax, (58, 36.5), (66, 36.5), color=GOLD, lw=1.1, mutation=8)

label(ax, 28, 15.0, "微调", fs=8.0, color=TEAL, weight="bold")
box(ax, 4, 4, 22, 13, "下游任务\n少量标注数据", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=7.2, weight="bold")
box(ax, 34, 4, 24, 13, "微调 / 冻结\n适配任务", fc=GOLD_L, ec=GOLD, tc=INK, fs=7.2, weight="bold")
box(ax, 66, 4, 26, 13, "解码运动、语音\n或脑状态", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=7.2, weight="bold")
arrow(ax, (26, 10.5), (34, 10.5), color=DEEP_L, lw=1.1, mutation=8)
arrow(ax, (58, 10.5), (66, 10.5), color=GOLD, lw=1.1, mutation=8)

arrow(ax, (79, 30), (79, 17), color=GRAY, lw=1.0, mutation=8, ls=(0, (2, 2)))

label(ax, 50, 24.0, "用一个模型学到的表征，服务多个下游任务", fs=6.8, color=GRAY)
label(ax, 50, 20.4, "瓶颈在数据：高质量、成对标注的神经数据仍然稀缺", fs=6.8, color=GRAY)

save(fig, "frontier", "ch06", "fig06-1.png")

# ------------------------------------------------------------------ 图 6-2
fig, ax = diagram(6.8, 3.5, xlim=(0, 100), ylim=(0, 50))

stages = [
    ("脑活动记录", "如 fMRI 全脑信号", DEEP_BG, DEEP_L),
    ("表征提取", "映射到潜在空间", GOLD_L, GOLD),
    ("扩散先验", "生成图像的先验模型", GOLD_L, GOLD),
    ("重建图像", "输出语义接近的画面", DEEP_BG, DEEP_L),
]
w, h = 20.0, 13.0
xs = [2.0, 27.0, 52.0, 77.0]
for (title, sub, fc, ec), x in zip(stages, xs):
    box(ax, x, 22, w, h, "", fc=fc, ec=ec, lw=0.9)
    label(ax, x + w / 2, 31.0, title, fs=7.2, color=INK, weight="bold")
    label(ax, x + w / 2, 25.6, sub, fs=6.3, color=GRAY)

for x in xs[:-1]:
    arrow(ax, (x + w + 0.4, 28.5), (x + w + 3.6, 28.5), color=DEEP_L, lw=1.0, mutation=8)

label(ax, 50, 13.5, "重建出的图像与原图语义相近，但不是逐像素还原", fs=6.8, color=GRAY)
label(ax, 50, 9.0, "这类「读心」能力引出的隐私问题，比解码本身更早需要回答", fs=6.8, color=GRAY)

save(fig, "frontier", "ch06", "fig06-2.png")
