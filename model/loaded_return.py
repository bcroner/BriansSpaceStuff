#!/usr/bin/env python3
"""BSS-H's ship coming home with cargo still aboard. Run: python3 model/loaded_return.py"""
import math
import descent as d
from ascent import G0


N = 5                                          # landing engines


def main():
    P = print
    P("# Results from model/loaded_return.py\n")
    P("| cargo t | entry mass t | hottest C | tile needed mm | peak g | falls at m/s | landing burn m/s | propellant t | thrust/weight |")
    P("|---|---|---|---|---|---|---|---|---|")
    for c in (0, 50e3, 100e3, 184e3):
        dry = 187e3+c
        prop = 20e3
        for _ in range(30):
            m = dry+prop
            if N*1.79e6*.9/m < 1.25*G0:
                break
            s = d.ship(m, .30)
            acc = min(N*1.79e6*.9/m, 25)
            dv = 90+acc*s["vfall"]/(acc-G0)+40 if acc > 1.05*G0 else float("nan")
            new = dry*(math.exp(dv*1.15/360/G0)-1)
            if abs(new-prop) < 50:
                break
            prop = new
        if N*1.79e6*.9/m < 1.25*G0:
            P(f"| {c/1e3:.0f} | over {dry/1e3:.0f} | | | | | | | too weak to land |")
            continue
        P(f"| {c/1e3:.0f} | {m/1e3:.0f} | {s['t']:.0f} | {d.tile(s['load'], s['t'])*1e3:.0f} | {s['g']:.1f} | {s['vfall']:.0f} | {dv:.0f} | {prop/1e3:.0f} | {acc/G0:.2f} |")
    keep0 = 187e3*(math.exp(400/360/G0)-1)/1e3
    P("\n## Loads that can be brought back, with propellant set aside for them before launch\n")
    P("| cargo t | propellant to land it t | most the rocket can lift with that set aside t | can launch and bring it back |\n|---|---|---|---|")
    for c in (50e3, 100e3, 125e3, 150e3, 175e3):
        dry, prop = 187e3+c, 30e3
        for _ in range(40):
            m = dry+prop
            s = d.ship(m, .30)
            acc = min(N*1.79e6*.9/m, 25)
            dv = 90+acc*s["vfall"]/(acc-G0)+40
            prop = dry*(math.exp(dv*1.15/360/G0)-1)
        lift = 184-max(0, prop/1e3-keep0)
        P(f"| {c/1e3:.0f} | {prop/1e3:.0f} | {lift:.0f} | {'yes' if lift >= c/1e3 else 'no'} |")
    keep = 187e3*(math.exp(400/360/G0)-1)
    P(f"\n- the design holds {keep/1e3:.0f} t for landing and has 67 mm of tile")


if __name__ == "__main__":
    main()
