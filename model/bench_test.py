#!/usr/bin/env python3
"""Sizing for the two-stage engine test. Run: python3 model/bench_test.py (standard library only)."""
import math
C, G0, KB = 299792458.0, 9.80665, 1.380649e-23
SB = 5.670374e-8


def main():
    P = print
    P("# Results from model/bench_test.py\n")
    f, d = 2.45e9, 0.090
    lam = C/f
    te11, tm01 = 1.8412*C/math.pi/d, 2.4048*C/math.pi/d
    lg = lam/math.sqrt(1-(te11/f)**2)
    P("## Test engine\n")
    P(f"- 2.45 GHz, free wavelength {lam*1e3:.1f} mm")
    P(f"- 90 mm bore: lowest wave starts at {te11/1e9:.2f} GHz, the next at {tm01/1e9:.2f} GHz, so only one wave shape travels")
    P(f"- wavelength in the tube {lg*1e3:.0f} mm, ring spacing (one quarter) {lg/4*1e3:.1f} mm\n")

    P("## Stage 1: 10 W on a lab scale\n")
    pw = 10.0
    P("| push, N per kW | force, mN | scale reads, g |\n|---|---|---|")
    for g in (3, 1, .1, .05, .01):
        n = g*pw/1e3
        P(f"| {g:g} | {n*1e3:.2f} | {n/G0*1e3:.3f} |")
    thr = 0.05/1e3*G0
    P(f"\n- pass mark 0.05 g = {thr*1e3:.2f} mN = {thr/pw*1e3:.3f} N per kW")
    dc = pw/.30
    P(f"- battery power at 30 % amplifier efficiency: {dc:.0f} W; a 20 s run warms a 2 kg engine by {dc*20/2/850:.2f} K\n")

    P("## Stage 2: 1 kW in vacuum\n")
    L, m, wd, wl = .5, 30.0, 1.6e-3, 1.0
    k = math.pi*79e9*wd**4/32/wl
    I = 2*m*L*L
    st = 2*m*G0/(math.pi*wd**2/4)
    P(f"- arm {L} m each side, {m:.0f} kg each end, steel wire {wd*1e3:.1f} mm x {wl:.0f} m")
    P(f"- wire stiffness {k:.3f} N·m/rad, swing period {2*math.pi*math.sqrt(I/k):.0f} s, wire stress {st/1e6:.0f} MPa")
    P(f"- 1 micronewton turns the arm {1e-6*L/k*1e6:.1f} microradians, moving its end {1e-6*L/k*L*1e6:.1f} micrometres")
    w0 = math.sqrt(k/I)
    P(f"- thermal noise over a 60 s run: {math.sqrt(4*KB*295*I*w0/10/60)/L*1e6:.6f} micronewtons")
    dc = 1000/.55
    P(f"- battery power {dc:.0f} W, {dc*60/3600:.0f} Wh per 60 s run, {dc/48:.0f} A at 48 V, warms 30 kg by {dc*60/30/800:.1f} K")
    amp = dc/48
    P(f"- light alone, waves let out of an open end: {1000/C*1e6:.2f} micronewtons\n")
    P("False thrusts, in micronewtons:\n\n| source | uncontrolled | controlled | how |\n|---|---|---|---|")
    B = 5e-5
    rows = [
        ("Earth's magnetic field on the wiring", amp*.01*B/L, amp*1e-4*B/L/50, "twisted pairs, magnetic shield"),
        ("Leftover gas pushed by warm walls", 1e-2*.1*10/4/295, 1e-4*.1*5/4/295, "pump to 0.0001 Pa"),
        ("Gas leaking from the can", 1e-9*470, 1e-7*.028/8.314/295*470, "leak check with helium"),
        ("Uneven heat glow", 4*.9*SB*295**3*10*.1*2/3/C, 4*.9*SB*295**3*5*.1*2/3/C, "even black coating"),
        ("Parts shifting as they warm", m*G0*1e-4*1e-5/L, m*G0*1e-5*5e-6/L, "level to 10 microradians, low-expansion mounts"),
    ]
    s = 0
    for n, a, b, h in rows:
        P(f"| {n} | {a*1e6:.3f} | {b*1e6:.3f} | {h} |")
        s += b*1e6
    P(f"| Sum if all push the same way | | {s:.2f} | |\n")
    noise, n = .3, 40
    e = noise/math.sqrt(2*n)
    P(f"- design noise {noise} micronewtons per run; {n} forward and {n} reversed runs give {e:.3f}")
    lim = s+5*e
    P(f"- smallest push the test can claim: {lim:.2f} micronewtons at 1 kW = {lim*1e-6:.1e} N per kW")
    P(f"- that is {1000/C*1e6/lim:.0f} times smaller than light alone")


if __name__ == "__main__":
    main()
