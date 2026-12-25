#!/usr/bin/env python3
"""BSS-H shaking: fuel-line surging, launch noise, and sloshing with steering. Run: python3 model/vibration.py

Needs numpy. Textbook lumped models for a first look, not a control design.
"""
import math
import numpy as np
from booster_frame import straight
from sloshing import R, wave

G0 = 9.80665


def pogo(P):
    P("## Lengthwise shaking and the oxygen pipes\n")
    k = 78e9*2*math.pi*R*.012/45                # hydrogen tank wall as the spring
    P("| propellant left | rocket's lengthwise beat Hz |\n|---|---|")
    beats = []
    for left in (1.0, .6, .3, .1):
        up, down = 2829e3*left+1371e3, 423e3*.55+471e3*left*.7
        f = math.sqrt(k*(up+down)/(up*down))/2/math.pi
        beats.append(f)
        P(f"| {100*left:.0f} % | {f:.1f} |")
    rho, d, wall, length = 1141.0, .70, .004, 48.0
    c = 1/math.sqrt(rho*(1/.95e9+d/(78e9*wall)))
    line = [c*(2*n+1)/4/length for n in range(3)]
    P(f"\n- sound travels at {c:.0f} m/s in the oxygen pipes, so they surge at "+", ".join(f"{x:.1f}" for x in line)+" Hz")
    hit = [x for x in line if min(beats)*.85 < x < max(beats)*1.15]
    P(f"- pipe surges inside the rocket's range: {', '.join(f'{x:.1f} Hz' for x in hit) or 'none'}. "
      + ("This can feed on itself and tear a rocket apart" if hit else "No match"))
    inert = rho*length/(math.pi*d*d/4)
    vol = 1.4*.6e6/((2*math.pi*1.0)**2*inert)
    P(f"- fix: a gas cushion of {vol*1e3:.0f} litres at the foot of each of the four pipes moves the surge down to 1 Hz\n")


def noise(P):
    P("## Noise at liftoff\n")
    power = .5*66.3e6*405*G0*.005
    lw = 10*math.log10(power/1e-12)
    at = lw-20*math.log10(105)-8
    P(f"- sound power about {power/1e6:.0f} MW; {at:.0f} dB at the payload bay with no water, about {at-10:.0f} with a water deluge and the bay's height off to the side")
    P(f"- inside the bay, about {at-10-15:.0f} dB. Satellites are commonly tested to around 140\n")


def coupled(order, damp, beat, tank="oxygen"):
    """Sway, tilt and sloshing together. Returns the least damped motion as a share of critical."""
    m, cg, cp, _, n = straight(order)
    ga = 70e6/m
    left, a = .58, 75.0/470
    f, share = wave(17*left, ga)
    ms = 2829e3*left*share
    ls = (5+45+17*left*.8 if order == "oxygen on top" else 5+17*left*.8)-cg
    if tank == "hydrogen":                      # lighter liquid in the tall lower tank
        f, share = wave(45*left, ga)
        ms, ls = 471e3*left*share, 5+45*left-R*.8-cg
    M, J = m-ms, m*121**2/14
    T, Tc = m*ga, 19*1.9e6
    aero = n*(cp-cg)/a*.6
    w0 = 2*math.pi*beat
    kp, kd = (J*w0**2+aero)/(cg*Tc), 1.4*w0*J/(cg*Tc)
    ws = 2*math.pi*f
    k, c = ms*ws**2, 2*damp*ms*ws
    mass = np.array([[M, 0, 0], [0, J, 0], [ms, ms*ls, ms]])
    # unknowns: sway, tilt, slosh. Rows: body sway, body tilt, sloshing mass
    K = np.array([[0, T-ms*ga+Tc*kp, k], [0, aero-cg*Tc*kp, ls*k+ms*ga], [0, ms*ga, -k]])
    C = np.array([[0, Tc*kd, c], [0, -cg*Tc*kd, ls*c], [0, 0, -c]])
    A = np.block([[np.zeros((3, 3)), np.eye(3)], [np.linalg.solve(mass, K), np.linalg.solve(mass, C)]])
    ev = [e for e in np.linalg.eigvals(A) if abs(e) > 1e-3]
    return min(-e.real/abs(e) for e in ev), f


def main():
    P = print
    P("# Results from model/vibration.py\n")
    pogo(P)
    noise(P)
    P("## Sloshing and steering together, at peak air pressure\n")
    P("Steering is a plain hold-straight rule. Below zero means the swaying grows.\n")
    P("| tank order | steering beat Hz | no baffles | baffles (1.4 % damping) | baffles twice as good |\n|---|---|---|---|---|")
    for o in ("oxygen on top", "oxygen at the bottom"):
        for b in (.08, .12, .20):
            r = [coupled(o, d, b)[0] for d in (.001, .014, .028)]
            P(f"| {o} | {b:.2f} | "+" | ".join(f"{100*x:+.1f} %" for x in r)+" |")
    P(f"\n- the oxygen swings at {coupled('oxygen on top', .014, .1)[1]:.2f} Hz")


if __name__ == "__main__":
    main()
