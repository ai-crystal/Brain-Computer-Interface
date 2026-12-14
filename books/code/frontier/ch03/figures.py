# -*- coding: utf-8 -*-
"""第 3 章插图：语音解码速度与错误率对比（公开数据）、解码流水线。"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, TEAL,
                      canvas, diagram, label, save, box, arrow, PALETTE)

# ------------------------------------------------------------------ 图 3-1
fig, ax = canvas(6.4, 3.2)

labels = ["2023\nECoG 语音", "2023\n皮层电极", "2024\n皮层电极"]
speed = [78, 62, 32]
colors = [DEEP, TEAL, GOLD]
bars = ax.bar(labels, speed, color=colors, width=0.52, edgecolor="white", lw=0.6)
for b, v in zip(bars, speed):
    ax.text(b.get_x() + b.get_width() / 2, v + 2.0, str(v),
            ha="center", va="bottom", fontsize=10.5, color=INK)

ax.axhline(150, color=GRAY, lw=1.0, ls=(0, (4, 3)))
ax.text(0.5, 154, "正常说话约 150 词/分钟", fontsize=9.0, color=GRAY, ha="center")
ax.set_ylim(0, 170)
ax.set_ylabel("每分钟输出词数")
ax.set_title("语音神经假体的解码速度（已发表结果）", fontsize=10.5, color=INK, pad=8)
ax.grid(axis="y", color="#E5E7EB", linewidth=0.5)
ax.set_axisbelow(True)

save(fig, "frontier", "ch03", "fig03-1.png")

# ------------------------------------------------------------------ 图 3-2
fig, ax = canvas(6.4, 3.2)

labels = ["2023 ECoG\n50 词词汇", "2023 皮层电极\n50 词词汇", "2024 皮层电极\n12.5 万词词汇"]
wer = [25.5, 9.1, 2.5]
colors = [DEEP, TEAL, GOLD]
bars = ax.bar(labels, wer, color=colors, width=0.52, edgecolor="white", lw=0.6)
for b, v in zip(bars, wer):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, "%.1f%%" % v,
            ha="center", va="bottom", fontsize=10.5, color=INK)

ax.set_ylim(0, 30)
ax.set_ylabel("词错误率 WER（%）")
ax.set_title("词错误率越低越好（已发表结果，词汇量不同）", fontsize=10.5, color=INK, pad=8)
ax.grid(axis="y", color="#E5E7EB", linewidth=0.5)
ax.set_axisbelow(True)

save(fig, "frontier", "ch03", "fig03-2.png")

# ------------------------------------------------------------------ 图 3-3
fig, ax = diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

stages = [
    ("神经信号", "电极记录皮层活动"),
    ("特征提取", "分帧、提取特征"),
    ("解码器", "把特征映射到音素/词"),
    ("文本输出", "候选词序列"),
    ("语音合成", "读出声音"),
]
w, h = 17.0, 12.0
xs = [2.0, 21.5, 41.0, 60.5, 80.0]
for i, ((title, sub), x) in enumerate(zip(stages, xs)):
    fc = DEEP_BG if i < 2 else (GOLD_L if i == 2 else DEEP_BG)
    ec = DEEP_L if i < 2 else (GOLD if i == 2 else DEEP_L)
    box(ax, x, 22, w, h, "", fc=fc, ec=ec, lw=0.9)
    label(ax, x + w / 2, 30.4, title, fs=7.2, color=INK, weight="bold")
    label(ax, x + w / 2, 25.6, sub, fs=6.3, color=GRAY)

for x in xs[:-1]:
    arrow(ax, (x + w + 0.4, 28), (x + w + 3.2, 28), color=DEEP_L, lw=1.0, mutation=8)

label(ax, 50, 14.0, "尝试说话与默读的差别在于：默读没有发声动作，信号更弱、更难对齐", fs=6.8, color=GRAY)
label(ax, 50, 9.6, "现有系统大多依赖尝试说话时残存的运动指令，而非纯默读", fs=6.8, color=GRAY)

save(fig, "frontier", "ch03", "fig03-3.png")
