#!/usr/bin/env python3
"""BSS-H's ship coming home with cargo still aboard. Run: python3 model/loaded_return.py"""
import math
import descent as d
from ascent import G0


def main():
    P = print
    P("# Results from model/loaded_return.py\n")
    P("| cargo t | entry mass t | hottest C | tile needed mm | peak g | falls at m/s | landing burn m/s | propellant t | thrust/weight on 3 engines |")
    P("|---|---|---|---|---|---|---|---|---|")
    for c in (0, 50e3, 100e3, 191e3):
        dry = 181e3+c
        prop = 20e3
        for _ in range(30):
            m = dry+prop
            if 3*1.79e6*.9/m < 1.25*G0:
                break
            s = d.ship(m, .30)
            acc = 3*1.79e6*.9/m
            dv = 90+acc*s["vfall"]/(acc-G0)+40 if acc > 1.05*G0 else float("nan")
            new = dry*(math.exp(dv*1.15/360/G0)-1)
            if abs(new-prop) < 50:
                break
            prop = new
        if 3*1.79e6*.9/m < 1.25*G0:
            P(f"| {c/1e3:.0f} | over {dry/1e3:.0f} | | | | | | | too weak to land |")
            continue
        P(f"| {c/1e3:.0f} | {m/1e3:.0f} | {s['t']:.0f} | {d.tile(s['load'], s['t'])*1e3:.0f} | {s['g']:.1f} | {s['vfall']:.0f} | {dv:.0f} | {prop/1e3:.0f} | {acc/G0:.2f} |")
    keep = 181e3*(math.exp(400/360/G0)-1)
    P(f"\n- the design holds {keep/1e3:.0f} t for landing and has 67 mm of tile")


if __name__ == "__main__":
    main()
