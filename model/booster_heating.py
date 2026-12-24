#!/usr/bin/env python3
"""Heating on the BSS-H booster as it falls. Run: python3 model/booster_heating.py"""
import math
import descent as d
from ascent import air

SB = 5.670374e-8
MATS = {"stainless steel": (16.0, 7900, 550, 1100), "titanium": (12.0, 4450, 600, 750),
        "nickel alloy": (18.0, 8200, 520, 1250), "aluminium": (150.0, 2700, 950, 420)}


def history():
    """Reference heating (W/m2 on a 1 m radius) against time for the design descent."""
    rec = []
    real = d.fly

    def spy(state, mass, cda, lift, stop, thrust=None, dt=.25, watch=None):
        def w(h, v, g, m, t, step):
            if watch:
                watch(h, v, g, m, t, step)
            rec.append((step, 1.7415e-4*math.sqrt(air(h)[1])*v**3))
        first = len(rec)
        out = real(state, mass, cda, lift, stop, thrust, dt, w)
        history.last = (first, len(rec))
        return out
    d.fly = spy
    try:
        s = d.booster(423e3, 173e3, 856, 87e3, 2610.0, 20.0, glide=.4)
    finally:
        d.fly = real
    # coast and slowing burn come first, then the repeated landing searches: keep one fall only
    out, t = [], 0.0
    for step, q in rec:
        out.append((step, q))
        t += step
        if q < 2e3 and t > 150 and max(x for _, x in out) > 5e4:
            break
    return out, s


def skin(rec, radius, mat, thick, factor=1.0):
    """Peak surface and average temperature of a plate heated on one side, glowing on that side."""
    k, rho, cp, _ = MATS[mat]
    n = 20
    dx = thick/n
    T = [290.0]*(n+1)
    top = avg = 0
    lim = .4*dx*dx*rho*cp/k
    for step, q0 in rec:
        q = q0/math.sqrt(radius)*factor
        m = max(1, math.ceil(step/lim))
        dt = step/m
        for _ in range(m):
            new = T[:]
            flux = q*(1-T[0]/2600)-.8*SB*T[0]**4
            new[0] += dt/(rho*cp*dx/2)*(flux-k*(T[0]-T[1])/dx)
            for i in range(1, n):
                new[i] += k/rho/cp*dt/dx/dx*(T[i-1]-2*T[i]+T[i+1])
            new[n] += dt/(rho*cp*dx/2)*k*(T[n-1]-T[n])/dx
            T = new
        top, avg = max(top, T[0]), max(avg, sum(T)/len(T))
    return top, avg


def main():
    P = print
    P("# Results from model/booster_heating.py\n")
    rec, s = history()
    peak = max(q for _, q in rec)
    P(f"- peak heating for a 1 m radius {peak/1e3:.0f} kW/m2; {sum(a*q for a, q in rec)/1e6:.1f} MJ/m2 in total, over {sum(a for a, q in rec if q > .1*peak):.0f} s\n")
    P("| part | edge radius m | material | thickness mm | peak heating kW/m2 | hottest K | limit K | |\n|---|---|---|---|---|---|---|---|")
    for part, r, mat, th, f in (("tail shield", 7.0, "stainless steel", 3, 1.3), ("engine nozzle rims", .65, "nickel alloy", 4, 1.3),
                                ("grid fin edges", .02, "titanium", 20, 1.0), ("grid fin edges", .02, "nickel alloy", 20, 1.0),
                                ("grid fin edges", .02, "stainless steel", 20, 1.0),
                                ("bare tank side, tilted", 7.0, "aluminium", 5, .5)):
        top, _ = skin(rec, r, mat, th/1e3, f)
        lim = MATS[mat][3]
        P(f"| {part} | {r} | {mat} | {th} | {peak/math.sqrt(r)*f/1e3:.0f} | {top:.0f} | {lim} | {'fine' if top < lim*.9 else 'close' if top < lim else 'too hot'} |")


if __name__ == "__main__":
    main()
