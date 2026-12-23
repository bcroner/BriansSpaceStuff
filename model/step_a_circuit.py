#!/usr/bin/env python3
"""Step A as it would be bought: 3 drivers, 12 plates, a stock aluminium tube.

Run:  python3 model/step_a_circuit.py     (needs numpy and scipy)
"""
import numpy as np
import open_test as o

AMPS = 15.0                                    # rms in every plate
TUBE = dict(r=.01702, wall=.889e-3, rho=4.0e-8)  # 1.375 in x 0.035 in wall, 6061-T6
VBAT = 25.6


def matrices(n=160, length=.40):
    r, wall, rho = TUBE["r"], TUBE["wall"], TUBE["rho"]
    wire = .0009
    own = lambda a: o.MU0*a*(np.log(8*a/wire)-1.75)
    m = np.array([[sum(own(p) if i == j and p == q else o.mutual(p, q, abs(o.ZP[i]-o.ZP[j]))
                       for p in o.RADII for q in o.RADII) for j in range(o.N)] for i in range(o.N)])
    dz = length/n
    z = (np.arange(n)-(n-1)/2)*dz
    d = abs(z[:, None]-z[None, :])
    lt = np.where(d > 0, o.mutual(r, r, np.where(d > 0, d, 1)), o.MU0*r*(np.log(8*r/(.2235*(dz+wall)))-2))
    rt = rho*2*np.pi*r/(wall*dz)*np.eye(n)
    mt = np.array([[sum(o.mutual(p, r, zz-zp) for p in o.RADII) for zp in o.ZP] for zz in z])
    copper = 1.72e-8*5.03/(12*.1288e-6)*1.03*1.45   # 12 strands of 26 AWG, 45 % extra for 20 kHz crowding
    return 1j*o.W*m+copper*np.eye(o.N)+o.W**2*mt.T@np.linalg.solve(rt+1j*o.W*lt, mt), copper


def main():
    P = print
    P("# Results from model/step_a_circuit.py\n")
    z, copper = matrices()
    s = (AMPS/25)**2
    P(f"{AMPS:.0f} A in every plate, 1.375 inch 6061 tube with 0.035 inch wall.\n")
    P("| wave | scale change, g | heat in tube, W | power into plates, W |\n|---|---|---|---|")
    for mode in ("up", "down", "standing"):
        f, q = o.tube_force(mode, **TUBE)
        i = o.currents(mode)/np.sqrt(2)*AMPS/25
        P(f"| {mode} | {f*s/o.G0*1e3:+.2f} | {q*s:.0f} | {np.real(np.sum(z@i*i.conj())):.0f} |")
    i = o.currents("up")/np.sqrt(2)*AMPS/25
    v = z@i
    P(f"\n- copper loss {copper*AMPS**2:.0f} W a plate, {copper*AMPS**2*10/(.081*385):.0f} C warmer after 10 s")
    P(f"- voltage across a plate: up to {abs(v).max():.0f} V rms\n")
    P("| driver | plates | tuning capacitance per plate, microfarads | drive needed, V rms |\n|---|---|---|---|")
    for k in range(3):
        pl = [k, k+3, k+6, k+9]
        zz = sum(v[p]/i[p] for p in pl)
        P(f"| {'ABC'[k]} | {', '.join(str(p+1)+('r' if n % 2 else '') for n, p in enumerate(pl))} | {4e6/o.W/zz.imag:.2f} | {AMPS*zz.real:+.1f} |")
    P(f"\n- r means wired in reverse. A minus sign means that driver takes power back from its plates.")
    P(f"- a full bridge on {VBAT} V gives at most {.9*VBAT:.0f} V rms")
    tot = np.real(np.sum(v*i.conj()))
    P(f"- battery current about {tot/.88/VBAT:.0f} A at 88 % driver efficiency")


if __name__ == "__main__":
    main()
