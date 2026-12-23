#!/usr/bin/env python3
"""Flies each rocket to a 200 km orbit and finds the most it can carry.

Run:  python3 model/ascent.py     (needs numpy and scipy; takes about a minute)
Flat-plane flight over a round, turning Earth from 28.5 degrees latitude, due east. Vertical
rise, a small tilt, then a gravity turn on stage 1 and straight-line-tangent steering on stage 2.
No wind, no engine-out, no heating limit. Two flown rockets are run first as a check.
"""
import math
from scipy.optimize import brentq, fsolve, minimize_scalar

G0, MU, RE = 9.80665, 3.986004418e14, 6378137.0
SPIN = 7.2921159e-5*math.cos(math.radians(28.5))
HT = 200e3
VC = math.sqrt(MU/(RE+HT))

# prop, dry, sea-level and vacuum thrust, vacuum Isp; held = propellant kept for landing.
ROCKETS = {
    "Falcon 9 expendable": dict(s1=(411e3, 25.6e3, 7.607e6, 8.227e6, 311, 0), s2=(107.5e3, 4.0e3, .981e6, 348, 0),
                                fairing=1.9e3, dia=5.2, real=22.8),
    "Delta IV Medium": dict(s1=(199.6e3, 26.8e3, 3.137e6, 3.56e6, 412, 0), s2=(20.4e3, 2.85e3, .110e6, 462, 0),
                            fairing=2.8e3, dia=5.1, real=9.4),
}


def held(dry, isp, dv):
    return dry*(math.exp(dv/isp/G0)-1)


def bss_h(ship_dry=169e3, booster_dry=431e3, reuse=True):
    r1 = held(booster_dry, 431, 1200) if reuse else 0
    r2 = held(ship_dry, 360, 600) if reuse else 0
    return dict(s1=(3500e3, booster_dry, 66.3e6, 66.3e6*438/410, 438, r1), s2=(800e3, ship_dry, 10e6, 458, r2),
                fairing=0, dia=14.0, real=None)


def air(h):
    if h > 120e3:
        return 0.0, 0.0
    if h < 11e3:
        t = 288.15-.0065*h
        p = 101325*(t/288.15)**5.2559
    elif h < 25e3:
        t, p = 216.65, 22632*math.exp(-(h-11e3)/6341.6)
    else:
        t, p = 216.65+min((h-25e3)*.0028, 54), 2488*math.exp(-(h-25e3)/6900)
    return p, p/287.05/t


def cd(m):
    return .3 if m < .8 else .3+.25*(m-.8)/.4 if m < 1.2 else max(.2, .55-.08*(m-1.2))


def step(s, dt, f):
    k1 = f(s)
    k2 = f([a+dt/2*b for a, b in zip(s, k1)])
    k3 = f([a+dt/2*b for a, b in zip(s, k2)])
    k4 = f([a+dt*b for a, b in zip(s, k3)])
    return [a+dt/6*(b+2*c+2*d+e) for a, b, c, d, e in zip(s, k1, k2, k3, k4)]


def stage1(r, payload, kick, info=None):
    prop, dry, tsl, tvac, isp, keep = r["s1"]
    p2, d2, *_ = r["s2"]
    m0 = prop+dry+p2+d2+payload+r["fairing"]
    end = m0-(prop-keep)
    area = math.pi*r["dia"]**2/4
    s, t, dt = [RE, 0.0, RE*SPIN, m0], 0.0, .5
    q_max = 0

    def f(s):
        rad, vr, vt, m = s
        p, rho = air(rad-RE)
        ux, uy = vt-rad*SPIN, vr
        v = math.hypot(ux, uy)
        d = .5*rho*v*v*cd(v/300)*area
        full = tvac-(tvac-tsl)*p/101325
        thr = 1.0
        q = .5*rho*v*v
        if q > 28e3:
            thr = max(.6, 1-(q-28e3)/20e3)
        if full*thr > 3.5*G0*m:
            thr = 3.5*G0*m/full
        if v < 60:
            cx, cy = 0.0, 1.0
        elif v < 90:
            cx, cy = math.sin(kick), math.cos(kick)
        else:
            cx, cy = ux/v, uy/v
        a = full*thr/m
        dx, dy = (d*ux/v/m, d*uy/v/m) if v > 1 else (0, 0)
        return [vr, vt*vt/rad-MU/rad**2+a*cy-dy, -vr*vt/rad+a*cx-dx, -tvac*thr/isp/G0]

    while s[3] > end:
        mdot = -f(s)[3]
        h = min(dt, (s[3]-end)/mdot+1e-9)
        s = step(s, h, f)
        t += h
        if info is not None:
            _, rho = air(s[0]-RE)
            q_max = max(q_max, .5*rho*((s[2]-s[0]*SPIN)**2+s[1]**2))
        if s[0] < RE:
            return None
    if info is not None:
        info.update(t1=t, h1=s[0]-RE, v1=math.hypot(s[2]-s[0]*SPIN, s[1]), q=q_max, liftoff=m0, tw=tsl/m0/G0)
    return s[:3], t


def stage2(r, payload, start, a, b, t_burn):
    """Burn for t_burn. Returns the final state."""
    p2, d2, th, isp, _ = r["s2"]
    m0, md = p2+d2+payload, th/isp/G0
    n = 160
    dt = t_burn/n
    s = list(start)
    t = 0.0
    for _ in range(n):
        def f(s, t=t):
            rad, vr, vt = s
            m = m0-md*(t+dt/2)
            c = math.atan(a-b*(t+dt/2))
            q = th/m
            return [vr, vt*vt/rad-MU/rad**2+q*math.sin(c), -vr*vt/rad+q*math.cos(c)]
        s = step(s, dt, f)
        t += dt
    return s


