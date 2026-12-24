#!/usr/bin/env python3
"""Can the crew get away from a failing BSS-H? Run: python3 model/crew_escape.py"""
import math
from ascent import G0, air


def escape(push, burn, v0, h0, motor_isp=250.0, base=13.5e3, dia=4.8):
    """Capsule pulled straight ahead of a rocket that stops pushing. Returns lead over time and peak g."""
    area = math.pi*dia**2/4
    prop = base*(math.exp(push*burn/motor_isp)-1)*1.05   # push in g, so g cancels
    m, v, x, t = base+prop*1.15, v0, 0.0, 0.0
    m0 = m
    thrust = push*G0*m0
    lead, peak = [], 0
    vr, xr = v0, 0.0
    while t < 20:
        rho = air(h0+x)[1]
        d = .5*rho*v*v*(.6 if t < burn+4 else 1.3)*area
        th = thrust if t < burn else 0
        a = (th-d)/m
        peak = max(peak, abs(a)/G0)
        v += (a-G0)*.01
        x += v*.01
        if v < 0:
            break
        # the rocket behind loses its engines and slows with much less drag for its weight
        dr = .5*rho*vr*vr*.4*154/3.6e6
        vr += (-dr-G0)*.01 if h0 > 100 else 0
        xr += vr*.01
        if t < burn:
            m -= prop/burn*.01
        t += .01
        lead.append((t, x-xr))
    return lead, peak, m0, prop


def ball(prop):
    """Usual rule for the size (m) and life (s) of a propellant fireball."""
    return 5.8*prop**(1/3), 2.6*prop**(1/6)


def main():
    P = print
    P("# Results from model/crew_escape.py\n")
    P("Six people ride in a 13.5 t capsule on the nose, with its own solid motors, heat shield and parachutes.\n")
    P("| moment | propellant left t | fireball radius m | capsule ahead after 3 s m | after 6 s | after 10 s | peak g |\n|---|---|---|---|---|---|---|")
    for n, v, h, left in (("on the pad", 1.0, 121, 4300e3), ("peak air pressure", 470, 12e3, 2900e3), ("just before staging", 2600, 87e3, 1200e3)):
        lead, g, m0, prop = escape(9, 4.0, v, h)
        d, life = ball(left)
        at = {k: next(x for t, x in lead if t >= k) for k in (3, 6, 10)}
        P(f"| {n} | {left/1e3:.0f} | {d/2:.0f} | {at[3]:.0f} | {at[6]:.0f} | {at[10]:.0f} | {g:.1f} |")
    P(f"\n- capsule with motors: {m0/1e3:.0f} t, of which {prop/1e3:.1f} t is motor propellant")
    P(f"- a full fireball lasts about {ball(4300e3)[1]:.0f} s and takes several seconds to reach full size")
    P(f"- the ship's own engines push with only {10e6/(1337e3*G0):.2f} times its weight, so it cannot pull itself clear")
    P(f"- cargo that can fly with the crew inside the 150 t limit: {150-m0/1e3:.0f} t")


if __name__ == "__main__":
    main()
