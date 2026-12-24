#!/usr/bin/env python3
"""Open bench test: what the 12-plate travelling wave does to things known to conduct.

Run:  python3 model/open_test.py     (needs numpy and scipy)
The plates are treated as rings of current. The aluminium tube is solved as 160 coupled rings,
so its own currents push back on the field. The liquids and gas are too weak to do that.
"""
import numpy as np
from scipy.special import ellipk, ellipe

MU0, G0 = 4e-7*np.pi, 9.80665
F0 = 20e3
W = 2*np.pi*F0
N, GAP, TURNS, AMP = 12, 1/30, 20, 25*np.sqrt(2)          # peak amps
RADII = np.linspace(.021, .059, TURNS)                    # one ring per turn
ZP = (np.arange(N)-(N-1)/2)*GAP


def mutual(a, b, d):
    """Mutual inductance of two coaxial rings, radii a and b, distance d."""
    k2 = 4*a*b/((a+b)**2+d*d)
    k = np.sqrt(k2)
    return MU0*np.sqrt(a*b)*((2/k-k)*ellipk(k2)-2/k*ellipe(k2))


def currents(mode):
    n = np.arange(N)
    if mode == "up":
        return AMP*np.exp(-1j*np.pi/3*n)
    if mode == "down":
        return AMP*np.exp(1j*np.pi/3*n)
    return AMP*np.cos(np.pi/3*n+np.pi/6)*np.sqrt(2)+0j     # standing, same heat


def flux(r, z, cur):
    """Flux through a ring of radius r at height z, from all plates."""
    tot = 0
    for zp, c in zip(ZP, cur):
        for a in RADII:
            tot = tot+c*mutual(a, r, z-zp)
    return tot


def tube_force(mode, r=.0175, wall=1e-3, length=.40, n=160, rho=2.8e-8):
    """Upward force (N) on a conducting tube, and heat in it (W)."""
    z = (np.arange(n)-(n-1)/2)*length/n
    dz = length/n
    cur = currents(mode)
    lself = MU0*r*(np.log(8*r/(.2235*(dz+wall)))-2)
    d = np.abs(z[:, None]-z[None, :])
    m = np.where(d > 0, mutual(r, r, np.where(d > 0, d, 1)), lself)
    res = rho*2*np.pi*r/(wall*dz)
    phi = flux(r, z, cur)
    i = np.linalg.solve(res*np.eye(n)+1j*W*m, -1j*W*phi)
    h = 1e-5
    grad = (flux(r, z+h, cur)-flux(r, z-h, cur))/(2*h)
    return .5*np.real(np.sum(i*np.conj(grad))), .5*res*np.sum(abs(i)**2)


def fluid_force(mode, sigma, r0=.017, length=.40, nr=12, nz=161):
    """Upward force (N) on a weak conductor filling a tube, at rest."""
    cur = currents(mode)
    z = np.linspace(-length/2, length/2, nz)
    dz, dr = z[1]-z[0], r0/nr
    h, f, heat = 1e-5, 0.0, 0.0
    for r in (np.arange(nr)+.5)*dr:
        phi = flux(r, z, cur)
        grad = (flux(r, z+h, cur)-flux(r, z-h, cur))/(2*h)
        i = -1j*W*phi*sigma*dr*dz/(2*np.pi*r)
        f += .5*np.real(np.sum(i*np.conj(grad)))
        heat += .5*np.sum(abs(i)**2)*2*np.pi*r/(sigma*dr*dz)
    return f, heat


def main():
    P = print
    P("# Results from model/open_test.py\n")
    b = (flux(1e-3, 0.0, currents("up")))/(np.pi*1e-6)
    P(f"- field on the centre line, all plates running: {abs(b)*1e3:.1f} mT peak, wave speed {6*GAP*F0/1e3:.0f} km/s\n")
    P("## Step A: aluminium tube, 35 mm across, 1 mm wall, 0.4 m long\n")
    P("| wave | push on tube, mN | change on engine's scale, g | heat in tube, W |\n|---|---|---|---|")
    fa = {}
    heat = {}
    for mode in ("up", "down", "standing"):
        f, q = tube_force(mode)
        fa[mode], heat[mode] = f, q
        P(f"| {mode} | {f*1e3:+.2f} | {f/G0*1e3:+.2f} | {q:.1f} |")
    P(f"\n- push times wave speed: {abs(fa['up'])*6*GAP*F0:.0f} W, less than the {heat['up']:.0f} W the tube takes in, as it must be")
    P(f"- the standing wave also heats the tube, by {heat['standing']:.0f} W, so it is no guide to the power a push needs\n")
    P("## Step B: strong salt water (25 S/m) in a flat loop of 34 mm bore\n")
    vol = np.pi*.017**2*.40
    loop, mu, rho = 1.3, 1.9e-3, 1200.0
    P("| wave | push on water, micronewtons | steady flow, mm/s | drift in 60 s, mm |\n|---|---|---|---|")
    for mode in ("up", "down", "standing"):
        f, q = fluid_force(mode, 25.0)
        v = f/(np.pi*.017**2*loop)*.017**2/(8*mu)
        tau = rho*.017**2/(5.78*mu)
        P(f"| {mode} | {f*1e6:+.1f} | {v*1e3:+.2f} | {v*1e3*(60-tau*(1-np.exp(-60/tau))):+.0f} |")
    P(f"\n- time to get going: {tau:.0f} s; heat put into the water {q:.2f} W")
    P(f"- plates warm by {316*60/(12*.15*385):.0f} C in a 60 s run with no cooling\n")
    P("## Step C: glowing argon at 100 Pa in the same 34 mm bore\n")
    kb, T, e, me = 1.38e-23, 400, 1.602e-19, 9.109e-31
    nu = 100/kb/T*1e-19*1e6
    P("| free electrons per m3 | conductivity S/m | push, micronewtons |\n|---|---|---|")
    for ne in (1e16, 1e17, 1e18):
        s = ne*e*e/me/nu
        f, _ = fluid_force("up", s)
        P(f"| {ne:.0e} | {s:.2f} | {f*1e6:.2f} |")


if __name__ == "__main__":
    main()
