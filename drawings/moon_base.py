"""First Moon base after four landings, one scale in metres. Run: python3 drawings/moon_base.py (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Ellipse, Circle, Wedge
INK, STEEL, H2, OX, RED, GLASS, DARK, SOIL, SUN = "#1d2733", "#dfe5ea", "#f2c879", "#7fb2dd", "#c4574f", "#9ccfd8", "#5b6570", "#b9b6b0", "#35507a"


def draw():
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 7.4))
    for ax in axes:
        ax.set_aspect("equal"), ax.axis("off"), ax.set_xlim(0, 60), ax.set_ylim(-5, 19)
        ax.add_patch(Rectangle((0, -1), 60, 1, fc=SOIL, ec="none", zorder=1))
        ax.plot([0, 60], [0, 0], color=INK, lw=1, zorder=1)
    a, b = axes

    def box(ax, x, y, w, h, c, z=3): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1, zorder=z))
    def poly(ax, p, c, z=3): ax.add_patch(Polygon(p, fc=c, ec=INK, lw=1, zorder=z))
    def wheels(ax, xs, r=.6): [ax.add_patch(Circle((x, r), r, fc=DARK, ec=INK, lw=1, zorder=4)) for x in xs]
    def person(ax, x): box(ax, x-.25, 0, .5, 1.35, "white", 5), ax.add_patch(Circle((x, 1.6), .28, fc="white", ec=INK, lw=1, zorder=5))
    def tag(ax, x, y, s, to=None):
        ax.text(x, y, s, ha="center", va="center", color=INK, fontsize=9, zorder=6)
        if to: ax.annotate("", to, (x, y-1.1 if to[1] < y else y+1.1), arrowprops=dict(arrowstyle="-", color=INK, lw=.7, shrinkA=0, shrinkB=0), zorder=6)
    def side(ax, x, y, s, to):
        ax.text(x, y, s, ha="left", va="center", color=INK, fontsize=9, zorder=6), ax.plot([to, x-.3], [y, y], color=INK, lw=.7, zorder=6)
    # lander: 5 m tanks hold 40 t of propellant, cargo deck on top
    for s in (-1, 1):
        a.plot([9+s*2.4, 9+s*4.6], [3, .15], color=INK, lw=2.5, zorder=2)
        a.plot([9+s*3.9, 9+s*5.3], [.12, .12], color=INK, lw=3, zorder=2)
        poly(a, [(9+s*1.3-.6, .8), (9+s*1.3+.6, .8), (9+s*1.3+.3, 2), (9+s*1.3-.3, 2)], DARK)
    box(a, 6.5, 2, 5, 1.7, OX), box(a, 6.5, 3.7, 5, 4.6, H2), box(a, 5.8, 8.3, 6.4, .5, DARK), box(a, 6.7, 8.8, 4.6, 5, STEEL)
    side(a, 13.6, 6.4, "hydrogen", 11.5), side(a, 13.6, 3.1, "oxygen", 11.5), tag(a, 9, 11.3, "cargo"), tag(a, 9, 16, "BSS-M1 lander")
    person(a, 18.7)
    # home under soil
    a.add_patch(Polygon([(21, 0), (24, 5.2), (26, 7), (36, 7), (38, 5.2), (41, 0)], fc="#cfccc6", ec=INK, lw=1, zorder=2))
    box(a, 26, .3, 10, 4.7, STEEL)
    box(a, 36, .3, 4, 2.6, STEEL), box(a, 39.3, .3, .7, 2.1, DARK)
    tag(a, 31, 9.6, "home for four under 2 m of soil", (31, 7)), tag(a, 45, 5, "airlock", (39.6, 2.9))
    # sealed rover
    box(a, 47, 1.1, 7.5, 2.7, STEEL), box(a, 52.7, 2, 1.5, 1.3, GLASS), wheels(a, (48.4, 50.8, 53.2), .8)
    tag(a, 51, 7.6, "sealed rover", (51, 3.8))
    a.plot([3, 13], [-2.3, -2.3], color=INK, lw=1.5), tag(a, 8, -3.6, "10 m")
    # power and ice plant
    for x in (3.5, 9.5):
        b.plot([x, x], [0, 14], color=INK, lw=2, zorder=2)
        box(b, x-1.7, 4, 3.4, 10, SUN), [b.plot([x-1.7, x+1.7], [y, y], color="white", lw=.6, zorder=4) for y in range(5, 14)]
    tag(b, 6.5, 16.3, "solar masts, 20 kW")
    b.add_patch(Polygon([(15, 0), (17.5, 3), (19, 3), (20.5, 0)], fc="#cfccc6", ec=INK, lw=1, zorder=4))
    b.add_patch(Polygon([(29, 0), (30.5, 3), (32, 3), (34.5, 0)], fc="#cfccc6", ec=INK, lw=1, zorder=4))
    box(b, 24, 0, 1.6, 2.6, RED), box(b, 24.4, 2.6, .8, 2.2, STEEL)
    for s in (-1, 1): poly(b, [(24.8+s*.4, 4.8), (24.8+s*5, 6.6), (24.8+s*5, 8.6), (24.8+s*.4, 6.8)], "#f3f4f5")
    tag(b, 24.8, 12, "40 kW reactor behind soil, one of two,\n1 km from the home", (24.8, 6.9))
    # ice plant
    box(b, 38, .9, 5.4, 2.2, H2), wheels(b, (39.2, 42.2), .7), poly(b, [(43.4, 2.4), (46, 4), (46.2, 3.5), (43.4, 1.6)], STEEL)
    b.plot([46.1, 46.1], [3.6, -.8], color=INK, lw=3, zorder=5)
    tag(b, 41.5, 7.5, "ice drill\nand hauler", (41, 3.1))
    box(b, 48.5, 0, 3.6, 4.6, STEEL)
    b.add_patch(Circle((54.3, 1.7), 1.6, fc=OX, ec=INK, lw=1, zorder=3)), b.add_patch(Circle((57.9, 1.7), 1.6, fc=H2, ec=INK, lw=1, zorder=3))
    tag(b, 51, 12, "ice plant", (50.3, 4.6)), tag(b, 56, 7.2, "oxygen and\nhydrogen", (55.8, 2.6))
    a.set_title("Landing pad and home", loc="left", fontsize=11, color=INK), b.set_title("Power and ice", loc="left", fontsize=11, color=INK)
    fig.tight_layout(h_pad=.5)
    return fig


if __name__ == "__main__":
    draw().savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "moon-base.png"), dpi=170, bbox_inches="tight")
