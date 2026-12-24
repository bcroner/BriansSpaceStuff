#!/usr/bin/env python3
"""Part-by-part dry mass of the BSS-H ship and booster. Run: python3 model/ship_mass.py"""
import math
DIA = 14.0
PROP = 1000e3            # ship
PROP_B = 3300e3          # booster
RHO_O, RHO_H, MR = 1141.0, 70.8, 6.0


def parts(tank=9.5, reuse=1.6, tile=12.0, shell=25.0, tw=60.0):
    """tank kg/m3 of volume, reuse factor on tanks, tile kg/m2, bay shell kg/m2, engine thrust/weight."""
    vh, vo = PROP/(1+MR)/RHO_H*1.04, PROP*MR/(1+MR)/RHO_O*1.04
    area = math.pi*DIA**2/4
    length = (vh+vo)/area+24+6                 # tanks, payload bay, engine bay
    side = math.pi*DIA*length
    return [
        ("Hydrogen and oxygen tanks", (vh+vo)*tank*reuse),
        ("Payload bay and nose, 24 m", math.pi*DIA*24*shell),
        ("Heat shield, windward half", side/2*tile),
        ("Blankets, leeward half", side/2*2.5),
        ("Tank insulation", math.pi*DIA*(vh+vo)/area*1.5),
        ("Five vacuum engines, 2 MN each", 5*2e6/9.81/tw),
        ("Three landing engines, 1.8 MN each", 3*1.8e6/9.81/70),
        ("Thrust frame and pipes", 10e6/9.81*.012),
        ("Flaps and actuators", 10e3),
        ("Landing gear, 3 % of landed mass", .03*190e3),
        ("Landing tanks, thrusters, power, computers", 11e3),
    ], length


def booster(tank=9.5, reuse=1.25, tw=65.0, frame=.012, extra=1.0):
    vol = PROP_B/(1+MR)*(1/RHO_H+MR/RHO_O)*1.04
    return [
        ("Hydrogen and oxygen tanks", vol*tank*reuse),
        ("37 engines, 1.79 MN each", 66.3e6/9.81/tw),
        ("Thrust frame and pipes", 66.3e6/9.81*frame),
        ("Interstage, 6 m", math.pi*DIA*6*40*extra),
        ("Four grid fins and actuators", 16e3*extra),
        ("Landing legs or catch points", 14e3*extra),
        ("Landing tanks, thrusters, power, heat protection", 14e3*extra),
    ]


def main():
    P = print
    P("# Results from model/ship_mass.py\n")
    ps, length = parts()
    tot = sum(m for _, m in ps)
    P("## Ship\n\n| part | tonnes |\n|---|---|")
    for n, m in ps:
        P(f"| {n} | {m/1e3:.1f} |")
    P(f"| Sum | {tot/1e3:.0f} |\n| Growth allowance, 20 % | {.2*tot/1e3:.0f} |\n| **Total** | **{1.2*tot/1e3:.0f}** |\n")
    lo = 1.2*sum(m for _, m in parts(8.5, 1.3, 9, 20, 75)[0])
    hi = 1.2*sum(m for _, m in parts(11, 2.0, 16, 35, 50)[0])
    P(f"- light and heavy cases, every figure good or bad together: {lo/1e3:.0f} t and {hi/1e3:.0f} t")
    P(f"- body length {length:.0f} m; Shuttle external tank for scale: 26.5 t dry for about 2,050 m3, or 13 kg per m3")

    ps = booster()
    tot = sum(m for _, m in ps)
    P("\n## Booster\n\n| part | tonnes |\n|---|---|")
    for n, m in ps:
        P(f"| {n} | {m/1e3:.1f} |")
    P(f"| Sum | {tot/1e3:.0f} |\n| Growth allowance, 20 % | {.2*tot/1e3:.0f} |\n| **Total** | **{1.2*tot/1e3:.0f}** |\n")
    lo = 1.2*sum(m for _, m in booster(8.5, 1.1, 80, .010, .8))
    hi = 1.2*sum(m for _, m in booster(11, 1.5, 55, .015, 1.3))
    P(f"- light and heavy cases: {lo/1e3:.0f} t and {hi/1e3:.0f} t")


if __name__ == "__main__":
    main()
