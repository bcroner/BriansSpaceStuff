#!/usr/bin/env python3
"""BSS-G geostationary satellite, part by part. Run: python3 model/geo_satellite.py"""


def main():
    P = print
    P("# Results from model/geo_satellite.py\n")
    beams = 300
    amp, digital, bus = beams*20/.35, 4000, 1500
    load = amp+digital+bus
    start = max(load, 27e3+bus)/.9/.75           # 25 % lost to radiation over 20 years
    area = start/(1361*.30*.88)
    batt = load*1.2/.9/.8
    waste = amp*.65+digital+bus
    rad = waste/350
    P(f"- beams on: {load/1e3:.1f} kW; climbing on electric thrusters: {(27e3+bus)/1e3:.1f} kW")
    P(f"- solar array {start/1e3:.0f} kW new, {area:.0f} m2; battery {batt/1e3:.0f} kWh for the longest 72 minute shadow")
    P(f"- waste heat {waste/1e3:.1f} kW, radiators {rad:.0f} m2\n")
    ps = [("Radio amplifiers, 300", beams*3.2), ("Four 5 m antennas and 300 feeds", 4*60+beams*.6), ("Digital processor", 200),
          ("Laser links to ground stations", 80), ("Solar array and drives", area*2+80), ("Battery", batt/170), ("Radiators and heat pipes", rad*6),
          ("Structure and docking port", 700), ("Thrusters and tanks", 300), ("Computers, sensors, wiring", 200)]
    dry = sum(m for _, m in ps)
    prop = 553+299
    P("| part | kg |\n|---|---|")
    for n, m in ps:
        P(f"| {n} | {m:.0f} |")
    tot = dry*1.15+prop
    P(f"| Allowance, 15 % | {.15*dry:.0f} |\n| Xenon for the climb and 20 years | {prop} |\n| **Total** | **{tot:.0f}** |\n")
    P(f"- inside the 6,000 kg planned, with {6000-tot:.0f} kg spare")
    P(f"- 553 Gbit/s over {tot:.0f} kg is {553e3/tot:.0f} Mbit/s per kg; BSS-L is about 870, but works a small area at a time")


if __name__ == "__main__":
    main()
