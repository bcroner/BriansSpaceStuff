#!/usr/bin/env python3
"""Lighter, better slosh baffles for BSS-H. Run: python3 model/baffles.py

Same formulas as model/sloshing.py. Wider rings are made thicker in step, so each ring's mass grows
with the square of its width.
"""
import math
from sloshing import R, damping
from vibration import coupled


def ring(w):
    return 2*math.pi*(R-w/2)*w*.004*(w/.4)*2700*2.2


def worst(w, sp, swing=.35):
    return sum(damping(w, sp*(k+1), swing) for k in range(8))


def main():
    P = print
    P("# Results from model/baffles.py\n\n## Does the hydrogen tank need baffles?\n")
    P("| hydrogen tank | least damped motion at peak air pressure |\n|---|---|")
    for n, d in (("bare wall, 0.1 %", .001), ("rings every 2 m, 0.9 %", .009)):
        P(f"| {n} | {100*coupled('oxygen on top', d, .12, 'hydrogen')[0]:+.1f} % |")
    P("\n## Oxygen rings that reach 3 %\n\n| width m | spacing m | damping % | rings | t |\n|---|---|---|---|---|")
    good = []
    for w in (.4, .5, .6, .7, .8):
        sp = max((s/20 for s in range(10, 61) if worst(w, s/20) >= .03), default=None)
        if sp:
            n = math.ceil(17/sp)
            good.append((n*ring(w), w, sp, n))
            P(f"| {w} | {sp:.2f} | {100*worst(w, sp):.1f} | {n} | {n*ring(w)/1e3:.1f} |")
    m, w, sp, n = min(good)
    low, high = math.ceil(12/2), 5
    P(f"\n- lightest: {w} m rings every {sp:.2f} m, {m/1e3:.1f} t")
    P(f"- hydrogen rings kept in the lowest 12 m for the landing, and from 20 to 30 m where the surface sits at peak air pressure: {low+high} rings, {(low+high)*ring(.4)/1e3:.1f} t")
    P(f"- total {(m+(low+high)*ring(.4))/1e3:.1f} t, against 14.2 t before")
    P(f"- least damped motion with steering: {100*coupled('oxygen on top', worst(w, sp), .12)[0]:+.1f} %")
    P(f"- damping falls when the swing is small: {100*worst(w, sp, .1):.1f} % at 0.1 m, against {100*worst(w, sp):.1f} % at 0.35 m")


if __name__ == "__main__":
    main()
