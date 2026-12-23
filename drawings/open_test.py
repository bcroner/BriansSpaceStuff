"""Open test, steps A and B. Run: python3 drawings/open_test.py (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
INK, STEEL, VIO, DARK, WOOD, WATER = "#1d2733", "#dfe5ea", "#6d4aa8", "#5b6570", "#c9a26b", "#9ccfd8"
fig, ax = plt.subplots(figsize=(9, 11), dpi=130)
def box(x, y, w, h, c, **k): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.1, **k))
def tag(x, y, tx, ty, s, ha="left"): ax.annotate(s, (x, y), (tx, ty), fontsize=10, color=INK, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=.7))
def title(y, a, b): ax.text(0, y, a, fontsize=13, weight="bold", color=INK); ax.text(0, y-2.6, b, fontsize=10, color=INK)
def arrow(a, b, c): ax.annotate("", b, a, arrowprops=dict(arrowstyle="->", color=c, lw=2.5))
title(82, "Step A: push on an aluminium tube", "Wave up pulls the tube up and presses the engine down: 2.5 g more on the scale")
box(10.5, 34, 2, 42, WOOD); box(10.5, 74, 20.5, 2, WOOD); box(13.5, 36, 30, 3, STEEL)
ax.text(28.5, 37.5, "+2.5 g", ha="center", va="center", fontsize=10, color=INK)
box(9, 32.4, 41, 1.6, WOOD)
box(20, 39, 2, 5, WOOD); box(35, 39, 2, 5, WOOD); box(18.5, 44, 20, 1.2, WOOD)
box(19.5, 45.2, 18, 22, STEEL); box(20.5, 46.2, 16, 20, "#f6f8fa")
for i in range(12):
    y = 47+i*1.6
    box(21, y, 5.6, .6, VIO); box(30.4, y, 5.6, .6, VIO)
box(27.1, 45.7, 2.8, 26, "#aeb8c2"); ax.plot([28.5, 28.5], [71.7, 74], color=INK, lw=1.3)
arrow((24, 48), (24, 65), "#2f7d5b"); arrow((41, 60), (41, 50), "#c4574f")
tag(29.9, 69.5, 46, 70, "aluminium tube, hung\\nfrom its own frame".replace("\\n", "\n")); tag(36, 64.9, 46, 63.5, "12 plates, open centre")
tag(41, 55, 46, 56, "engine pushed down"); tag(24, 57, 8, 57, "wave", "right"); tag(10.5, 69, 8, 69, "frame", "right")
tag(35, 41.5, 46, 44, "wooden stand"); tag(43.5, 37.5, 52, 38, "scale")
title(25, "Step B: move salt water round a loop", "Seen from above. Dye should drift about 61 mm in 60 seconds")
ax.add_patch(FancyBboxPatch((14, -5), 40, 20, boxstyle="round,pad=0,rounding_size=6", fc=WATER, ec=INK, lw=1.1))
ax.add_patch(FancyBboxPatch((18, -1), 32, 12, boxstyle="round,pad=0,rounding_size=3", fc="white", ec=INK, lw=1.1))
for i in range(12):
    x = 23+i*1.95
    box(x, 15.3, .7, 2.6, VIO); box(x, 8.1, .7, 2.6, VIO)
arrow((25, 13), (43, 13), "#2f7d5b"); arrow((40, -3), (33, -3), "#c4574f")
ax.plot([42], [-3], "o", color="#b9474a", ms=10)
tag(44.8, 17, 57, 18, "12 plates"); tag(54, 6, 57, 6, "clear tube of\nsalt water"); tag(42, -3.4, 46, -8, "dye drop"); tag(25, 13, 10, 13, "wave", "right")
ax.set_xlim(-1, 71); ax.set_ylim(-10, 85); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "open-test.png"), bbox_inches="tight", facecolor="white")
