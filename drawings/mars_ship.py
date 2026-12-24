"""BSS-N Mars ship and landers, one scale in metres. Run: python3 drawings/mars_ship.py (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Ellipse, FancyBboxPatch
INK, STEEL, H2, RED, VIO, GLASS, DARK, SAND = "#1d2733", "#dfe5ea", "#f2c879", "#c4574f", "#6d4aa8", "#9ccfd8", "#5b6570", "#d9a77c"
fig, ax = plt.subplots(figsize=(9, 11), dpi=130)
def box(x, y, w, h, c, z=2): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.1, zorder=z))
def poly(p, c, z=2): ax.add_patch(Polygon(p, fc=c, ec=INK, lw=1.1, zorder=z))
def pill(x, y, w, h, c): ax.add_patch(FancyBboxPatch((x+3, y+3), w-6, h-6, boxstyle="round,pad=3,rounding_size=4", fc=c, ec=INK, lw=1.1, zorder=2))
def tag(x, y, tx, ty, s, ha="center"): ax.annotate(s, (x, y), (tx, ty), fontsize=9.5, color=INK, ha=ha, va="center", zorder=6, arrowprops=dict(arrowstyle="-", color=INK, lw=.7))
def title(y, a, b): ax.text(0, y, a, fontsize=13, weight="bold", color=INK); ax.text(0, y-3.6, b, fontsize=10, color=INK)
title(104, "BSS-N crew ship", "Six people, Earth orbit to Mars orbit and back. Shown with four hydrogen modules")
y = 74
for d in (-3.2, 0, 3.2):
    poly([(4, y+d-1.3), (4, y+d+1.3), (8, y+d+.5), (8, y+d-.5)], "#8a949e"); box(8, y+d-.8, 2.4, 1.6, RED)
poly([(10.8, y-4.6), (12.4, y-4), (12.4, y+4), (10.8, y+4.6)], DARK)
box(12.4, y-.7, 51, 1.4, STEEL, 1)
for i, x in enumerate((14, 38)):
    for s in (1, -1):
        pill(x, y+1 if s > 0 else y-13.5, 22, 12.5, H2)
ax.text(25, y+7.2, "leave Earth", ha="center", va="center", fontsize=9.5, color=INK, zorder=5)
ax.text(25, y-7.2, "leave Earth", ha="center", va="center", fontsize=9.5, color=INK, zorder=5)
ax.text(49, y+7.2, "stop at Mars", ha="center", va="center", fontsize=9.5, color=INK, zorder=5)
ax.text(49, y-7.2, "leave Mars", ha="center", va="center", fontsize=9.5, color=INK, zorder=5)
box(63.4, y-4, 15, 8, STEEL); box(68, y-2.2, 5, 4.4, GLASS)
ax.add_patch(Ellipse((70.9, y), 14, 13.5, fill=False, ec=VIO, lw=3, zorder=1))
poly([(78.4, y-2.5), (82, y-1), (82, y+1), (78.4, y+2.5)], STEEL)
tag(9, y-4, 5, 58, "3 reactors"); tag(11.6, y+4.3, 5, 86, "radiation\nshield"); tag(27, y+13.5, 38, 94, "hydrogen modules, 22 m long, dropped when empty")
tag(70.9, y+6.7, 76, 90, "optional\nmagnet coil"); tag(70, y-2.2, 65, 58.5, "cabin and\nstorm shelter"); tag(80.5, y-1.7, 84, 60, "Earth landing\ncapsule")
title(47, "The two landers", "Sent one window ahead, each pushed by one reactor. 12 m heat shields")
def shell(cx, cy):
    ax.add_patch(Polygon([(cx-6, cy), (cx-5, cy-1.6), (cx, cy-2.6), (cx+5, cy-1.6), (cx+6, cy)], fc=DARK, ec=INK, lw=1.1, zorder=2))
g = 6
ax.plot([0, 90], [g, g], color=SAND, lw=5, zorder=1)
for cx in (20, 62):
    box(cx-4.5, g+2.4, 9, 2.4, STEEL)
    for s in (-1, 1): ax.plot([cx+4.2*s, cx+6*s], [g+2.8, g+.2], color=INK, lw=2.4); poly([(cx+2.6*s-.8, g+1), (cx+2.6*s+.8, g+1), (cx+2.6*s+.4, g+2.4), (cx+2.6*s-.4, g+2.4)], "#8a949e")
box(17.3, g+4.8, 5.4, 5.8, H2); box(17.3, g+10.6, 5.4, 2.4, "#7fb2dd"); poly([(17.3, g+13), (22.7, g+13), (21.6, g+16.5), (18.4, g+16.5)], STEEL)
box(57.8, g+4.8, 8.4, 6, STEEL); box(59, g+7, 2, 2, GLASS); box(63, g+7, 2, 2, GLASS)
ax.plot([80, 80], [g, g+1.8], color="white", lw=2); ax.add_patch(Ellipse((80, g+1.6), .5, .5, fc=INK)); ax.plot([80, 80], [g+.2, g+1.4], color=INK, lw=2.2)
shell(42, 27); poly([(36, 27), (48, 27), (45, 33), (39, 33)], STEEL)
tag(22.7, g+15, 27, 30, "crew cabin"); tag(17.3, g+8, 6, g+13, "propellant\nfor the ride up"); tag(45, 32.5, 56, 35, "folded for entry"); tag(66.2, g+9, 74, g+15, "home for\n540 days"); tag(80, g+2, 85, g+7, "person")
ax.text(20, 1.4, "Ascent craft: 47 t landed", ha="center", fontsize=10, color=INK); ax.text(62, 1.4, "Surface base: 35 t landed", ha="center", fontsize=10, color=INK)
ax.plot([0, 20], [-5, -5], color=INK, lw=2); [ax.plot([t, t], [-5.7, -4.3], color=INK, lw=2) for t in (0, 20)]; ax.text(21.5, -5, "20 m", va="center", fontsize=10, color=INK)
ax.set_xlim(-2, 93); ax.set_ylim(-7, 108); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mars-ship.png"), bbox_inches="tight", facecolor="white")
