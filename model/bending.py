#!/usr/bin/env python3
"""How much BSS-H bends in flight. Run: python3 model/bending.py

A free beam cut into 1 m pieces. Wall thicknesses follow model/structure.py. Joints are taken to make
the body 25 % less stiff. Liquids move sideways with the wall, which makes the answers a little slow.
"""
import math
import numpy as np
from scipy.linalg import eigh
G0, R, N = 9.80665, 7.0, 121
SIDE, ALLOW, RELIEF = 2*math.pi*R, 75e6, .25e6*R/2
WALL = [(5, .014), (50, .0119), (67, .0075), (103, .006), (121, .004)]     # top of section, wall m


def masses(left):
    """kg in each 1 m slice, from the engines up."""
    m = np.zeros(N)

    def put(t, a, b):
        for i in range(N):
            m[i] += t*max(0, min(b, i+1)-max(a, i))/(b-a)
    put(225e3, 0, 5), put(198e3, 5, 67), put(187e3, 67, 121), put(1000e3, 72, 100), put(184e3, 103, 117)
    if left > 0:
        put(471e3*left, 5, 5+45*left), put(2829e3*left, 50, 50+17*left)
    return m


def modes(left):
    K, M, sm = np.zeros((2*N+2,)*2), np.zeros((2*N+2,)*2), masses(left)
    ke = np.array([[12, 6, -12, 6], [6, 4, -6, 2], [-12, -6, 12, -6], [6, 2, -6, 4]], float)
    me = np.array([[156, 22, 54, -13], [22, 4, 13, -3], [54, 13, 156, -22], [-13, -3, -22, 4]])/420
    for i in range(N):
        t = next(w for top, w in WALL if i < top)
        s = slice(2*i, 2*i+4)
        K[s, s] += ke*78e9*math.pi*R**3*t*.75
        M[s, s] += me*sm[i]
    return np.sqrt(np.abs(eigh(K, M, eigvals_only=True)[:5]))/2/math.pi


def carried(left):
    """Mass whose weight passes through the hydrogen tank wall. The hydrogen itself sits on the floor of its tank."""
    return 2829e3*left+1371e3


def squeeze(gust=75.0, q=27e3, v=470.0, left=.58, thrust=70e6):
    """Worst squeeze on the hydrogen tank wall at peak air pressure, MN/m with the 1.4 safety factor."""
    m, z = masses(left), np.arange(N)+.5
    a, area = gust/v, math.pi*R*R
    drag = .4*q*area
    side = np.where(z > 106, 2*q*area*a/15, 1.1*q*2*R*math.sin(a)**2)
    cg = (m*z).sum()/m.sum()
    engines = -(side*(z-cg)).sum()/(0-cg)       # engines tilt to stop the rocket turning
    acc = (side.sum()+engines)/m.sum()
    net = side-m*acc
    best = (0, 0, 0)
    for i in range(5, 50):
        bend = abs((net[i:]*(z[i:]-i)).sum())
        push = carried(left)*(thrust-drag)/m.sum()+drag        # drag acts mostly on the nose
        best = max(best, ((push/SIDE+bend/area)*1.4, bend, i))
    return best


def main():
    P = print
    P("# Results from model/bending.py\n")
    P("| moment | first bend Hz | second bend Hz |\n|---|---|---|")
    first = []
    for n, l in (("liftoff", 1.0), ("peak air pressure", .58), ("just before staging", .12)):
        f = modes(l)
        first.append(f[2])
        P(f"| {n} | {f[2]:.2f} | {f[3]:.2f} |")
    P(f"\n- slowest bend is {min(first)/.12:.0f} times the 0.12 Hz steering beat and {min(first)/.33:.1f} times the slosh. Ten and three are comfortable rules of thumb")
    cap = RELIEF+.0119*ALLOW
    P(f"\n## Hydrogen tank wall in a side gust\n\nIt can take {cap/1e6:.2f} MN/m, {RELIEF/1e6:.2f} of it from gas pressure.\n")
    P("| side gust m/s | bending MN m | squeeze MN/m | room left |\n|---|---|---|---|")
    for g in (0, 25, 50, 75):
        s, b, i = squeeze(g)
        P(f"| {g} | {b/1e6:.0f} | {s/1e6:.2f} | {100*(cap/s-1):+.0f} % |")
    s = squeeze()[0]
    P("\n| calm air | thrust MN | squeeze MN/m |\n|---|---|---|")
    for n, l, t in (("liftoff", 1.0, 66.3e6), ("peak air pressure", .58, 70e6), ("later, a third left", .33, 71e6), ("just before staging", .053, 67.6e6)):
        P(f"| {n} | {t/1e6:.0f} | {carried(l)*t/masses(l).sum()/SIDE*1.4/1e6:.2f} |")
    extra = max(0, s*1.05-cap)                  # hold the gust with 5 % to spare
    up = extra*2/R                              # more gas pressure in the hydrogen tank alone
    P(f"\n- to hold 75 m/s with 5 % to spare: {extra/ALLOW*SIDE*45*2700/1e3:.0f} t more wall, or {up/1e5:.1f} bar more gas in the hydrogen tank, {2.5+up/1e5:.1f} bar in all")
    skin = lambda u: (u+70.8*3.5*G0*45*.5)*R/(690e6*.8/1.4)
    dome = 2*2*math.pi*R*R*.8*.6*(skin(.25e6+up)-skin(.25e6))*2700*1.2
    gas = up*math.pi*R*R*45/(8.314*100)*.002
    P(f"- the pressure needs {1e3*skin(.25e6+up):.1f} mm of skin against bursting, up from {1e3*skin(.25e6):.1f}. The wall has 11.9 mm of metal in skin and stiffeners together, so metal moves from one to the other")
    P(f"- the domes gain {dome/1e3:.1f} t, and the tank holds {gas/1e3:.1f} t more gas when empty, at 100 K")
    P(f"- tanks then weigh {109+dome/1e3:.0f} t of the 113 t allowed")

if __name__ == "__main__":
    main()
