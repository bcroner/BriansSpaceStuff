#!/usr/bin/env python3
"""Fuelling BSS-H and what the pad needs. Run: python3 model/launch_pad.py"""


def main():
    P = print
    P("# Results from model/launch_pad.py\n")
    h2, ox = 4300e3/7, 4300e3*6/7
    vh, vo = h2/70.8, ox/1141
    P(f"- hydrogen {h2/1e3:.0f} t or {vh:.0f} m3; oxygen {ox/1e3:.0f} t or {vo:.0f} m3\n")
    P("| hydrogen pumping rate | m3 a second | hours to fill, with an hour to chill and top up |\n|---|---|---|")
    for n, r in (("about what NASA's Moon rocket pad uses", .63), ("twice that", 1.26), ("four times that", 2.5)):
        P(f"| {n} | {r} | {vh/r/3600+1:.1f} |")
    use = h2*1.15
    P(f"\n- hydrogen bought or made for each launch, with 15 % lost: {use/1e3:.0f} t")
    P(f"- one of NASA's largest hydrogen spheres holds about 4,700 m3, so one launch needs {vh*1.15/4700:.1f} of them")
    e = use*(52+11)
    P(f"- made from water: {e/1e6:.0f} GWh a launch ({52} kWh a kg to split, {11} to chill)")
    P(f"- splitting that water also gives {use*7.94/1e3:.0f} t of oxygen, more than the {ox/1e3:.0f} t needed\n")
    P("| launches | hydrogen t a day | steady power MW |\n|---|---|---|")
    for n, d in (("one a month", 30.4), ("one a week", 7), ("Mars mission, 11 in 60 days", 60/11)):
        P(f"| {n} | {use/d/1e3:.0f} | {e/d/24/1e3:.0f} |")


if __name__ == "__main__":
    main()
