"""Concept views of BSS-V and BSS-VA. Run: python3 drawings/bss_v.py (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Ellipse
INK, STEEL, RED, VIO, GLASS, DARK, FUEL = "#1d2733", "#dfe5ea", "#c4574f", "#6d4aa8", "#9ccfd8", "#5b6570", "#f2c879"
fig, ax = plt.subplots(figsize=(9, 10), dpi=130)
def box(x, y, w, h, c): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.1))
def poly(p, c): ax.add_patch(Polygon(p, fc=c, ec=INK, lw=1.1))
def tag(x, y, tx, ty, s): ax.annotate(s, (x, y), (tx, ty), fontsize=10, color=INK, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=.7))
def title(y, a, b):
    ax.text(0, y, a, fontsize=13, weight="bold", color=INK); ax.text(0, y-2.6, b, fontsize=10, color=INK)
def waves(x, y, h):
    for i in range(4): ax.plot([x-1.6*i]*2, [y-h/2+i*.5, y+h/2-i*.5], color=VIO, lw=2.4, alpha=.8-.18*i)
# spacecraft, side view, nose right
title(62, "BSS-V spacecraft", "110 t, 5 MW reactor, launched on BSS-H")
y = 42
waves(5.5, y, 9)
box(7, y-5, 2.5, 10, VIO); box(9.5, y-2, 3, 4, DARK)
box(12.5, y-1.6, 3.4, 3.2, RED); poly([(15.9, y-1.8), (17.1, y-2.8), (17.1, y+2.8), (15.9, y+1.8)], DARK)
box(17.1, y-.5, 21, 1, STEEL)
box(19, y+.5, 17, 7, "#d98a84"); box(19, y-7.5, 17, 7, "#d98a84")
box(38.1, y-3.6, 17, 7.2, STEEL); box(43, y-2, 6, 4, GLASS)
poly([(55.1, y-3.6), (59, y-1.6), (59, y+1.6), (55.1, y+3.6)], STEEL)
ax.add_patch(Ellipse((46, y), 4, 12.5, fill=False, ec=VIO, lw=3))
tag(8.2, y+5, 7, 54, "emitter ring"); tag(14.2, y-1.6, 11, 29.5, "reactor"); tag(16.6, y-2.6, 21, 31.5, "radiation shield")
tag(27, y+7.5, 27, 54, "radiators"); tag(46, y+6.2, 42, 54, "radiation magnet"); tag(53, y+3.6, 56, 52, "layered\ndebris shield"); tag(46, y-2, 46, 30.5, "crew and storm shelter")
# aircraft, side view
title(22, "BSS-VA aircraft", "40 t, jet-fuel generators, up to 45,000 ft, no reactor")
y = 7
waves(5.5, y, 5)
box(7, y-2.7, 2, 5.4, VIO)
poly([(9, y-2), (20, y-2.4), (48, y-2.4), (56, y-1), (59, y), (55, y+1.5), (49, y+2.4), (20, y+2.4), (9, y+2)], STEEL)
poly([(12, y+2.1), (20, y+2.4), (15, y+8.5), (11, y+8.5)], STEEL)
poly([(24, y-1), (40, y-1), (32, y-2.6), (22, y-2.6)], DARK)
box(13, y-1, 7, 2, RED); box(23, y-.2, 13, 1.8, FUEL)
for i in range(5): box(39+i*2.2, y+.7, 1, .9, GLASS)
tag(8, y-2.7, 7, -1.5, "emitter ring"); tag(16.5, y-1, 19, -1.5, "generators"); tag(30, y+1.6, 31, 14.5, "jet fuel"); tag(31, y-2.6, 34, -1.5, "wing"); tag(44, y+1.6, 46, 14.5, "cabin")
ax.set_xlim(-1, 62); ax.set_ylim(-4, 65); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bss-v.png"), bbox_inches="tight", facecolor="white")
