#!/usr/bin/env python3
"""BSS-V sizing: ASSUMES the Dark Matter Vectoring Engine works. No test has shown that it does.

Run:  python3 model/bss_v.py     (standard library only)

Engine rule used everywhere:  thrust = smaller of  GRIP * power  and  EFF * power / speed
  GRIP  assumed push per watt at low speed. No measurement or theory supplies it yet.
  EFF   assumed share of electrical power that becomes useful motion. The second limit is
        energy conservation: an engine cannot add more energy than its reactor supplies.
Speed is measured against the medium being pushed. The medium is assumed to move with the
Earth's air for the aircraft, and to be at rest with the ship's starting point in deep space.
"""
import math

GRIP = 3.0e-3      # N per W (3 N per kW): the least that lets the aircraft cruise
EFF = 0.70
G0 = 9.80665
C = 299792458.0
DAY = 86400.0


def thrust(power, speed, grip=GRIP):
    return min(grip*power, EFF*power/speed) if speed > 0 else grip*power


# spacecraft
POWER = 5e6
MASS = dict(reactor_and_radiators=50e3, engine=5e3, structure_tanks_shield=15e3, payload=40e3)
# aircraft
AIR = dict(mass=40e3, lift_drag=18.0, cruise=230.0, takeoff_speed=75.0, roll_accel=1.2, gen=0.45, fuel=43e6)


def cruise_leg(dist, power, mass, grip=GRIP, steps=200000):
    """Accelerate to halfway, then brake for the same time. Straight line, gravity ignored."""
    half, x, v, t = dist/2, 0.0, 0.0, 0.0
    dt = 200.0
    while x < half:
        a = thrust(power, v, grip)/mass
        v += a*dt
        x += v*dt
        t += dt
    return 2*t, v


def main():
    P = print
    P("# Results from model/bss_v.py\n")
    P("**These numbers assume the engine works at 3 N per kW. No test has shown that.**\n")
    m = sum(MASS.values())
    P("## Spacecraft BSS-V\n")
    for k, v in MASS.items():
        P(f"- {k.replace('_', ' ')}: {v/1e3:.0f} t")
    P(f"- total {m/1e3:.0f} t, {POWER/1e6:.0f} MW electric")
    P(f"- starting thrust {thrust(POWER, 0)/1e3:.0f} kN, acceleration {thrust(POWER, 0)/m:.2f} m/s2; "
      f"above {EFF/GRIP:.0f} m/s the reactor's power is the limit")
    P(f"- thrust at 10 km/s: {thrust(POWER, 1e4):.0f} N\n")
    P("| Trip (straight line, gravity ignored) | distance, million km | days | top speed km/s |\n|---|---|---|---|")
    for n, d in (("Moon", 0.384), ("Mars, close approach", 60), ("Mars, average", 225), ("Jupiter, average", 780)):
        t, v = cruise_leg(d*1e9, POWER, m)
        P(f"| {n} | {d:g} | {t/DAY:.1f} | {v/1e3:.1f} |")
    P("\nAverage Mars trip if the assumed grip is wrong:\n\n| grip, N per kW | days |\n|---|---|")
    for g in (0.001, 0.01, 0.1, 1, 3, 10):
        t, _ = cruise_leg(225e9, POWER, m, g*1e-3)
        P(f"| {g:g} | {t/DAY:.0f} |")
    P(f"\n- light alone gives {1e3/C*1e6:.1f} micronewtons per kW, so 3 N per kW is {GRIP*C:.0f} times stronger")
    P("")
    P("## Gas-free pushes that are already understood\n")
    rho, vw = 5e6*1.6726e-27, 4e5              # solar wind near Earth
    for area in (100e6, 1000e6):
        md = rho*vw*area
        act = md*(math.sqrt(vw*vw+2*POWER/md)-vw)
        P(f"- magnetic bubble of {area/1e6:.0f} km2 throwing the solar stream with all {POWER/1e6:.0f} MW: at most {act:.1f} N, "
          f"or {act/m*DAY:.1f} m/s a day for {m/1e3:.0f} t")
    f = rho*vw**2*100e6
    P(f"- same 100 km2 bubble with no power, on a 500 kg probe: at most {f:.2f} N, {f/500*DAY:.0f} m/s a day, always away from the Sun")
    P(f"- {POWER/1e6:.0f} MW of light: {POWER/C*1e3:.0f} millinewtons\n")
    P("## Aircraft BSS-VA\n")
    a = AIR
    drag = a["mass"]*G0/a["lift_drag"]
    pc = max(drag/GRIP, drag*a["cruise"]/EFF)
    fto = a["mass"]*a["roll_accel"] + 0.03*a["mass"]*G0
    pt = max(fto/GRIP, fto*a["takeoff_speed"]/EFF)
    P(f"- 40 t, cruising at 230 m/s and 45,000 ft: drag {drag/1e3:.1f} kN, {pc/1e6:.1f} MW electric")
    P(f"- takeoff thrust {fto/1e3:.0f} kN, {pt/1e6:.0f} MW electric, runway roll {a['takeoff_speed']**2/2/a['roll_accel']:.0f} m")
    f = pc/a["gen"]/a["fuel"]*3600
    P(f"- jet fuel in cruise {f:.0f} kg/h; the same aircraft with 80 % efficient electric fans {f*EFF/.8:.0f} kg/h")
    P(f"- grip needed to hold cruise at this efficiency: {EFF/a['cruise']*1e3:.1f} N per kW\n")

    P("## Why the aircraft does not fly on to orbit\n")
    e = 7800**2/2 + 9.2*300e3
    P(f"- energy to reach a 300 km orbit: {e/1e6:.0f} MJ per kg of craft, {e/EFF/1e6:.0f} MJ electric at 70 %")
    mix = a["fuel"]/(1+3.4)*a["gen"]
    P(f"- jet fuel plus the oxygen to burn it gives {mix/1e6:.1f} MJ electric per kg, so fuel alone cannot do it")


if __name__ == "__main__":
    main()
