#!/usr/bin/env python3
"""BSS-N to Mars and back: launch windows, tank modules and launches.

Run:  python3 model/mars_trip.py     (needs numpy; takes about a minute)
Planet positions use standard mean orbits. Transfers are two-body (Lambert), burns are single
impulses with a 5 % allowance. Leaves from a 400 km Earth orbit, uses a one-day oval orbit at Mars.
"""
import datetime as dt
import math
import numpy as np

G0, DAY = 9.80665, 86400.0
SUN, AU = 1.32712440018e20, 1.495978707e11
EARTH = dict(mu=3.986004418e14, r=6378137.0, el=(1.00000261, .01671123, -.00001531, 100.46457166, 102.93768193, 0.0,
             35999.37244981, .32327364))
MARS = dict(mu=4.282837e13, r=3396200.0, el=(1.52371034, .09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891,
            19140.30268499, .44441088))
J2000 = dt.date(2000, 1, 1)


def where(p, day):
    """Position and speed round the Sun, days after 1 Jan 2000."""
    a, e, inc, L, peri, node, n, dperi = p["el"]
    T = (day-.5)/36525
    a *= AU
    inc, node = math.radians(inc), math.radians(node)
    peri = math.radians(peri+dperi*T)
    M = math.radians(L+n*T)-peri
    E = M
    for _ in range(20):
        E -= (E-e*math.sin(E)-M)/(1-e*math.cos(E))
    b = math.sqrt(1-e*e)
    x, y = a*(math.cos(E)-e), a*b*math.sin(E)
    k = math.sqrt(SUN/a)/(1-e*math.cos(E))
    vx, vy = -k*math.sin(E), k*b*math.cos(E)
    w = peri-node
    cw, sw, cn, sn, ci, si = math.cos(w), math.sin(w), math.cos(node), math.sin(node), math.cos(inc), math.sin(inc)
    R = np.array([[cn*cw-sn*sw*ci, -cn*sw-sn*cw*ci], [sn*cw+cn*sw*ci, -sn*sw+cn*cw*ci], [sw*si, cw*si]])
    return R@np.array([x, y]), R@np.array([vx, vy])


def lambert(r1, r2, tof):
    """Speeds at both ends of the short prograde path that takes tof seconds."""
    a, b = np.linalg.norm(r1), np.linalg.norm(r2)
    c = np.dot(r1, r2)/a/b
    th = math.acos(max(-1, min(1, c)))
    if np.cross(r1, r2)[2] < 0:
        th = 2*math.pi-th
    A = math.sin(th)*math.sqrt(a*b/(1-math.cos(th)))
    if abs(A) < 1:
        return None

    def cs(z):
        if z > 1e-6:
            s = math.sqrt(z)
            return (1-math.cos(s))/z, (s-math.sin(s))/s**3
        if z < -1e-6:
            s = math.sqrt(-z)
            return (1-math.cosh(s))/z, (math.sinh(s)-s)/s**3
        return .5, 1/6

    def t(z):
        C, S = cs(z)
        y = a+b+A*(z*S-1)/math.sqrt(C)
        if y < 0:
            return -1, y
        return ((y/C)**1.5*S+A*math.sqrt(y))/math.sqrt(SUN), y
    lo, hi = -30.0, 4*math.pi**2-1e-6
    for _ in range(70):
        z = (lo+hi)/2
        v, y = t(z)
        lo, hi = (z, hi) if v < tof else (lo, z)
    f, g, gd = 1-y/a, A*math.sqrt(y/SUN), 1-y/b
    return (r2-f*r1)/g, (gd*r2-r1)/g


def burn(p, vinf, rp, ra=None):
    """Impulse between a parking orbit and a departure or arrival speed."""
    v = math.sqrt(vinf**2+2*p["mu"]/rp)
    return v-math.sqrt(p["mu"]*(2/rp-2/(rp+(ra or rp))))


def leg(a, b, day, days):
    r1, v1 = where(a, day)
    r2, v2 = where(b, day+days)
    s = lambert(r1, r2, days*DAY)
    if s is None:
        return None
    return np.linalg.norm(s[0]-v1), np.linalg.norm(s[1]-v2)


RE, RM = EARTH["r"]+400e3, MARS["r"]+300e3
PERIOD = 88775.0
RA = 2*(MARS["mu"]*(PERIOD/2/math.pi)**2)**(1/3)-RM


