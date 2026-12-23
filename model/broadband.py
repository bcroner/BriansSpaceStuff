#!/usr/bin/env python3
"""Sizes the BSS-L low-orbit broadband satellite. Run: python3 model/broadband.py"""
import math
C = 299792458.0
RE = 6378.137e3
H = 550e3


def slant(el):
    e = math.radians(el)
    return math.sqrt((RE*math.sin(e))**2+2*RE*H+H*H)-RE*math.sin(e)


def db(x):
    return 10*math.log10(x)


def link(dish, bw, f, gt, target_cn, el, scan_loss=3.0, other=3.0):
    """Radio watts one beam needs for the wanted signal-to-noise ratio."""
    gain = db(.6*(math.pi*dish*f/C)**2)-scan_loss
    loss = 20*math.log10(4*math.pi*slant(el)*f/C)+other
    return 10**((target_cn+db(bw)-228.6+loss-gt-gain)/10), gain


def main():
    P = print
    P("# Results from model/broadband.py\n")
    f, bw, dish, gt, cn = 11.7e9, 250e6, 1.2, 9.0, 11.0
    interference = 13.0                       # dB, from other beams on the same channel
    cni = -db(10**(-cn/10)+10**(-interference/10))
    se = .75*math.log2(1+10**(cni/10))*.85     # coding gap, then overhead
    pw, gain = link(dish, bw, f, gt, cn, 40)
    per = bw*se
    n = math.ceil(1.0e12/per)
    P("## Downlink\n")
    P(f"- 11.7 GHz, 250 MHz channels, {dish} m phased array, user dish 0.5 m, 40 degrees above the horizon or higher")
    P(f"- signal to noise {cn:.0f} dB, {cni:.1f} dB with interference, {se:.2f} bit/s per Hz")
    P(f"- each beam: {per/1e6:.0f} Mbit/s for {pw:.2f} W of radio power")
    P(f"- beams for 1 Tbit/s: {n}")
    spot = 1.2*C/f/dish*H
    lam = math.acos(RE/(RE+H)*math.cos(math.radians(40)))-math.radians(40)
    foot = 2*math.pi*RE**2*(1-math.cos(lam))
    chans = 2*2000/250
    cells = foot/(math.pi*(spot/2)**2)
    P(f"- spot {spot/1e3:.0f} km across; {cells:.0f} spots in view; 2 GHz in two polarisations gives {chans:.0f} channels")
    P(f"- each channel is reused {n/chans:.0f} times, one spot in {cells/(n/chans):.0f}\n")
    arrays = 4
    rf = n*pw
    amp, compute, laser, bus = rf/.18, 2600, 400, 500
    uplink = 700
    load = amp+compute+laser+bus+uplink
    P("## Power\n")
    P(f"- radio output {rf:.0f} W across {arrays} arrays, drawing {amp:.0f} W; digital beamforming {compute} W; "
      f"receive {uplink} W; laser links {laser} W; the rest {bus} W")
    day, night = 60.0, 35.7
    batt = load*night/60/.9/.35
    arr = (load+load*night/day/.85)/.9
    area = arr/(1361*.30*.85*.88)
    P(f"- load {load/1e3:.1f} kW, solar array {arr/1e3:.1f} kW and {area:.0f} m2, battery {batt/1e3:.1f} kWh\n")
    mass = [("Phased arrays, 4 of 1.2 m", 4*math.pi*.36*38), ("Digital processing", 2600/25), ("Gateway antennas and lasers", 90),
            ("Solar array", area*2.2), ("Battery", batt/150), ("Radiators and heat pipes", load/90),
            ("Structure", 210), ("Propulsion with 28 kg argon", 75), ("Computers, sensors, wiring", 85)]
    tot = sum(m for _, m in mass)
    P("## Mass\n\n| part | kg |\n|---|---|")
    for a, m in mass:
        P(f"| {a} | {m:.0f} |")
    P(f"| Allowance, 15 % | {.15*tot:.0f} |\n| **Total** | **{1.15*tot:.0f}** |\n")
    m = 1.15*tot
    P(f"- {1e6/m:.0f} Mbit/s per kg; Starlink V3 at 1 Tbit/s and about 1,500 kg is {1e6/1500:.0f}")
    for name, cap, vol in (("BSS-H at 190 t", 190e3, 0),):
        k = int(cap*.9/m)
        P(f"- {name}, with a tenth of the payload spent on racks: {k} satellites by mass, {k} Tbit/s a launch")


if __name__ == "__main__":
    main()
