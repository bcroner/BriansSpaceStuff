#!/usr/bin/env python3
"""BSS-H from liftoff to booster landing, with propellant shared out so the booster survives.

Run:  python3 model/launcher.py     (needs numpy and scipy; takes about five minutes)
"""
from ascent import PAD, bss_h, max_payload
from descent import booster

Q_LIMIT, GLIDE, SPARE = 120e3, .4, 1.12       # Pa on the way down, lift/drag, landing reserve


def descent_need(dry, i, start=280e3):
    """Least propellant that slows, glides and lands the booster within the pressure limit."""
    at = (i["h1"], i["v1"], i["climb"])
    prop = start
    for _ in range(12):
        def fall(e):
            return booster(dry, prop, e, *at, glide=GLIDE)
        lo, hi = 0.0, 2600.0
        if fall(0)["q"] <= Q_LIMIT:
            hi = 0.0
        else:
            for _ in range(10):
                mid = (lo+hi)/2
                lo, hi = (mid, hi) if fall(mid)["q"] > Q_LIMIT else (lo, mid)
        s = fall(hi)
        new = s["used"]*SPARE
        # 25 m/s is the step size of the height search, not a real touchdown speed
        if s["v"] > 25 or s["q"] > Q_LIMIT*1.02:
            raise SystemExit(f"booster of {dry/1e3:.0f} t does not land: {s}")
        if abs(new-prop) < 500:
            break
        prop = new
    return new, hi, s


def design(ship, boost, p1=3300e3, p2=1000e3):
    keep = 290e3
    for _ in range(4):
        pl, i = max_payload(dict(bss_h(ship, boost, p1=p1, p2=p2, keep1=keep), pad=PAD), 1e3, 330e3)
        new, e, s = descent_need(boost, i, keep)
        done, keep = abs(new-keep) < 1500, new
        if done:
            break
    return pl, i, keep, e, s


def main():
    print("# Results from model/launcher.py\n")
    print("Booster 3,300 t and ship 1,000 t of propellant. The booster tilts to glide and must stay under 120 kPa.\n")
    print("| case | ship dry t | booster dry t | payload t, both reused | kept for booster landing t |\n|---|---|---|---|---|", flush=True)
    best = None
    for name, d, b in (("everything light", 159e3, 341e3), ("best estimate", 187e3, 423e3),
                       ("ship heavy", 233e3, 423e3), ("everything heavy", 233e3, 542e3)):
        r = design(d, b)
        if name == "best estimate":
            best = r
        print(f"| {name} | {d/1e3:.0f} | {b/1e3:.0f} | {r[0]/1e3:.0f} | {r[2]/1e3:.0f} |", flush=True)
    pl, i, keep, e, s = best
    x = max_payload(dict(bss_h(reuse=False), pad=PAD), 80e3, 330e3)[0]
    print(f"\nBest estimate in detail:\n\n- liftoff {i['liftoff']/1e3:.0f} t, payload {100*pl/i['liftoff']:.1f} %; {x/1e3:.0f} t if nothing is reused")
    print(f"- stages part at {i['h1']/1e3:.0f} km and {i['v1']/1e3:.2f} km/s after {i['t1']:.0f} s; orbit after {(i['t1']+i['t2'])/60:.1f} min")
    print(f"- booster slows by {e:.0f} m/s, then peaks at {s['q']/1e3:.0f} kPa, {s['a']:.1f} g and {s['heat']/1e3:.0f} kW/m2")
    print(f"- it falls at {s['fall']:.0f} m/s until {s['hs']/1e3:.1f} km up, then lands on five engines")


if __name__ == "__main__":
    main()
