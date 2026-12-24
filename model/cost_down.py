#!/usr/bin/env python3
"""Looking for a cheaper BSS-H. Run: python3 model/cost_down.py   (standard library only)

The first payload is the current design. The other three come from RESULTS_catch.md, which was run
with the lighter three-engine landing system, so they are about 6 t too kind. Same formula and Starship inputs as model/cost.py.
"""
import random

LOX = .15


def per_kg(payload, build, fuel, ops, flights, repair=.02):
    return (build/flights+repair*build+fuel+ops)*1e6/(payload*1e3)


def fuel(h2_price):
    return (614e3*1.15*h2_price+3686e3*1.05*LOX)/1e6


# name: payload t, bare structure t, engines, $/kg of structure, launch and recovery $M
KINDS = [("sea landing, aluminium (the design)", 184, 475, 47, 400, 8), ("caught at pad, aluminium", 151, 487, 48, 400, 5),
         ("sea landing, steel", 157, 534, 45, 210, 8), ("caught at pad, steel", 115, 545, 47, 210, 5)]


def main():
    P = print
    P("# Results from model/cost_down.py\n")
    P("| version | payload t | build $M | $ a kg, 50 flights | $ a kg, 100 flights |\n|---|---|---|---|---|")
    for n, pl, st, e, rate, ops in KINDS:
        b = st*1e3*rate/1e6+e*2.0
        P(f"| {n} | {pl} | {b:.0f} | {per_kg(pl, b, fuel(8.78), ops, 50):.0f} | {per_kg(pl, b, fuel(8.78), ops, 100):.0f} |")
    P(f"| Starship V3 | 100 | 90 | {per_kg(100, 90, 1.5, 5, 50):.0f} | {per_kg(100, 90, 1.5, 5, 100):.0f} |")
    P("\n## Improving the design version one step at a time, 100 flights\n\n| step | $ a kg |\n|---|---|")
    st, pl = 475e3, 184
    steps = [("as designed", 400, 2.0, 8.78, 8), ("own hydrogen plant, $5 a kg", 400, 2.0, 5, 8), ("engines at $1.2M", 400, 1.2, 5, 8),
             ("structure at $300 a kg", 300, 1.2, 5, 8), ("sea recovery at $4M with launch", 300, 1.2, 5, 4)]
    for n, r, e, h, o in steps:
        P(f"| {n} | {per_kg(pl, st*r/1e6+47*e, fuel(h), o, 100):.0f} |")
    rnd = random.Random(7)
    wins, a, c = 0, [], []
    N = 40000
    for _ in range(N):
        n, rep = rnd.uniform(20, 100), rnd.uniform(.01, .03)
        x = per_kg(rnd.uniform(130, 215), st*rnd.uniform(200, 600)/1e6+47*rnd.uniform(1, 3), fuel(rnd.uniform(4, 9)), rnd.uniform(5, 12), n, rep)
        y = per_kg(rnd.uniform(80, 130), rnd.uniform(60, 130), rnd.uniform(1, 2), rnd.uniform(3, 8), n, rep)
        wins += x < y
        a.append(x)
        c.append(y)
    a.sort()
    c.sort()
    P("\n## If every guess is allowed to vary\n")
    P(f"- BSS-H: middle ${a[N//2]:.0f} a kg, most cases ${a[N//10]:.0f} to ${a[9*N//10]:.0f}")
    P(f"- Starship: middle ${c[N//2]:.0f} a kg, most cases ${c[N//10]:.0f} to ${c[9*N//10]:.0f}")
    P(f"- BSS-H is cheaper in {100*wins/N:.0f} % of the draws. That share depends on the ranges chosen, so read it as \"unlikely but possible\"")


if __name__ == "__main__":
    main()
