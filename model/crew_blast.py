#!/usr/bin/env python3
"""Does the crew capsule survive the blast if BSS-H explodes? Run: python3 model/crew_blast.py

Safety check for the people aboard. Uses the yield rule that US launch-site safety rules apply to
hydrogen and oxygen (the larger of two estimates), and a standard open-air blast curve scaled for
thin air. Real explosions of leaking tanks are usually weaker and uneven.
"""
import math
from ascent import air
from crew_escape import escape

LIMIT = 50.0                                   # kPa the capsule must be built to take, assumed


def tnt(prop):
    lb = prop/.45359
    return max(8*lb**(2/3), .14*lb)*.45359


def over(r, w, p0):
    """Peak extra pressure (kPa) at distance r (m) for w kg, in air at p0 (Pa)."""
    s = p0/101325
    z = max(r, 1)/w**(1/3)*s**(1/3)
    return s*(84/z+270/z**2+700/z**3)


def meet(lead, w, warn, p0, sound):
    """Follow the blast front until it catches the capsule. Returns distance, seconds and kPa."""
    r, i = 5.0, 0
    dt = .01
    while i < len(lead) and lead[i][0] < warn:
        i += 1
    t = 0.0
    while i < len(lead):
        dp = over(r, w, p0)*1e3
        r += sound*math.sqrt(1+6*dp/7/p0)*dt
        t += dt
        if r >= lead[i][1]:
            return lead[i][1], lead[i][0], over(lead[i][1], w, p0)
        i += 1
    return None


def main():
    P = print
    P("# Results from model/crew_blast.py\n")
    P(f"The capsule is assumed to take {LIMIT:.0f} kPa of blast from behind. Warning is how long the motors fire before the explosion.\n")
    P("| moment | propellant t | counted as TNT t | warning s | blast meets capsule at m | blast kPa | survives |\n|---|---|---|---|---|---|---|")
    for n, v, h, left in (("on the pad", 1.0, 121, 4300e3), ("peak air pressure", 470, 12e3, 2900e3), ("just before staging", 2600, 87e3, 1200e3)):
        lead = [(t, x+45) for t, x in escape(9, 4.0, v, h)[0]]   # explosion centre is 45 m below the capsule
        w = tnt(left)
        p0, rho = air(h)
        c = math.sqrt(1.4*p0/rho)
        for warn in (0, .5, 1, 1.5, 2, 3):
            m = meet(lead, w, warn, p0, c)
            if m is None:
                P(f"| {n} | {left/1e3:.0f} | {w/1e3:.0f} | {warn} | never | 0 | yes |")
                continue
            P(f"| {n} | {left/1e3:.0f} | {w/1e3:.0f} | {warn} | {m[0]:.0f} | {m[2]:.0f} | {'yes' if m[2] < LIMIT else 'no'} |")
    P("")
    P("## Stronger motors\n\n| motor push | pad, least warning s | peak air pressure s | staging s | capsule with motors t |\n|---|---|---|---|---|")
    for push, burn in ((9, 4.0), (12, 3.5), (15, 3.0)):
        cells = []
        for v, h, left in ((1.0, 121, 4300e3), (470, 12e3, 2900e3), (2600, 87e3, 1200e3)):
            run = escape(push, burn, v, h)
            lead, m0 = [(t, x+45) for t, x in run[0]], run[2]
            p0, rho = air(h)
            c = math.sqrt(1.4*p0/rho)
            k = 0.0
            while k < 6:
                m = meet(lead, tnt(left), k, p0, c)
                if m is None or m[2] < LIMIT:
                    break
                k += .1
            cells.append(f"{k:.1f}")
        P(f"| {push} g for {burn} s | "+" | ".join(cells)+f" | {m0/1e3:.0f} |")
    P("")
    P("## Debris\n\n| capsule distance m | chance that any of 10,000 pieces hits it |\n|---|---|")
    for r in (200, 500, 1000):
        hit = 10000*math.pi*2.4**2/(4*math.pi*r*r)
        P(f"| {r} | {100*(1-math.exp(-hit)):.0f} % |")
    P("\nPieces are assumed to fly evenly in all directions. The nose may see fewer, or more if the ship bursts forwards.")


if __name__ == "__main__":
    main()
