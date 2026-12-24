#!/usr/bin/env python3
"""Propellant sloshing in the BSS-H booster. Run: python3 model/sloshing.py

Textbook formulas for round tanks: first sideways wave, and Miles' rule for ring baffles.
"""
import math
R, G0, K = 7.0, 9.80665, 1.841


def wave(depth, g):
    """Frequency (Hz) and the share of the liquid that swings."""
    t = math.tanh(K*depth/R)
    return math.sqrt(K*g/R*t)/2/math.pi, 2*R/(K*depth*(K*K-1))*t


def damping(width, below, swing=.35):
    """Share of critical damping from one ring of this width, this far under the surface."""
    c = width/R*(2-width/R)
    return 2.83*math.exp(-4.6*below/R)*c**1.5*math.sqrt(swing/R)


def main():
    P = print
    P("# Results from model/sloshing.py\n")
    P("| moment | g | tank | liquid depth m | swings at Hz | swinging mass t |\n|---|---|---|---|---|---|")
    for name, g, left in (("liftoff", 1.33, 1.0), ("peak air pressure", 1.7, .58), ("just before staging", 3.0, .12)):
        for tank, full, mass in (("oxygen", 17.0, 2829e3), ("hydrogen", 45.0, 471e3)):
            d = full*left
            f, s = wave(d, g*G0)
            P(f"| {name} | {g} | {tank} | {d:.0f} | {f:.2f} | {min(s, 1)*mass*left/1e3:.0f} |")
    ei = 78e9*math.pi*R**3*.008
    bend = 3.56/121**2*math.sqrt(ei/(3711e3/121))
    P(f"\n- the whole rocket bends at about {bend:.1f} Hz, so the steering must work between the two or below both")
    P("\n## Ring baffles 0.4 m wide\n\n| spacing m | least damping, % of critical |\n|---|---|")
    for sp in (1.0, 1.5, 2.0, 3.0):
        # worst place for the surface is just above a ring's far neighbour
        worst = sum(damping(.4, sp*(k+1)) for k in range(6))
        P(f"| {sp} | {100*worst:.1f} |")
    ring = 2*math.pi*(R-.2)*.4*.004*2700*2.2
    n_o, n_h = math.ceil(17/1.5), math.ceil(45/2)
    P(f"\n- 1.5 m spacing in oxygen and 2 m in hydrogen: {n_o+n_h} rings at {ring:.0f} kg, {(n_o+n_h)*ring/1e3:.0f} t")
    P("- the tank check adds 20 % for joints, baffles, supports and pipes, which is 18 t")


if __name__ == "__main__":
    main()
