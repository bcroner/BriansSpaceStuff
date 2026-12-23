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
title(76, "Stage 1: ten watts on a lab scale", "Looks for a change of 0.05 g or more")
ax.add_patch(Rectangle((17, 41), 24, 30, fill=False, ec=DARK, lw=1.2, ls="--"))
box(15, 38, 28, 3, STEEL); ax.text(29, 39.5, "0.00 g", ha="center", va="center", fontsize=10, color=INK)
box(22, 41, 14, 7, STEEL); box(23, 42, 6, 5, FUEL); box(30, 42, 5, 5, RED)
box(22, 48, 14, 21, STEEL); box(23, 49, 12, 2.5, DARK); box(23, 65.5, 12, 2.5, DARK)
for yy in (54, 58.2, 62.4):
    for xx in (23, 26.6, 30.2, 33.8): box(xx, yy, 1.3, 1, VIO)
ax.annotate("", (29, 65), (29, 52), arrowprops=dict(arrowstyle="->", color=VIO, lw=2.5))
tag(35.1, 58.7, 46, 60, "12 antennas in 3 rings"); tag(35, 66.7, 46, 67, "absorber at each end"); tag(29.4, 53, 46, 53, "wave: up, down or off")
tag(35, 44, 46, 45, "dummy load\nand electronics"); tag(23, 44.5, 13, 47, "battery", "right"); tag(17, 60, 13, 60, "draft\nshield", "right"); tag(22, 54, 13, 54, "sealed can", "right")
title(29, "Stage 2: one kilowatt in vacuum", "Looks for 0.25 micronewtons or more, seen from the side")
box(8, -7, 44, 30, "#f6f8fa")
ax.plot([30, 30], [23, 8], color=INK, lw=1.6)
box(28.5, 22.2, 3, 1.6, DARK); box(14, 7, 32, 1.6, STEEL)
box(12, -1, 7, 8, STEEL); ax.add_patch(Ellipse((15.5, 3), 5, 5, fc=VIO, ec=INK))
box(41.5, 0, 6, 7, DARK); box(37.5, 6.8, 2.2, 2, RED)
box(28.2, 3, 3.6, 3.2, FUEL)
tag(30, 18, 34, 19, "steel wire"); tag(15.5, .5, 21.5, -4.2, "sealed engine,\nfacing out of the page"); tag(44.5, 0, 42, -4.2, "balance\nweight", "center")
tag(38.6, 8.8, 36.5, 13, "laser sensor,\nin front of the beam"); tag(30, 6.2, 27, 12, "feedback coil", "right"); tag(8, 18, 5, 18, "vacuum\nchamber", "right")
ax.set_xlim(-2, 68); ax.set_ylim(-8, 79); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bench-test.png"), bbox_inches="tight", facecolor="white")
