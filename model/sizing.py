#!/usr/bin/env python3
"""BriansSpaceStuff: first-order sizing for every design in this repository.

Run:  python3 model/sizing.py     (standard library only)
Every number quoted in designs/*.md comes from this file. SI units.
Conceptual sizing only: no trajectory, structural, thermal or neutronic analysis.
"""
import math

G0 = 9.80665
MU = 3.986004418e14      # Earth, m^3/s^2
RE = 6378.137e3
C = 299792458.0
MU0 = 4e-7 * math.pi


# ---------------------------------------------------------------- 1. engine
def nozzle(pc, eps, tc, mw, gam, eta, pa):
    """Ideal frozen nozzle times efficiency. Returns Isp (s), thrust per exit area (Pa)."""
    r = 8314.46 / mw
    lo, hi = 1.0001, 20.0
    for _ in range(200):
        m = (lo + hi) / 2
        ar = (1/m) * ((2/(gam+1)) * (1 + (gam-1)/2*m*m)) ** ((gam+1)/(2*(gam-1)))
        lo, hi = (m, hi) if ar < eps else (lo, m)
    pe = pc * (1 + (gam-1)/2*m*m) ** (-gam/(gam-1))
    cstar = math.sqrt(r*tc/gam) * ((gam+1)/2) ** ((gam+1)/(2*(gam-1)))
    te = tc / (1 + (gam-1)/2*m*m)
    ve = m * math.sqrt(gam*r*te)
    mdot_at = pc / cstar                       # per unit throat area
    f_at = eta*(mdot_at*ve + pe*eps) - pa*eps  # per unit throat area
    return f_at/mdot_at/G0, f_at/eps, pe


GAS = dict(tc=3600.0, mw=13.6, gam=1.20)       # LOX/LH2, mixture ratio 6
# Efficiency fitted so the model gives the RS-25's 452 s in vacuum (20.6 MPa, area ratio 69)
ETA = 1.0
ETA = 452.0 / nozzle(20.6e6, 69, eta=1.0, pa=0, **GAS)[0]


# ---------------------------------------------------------------- 2. launcher
def payload_two_stage(s1, s2, dv, res1=0.0, res2=0.0):
    """Payload to orbit (kg). sN = (propellant, dry, isp). resN = delta-v held back for recovery."""
    def held(dry, isp, d):
        return dry * (math.exp(d/(isp*G0)) - 1)
    p1, d1, i1 = s1
    p2, d2, i2 = s2
    r1 = held(d1, s1[2], res1)
    r2 = held(d2, 360.0, res2)          # ship lands on sea-level engines
    def total(pl):
        m0 = p1+d1+p2+d2+pl
        a = i1*G0*math.log(m0/(m0-(p1-r1)))
        m1 = p2+d2+pl
        return a + i2*G0*math.log(m1/(m1-(p2-r2)))
    lo, hi = 0.0, 1e6
    if total(0.0) < dv:
        return 0.0
    for _ in range(100):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if total(mid) > dv else (lo, mid)
    return lo


RHO_LOX, RHO_LH2, MR = 1141.0, 70.8, 6.0
RHO_BULK = (1+MR) / (MR/RHO_LOX + 1/RHO_LH2)

# Dry fractions: Delta IV core is 0.134 and SLS core about 0.09, both expendable. These add recovery hardware.
BOOST = dict(prop=3500e3, frac=0.120, engines=37, pc=27e6, eps=32)
SHIP = dict(prop=800e3, frac=0.200, isp=458.0)
DIA = 14.0
DV_LEO = 9300.0        # dense-fuel rockets: includes gravity, drag, steering losses (matches Falcon 9)
D4 = ((199.6e3, 26.8e3, 400), (20.4e3, 2.85e3, 462), 9400.0)   # Delta IV Medium, published payload
RES_BOOST, RES_SHIP = 1200.0, 600.0   # booster lands downrange at sea; flying back to the pad needs about 2200


