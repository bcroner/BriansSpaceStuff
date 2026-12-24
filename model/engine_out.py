#!/usr/bin/env python3
"""BSS-H losing engines. Run: python3 model/engine_out.py   (needs numpy and scipy, about two minutes)

An engine that fails is treated as lost for the whole burn, the worst timing. The other engines are
not turned up. Payload is what the rocket could still carry with the same landing propellant.
"""
from ascent import G0, PAD, bss_h, max_payload

KEEP = 173e3


def carry(boost_out=0, ship_out=0, reuse=True):
    r = bss_h(keep1=KEEP if reuse else 0, reuse=reuse)
    p, d, a, b, i, k = r["s1"]
    f = (37-boost_out)/37
    r["s1"] = (p, d, a*f, b*f, i, k)
    q, e, t, i2, k2 = r["s2"]
    r["s2"] = (q, e, t*(5-ship_out)/5, i2, k2)
    return max_payload(dict(r, pad=PAD), 1e3, 330e3)[0]


def main():
    P = print
    P("# Results from model/engine_out.py\n")
    m0 = 5095e3
    P("| engines lost | thrust/weight at liftoff | can still carry t | with a full load |\n|---|---|---|---|")
    full = carry()
    for b, s in ((0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1)):
        c = carry(b, s)
        free = carry(b, s, reuse=False) if c < full-500 else c
        what = "reaches orbit" if c >= full-500 else ("reaches orbit if the landings are given up" if free >= full else "does not reach orbit")
        P(f"| {b} booster, {s} ship | {66.3e6*(37-b)/37/m0/G0:.2f} | {c/1e3:.0f} | {what} |", flush=True)


if __name__ == "__main__":
    main()
