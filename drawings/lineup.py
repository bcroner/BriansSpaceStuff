"""Concept side views, all to one scale in metres. Run: python3 drawings/lineup.py (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Ellipse
INK, STEEL, LOX, LH2, HOT, PV = "#1d2733", "#dfe5ea", "#7fb2dd", "#f2c879", "#d9694a", "#33507f"
fig, ax = plt.subplots(figsize=(9, 10.5), dpi=130)
def box(x, y, w, h, c, **k): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1, **k))
def poly(p, c): ax.add_patch(Polygon(p, fc=c, ec=INK, lw=1))
def tag(x, y, tx, ty, s): ax.annotate(s, (x, y), (tx, ty), fontsize=9.5, color=INK, va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=.7))
# --- BSS-H, 14 m diameter
x, w = 0, 14
for i in range(5): poly([(x+1+i*2.6, 0), (x+2.6+i*2.6, 0), (x+2.2+i*2.6, 2.6), (x+1.4+i*2.6, 2.6)], "#8a949e")
box(x, 2.6, w, 5, STEEL)
box(x, 7.6, w, 47.5, LH2); box(x, 55.1, w, 17.5, LOX)
box(x, 72.6, w, 6, STEEL)
for s in (-1, 1):
    a = x if s < 0 else x+w
    box(a if s > 0 else a-3, 74, 3, 1.6, "#8a949e")
box(x, 78.6, w, 3, STEEL); box(x, 81.6, w, 11.3, LH2); box(x, 92.9, w, 4.7, LOX)
poly([(x, 97.6), (x+w, 97.6), (x+w, 108), (x+w-2, 115), (x+w/2, 121), (x+2, 115), (x, 108)], STEEL)
ax.text(x+w/2, 104, "payload", ha="center", fontsize=9, color=INK)
tag(w, 30, 20, 30, "hydrogen tank"); tag(w, 61, 20, 61, "oxygen tank")
tag(w, 5, 20, 7, "37 engines"); tag(w+3, 74.8, 20, 75, "grid fins"); tag(w, 87, 20, 87, "ship: hydrogen"); tag(w, 95, 20, 95, "ship: oxygen")
ax.text(w/2, -5, "BSS-H launcher", ha="center", weight="bold", fontsize=12, color=INK)
ax.text(w/2, -9, "about 121 m tall, 14 m wide", ha="center", fontsize=9.5, color=INK)
# --- BSS-N, vertical
x = 62
for i in (-3.2, 0, 3.2): poly([(x+i-1.2, 0), (x+i+1.2, 0), (x+i+.4, 4), (x+i-.4, 4)], "#8a949e")
for i in (-3.2, 0, 3.2): box(x+i-.7, 4, 1.4, 2, HOT)
poly([(x-4.4, 6.2), (x+4.4, 6.2), (x+3.9, 7.6), (x-3.9, 7.6)], "#5b6570")
box(x-.6, 7.6, 1.2, 12, STEEL)
for s in (-1, 1): box(x+.6 if s > 0 else x-10.6, 9, 10, 9, "#b9474a", alpha=.75)
box(x-5, 19.6, 10, 30, LH2)
box(x-5, 49.6, 10, 3, STEEL)
box(x-4, 52.6, 8, 15, STEEL); box(x-2.2, 57, 4.4, 6, "#9ccfd8")
ax.add_patch(Ellipse((x, 60), 19, 5.5, fill=False, ec="#6d4aa8", lw=3))
poly([(x-4, 67.6), (x+4, 67.6), (x+2, 71), (x-2, 71)], STEEL)
box(x-2.5, 71, 5, .8, "#6d4aa8")
tag(x+3.9, 5, x+13, 3, "3 reactors with\nswivelling nozzles"); tag(x+4.3, 7, x+13, 8.7, "radiation shield")
tag(x+10.6, 15, x+13, 15, "radiators"); tag(x+5, 35, x+13, 35, "hydrogen: 160 t\n(filled in orbit)")
tag(x+2.2, 59, x+13, 52, "storm shelter")
tag(x+9.5, 60.5, x+13, 60.5, "magnet coil:\nradiation only"); tag(x+4, 66, x+13, 67, "layered debris\nshield"); tag(x+2.5, 71.4, x+13, 74, "dark matter\ntest bay")
ax.text(x+3, -5, "BSS-N deep-space ship", ha="center", weight="bold", fontsize=12, color=INK)
ax.text(x+3, -9, "assembled in orbit", ha="center", fontsize=9.5, color=INK)
# --- satellites (enlarged)
ax.text(68, 119, "Satellites (drawn 2x larger)", ha="center", weight="bold", fontsize=12, color=INK)
def sat(cx, cy, b, wing, name, dish):
    box(cx-b/2-wing, cy-1.6, wing, 3.2, PV); box(cx+b/2, cy-1.6, wing, 3.2, PV); box(cx-b/2, cy-b/2, b, b, "#e6c36a")
    if dish: ax.add_patch(Ellipse((cx, cy-b/2-1.6), 10, 2.6, fc=STEEL, ec=INK))
    ax.text(cx, cy-b/2-(6 if dish else 3.6), name, ha="center", fontsize=9.5, color=INK)
sat(68, 110, 5, 20, "BSS-G geostationary", True)
sat(54, 94, 3, 8, "BSS-L low orbit", False); sat(83, 94, 3, 6, "BSS-P polar imaging", False)
ax.plot([40, 40], [0, 50], color=INK, lw=2)
for t in (0, 50): ax.plot([39, 41], [t, t], color=INK, lw=2)
ax.text(41.2, 25, "50 m", fontsize=10, color=INK, va="center")
ax.set_xlim(-6, 96); ax.set_ylim(-12, 124); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lineup.png"), bbox_inches="tight", facecolor="white")
