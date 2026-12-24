#!/usr/bin/env python3
"""BSS-H coming home: ship re-entry with heating, and booster descent to the sea platform.

Run:  python3 model/descent.py     (standard library only)
Point-mass flight in one plane. Heating uses the Sutton-Graves rule with a cylinder factor and a
margin for rough flow. Concept level: no control, no wind, no detailed shape.
"""
import math
from ascent import G0, MU, RE, SPIN, air, held

SB = 5.670374e-8


def fly(state, mass, cda, lift_ratio, stop, thrust=None, dt=.25, watch=None):
    """state = [altitude, speed, climb angle]. thrust(state, mass) -> (newtons, isp), pushing backwards."""
    h, v, g = state
    t = burned = 0.0
    while not stop(h, v, t):
        def f(y):
            h, v, g = y
            _, rho = air(h)
            d = .5*rho*v*v*cda/mass
            r = RE+h
            th = thrust(y, mass)[0]/mass if thrust else 0
            grav = MU/r**2
            return [v*math.sin(g), -d-th-grav*math.sin(g),
                    (lift_ratio(y)*d+(v*v/r-grav)*math.cos(g))/max(v, 1)]
        y = [h, v, g]
        k1 = f(y)
        k2 = f([a+dt/2*b for a, b in zip(y, k1)])
        h, v, g = [a+dt*b for a, b in zip(y, k2)]
        if thrust:
            th, isp = thrust(y, mass)
            mass -= th/isp/G0*dt
            burned += th/isp/G0*dt
        t += dt
        if watch:
            watch(h, v, g, mass, t, dt)
        if t > 5000 or h > 400e3:
            return None
    return dict(h=h, v=v, g=g, t=t, mass=mass, burned=burned)


def ship(mass, bank_lift):
    """Belly-first glide from a 200 km orbit after a small braking burn."""
    length, dia = 49.0, 14.0
    cda = 1.15*length*dia*.93
    s = dict(q=0, load=0, g=0, tmax=0)

    def watch(h, v, g, m, t, dt):
        _, rho = air(h)
        q = 1.7415e-4*math.sqrt(rho/(dia/2))*v**3*.75*1.5      # cylinder, then 50 % margin for rough flow
        s["q"] = max(s["q"], q)
        s["load"] += q*dt
        s["g"] = max(s["g"], .5*rho*v*v*cda/m/G0*math.hypot(1, bank_lift))
    v0 = math.sqrt(MU/(RE+120e3))*1.004-RE*SPIN
    out = fly([120e3, v0, math.radians(-1.0)], mass, cda, lambda y: bank_lift, lambda h, v, t: h < 12e3, watch=watch)
    s["t"] = (s["q"]/.85/SB)**.25-273
    s["out"] = out
    s["vfall"] = math.sqrt(2*mass*G0/(1.225*1.1*length*dia))
    return s


def tile(load, peak_c):
    """Thickness of light silica tile (m) so its back stays under 175 C, one-dimensional slab."""
    k, rho, cp, back = .09, 150.0, 1100.0, 12.0*900           # back: 4.5 mm of aluminium-class skin
    lo, hi = .01, .25
    dur, face = 900.0, peak_c*.85
    for _ in range(30):
        L = (lo+hi)/2
        n = 24
        dx = L/n
        T = [20.0]*(n+1)
        dt = .3*dx*dx*rho*cp/k
        t = 0
        top = 0
        while t < 4*dur:
            T[0] = face if t < dur else max(20, T[1])
            new = T[:]
            for i in range(1, n):
                new[i] = T[i]+k/rho/cp*dt/dx**2*(T[i-1]-2*T[i]+T[i+1])
            new[n] = T[n]+dt*k*(T[n-1]-T[n])/dx/(back+rho*cp*dx/2)
            T = new
            top = max(top, T[n])
            t += dt
        lo, hi = (L, hi) if top > 175 else (lo, L)
    return hi


def booster(dry, prop, entry_dv, h0=96e3, v0=3180.0, climb=18.0, engines=9, land=5, glide=0.0):
    """Coast, slow down before thick air, fall, then land. Returns propellant used and peak loads."""
    # Tilting 15 degrees shows more of the long body to the air and gives lift.
    cda = 1.2*math.pi*49*(1.2 if glide else 1)
    s = dict(q=0, a=0, heat=0)

    def watch(h, v, g, m, t, dt):
        _, rho = air(h)
        s["q"] = max(s["q"], .5*rho*v*v)
        s["a"] = max(s["a"], .5*rho*v*v*cda/m/G0)
        s["heat"] = max(s["heat"], 1.7415e-4*math.sqrt(rho/7)*v**3)
    m = dry+prop
    a = fly([h0, v0, math.radians(climb)], m, cda, lambda y: glide, lambda h, v, t: h < 65e3 and t > 20, watch=watch)
    top = a["t"]
    target = max(a["v"]-entry_dv, 300)
    used = 0.0
    st = [a["h"], a["v"], a["g"]]
    if entry_dv > 0:
        b = fly(st, m, cda, lambda y: glide, lambda h, v, t: v <= target or h < 5e3,
                thrust=lambda y, mm: (engines*1.91e6, 430), watch=watch)
        used += b["burned"]
        m, st, top = b["mass"], [b["h"], b["v"], b["g"]], top+b["t"]
    # landing burn starts at the height that gives zero speed at the deck
    lo, hi = 100.0, 9000.0
    for _ in range(24):
        hs = (lo+hi)/2
        c = fly(st, m, cda, lambda y: glide, lambda h, v, t: h < hs, watch=watch, dt=.1)
        th = land*1.79e6*.9
        d = fly([c["h"], c["v"], c["g"]], m, cda, lambda y: 0, lambda h, v, t: h <= 0 or v < 3,
                thrust=lambda y, mm: (th, 385), dt=.05)
        if d["h"] <= 0:
            lo = hs
        else:
            hi = hs
    s.update(used=used+d["burned"], fall=c["v"], hs=hs, t=top+c["t"]+d["t"], v=d["v"], entry_v=a["v"])
    return s


def main():
    P = print
    P("# Results from model/descent.py\n")
    sd = 187e3
    P("## Ship re-entry\n")
    keep = held(sd, 360, 400)
    m = sd+.8*keep
    P(f"- mass at entry {m/1e3:.0f} t, belly 49 m by 14 m\n")
    P("| lift/drag used | hottest spot C | heat load MJ/m2 | peak g | flight time min |\n|---|---|---|---|---|")
    for l in (0.0, .15, .30):
        s = ship(m, l)
        P(f"| {l:.2f} | {s['t']:.0f} | {s['load']/1e6:.0f} | {s['g']:.1f} | {s['out']['t']/60:.0f} |")
    P(f"\n- falls belly-first at about {s['vfall']:.0f} m/s near sea level")
    th = tile(s["load"], s["t"])
    P(f"- tile thickness for the hottest line: {th*1e3:.0f} mm at 150 kg/m3 = {th*150+1.5:.1f} kg/m2 with coating and glue; 12 was assumed")
    a3 = min(5*1.79e6*.9/m, 25)
    dv = s["vfall"]*1.0
    dt = dv/(a3-G0)
    need = 90+a3*dt+40
    P(f"- landing: {a3/G0:.1f} g on five throttled engines; braking burn, flip and orbit exit need about {need:.0f} m/s of the 400 held\n")
    P("- the booster descent is worked out with the ascent, in RESULTS_launcher.md")


if __name__ == "__main__":
    main()
