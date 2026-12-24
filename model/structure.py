#!/usr/bin/env python3
"""First strength check of the BSS-H booster tanks. Run: python3 model/structure.py

Thin-shell hand formulas, aluminium-lithium 2195 figures from general knowledge, safety factor 1.4,
welds at 80 % strength. Not a substitute for a real stress analysis.
"""
import math
G0, R, RHO = 9.80665, 7.0, 2700.0
SF, WELD = 1.4, .8
ULLAGE = .25e6                              # gas pressure in both tanks, Pa


def main():
    P = print
    P("# Results from model/structure.py\n")
    ox, h2 = 3300e3*6/7, 3300e3/7
    area = math.pi*R*R
    lo, lh = ox/1141*1.04/area, h2/70.8*1.04/area
    ship = 1000e3+186e3+160e3
    acc = 1.35*G0
    P(f"- booster tanks: oxygen {lo:.0f} m, hydrogen {lh:.0f} m, both 14 m across, {ULLAGE/1e5:.1f} bar of gas pressure\n")

    def wall(p, strength):
        return p*R/(strength*WELD/SF)
    th = wall(ULLAGE+70.8*3.5*G0*lh*.5, 690e6)
    to = wall(ULLAGE+1141*acc*lo, 610e6)
    to_avg = wall(ULLAGE+1141*acc*lo/2, 610e6)
    side = 2*math.pi*R
    dome = 2*math.pi*R*R*.8
    skin_h, skin_o = (side*lh*th+2*dome*th*.6)*RHO, (side*lo*to_avg+2*dome*to*.6)*RHO
    P(f"- wall against bursting: hydrogen {th*1e3:.1f} mm, oxygen {to*1e3:.1f} mm at the bottom")
    relief = ULLAGE*R/2
    P("\n| layout | squeeze on hydrogen wall MN/m | held up by gas pressure | extra stiffening t | tanks in total t |\n|---|---|---|---|---|")
    for name, above in (("oxygen on top (as drawn)", ox+ship), ("oxygen at the bottom", ship)):
        line = above*acc/side*SF
        short = max(0, line-relief)
        extra_t = max(0, short/75e6-th)          # stiffened wall allowed 75 MPa in squeeze
        stiff = extra_t*side*lh*RHO
        tot = (skin_h+skin_o+stiff)*1.2          # joints, baffles, supports, pipes
        P(f"| {name} | {line/1e6:.2f} | {relief/1e6:.2f} | {stiff/1e3:.0f} | {tot/1e3:.0f} |")
    import ship_mass
    P(f"\n- the mass estimate allows {ship_mass.booster()[0][1]/1e3:.0f} t for these tanks, before its 20 % growth allowance")
    q, n = 120e3, 164.0
    bend = .3*q*n*(lo+lh+20)/8/(math.pi*R*R)*SF
    P(f"- falling tilted at 120 kPa bends the body: {bend/1e6:.2f} MN/m against {relief/1e6:.2f} from gas pressure, so the tanks must stay pressurised on the way down")


if __name__ == "__main__":
    main()
