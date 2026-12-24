#!/usr/bin/env python3
"""Keeping hydrogen cold on the Mars trip. Run: python3 model/cold_storage.py"""
import math


def main():
    P = print
    P("# Results from model/cold_storage.py\n")
    d, l = 12.5, 17.5
    area = math.pi*d*l+2*math.pi*d*d/4*1.4
    P(f"- module surface {area:.0f} m2, 145 t of hydrogen\n")
    P("| method | heat into hydrogen W | lost a day kg | lost in 210 days t | lost in 950 days t |\n|---|---|---|---|---|")
    for n, flux, leak in (("plain foil blanket", .45, 60), ("foil, and always shaded from the Sun", .20, 40), ("foil with a cooled 90 K shield", .08, 20)):
        q = flux*area+leak
        k = q*86400/446e3
        P(f"| {n} | {q:.0f} | {k:.0f} | {k*210/1e3:.1f} | {k*950/1e3:.0f} |")
    q20, q90 = .08*area+20, .45*area+120
    pw = q20*90+q90*12
    mass = q20*14+q90*2.5
    P(f"\n- to lose nothing: coolers lift {q20:.0f} W at 20 K and {q90:.0f} W at 90 K, using {pw/1e3:.0f} kW and weighing {mass/1e3:.1f} t a module")
    P("- the mass estimate allows 4 t a module for foil and coolers, and 50 kW for the ship")
    P(f"- modules needing coolers after leaving Earth: 2 (stop at Mars, leave Mars), {2*pw/1e3:.0f} kW. One after Mars arrival")


if __name__ == "__main__":
    main()
