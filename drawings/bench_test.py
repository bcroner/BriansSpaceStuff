"""Both stages of the engine test. Run: python3 drawings/bench_test.py (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse
INK, STEEL, VIO, DARK, RED, FUEL = "#1d2733", "#dfe5ea", "#6d4aa8", "#5b6570", "#c4574f", "#f2c879"
fig, ax = plt.subplots(figsize=(9, 11), dpi=130)
def box(x, y, w, h, c, **k): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.1, **k))
def tag(x, y, tx, ty, s, ha="left"): ax.annotate(s, (x, y), (tx, ty), fontsize=10, color=INK, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=.7))
def title(y, a, b): ax.text(0, y, a, fontsize=13, weight="bold", color=INK); ax.text(0, y-2.6, b, fontsize=10, color=INK)
title(76, "Stage 1: one kilowatt on a scale", "20 kHz magnetic wave. Looks for a change of 0.5 g or more")
ax.add_patch(Rectangle((15, 35), 28, 36, fill=False, ec=DARK, lw=1.2, ls="--"))
box(13, 32, 32, 3, STEEL); ax.text(29, 33.5, "0.0 g", ha="center", va="center", fontsize=10, color=INK)
box(21, 35, 2, 8, "#c9a26b"); box(35, 35, 2, 8, "#c9a26b"); box(19, 43, 20, 1.4, "#c9a26b")
box(20, 44.4, 18, 25, STEEL); box(21, 45.4, 16, 23, "#f6f8fa")
box(22, 46, 6.5, 4.5, FUEL); box(29.5, 46, 6.5, 4.5, RED)
for i in range(12):
    yy = 52+i*1.35
    box(23, yy, 5, .5, VIO); box(30, yy, 5, .5, VIO)
ax.annotate("", (29, 67.5), (29, 52), arrowprops=dict(arrowstyle="->", color=VIO, lw=2.5))
tag(35, 62, 47, 64, "12 flat spiral plates,\nfired in turn"); tag(29.4, 57, 47, 57, "magnetic wave: up,\ndown or standing still"); tag(36, 48, 47, 48, "coil drivers")
tag(37, 39, 47, 40, "wooden stand"); tag(22, 48, 11, 48, "battery", "right"); tag(15, 66, 11, 66, "draft\nshield", "right"); tag(20, 57, 11, 57, "sealed\naluminium can", "right")
title(25, "Stage 2: ten kilowatts in vacuum", "Looks for 0.8 micronewtons or more, seen from the side")
box(8, -7, 44, 26, "#f6f8fa")
ax.plot([30, 30], [19, 8], color=INK, lw=1.6)
box(28.5, 18.2, 3, 1.6, DARK); box(14, 7, 32, 1.6, STEEL)
box(12, -1, 7, 8, STEEL); ax.add_patch(Ellipse((15.5, 3), 5, 5, fc=VIO, ec=INK))
box(41.5, 0, 6, 7, DARK); box(37.5, 6.8, 2.2, 2, RED)
box(28.2, 3, 3.6, 3.2, FUEL)
tag(30, 15.5, 25, 16.5, "steel wire", "right"); tag(15.5, .5, 21.5, -4.2, "sealed engine,\nfacing out of the page"); tag(44.5, 0, 42, -4.2, "balance\nweight", "center")
tag(38.6, 8.8, 36.5, 13, "laser sensor,\nin front of the beam"); tag(30, 6.2, 27, 12, "feedback coil", "right"); tag(8, 15, 5, 15, "vacuum\nchamber", "right")
ax.set_xlim(-2, 68); ax.set_ylim(-8, 79); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bench-test.png"), bbox_inches="tight", facecolor="white")
