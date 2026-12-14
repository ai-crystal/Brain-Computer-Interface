# -*- coding: utf-8 -*-
"""第 8 章插图：主要植入路线的公司分布、监管路径与证据层级。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from figstyle import (DEEP, DEEP_BG, DEEP_L, GOLD, GOLD_L, GRAY, INK, TEAL,
                      RED, RED_L, GREEN, GREEN_L, arrow, box, diagram, label,
                      line, rect, save)

# ------------------------------------------------------------------ 图 8-1
fig, ax = diagram(6.8, 3.9, xlim=(0, 100), ylim=(0, 52))

label(ax, 17, 47.5, "皮层植入", fs=8.2, color=DEEP, weight="bold")
box(ax, 2, 26, 30, 18, "皮层电极", fc=DEEP_BG, ec=DEEP_L, tc=DEEP, fs=8.4, weight="bold")
label(ax, 17, 38.6, "Neuralink 线状电极", fs=6.6, color=INK)
label(ax, 17, 35.0, "Blackrock Utah 阵列", fs=6.6, color=INK)
label(ax, 17, 31.4, "Paradromics 高带宽", fs=6.6, color=INK)
label(ax, 17, 27.8, "Precision 薄膜电极", fs=6.6, color=INK)

label(ax, 50, 47.5, "血管内", fs=8.2, color=TEAL, weight="bold")
box(ax, 35, 26, 30, 18, "血管内电极", fc="#E2F0EF", ec=TEAL, tc=INK, fs=8.4, weight="bold")
label(ax, 50, 38.6, "Synchron 支架电极", fs=6.6, color=INK)
label(ax, 50, 35.0, "经颈静脉送入脑血管", fs=6.6, color=INK)
label(ax, 50, 31.4, "不开颅", fs=6.6, color=INK)

label(ax, 83, 47.5, "深部电极", fs=8.2, color=GOLD, weight="bold")
box(ax, 68, 26, 30, 18, "深部脑刺激", fc=GOLD_L, ec=GOLD, tc=INK, fs=8.4, weight="bold")
label(ax, 83, 38.6, "Medtronic 等 DBS", fs=6.6, color=INK)
label(ax, 83, 35.0, "国内团队同步布局", fs=6.6, color=INK)

line(ax, (2, 14), (98, 14), color=GRAY, lw=0.6, ls=(0, (2, 2)))
label(ax, 50, 9.5, "路线不同，监管路径与风险也不同：侵入越深，风险与收益往往同步上升", fs=6.9, color=GRAY)
label(ax, 50, 5.0, "已发表、已获批、仅演示是三种不同的证据，不能混为一谈", fs=6.9, color=GRAY)

save(fig, "frontier", "ch08", "fig08-1.png")

# ------------------------------------------------------------------ 图 8-2
fig, ax = diagram(6.8, 3.6, xlim=(0, 100), ylim=(0, 50))

stages = [
    ("临床前", "动物与台架"),
    ("早期可行性", "少数受试者"),
    ("关键试验", "验证安全有效"),
    ("上市许可", "监管机构批准"),
    ("商业化", "面向患者"),
]
w, h = 17.0, 9.0
xs = [1.5, 21.0, 40.5, 60.0, 79.5]
for (title, sub), x in zip(stages, xs):
    box(ax, x, 30, w, h, "", fc=DEEP_BG, ec=DEEP_L, lw=0.9)
    label(ax, x + w / 2, 36.4, title, fs=7.0, color=INK, weight="bold")
    label(ax, x + w / 2, 32.4, sub, fs=6.0, color=GRAY)
for x in xs[:-1]:
    arrow(ax, (x + w + 0.4, 34.5), (x + w + 3.2, 34.5), color=DEEP_L, lw=1.0, mutation=8)

line(ax, (2, 22), (98, 22), color=GRAY, lw=0.6, ls=(0, (2, 2)))

label(ax, 20, 16.5, "已发表", fs=7.6, color=GREEN, weight="bold")
label(ax, 20, 12.5, "经同行评议的论文，证明有初步结果", fs=6.4, color=GRAY)
label(ax, 50, 16.5, "已获批", fs=7.6, color=GOLD, weight="bold")
label(ax, 50, 12.5, "拿到监管许可，可以合法用于患者", fs=6.4, color=GRAY)
label(ax, 82, 16.5, "仅演示", fs=7.6, color=RED, weight="bold")
label(ax, 82, 12.5, "公司视频或新闻，未经独立验证", fs=6.4, color=GRAY)

label(ax, 50, 5.0, "融资规模说的是公司有多少钱，不是产品有多成熟", fs=6.8, color=INK)

save(fig, "frontier", "ch08", "fig08-2.png")
