#!/usr/bin/env python3
"""Cost per launch of BSS-H, a methane-booster version, and Starship. Run: python3 model/cost.py

Needs numpy and scipy. Every rocket goes through the same formula. Hydrogen price, Starship build
cost and Starship fuel cost come from published sources (see designs/launcher.md). The rest are
assumptions, listed in main(), and the ranges matter more than the middle values.
"""
from ascent import G0, PAD, max_payload

LH2, LOX, LNG = 8.78, .15, .60               # dollars per kg


def mixed(p1=3600e3, p2=1000e3, ship=187e3):
    """Methane/oxygen booster under the same hydrogen ship."""
    vol = p1/4.6*(3.6/1141+1/423)*1.04
    dry = 1.2*(vol*9.5*1.25+66.3e6/9.81/110+66.3e6/9.81*.009+10.6e3+58e3)
    keep = .537*dry                            # same landing speed change as BSS-H, at methane's lower efficiency
    ship_keep = ship*(2.718281828**(400/360/G0)-1)
    r = dict(s1=(p1, dry, 66.3e6, 66.3e6*350/327, 347, keep), s2=(p2, ship, 10e6, 458, ship_keep),
             fairing=0, dia=12.0, real=None, pad=PAD)
    return max_payload(r, 5e3, 300e3), dry


def flight(build, fuel, flights, repair, ops):
    return build/flights+repair*build+fuel+ops


def main():
    P = print
    P("# Results from model/cost.py\n")
    h2_loss, ox_loss = 1.15, 1.05
    fuel_h = (614e3*h2_loss*LH2+3686e3*ox_loss*LOX)/1e6
    P("## Methane booster under the hydrogen ship\n")
    P("| booster propellant t | booster dry t | liftoff t | payload t |\n|---|---|---|---|")
    best = None
    for p in (3000e3, 3400e3, 3800e3):
        (pl, i), dry = mixed(p)
        P(f"| {p/1e3:.0f} | {dry/1e3:.0f} | {i['liftoff']/1e3:.0f} | {pl/1e3:.0f} |", flush=True)
        if i["tw"] > 1.25 and (best is None or pl > best[1]):
            best = (p, pl, dry)
    p, pl_m, dry_m = best
    fuel_m = (1000e3/7*h2_loss*LH2+(1000e3*6/7+p*3.6/4.6)*ox_loss*LOX+p/4.6*1.05*LNG)/1e6
    # build cost, millions: engines at a price each, the rest by weight
    struct_h = (423+187-104-31)*1e3
    build_h = 47*2.0+struct_h*400/1e6
    build_m = 33*1.0+10*2.0+(dry_m-50e3)*300/1e6+(187-31)*1e3*400/1e6
    cars = [("BSS-H", 184e3, build_h, fuel_h, 8.0), ("Methane booster version", pl_m, build_m, fuel_m, 8.0),
            ("Starship V3", 100e3, 90.0, 1.5, 5.0)]
    P("\n## Inputs, millions of dollars\n\n| rocket | payload t | build | propellant | launch and recovery | repair, 2 % of build |\n|---|---|---|---|---|---|")
    for n, pl, b, f, o in cars:
        P(f"| {n} | {pl/1e3:.0f} | {b:.0f} | {f:.1f} | {o:.0f} | {.02*b:.1f} |")
    P("\n## Cost, millions a launch and dollars a kg\n\n| flights per rocket | "+" | ".join(c[0] for c in cars)+" |\n|---|"+"---|"*len(cars))
    for n in (1, 10, 20, 50, 100):
        P(f"| {n} | "+" | ".join(f"${flight(b, f, n, .02 if n > 1 else 0, o):.0f}M, ${flight(b, f, n, .02 if n > 1 else 0, o)*1e6/pl:.0f}" for _, pl, b, f, o in cars)+" |")
    P("\n## What BSS-H would need to match Starship at 50 flights each\n")
    goal = flight(90, 1.5, 50, .02, 5)*1e6/100e3
    P(f"- Starship: ${goal:.0f} a kg, so BSS-H must cost ${goal*184e3/1e6:.0f}M a launch. It costs ${flight(build_h, fuel_h, 50, .02, 8):.0f}M\n")
    P("| change | BSS-H dollars a kg |\n|---|---|")
    cheap_f = (614e3*h2_loss*4.0+3686e3*ox_loss*LOX)/1e6
    low_b = 47*1.0+struct_h*200/1e6
    for t, b, f, o in (("as designed", build_h, fuel_h, 8), ("hydrogen at $4 a kg", build_h, cheap_f, 8), ("rocket at half the price", low_b, fuel_h, 8),
                       ("recovery as cheap as Starship's", build_h, fuel_h, 5), ("all three", low_b, cheap_f, 5)):
        P(f"| {t} | {flight(b, f, 50, .02, o)*1e6/184e3:.0f} |")


if __name__ == "__main__":
    main()
