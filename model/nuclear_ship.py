#!/usr/bin/env python3
"""Mass of BSS-N part by part, with its radiation magnet. Run: python3 model/nuclear_ship.py"""
import math
G0 = 9.80665


def magnet(bend, r_in=4.6, width=2.5, length=15.0, stress=400e6, rho=2800.0):
    """Ring-shaped magnet round the cabin. bend = field times thickness, T m."""
    b = bend/width
    vol = math.pi*((r_in+width)**2-r_in**2)*length
    e = b*b/2/(4e-7*math.pi)*vol
    hold = 2.0*e*rho/stress                   # twice the least mass any support can have
    amps = b*2*math.pi*(r_in+width/2)/(4e-7*math.pi)
    turn = 2*(length+width)
    tape = amps*turn/300e6*8500               # superconducting tape at 300 A/mm2
    return b, e, hold, tape, hold+tape+3000   # 3 t of cooling and insulation


def main():
    P = print
    P("# Results from model/nuclear_ship.py\n")
    P("## Radiation magnet round an 8 m by 15 m cabin\n")
    P("| stops protons up to | field x thickness T m | field T | stored energy GJ | support t | magnet total t |\n|---|---|---|---|---|---|")
    for mev in (100, 250, 500, 1000):
        bd = math.sqrt(mev**2+2*mev*938.272)/299.792
        b, e, h, t, m = magnet(bd)
        P(f"| {mev} MeV | {bd:.1f} | {b:.2f} | {e/1e9:.2f} | {h/1e3:.1f} | {m/1e3:.0f} |")
    P("\nThis is the simplest limit, for particles crossing the field squarely. Slanted ones and the ends of the cabin leak through.\n")
    m0, dv, isp = 400e3, 4500, 900
    prop = m0*(1-math.exp(-dv/isp/G0))*1.03
    vol = prop/70.8*1.05
    mag = magnet(math.sqrt(250**2+2*250*938.272)/299.792)[4]
    ps = [
        ("Hydrogen", prop), ("Hydrogen tanks, foil and coolers", vol*9.5+6e3),
        ("Three reactors with nozzles", 3*3.5e3), ("Radiation shadow shield", 9e3), ("Truss", 7e3),
        ("Electric power, 50 kW, and radiators", 4e3), ("Radiation magnet, 250 MeV", mag),
        ("Cabin, 750 m3, with layered debris shield", 36e3), ("Water ring round the storm shelter", 18e3),
        ("Life support and spares", 14e3), ("Food and supplies, 6 people for 900 days", 6*900*3.2),
        ("Docking, thrusters, computers", 7e3),
    ]
    tot = sum(m for _, m in ps)
    dry = tot-prop
    P("## 400 t ship, 4.5 km/s\n\n| part | t |\n|---|---|")
    for n, m in ps:
        P(f"| {n} | {m/1e3:.1f} |")
    P(f"| Growth allowance, 20 % of everything but hydrogen | {.2*dry/1e3:.1f} |")
    left = m0-tot-.2*dry
    P(f"| **Left for landers and cargo** | **{left/1e3:.0f}** |\n")
    P(f"- hydrogen fills {vol:.0f} m3, a 10 m tank {vol/math.pi/25:.0f} m long")
    P(f"- without the magnet: {(left+1.2*mag)/1e3:.0f} t left")


if __name__ == "__main__":
    main()
