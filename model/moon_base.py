#!/usr/bin/env python3
"""A first Moon base from 29 t loads. Run: python3 model/moon_base.py"""

LOADS = [
    ("1. Power and roads", [("40 kW fission power plant with radiators", 7.5), ("20 kW solar masts and batteries", 4.0), ("Digger and crane rover", 4.5),
                            ("Two small rovers", 1.5), ("Cables, lights, landing beacons", 1.2), ("Landing pad tiles and compactor", 3.0)]),
    ("2. Home", [("Cabin for four, 130 m3", 13.0), ("Air and water recycling", 3.5), ("Airlock and suits", 2.8), ("Food, water and air for four, 180 days", 4.0)]),
    ("3. Ice plant", [("Ice drill and hauler", 4.0), ("Oven, filters and water tank", 3.0), ("Splitter and coolers", 3.5), ("Storage tanks", 3.0),
                      ("Second 40 kW power plant", 7.5), ("Spares", 2.0)]),
    ("4. Ride and reserve", [("Sealed crew rover", 6.5), ("Science and workshop", 5.0), ("Food, water and air for four, 360 days", 8.0), ("Spares", 4.0)]),
]


def main():
    P = print
    P("# Results from model/moon_base.py\n")
    P("| landing | item | t |\n|---|---|---|")
    for n, items in LOADS:
        s = sum(m for _, m in items)
        for t, m in items:
            P(f"| {n} | {t} | {m} |")
        P(f"| {n} | **Total, with 15 % allowance** | **{s*1.15:.1f}** of 29 |")
        assert s*1.15 <= 29.1, n
    use = 2.5+6.8+.111*12+.889*.8+.5             # kWh a kg of water: dig and melt, split, chill both, other
    water = 45*.75*8766/use
    P(f"\n## Ice plant\n\n- {use:.1f} kWh for each kg of water dug, split and chilled")
    P(f"- 45 kW, running three quarters of the time: {water/1e3:.0f} t of water a year, giving {water*.889/1e3:.0f} t of oxygen and {water*.111/1e3:.1f} t of hydrogen")
    P(f"- a lander needs 40 t of propellant at six parts oxygen to one hydrogen, {40/7:.1f} t of it hydrogen, so this plant fills one every {40/7*1000/(water*.111)*12:.0f} months")
    P("- four people need about 1.2 t of oxygen a year, so breathing air is easily covered")
    P("- this works only near the poles, where ice has been detected. How much there is, and how hard it is to dig, is not known")


if __name__ == "__main__":
    main()
