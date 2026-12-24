#!/usr/bin/env python3
"""Thrust frame strength and straight-flight check for BSS-H. Run: python3 model/booster_frame.py

Hand formulas for a first check. The straight-flight part asks one thing: how far must the engines
tilt to cancel a side gust at the worst moment? It does not design a control system.
"""
import math
G0, R = 9.80665, 7.0
THRUST, ENG = 1.79e6, 37
RINGS = [(1, 0.0), (6, 1.95), (12, 3.95), (18, 6.0)]      # engines and their distance from the middle, m


def frame():
    sf, rho, allow = 1.4, 2700.0, 250e6
    skirt_t = ENG*THRUST*sf/(2*math.pi*R)/150e6
    skirt = 2*math.pi*R*5*skirt_t*rho
    reach = sum(n*THRUST*sf*(R-r) for n, r in RINGS)      # force times distance out to the skirt
    beams = 2*reach*rho/allow*4                           # least mass times 4 for real joints and bending
    flow = ENG*THRUST/(410*G0)
    ox = flow*6/7/1141/8
    dia = math.sqrt(ox/4*4/math.pi)
    lines = 4*math.pi*dia*48*.004*2700
    ps = [("Skirt, 5 m tall, %.0f mm wall" % (skirt_t*1e3), skirt), ("Beams carrying inner engines to the skirt", beams),
          ("Engine mounts and swivels", 37*250), ("Swivel motors, 19 engines", 19*300), ("Pipes at each engine", 37*500),
          ("Four oxygen pipes, %.2f m wide, through the hydrogen tank" % dia, lines), ("Base heat shield", math.pi*R*R*30)]
    return ps


def straight(order, q=27e3, v=470.0, gust=75.0, burnt=.42):
    """Moments about the centre of mass at peak air pressure. Heights are measured from the engine pivots."""
    lh, lo = 45.0, 17.0
    base = 5.0
    if order == "oxygen on top":
        zh, zo = base+lh/2, base+lh+lo/2
    else:
        zo, zh = base+lo/2, base+lo+lh/2
    top = base+lh+lo
    left = 1-burnt
    ox, h2 = 3300e3*6/7*left, 3300e3/7*left
    # propellant settles to the bottom of each tank as it drains
    zo -= lo/2*burnt
    zh -= lh/2*burnt
    parts = [(ox, zo), (h2, zh), (225e3, 3.0), (198e3, base+31), (181e3, top+22), (1000e3, top+19), (193e3, top+42)]
    m = sum(a for a, _ in parts)
    cg = sum(a*z for a, z in parts)/m
    length = top+55
    area = math.pi*R*R
    a = gust/v
    nose, body = 2.0*q*area*a, 1.1*q*2*R*(length-15)*math.sin(a)**2
    n = nose+body
    cp = (nose*(length-9)+body*(length-15)/2)/n
    need = n*(cp-cg)
    swivel = 19*1.9e6
    return m, cg, cp, math.degrees(math.asin(min(1, need/(swivel*cg)))), n


def main():
    P = print
    P("# Results from model/booster_frame.py\n")
    ps = frame()
    P("## Thrust frame, 66.2 MN\n\n| part | t |\n|---|---|")
    for n, m in ps:
        P(f"| {n} | {m/1e3:.1f} |")
    tot = sum(m for _, m in ps)
    import ship_mass
    P(f"| **Total** | **{tot/1e3:.0f}** |\n\nThe mass estimate allows {ship_mass.booster()[2][1]/1e3:.0f} t before its 20 % growth allowance.\n")
    P("## Holding straight in a 75 m/s side gust at peak air pressure\n")
    P("| tank order | centre of mass, m above engines | centre of side push | engine tilt needed, 19 of 37 swivelling |\n|---|---|---|---|")
    for o in ("oxygen on top", "oxygen at the bottom"):
        m, cg, cp, d, n = straight(o)
        P(f"| {o} | {cg:.0f} | {cp:.0f} | {d:.1f} degrees |")
    P(f"\n- side push {n/1e6:.1f} MN on {m/1e3:.0f} t. Large engines usually swivel 6 to 10 degrees, and half should be kept in reserve")


if __name__ == "__main__":
    main()
