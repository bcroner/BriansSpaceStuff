#!/usr/bin/env python3
"""Sizing for the 20 kHz engine and its two-stage test. Run: python3 model/bench_test.py
Standard library only.

At 20 kHz a free wave is 15 km long, far bigger than any craft. The engine therefore makes a
travelling magnetic wave from a row of coils fired in turn, as a linear motor does. The coil
spacing sets the wave's length, and length times frequency sets its speed. Whatever the wave
pushes on, power = force x wave speed at best, so force per watt can never exceed 1 / speed.
"""
import math
C, G0, MU0 = 299792458.0, 9.80665, 4e-7*math.pi
SB = 5.670374e-8
F0 = 20e3


def skin(f, sigma=3.5e7):
    return 1/math.sqrt(math.pi*f*MU0*sigma)


def main():
    P = print
    P("# Results from model/bench_test.py\n")
    P("## Wave speed sets the best possible push\n")
    P(f"- free wavelength at 20 kHz: {C/F0/1e3:.0f} km\n")
    P("| job | craft speed km/s | wave speed km/s at 70 % | best push N per kW | frequency with a 1.6 m wave |\n|---|---|---|---|---|")
    for n, v in (("aircraft cruise", 230), ("ship starting out", 233), ("ship at 5 km/s", 5000), ("ship at Mars-trip top speed", 22100)):
        w = v/.7
        P(f"| {n} | {v/1e3:.2f} | {w/1e3:.2f} | {1e3/w:.3f} | {w/1.6/1e3:.1f} kHz |")

    P("\n## Test engine\n")
    lw, n, r = .20, 12, .06
    vw = lw*F0
    ni, j, rho = 500.0, 5e6, 1.9e-8
    area = ni/j
    vol = area*2*math.pi*r
    loss = j*j*rho*vol
    turns = 20
    a = math.sqrt(area/math.pi/.6)
    ind = MU0*turns**2*r*(math.log(8*r/a)-2)
    x = 2*math.pi*F0*ind
    i = ni/turns
    P(f"- {n} coils, {lw/6*1e3:.0f} mm apart, 120 mm across; wave {lw*1e3:.0f} mm long moving at {vw/1e3:.0f} km/s")
    P(f"- best possible push {1e3/vw:.2f} N per kW")
    P(f"- each coil: {turns} turns, {i:.0f} A, {vol*8960:.2f} kg copper, {loss:.0f} W lost, {i*x:.0f} V across it")
    P(f"- all coils: {n*vol*8960:.1f} kg copper, {n*loss:.0f} W lost, peak field in one coil {MU0*ni*math.sqrt(2)/2/r*1e3:.0f} mT")
    left = 1000*.9-n*loss
    P(f"- of 1 kW from the battery, {left:.0f} W is left for pushing after 10 % inverter loss and coil heat, so the most it can push is {left/vw*1e3:.0f} mN")
    P(f"- a real push of 0.1 N must draw {.1*vw:.0f} W more than the standing-wave runs do")
    d = skin(F0)
    att = math.exp(3e-3/d)
    P(f"- 20 kHz fades by 63 % in {d*1e3:.2f} mm of aluminium; a 3 mm can cuts it about {att:.0f} times")
    m = ni*math.pi*r*r
    def field(mm, dist): return MU0*mm/(2*math.pi*dist**3)
    P(f"- worst-case field 0.4 m away, one coil, bare: {field(m, .4)*1e6:.0f} microtesla; through the can {field(m, .4)/att*1e6:.1f}\n")

    P("## Stage 1: 1 kW on a scale\n")
    pw = 1000.0
    P("| push, N per kW | force, mN | scale reads, g |\n|---|---|---|")
    for g in (.1, .05, .01, .005):
        P(f"| {g:g} | {g*pw:.0f} | {g*pw/1e3/G0*1e3:.1f} |")
    P(f"\n- pass mark 0.5 g = {0.5e-3*G0/pw*1e3:.4f} N per kW")
    P(f"- a 10 s run warms a 15 kg engine by {pw/.9*10/15/600:.1f} K")
    b = field(m*math.sqrt(2), .4)
    P(f"- push of the bare wave on metal nearby, 0.1 m2 at 0.4 m: up to {b*b/2/MU0*.1*1e3:.2f} mN; through the can {(b/att)**2/2/MU0*.1*1e3:.6f} mN\n")

    P("## Stage 2: 10 kW in vacuum\n")
    pw, L, mass, wd = 1e4, .5, 40.0, 1.8e-3
    k = math.pi*79e9*wd**4/32
    I = 2*mass*L*L
    P(f"- {mass:.0f} kg each end, wire {wd*1e3:.1f} mm x 1 m: stress {2*mass*G0/(math.pi*wd**2/4)/1e6:.0f} MPa, period {2*math.pi*math.sqrt(I/k):.0f} s")
    P(f"- 1 micronewton moves the beam end {1e-6*L/k*L*1e6:.1f} micrometres if held; 10 s of it gives a peak swing of {1e-6*L*10/math.sqrt(I*k)*L*1e6:.1f} micrometres")
    dc = pw/.95
    P(f"- battery {dc/1e3:.1f} kW, {dc/400:.0f} A at 400 V; a 10 s run warms it by {dc*10/mass/700:.1f} K")
    P(f"- light of this power could push {pw/C*1e6:.0f} micronewtons\n")
    amp = dc/400
    mm = m*math.sqrt(10)*math.sqrt(2)
    bw = field(mm, .5)
    rows = [
        ("Wave pushing on the chamber's metal", bw**2/2/MU0*1, (bw/att)**2/2/MU0*1, "aluminium can"),
        ("Earth's magnetic field on battery wiring", amp*.01*5e-5/L, amp*1e-4*5e-5/L/50, "twisted pairs, magnetic shield"),
        ("Leftover gas pushed by warm walls", 1e-2*.3*10/4/295, 1e-4*.3*5/4/295, "pump to 0.0001 Pa"),
        ("Parts shifting as they warm", mass*G0*1e-4*1e-5/L, mass*G0*1e-5*5e-6/L, "careful levelling"),
        ("Uneven heat glow", 4*.9*SB*295**3*10*.3*2/3/C, 4*.9*SB*295**3*5*.3*2/3/C, "even black coating"),
    ]
    P("False thrusts, in micronewtons:\n\n| source | uncontrolled | controlled | how |\n|---|---|---|---|")
    s = 0
    for nme, u, c, h in rows:
        P(f"| {nme} | {u*1e6:.2f} | {c*1e6:.3f} | {h} |")
        s += c*1e6
    e = 1.0/math.sqrt(80)
    lim = s+5*e
    P(f"\n- sum if all push the same way {s:.2f}; design noise 1 micronewton a run, 80 runs, gives {e:.2f}")
    P(f"- smallest push it can claim: {lim:.1f} micronewtons = {lim*1e-6/10:.1e} N per kW")


if __name__ == "__main__":
    main()
