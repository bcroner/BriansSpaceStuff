#!/usr/bin/env python3
"""BSS-H variants: booster caught at the pad or landed at sea, in aluminium-lithium or steel.

Run:  python3 model/catch.py     (needs numpy and scipy; takes several minutes)
"""
import math
import sys
from ascent import G0, MU, PAD, RE, bss_h, max_payload
from descent import booster
from launcher import descent_need


def back_to_pad(dry, i, start):
    """Propellant to turn round, fly back and land. Vacuum hop, then the real descent model."""
    v, c, h, x = i["v1"], math.radians(i["climb"]), i["h1"], i["range"]
    prop = start
    for _ in range(15):
        m = dry+prop
        vx, vy = v*math.cos(c), v*math.sin(c)
        g = MU/(RE+h)**2
        burn = 0.0
        for _ in range(30):                     # burn time shifts the distance and the hop
            up = vy-g*burn*.5
            t = (up+math.sqrt(up*up+2*g*max(h-30e3, 1)))/g
            home = (x+vx*burn*.5)/t
            dv = math.hypot(vx+home, g*burn*.5)
            used = m*(1-math.exp(-dv/430/G0))
            burn = used/(13*1.9e6/430/G0)
        m2 = m-used
        speed = math.hypot(home, up)
        s = booster(dry, prop-used, 0, h, speed, math.degrees(math.atan2(up, home)), glide=.2)
        new = used+s["used"]*1.12
        if abs(new-prop) < 500:
            break
        prop = .5*prop+.5*new
    return new, dv, s


def masses(p1, p2, steel):
    """Dry masses scaled from the part-by-part estimate. Steel tanks weigh 1.35 times as much, less heat shield."""
    b = 423e3+.043*(p1-3300e3)
    d = 181e3+.080*(p2-1000e3)                  # includes one more 2 MN engine for every 200 t
    if steel:
        b += .35*113e3*1.2*p1/3300e3
        d += .35*44e3*1.2*p2/1000e3-6e3
    return b, d


def fly(p1, p2, steel, catch):
    b, d = masses(p1, p2, steel)
    keep = 300e3 if catch else 180e3
    for _ in range(5):
        r = dict(bss_h(d, b, p1=p1, p2=p2, keep1=keep), pad=PAD)
        q, e, _, isp, held2 = r["s2"]
        r["s2"] = (q, e, 10e6*p2/1000e3, isp, held2)
        pl, i = max_payload(r, 1e3, 330e3)
        if catch:
            new, dv, s = back_to_pad(b, i, keep)
        else:
            new, dv, s = descent_need(b, i, keep)
        done, keep = abs(new-keep) < 2e3, new
        if done:
            break
    return dict(b=b, d=d, pl=pl, keep=keep, dv=dv, q=s["q"], v=i["v1"])


def main():
    P = print
    P("# Results from model/catch.py\n")
    P("| booster | tanks | booster/ship propellant t | booster dry t | ship dry t | stages part at km/s | kept for return t | peak pressure kPa | payload t |")
    P("|---|---|---|---|---|---|---|---|---|", flush=True)
    for steel in (False, True):
        for catch, splits in ((False, [(3300e3, 1000e3)]), (True, [(3100e3, 1200e3), (2900e3, 1400e3), (2700e3, 1600e3)])):
            for p1, p2 in splits:
                try:
                    r = fly(p1, p2, steel, catch)
                except (ValueError, TypeError, OverflowError) as e:
                    P(f"| {'caught at pad' if catch else 'sea'} | {'steel' if steel else 'aluminium'} | {p1/1e3:.0f}/{p2/1e3:.0f} | | | | | | no solution |", flush=True)
                    print(e, file=sys.stderr)
                    continue
                P(f"| {'caught at pad' if catch else 'sea'} | {'steel' if steel else 'aluminium'} | {p1/1e3:.0f}/{p2/1e3:.0f} | {r['b']/1e3:.0f} | "
                  f"{r['d']/1e3:.0f} | {r['v']/1e3:.2f} | {r['keep']/1e3:.0f} | {r['q']/1e3:.0f} | {r['pl']/1e3:.0f} |", flush=True)


if __name__ == "__main__":
    main()