# ---------------------------------------------------------------- 3. deep space
def stage_payload_fraction(dv, isp, tank, fixed, m0=1.0):
    """Payload / departure mass. tank = tankage per kg propellant, fixed = engine etc. per kg m0."""
    prop = m0 * (1 - math.exp(-dv/(isp*G0)))
    return (m0 - prop*(1+tank) - fixed*m0) / m0


def main():
    P = print
    P("# Results from model/sizing.py\n")
    P("## 1. Booster engine (LOX/LH2)\n")
    for name, pc, eps in (("RS-25 check", 20.6e6, 69), ("BSS-H booster engine", BOOST["pc"], BOOST["eps"])):
        v, _, pe = nozzle(pc, eps, eta=ETA, pa=0, **GAS)
        s, fa, _ = nozzle(pc, eps, eta=ETA, pa=101325, **GAS)
        P(f"- {name}: vacuum Isp {v:.0f} s, sea-level Isp {s:.0f} s, exit pressure {pe/1e3:.0f} kPa, "
          f"sea-level thrust per exit area {fa/1e3:.0f} kPa")
    P(f"- fitted nozzle efficiency {ETA:.3f}\n")

    P("## 2. Launcher BSS-H\n")
    P("Method check against flown expendable rockets (public masses, same delta-v target):")
    f9 = payload_two_stage((411e3, 25.6e3, 303), (107.5e3, 4e3, 348), DV_LEO)
    d4 = payload_two_stage(D4[0], D4[1], DV_LEO)
    P(f"- Falcon 9 expendable: model {f9/1e3:.1f} t, published 22.8 t")
    P(f"- Delta IV Medium (LOX/LH2): model {d4/1e3:.1f} t, published about {D4[2]/1e3:.1f} t. Too optimistic for hydrogen,")
    lo, hi = 9000.0, 11000.0
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if payload_two_stage(D4[0], D4[1], mid) > D4[2] else (lo, mid)
    dvh = lo
    P(f"  so BSS-H is sized to the {dvh/1e3:.2f} km/s that makes the model match Delta IV\n")

    v, _, _ = nozzle(BOOST["pc"], BOOST["eps"], eta=ETA, pa=0, **GAS)
    s, fa, _ = nozzle(BOOST["pc"], BOOST["eps"], eta=ETA, pa=101325, **GAS)
    isp1 = s + 0.75*(v-s)                       # ascent average
    s1 = (BOOST["prop"], BOOST["prop"]*BOOST["frac"], isp1)
    s2 = (SHIP["prop"], SHIP["prop"]*SHIP["frac"], SHIP["isp"])
    pl = payload_two_stage(s1, s2, dvh, RES_BOOST, RES_SHIP)
    ple = payload_two_stage(s1, s2, dvh)
    m0 = s1[0]+s1[1]+s2[0]+s2[1]+pl
    thr = 1.35*m0*G0
    area = math.pi*DIA**2/4
    de = math.sqrt(4*thr/BOOST["engines"]/fa/math.pi)
    h1 = BOOST["prop"]/RHO_BULK/area*1.04
    h2 = SHIP["prop"]/RHO_BULK/area*1.04
    P(f"- payload to LEO: {pl/1e3:.0f} t both stages reused, {ple/1e3:.0f} t expended")
    back = payload_two_stage(s1, s2, dvh, 2200.0, RES_SHIP)
    P(f"- payload if the booster flies back to the pad instead of landing at sea: {back/1e3:.0f} t")
    P(f"- liftoff mass {m0/1e3:.0f} t, payload fraction {100*pl/m0:.2f} %")
    P(f"- propellant per kg payload (reused): {(s1[0]+s2[0])/pl:.1f} kg")
    P(f"- booster: {s1[0]/1e3:.0f} t propellant, {s1[1]/1e3:.0f} t dry, ascent-average Isp {isp1:.0f} s")
    P(f"- ship: {s2[0]/1e3:.0f} t propellant, {s2[1]/1e3:.0f} t dry, Isp {SHIP['isp']:.0f} s")
    P(f"- liftoff thrust {thr/1e6:.1f} MN (T/W 1.35): {BOOST['engines']} engines of {thr/BOOST['engines']/1e6:.2f} MN, "
      f"nozzle exit {de:.2f} m, exits fill {100*BOOST['engines']*de**2/DIA**2:.0f} % of a {DIA:.0f} m base")
    P(f"- bulk propellant density {RHO_BULK:.0f} kg/m3; tank lengths {h1:.0f} m and {h2:.0f} m at {DIA:.0f} m diameter\n")
    P("Payload (t, both stages reused) if the dry-mass guess is wrong:\n")
    P("| booster dry / propellant | ship 0.16 | ship 0.20 | ship 0.24 | ship 0.28 |\n|---|---|---|---|---|")
    for b in (0.10, 0.12, 0.14, 0.16):
        P(f"| {b:.3f} | " + " | ".join(
            f"{payload_two_stage((s1[0], s1[0]*b, isp1), (s2[0], s2[0]*q, SHIP['isp']), dvh, RES_BOOST, RES_SHIP)/1e3:.0f}"
            for q in (.16, .20, .24, .28)) + " |")

    P("\n## 3. Deep-space ship BSS-N\n")
    P("Payload as % of departure mass, single burn stage:\n")
    P("| delta-v | methane/oxygen 380 s | hydrogen/oxygen 460 s | nuclear thermal 900 s |\n|---|---|---|---|")
    for dv in (3600, 4500, 6000, 7500, 9000):
        cells = [stage_payload_fraction(dv, 380, .05, .01), stage_payload_fraction(dv, 460, .10, .01),
                 stage_payload_fraction(dv, 900, .20, .04)]
        P(f"| {dv/1e3:.1f} km/s | " + " | ".join(f"{100*x:.0f}" if x > 0 else "none" for x in cells) + " |")
    f, isp, eff = 110e3*3, 900, 1.0
    mdot = f/(isp*G0)
    pw = mdot*0.5*(isp*G0)**2
    P(f"\n- three 110 kN engines: hydrogen flow {mdot:.1f} kg/s, jet power {pw/1e6:.0f} MW")
    m = 400e3
    dv = 4500
    prop = m*(1-math.exp(-dv/(isp*G0)))
    burn = prop/mdot
    P(f"- 400 t ship, 4.5 km/s: {prop/1e3:.0f} t hydrogen, {burn/60:.0f} min burn, "
      f"payload {stage_payload_fraction(dv, 900, .2, .04)*400:.0f} t")
    P(f"- heavy metal fissioned in that burn: {pw*burn/8.2e13*1e3:.0f} g\n")

    P("### Dark matter: the most thrust nature allows\n")
    rho = 0.4e9*1.602e-19/C**2*1e6
    vd = 2.3e5
    P(f"- local density 0.4 GeV/cm3 = {rho:.1e} kg/m3, speed past us 230 km/s")
    P(f"- force if every particle were caught: {rho*vd*vd:.1e} N per m2, or {rho*vd*vd*1e6*1e6:.0f} micronewtons per square km")
    P(f"- mass crossing 1 km2 in a year: {rho*vd*1e6*3.156e7*1e3:.1f} g\n")

    P("## 4. Protection\n")
    sig, a, gr, vp = 3.8e7, 4.45e-3, 10.0, 1e4
    fdrag = 2*math.pi/15*sig*a**5*gr**2*vp
    ke = .5*1e-3*vp**2
    P(f"- 1 g aluminium fragment at 10 km/s carries {ke/1e3:.0f} kJ")
    P(f"- energy a 10 T, 1 m field edge takes from it (upper bound): {fdrag:.0f} J = {100*fdrag/ke:.2f} %")
    for t, n in ((100, "solar-storm proton, 100 MeV"), (1000, "cosmic-ray proton, 1 GeV")):
        p = math.sqrt(t*t+2*t*938.272)
        P(f"- magnetic rigidity, {n}: {p/299.792:.1f} T·m")
    def stuffed(tw, S, v, rw=2.85, rp=2.8, sg=52):
        return .6*(tw*rw)**(1/3)*rp**(-1/3)*v**(-1/3)*S**(2/3)*(sg/40)**(1/6)
    P(f"- stuffed Whipple check (ISS-like, 4.8 mm wall, 11 cm gap, 7 km/s): stops {stuffed(.48, 11, 7)*10:.0f} mm aluminium")
    P(f"- BSS crew shield (5 mm wall, 20 cm gap): stops {stuffed(.5, 20, 7)*10:.0f} mm at 7 km/s, "
      f"{stuffed(.5, 20, 14)*10:.0f} mm at 14 km/s, head-on\n")

    P("## 5. Satellites\n")
    P("| orbit | altitude km | period | min round trip ms | one satellite sees (10° elevation) |\n|---|---|---|---|---|")
    for n, h in (("low", 550e3), ("polar imaging", 600e3), ("medium", 8062e3), ("geostationary", 35786e3)):
        r = RE+h
        T = 2*math.pi*math.sqrt(r**3/MU)
        e = math.radians(10)
        lam = math.acos(RE/r*math.cos(e))-e
        P(f"| {n} | {h/1e3:.0f} | {T/3600:.2f} h | {4*h/C*1e3:.0f} | {100*(1-math.cos(lam))/2:.1f} % of Earth |")
    def ep(m0, dv, isp):
        return m0*(1-math.exp(-dv/(isp*G0)))
    # geostationary: GTO start, electric raise, 20 years station keeping
    m, isp, pwr = 6000.0, 1900, 27e3
    up = ep(m, 1800, isp)
    keep = ep(m-up, 20*52+11, isp)
    F = 2*.60*pwr/(isp*G0)
    days = up*isp*G0/F/86400
    P(f"\n- BSS-G: {up:.0f} kg propellant to climb from transfer orbit in about {days:.0f} days of thrust "
      f"({F:.1f} N at 27 kW); {keep:.0f} kg for 20 years on station")
    chem = m*(1-math.exp(-1800/(320*G0)))
    P(f"- the same climb with chemical thrusters: {chem:.0f} kg")
    # downlink budget GEO, Ka 20 GHz, one beam
    def cn(eirp, d, freq, gt, bw):
        return eirp - 20*math.log10(4*math.pi*d*freq/C) + gt + 228.6 - 10*math.log10(bw)
    D, fr = 5.0, 20e9
    g = 10*math.log10(.6*(math.pi*D*fr/C)**2)
    beam = 70*C/fr/D
    c_n = cn(g+10*math.log10(20)-3, 38000e3, fr, 17, 500e6)-3
    gap = 10**(-.3)                           # 3 dB implementation gap to Shannon
    se = math.log2(1+gap*10**(c_n/10))
    nb = 300
    P(f"- BSS-G link: 5 m antenna gain {g:.0f} dBi, beam {beam:.2f}° (about {math.radians(beam)*35786:.0f} km), 20 W per 500 MHz carrier, "
      f"C/N {c_n:.1f} dB after 3 dB rain and 3 dB losses, {se:.1f} bit/s/Hz")
    P(f"- {nb} beams x 500 MHz = {nb*.5*se:.0f} Gbit/s, {nb*20/1e3:.0f} kW radio output, "
      f"about {nb*20/.35/1e3:.0f} kW direct current at 35 % amplifier efficiency")
    m = 1500.0
    P(f"- BSS-P: 1 m telescope at 600 km resolves {1.22*.5e-6*600e3:.2f} m on the ground at best (green light)")
    P(f"- BSS-L: 10 years at 550 km (15 m/s/yr) plus disposal 160 m/s: {ep(m, 310, 1700):.0f} kg argon")


if __name__ == "__main__":
    main()
