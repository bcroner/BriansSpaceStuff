#!/usr/bin/env python3
"""How many BSS-L satellites fit in BSS-H's bay. Run: python3 model/packing.py"""
import math


def per_layer(side, dia, gap=.10):
    """Most squares of this side that fit in a circle, in straight rows, trying every offset."""
    p, r = side+gap, dia/2
    best = 0
    for a in range(20):
        y0 = -r+a*p/20
        n = 0
        while y0+side <= r:
            h = max(abs(y0), abs(y0+side))
            if h < r:
                n += int((2*math.sqrt(r*r-h*h)+gap)//p)
            y0 += p
        best = max(best, n)
    return best


def main():
    P = print
    P("# Results from model/packing.py\n")
    side, body = 2.7, .35
    wings = 44/(side*side)*.022                # 44 m2 of array folded into 22 mm layers
    thick = body+wings+.05
    mass = 1154
    P(f"- folded satellite: {side} m square, {thick:.2f} m thick with its solar array\n")
    P("| usable bay | layers | in each layer | fit by space | fit by weight, 184 t less 10 % for racks | carried |\n|---|---|---|---|---|---|")
    for dia, h in ((13.0, 17.0), (12.0, 14.0), (11.0, 11.0)):
        n, k = per_layer(side, dia), int(h/thick)
        w = int(184e3*.9/mass)
        P(f"| {dia:.0f} m wide, {h:.0f} m tall | {k} | {n} | {n*k} | {w} | {min(n*k, w)} |")
    w = int(84e3*.9/mass)
    P(f"\n- if every rocket part comes out heavy (84 t): {w} satellites, {w} Tbit/s a launch")


if __name__ == "__main__":
    main()
