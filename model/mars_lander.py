#!/usr/bin/env python3
"""Mars lander, ascent craft, cargo ships and the full launch count. Run: python3 model/mars_lander.py"""
import math
import datetime as dt
import mars_trip as mt
G0 = 9.80665
MU, RM = 4.282837e13, 3396.2e3


def ascent(cabin=5e3, dv=5600.0, isp=450.0, made_oxygen=False):
    """One-stage hydrogen/oxygen craft from the ground to the waiting ship. 20 % growth on dry parts."""
    x = math.exp(dv*1.03/isp/G0)
    fixed, frac = 1.2*(cabin+2.2e3), 1.2*.10
    p = fixed*(x-1)/(1-frac*(x-1))
    dry = fixed+frac*p
    landed = dry+p-(p*6/7 if made_oxygen else 0)
    return dry, p, landed


def land(mass, width=12.0, twr=3.0):
    """Entry from the one-day orbit, lifting shell, then engines. Returns landing burn m/s, peak g, engine start."""
    area = math.pi*width**2/4
    ra = mt.RA
    a = (RM+300e3+ra)/2

    def fall(hstart):
        r = RM+125e3
        v, g, h, t = math.sqrt(MU*(2/r-1/a)), math.radians(-12.5), 125e3, 0.0
        used = peak = 0.0
        m = mass
        on = False
        d = .05
        while h > 0 and t < 3000:
            rho = .0158*math.exp(-h/11.1e3) if h < 90e3 else 0
            drag = .5*rho*v*v*1.45*area/m
            lift = .24*drag
            grav = MU/(RM+h)**2
            on = on or (h < hstart and t > 60)
            th = twr*3.71*mass/m if on else 0
            if on:
                drag *= .3                      # engines blowing forward spoil most of the drag
                lift = 0
                used += th*d
                m -= th*m/360/G0*d
            peak = max(peak, drag/G0)
            v += (-drag-th-grav*math.sin(g))*d
            g += (lift+(v*v/(RM+h)-grav)*math.cos(g))/max(v, 1)*d
            h += v*math.sin(g)*d
            t += d
            if h > 200e3:
                return None
            if on and v < 5:
                return h, used, peak
        return -1, used, peak
    lo, hi = 200.0, 25e3
    for _ in range(30):
        mid = (lo+hi)/2
        r = fall(mid)
        if r is None:
            return None
        lo, hi = (mid, hi) if r[0] < 0 else (lo, mid)
    r = fall(hi)
    return r[1], r[2], hi


def lander(cargo):
    """Whole lander for a given landed cargo."""
    m = cargo*1.8
    for _ in range(40):
        dv, g, h = land(m)
        prop = m*.85*(1-math.exp(-(dv*1.15+60)/360/G0))
        shell, stage = .15*m, 1.2*(.06*m+.12*prop+2e3)
        m = cargo+prop+shell+stage
    return m, prop, shell, stage, dv, g, h


def main():
    P = print
    P("# Results from model/mars_lander.py\n")
    P("## Ascent craft: six people from the ground to the waiting ship, 5.6 km/s\n")
    P("| oxygen | dry t | propellant t | landed t |\n|---|---|---|---|")
    keep = {}
    for n, f in (("brought from Earth", False), ("made from Mars air", True)):
        d, p, l = ascent(made_oxygen=f)
        l += 9e3 if f else 0                   # oxygen plant and 40 kW of power
        keep[f] = (l, p)
        P(f"| {n} | {d/1e3:.1f} | {p/1e3:.1f} | {l/1e3:.0f}{' with 9 t of plant and power' if f else ''} |")
    ox = keep[True][1]*6/7
    P(f"\n- making {ox/1e3:.0f} t of oxygen in 450 days is {ox/450/24:.1f} kg an hour\n")
    P("## Landers, 12 m shell\n")
    P("| lander | landed cargo t | whole lander t | landing burn m/s | engines start km | peak g |\n|---|---|---|---|---|---|")
    base = 1.2*(16+4+3+4+2)*1e3                # home, power, rovers, suits and tools, spares
    jobs = [("ascent craft, oxygen from Earth", keep[False][0]), ("surface base for 540 days", base)]
    whole = []
    for n, c in jobs:
        m, pr, sh, st, dv, g, h = lander(c)
        whole.append(m)
        P(f"| {n} | {c/1e3:.0f} | {m/1e3:.0f} | {dv:.0f} | {h/1e3:.1f} | {g:.1f} |")
    s0 = (dt.date(2034, 6, 1)-mt.J2000).days
    P("\n## Every launch, with cargo sent in the window before the crew\n")
    P("| crew leaves | cargo ships t in Earth orbit | cargo launches | crew launches, no magnet | total | total with magnet |\n|---|---|---|---|---|---|")
    trips = [mt.best_trip(s0+780*k, 210) for k in range(-1, 5)]
    drive1 = 1.2*(3.5+3+4)*1e3
    crew = (1.2*(36+18+14+4+7)+17.3+9+1.2*26.5)*1e3
    for before, now in zip(trips, trips[1:]):
        orbit, n = [], 0
        for m in whole:
            t, r = mt.stack(m+drive1, before["dv"][:2])
            orbit.append(t)
            hyd = sum(x[0] for x in r)
            n += math.ceil((m+drive1)/175e3)+math.ceil(hyd/145e3)
        c = []
        for mag in (0, 46.2e3):
            _, r = mt.stack(crew+mag, now["dv"])
            c.append(sum(math.ceil(x[0]/145e3) for x in r)+math.ceil((crew+mag)/175e3))
        P(f"| {mt.date(now['leave'])} | {orbit[0]/1e3:.0f} and {orbit[1]/1e3:.0f} | {n} | {c[0]} | {n+c[0]} | {n+c[1]} |")


if __name__ == "__main__":
    main()
