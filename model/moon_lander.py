#!/usr/bin/env python3
"""BSS-M1 Moon cargo lander, part by part. Run: python3 model/moon_lander.py"""
import math
from beyond_orbit import stage
G0 = 9.80665


def lander(arrive, dv=2950.0, isp=450.0):
    """Mass list for a one-stage lander that starts heavy at the Moon with arrive kg."""
    lost = .012*arrive*.5                       # hydrogen and oxygen boiled away on a 5 day trip
    m0 = arrive-lost
    prop = m0*(1-math.exp(-dv*1.05/isp/G0))
    down = m0-prop
    vol = prop/7/70.8*1.08+prop*6/7/1141*1.08
    thrust = m0*4.5
    ps = [("Tanks and insulation", vol*14), ("Four engines, %.0f kN each" % (thrust/4e3), thrust/G0/45+160),
          ("Legs", .035*down), ("Frame and cargo deck", .055*down), ("Power, computers, landing radar", 1100),
          ("Small thrusters", 450), ("Pipes and pressurisation", 600)]
    dry = 1.2*sum(m for _, m in ps)
    return ps, dry, prop, lost, down-dry, vol


def main():
    P = print
    P("# Results from model/moon_lander.py\n")
    P("| case | sent toward the Moon t | cargo landed t |\n|---|---|---|")
    for n, m in (("best estimate, 184 t", 184e3), ("150 t crew limit", 150e3), ("everything heavy, 84 t", 84e3), ("Starship V3 with the same stages, 100 t", 100e3)):
        a = stage(m, 3150)
        P(f"| {n} | {a/1e3:.0f} | {lander(a)[4]/1e3:.0f} |")
    a = stage(184e3, 3150)
    ps, dry, prop, lost, cargo, vol = lander(a)
    P("\n## Best estimate\n\n| part | kg |\n|---|---|")
    for n, m in ps:
        P(f"| {n} | {m:.0f} |")
    P(f"| Growth allowance, 20 % | {dry/6:.0f} |\n| Propellant | {prop:.0f} |\n| Boiled away on the way | {lost:.0f} |\n| **Cargo on the ground** | **{cargo:.0f}** |\n")
    P(f"- tanks hold {vol:.0f} m3; weight on the Moon at touchdown {(cargo+dry)*1.62/1e3:.0f} kN, so the engines must turn down to about {100*(cargo+dry)*1.62/(a*4.5):.0f} % or land on two of four")
    home = 1.15*8000+300
    x = math.exp(2850*1.05/330/G0)
    up = home*x+1.2*(1200+.08*home*(x-1))*x/(1)
    P(f"\n## Could four people go and come back on one lander?\n\n- an 8 t capsule that flies straight home needs about {up/1e3:.0f} t on the ground, against {cargo/1e3:.0f} t of cargo room")
    P(f"- but a rocket loaded for this is at 184 t, over the 150 t crew limit, where the lander carries {lander(stage(150e3, 3150))[4]/1e3:.0f} t")


if __name__ == "__main__":
    main()