def best_trip(start, max_leg):
    """Cheapest out and back for one window: leave Earth, Mars in, Mars out. Crew lands by capsule."""
    out = []
    for d in range(start, start+780, 6):
        for n in range(120, max_leg+1, 10):
            s = leg(EARTH, MARS, d, n)
            if s:
                out.append((burn(EARTH, s[0], RE)+burn(MARS, s[1], RM, RA), d, n, s))
    o = min(out, key=lambda x: x[0])
    back = []
    arrive = o[1]+o[2]
    for d in range(arrive+30, arrive+800, 6):
        for n in range(120, max_leg+1, 10):
            s = leg(MARS, EARTH, d, n)
            if s and s[1] < 7000:             # capsule entry limit, about 13 km/s at Earth
                back.append((burn(MARS, s[0], RM, RA), d, n, s))
    b = min(back, key=lambda x: x[0])
    return dict(leave=o[1], out=o[2], arrive=arrive, home=b[1], back=b[2], dv=(burn(EARTH, o[3][0], RE),
                burn(MARS, o[3][1], RM, RA), b[0]), entry=math.sqrt(b[3][1]**2+2*EARTH["mu"]/(EARTH["r"]+120e3)))


def tank(prop):
    """Launch-ready tank module holding prop kg of hydrogen, with coolers and 20 % growth."""
    return 1.2*(prop*1.05/70.8*9.5+4e3)


def stack(core, dvs, isp=900.0):
    """Work backwards. Each burn has its own tank, dropped when empty. Returns (hydrogen, tank) per burn."""
    m, res = core, []
    for dv in reversed(dvs):
        prop = 0.0
        for _ in range(60):
            after = m+tank(prop)
            prop = after*(math.exp(dv*1.05/isp/G0)-1)*1.03
        res.append((prop, tank(prop)))
        m += prop+tank(prop)
    return m, res[::-1]


def date(day):
    return (J2000+dt.timedelta(days=day)).strftime("%b %Y")


def main():
    P = print
    P("# Results from model/mars_trip.py\n")
    P("## Launch windows, legs of 210 days or less\n")
    P("| leave Earth | days out | days at Mars | days home | leave Earth km/s | stop at Mars | leave Mars | capsule entry km/s |")
    P("|---|---|---|---|---|---|---|---|")
    trips = []
    s0 = (dt.date(2034, 6, 1)-J2000).days
    for k in range(5):
        t = best_trip(s0+780*k, 210)
        trips.append(t)
        P(f"| {date(t['leave'])} | {t['out']} | {t['home']-t['arrive']} | {t['back']} | {t['dv'][0]/1e3:.2f} | "
          f"{t['dv'][1]/1e3:.2f} | {t['dv'][2]/1e3:.2f} | {t['entry']/1e3:.1f} |")
    worst = max(trips, key=lambda t: stack(180e3, t["dv"])[0])
    easy = min(trips, key=lambda t: stack(180e3, t["dv"])[0])
    crew = 1.2*(36+18+14+4+7)+17.3+9.0          # cabin, water, life support, power, docking; food; capsule
    drive = 1.2*(10.5+9+7)
    P("\n## Crew ship\n\nEach burn empties its own tank, which is then dropped.\n")
    P("| case | hydrogen t: leave Earth, stop, leave Mars | mass in Earth orbit t | hydrogen modules | launches |\n|---|---|---|---|---|")
    for name, mag, t in (("easiest window, no magnet", 0, easy), ("hardest window, no magnet", 0, worst),
                         ("easiest window, 38 t magnet", 38.5*1.2, easy), ("hardest window, 38 t magnet", 38.5*1.2, worst)):
        core = (crew+drive+mag)*1e3
        m, r = stack(core, t["dv"])
        mods = [math.ceil(x[0]/145e3) for x in r]
        n = sum(mods)+math.ceil(core/175e3)
        P(f"| {name} | {', '.join(f'{x[0]/1e3:.0f}' for x in r)} | {m/1e3:.0f} | {sum(mods)} | {n} |")
    P(f"\n- crew ship without hydrogen: {crew+drive:.0f} t, or {crew+drive+46:.0f} t with the magnet")
    P(f"- one hydrogen module: 145 t of hydrogen, {tank(145e3)/1e3:.0f} t of tank, {145e3*1.05/70.8:.0f} m3, 12.5 m wide and "
      f"{145e3*1.05/70.8/(math.pi*6.25**2)+4:.0f} m long. It fits BSS-H's 24 m bay and 184 t limit")
    m, r = stack((crew+drive+46)*1e3, worst["dv"])
    P(f"- engine burn time, whole trip: {sum(x[0] for x in r)/(330e3/900/G0)/60:.0f} min")
    P("\n## The same trip with methane and oxygen (380 s, tanks 5 % of propellant, engines 1 %)\n")
    for name, t in (("easiest", easy), ("hardest", worst)):
        m = crew*1e3
        for dv in reversed(t["dv"]):
            x = math.exp(dv*1.05/380/G0)
            m = m*x/(1-.06*(x-1))
        P(f"- {name} window, no magnet: {m/1e3:.0f} t in Earth orbit, against {stack((crew+drive)*1e3, t['dv'])[0]/1e3:.0f} t for BSS-N")


if __name__ == "__main__":
    main()
