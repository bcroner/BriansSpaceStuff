#!/usr/bin/env python3
"""How much pressure can a hydrogen engine reach? Power balance only. Run: python3 model/engine_cycle.py

Full-flow layout: nearly all the hydrogen drives one turbine and nearly all the oxygen the other,
then both burn in the main chamber. Checks pump power against turbine power. No engine design detail.
"""


def balance(pc, t_fuel=850.0, t_ox=700.0, eff=.75):
    """Pump outlet pressures (Pa) that close the loop, or None if they run away."""
    flow = 1.79e6/(410*9.80665)
    ox, h2 = flow*6/7, flow/7
    inj = pc*1.12
    pf = po = inj*1.6
    o_to_f = h2*.95*.85*t_fuel/850              # oxygen burned to heat the hydrogen side
    gas_f, gas_o = h2*.97+o_to_f, ox-o_to_f+h2*.03
    for _ in range(300):
        need_f = h2*pf/(74*eff)
        need_o = ox*po/(1141*(eff+.03))
        a = need_f/(gas_f*8300*t_fuel*eff)
        b = need_o/(gas_o*1080*t_ox*eff)
        if a > .6 or b > .6:
            return None
        rf, ro = (1-a)**(-1/.27), (1-b)**(-1/.23)
        nf, no = inj*rf/.86, inj*ro/.88
        if nf > 150e6 or no > 150e6:
            return None
        if abs(nf-pf)+abs(no-po) < 1e3:
            return nf, no, need_f, need_o
        pf, po = (pf+nf)/2, (po+no)/2
    return None


def main():
    P = print
    P("# Results from model/engine_cycle.py\n")
    P("| chamber MPa | hydrogen pump MPa | oxygen pump MPa | hydrogen pump MW | oxygen pump MW |\n|---|---|---|---|---|")
    for pc in (18, 20.6, 22, 24, 25.5, 27):
        r = balance(pc*1e6)
        P(f"| {pc:g} | "+(" | ".join(f"{x/1e6:.0f}" for x in r) if r else "does not close | | |")+" |")
    P("\nHow hot the turbines must run for the chosen 22 MPa:\n\n| hydrogen side K | oxygen side K | pump outlets MPa |\n|---|---|---|")
    for tf, to in ((600, 500), (700, 600), (850, 700), (950, 750)):
        r = balance(22e6, tf, to)
        P(f"| {tf} | {to} | "+(f"{r[0]/1e6:.0f} and {r[1]/1e6:.0f}" if r else "does not close")+" |")
    lo, hi = 20e6, 80e6
    while hi-lo > 1e5:
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if balance(mid) else (lo, mid)
    P(f"\n- at 850 K and 700 K the loop stops closing near {lo/1e6:.0f} MPa")


if __name__ == "__main__":
    main()
