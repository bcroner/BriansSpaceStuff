#!/usr/bin/env python3
"""What one BSS-H launch can send past low orbit, with no refuelling. Run: python3 model/beyond_orbit.py

A hydrogen/oxygen stage rides in the bay and does the rest. Starship is given the same kind of
stage inside its own 100 t, so the two are compared on lift alone.
"""
import math
G0 = 9.80665


def stage(m0, dv, isp=455.0, fixed=1.5e3, frac=.085):
    """What is left after a burn once the empty stage is dropped (kg)."""
    m1 = m0/math.exp(dv*1.03/isp/G0)
    return m1-fixed-frac*(m0-m1)


def main():
    P = print
    P("# Results from model/beyond_orbit.py\n")
    P("One launch, no refuelling, stage dropped when empty.\n")
    P("| destination | speed needed km/s | BSS-H t | BSS-H heavy case t | Starship V3 t |\n|---|---|---|---|---|")
    jobs = [("toward the Moon", (3150,)), ("onto the Moon", (3150, 2950)), ("geostationary orbit", (2450, 1800)), ("toward Mars", (3650,)), ("toward Jupiter", (6300,))]
    for n, dvs in jobs:
        out = []
        for m in (184e3, 84e3, 100e3):
            for dv in dvs:
                m = stage(m, dv)
            out.append(max(m, 0)/1e3)
        P(f"| {n} | {sum(dvs)/1e3:.1f} | "+" | ".join(f"{x:.0f}" for x in out)+" |")
    m1 = 184e3/math.exp(3150*1.03/455/G0)
    p = 184e3-m1
    vol = p/7/70.8*1.05+p*6/7/1141*1.05
    P(f"\n- the Moon stage holds {p/1e3:.0f} t of propellant in {vol:.0f} m3, a tank 12 m wide and {vol/(math.pi*36)+2:.0f} m long in the 24 m bay")
    P("- Starship is planned to refuel in orbit from tanker flights, which would let it send far more than this. That has not been done yet")


if __name__ == "__main__":
    main()