def spare(r, payload, kick, guess, info=None):
    """Propellant left over in orbit (kg). Negative means it falls short."""
    s1 = stage1(r, payload, kick, info)
    if s1 is None:
        return None, guess
    p2, d2, th, isp, keep = r["s2"]
    md = th/isp/G0

    def miss(x):
        tb = x[2]*100
        if not 0 < tb*md < p2+d2*.7+payload*.7:
            return [1e3, 1e3, 1e3]
        rad, vr, vt = stage2(r, payload, s1[0], x[0], x[1]/1000, tb)
        return [(rad-RE-HT)/1e4, vr/100, (vt-VC)/100]
    for g in (guess, [.5, 1.5, guess[2]], [.9, 2.5, guess[2]], [.2, .8, guess[2]]):
        x, _, ok, _ = fsolve(miss, g, full_output=True, xtol=1e-7)
        if ok == 1 and max(map(abs, miss(x))) < 1e-3:
            if info is not None:
                info["t2"] = x[2]*100
            left = p2+d2+payload-md*x[2]*100
            pad = left*(1-math.exp(-r.get("pad", 0)/isp/G0))
            return p2-keep-md*x[2]*100-pad, list(x)
    return None, guess


def best_kick(r, payload, guess):
    keepg = [guess]

    def cost(k):
        v, x = spare(r, payload, k, keepg[0])
        if v is None:
            return 1e7
        keepg[0] = x
        return -v
    ks = [math.radians(d) for d in (1, 2, 3, 4, 6, 8, 11, 15, 20)]
    c = [cost(k) for k in ks]
    i = c.index(min(c))
    lo, hi = ks[max(i-1, 0)], ks[min(i+1, len(ks)-1)]
    o = minimize_scalar(cost, bounds=(lo, hi), method="bounded", options=dict(xatol=2e-4))
    return -o.fun, o.x, keepg[0]


def max_payload(r, lo, hi):
    p2, _, th, isp, _ = r["s2"]
    st = dict(g=[.5, 1.5, p2/(th/isp/G0)/100])

    def f(pl):
        v, k, g = best_kick(r, pl, st["g"])
        if v > -9e6:
            st.update(g=g, k=k)
        return v
    pl = brentq(f, lo, hi, xtol=50 if hi < 5e4 else 300)
    info = {}
    spare(r, pl, st["k"], st["g"], info)
    return pl, info


def show(name, r, lo, hi):
    pl, i = max_payload(r, lo, hi)
    line = (f"| {name} | {pl/1e3:.1f} | {r['real'] or '-'} | {i['liftoff']/1e3:.0f} | {i['tw']:.2f} | "
            f"{i['q']/1e3:.0f} | {i['t1']:.0f} s, {i['h1']/1e3:.0f} km, {i['v1']/1e3:.2f} km/s | {(i['t1']+i['t2'])/60:.1f} min |")
    print(line, flush=True)
    return pl


def fit_pad(name, lo, hi):
    """Speed (m/s) the simulation gives away too cheaply, judged by a rocket's published payload."""
    r = ROCKETS[name]

    def f(pad):
        return max_payload(dict(r, pad=pad), lo, hi)[0]/1e3-r["real"]
    return brentq(f, 0, 900, xtol=5)


def main():
    print("# Results from model/ascent.py\n")
    print("Most payload to a 200 km circular orbit.\n")
    head = ("| rocket | simulated t | published t | liftoff t | thrust/weight | peak air pressure kPa | staging | orbit |\n"
            "|---|---|---|---|---|---|---|---|")
    print("## Check against flown rockets, no correction\n\n"+head, flush=True)
    show("Falcon 9 expendable", ROCKETS["Falcon 9 expendable"], 12e3, 32e3)
    show("Delta IV Medium", ROCKETS["Delta IV Medium"], 4e3, 14e3)
    a, b = fit_pad("Falcon 9 expendable", 12e3, 32e3), fit_pad("Delta IV Medium", 4e3, 14e3)
    pad = max(a, b)
    print(f"\nThe simulation is too kind by {a:.0f} m/s for Falcon 9 and {b:.0f} m/s for Delta IV Medium. "
          f"BSS-H is charged {pad:.0f} m/s, the larger.\n")
    print("## BSS-H with that correction\n\n"+head, flush=True)
    show("BSS-H, both stages reused", dict(bss_h(), pad=pad), 40e3, 260e3)
    show("BSS-H, expended", dict(bss_h(reuse=False), pad=pad), 80e3, 330e3)
    print("\n## With the mass estimates from model/ship_mass.py\n")
    print("| case | ship dry t | booster dry t | payload t, both reused |\n|---|---|---|---|", flush=True)
    for name, d, q in (("everything light", 143e3, 348e3), ("best estimate", 169e3, 431e3),
                       ("ship heavy", 209e3, 431e3), ("everything heavy", 209e3, 554e3)):
        pl = max_payload(dict(bss_h(ship_dry=d, booster_dry=q), pad=pad), 5e3, 330e3)[0]
        print(f"| {name} | {d/1e3:.0f} | {q/1e3:.0f} | {pl/1e3:.0f} |", flush=True)


if __name__ == "__main__":
    main()
