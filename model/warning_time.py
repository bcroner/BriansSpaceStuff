#!/usr/bin/env python3
"""How often would a BSS-H crew get enough warning? Run: python3 model/warning_time.py

Two facts from NASA reviews of real accidents:
- about 18 % of explosions came less than 0.5 s after the first failure, and the longest of 30 or so
  took nearly a minute (NTRS 20150002597)
- of 52 US launch failures from 1980 to 2015, 24 were destroyed on the way up (NASA/TM-2017-219497)
A bell curve on the logarithm of time is drawn through the first two numbers. That curve is our guess.
"""
import math
from statistics import NormalDist
Z = NormalDist()
NEED = [("on the pad", 2.2, 2.0), ("peak air pressure", 2.0, 1.8), ("just before staging", 1.3, 1.1)]


def curve(longest, share=.18, rank=29.5/30):
    a, b = Z.inv_cdf(share), Z.inv_cdf(rank)
    s = (math.log(longest)-math.log(.5))/(b-a)
    return NormalDist(math.log(.5)-a*s, s)


def main():
    P = print
    P("# Results from model/warning_time.py\n")
    lag = .2
    mid, short, long_ = curve(55), curve(20), curve(120)
    P(f"Half of explosions give less than {math.exp(mid.mean):.1f} s on the fitted curve. Sensors and motors are given {lag} s to react.\n")
    P("| moment | warning needed s | explosions that give too little | range |\n|---|---|---|---|")
    for n, a, _ in NEED:
        c = [d.cdf(math.log(a+lag)) for d in (mid, short, long_)]
        P(f"| {n} | {a} | {100*c[0]:.0f} % | {100*min(c):.0f} to {100*max(c):.0f} % |")
    P("\nThe range comes from taking the longest warning as 20 or 120 s instead of 55.\n\n## Stronger motors\n\n| moment | 12 g | 15 g |\n|---|---|---|")
    for n, a, b in NEED:
        P(f"| {n} | {100*mid.cdf(math.log(a+lag)):.0f} % | {100*mid.cdf(math.log(b+lag)):.0f} % |")
    late = mid.cdf(math.log(NEED[1][1]+lag))
    boom = 24/52
    P(f"\n## What it means for a crew\n\n- {100*boom:.0f} % of failures ended in destruction on the way up, and about {100*late:.0f} % of those would come too fast")
    P("- so roughly one failure in "+f"{1/(boom*late):.0f} would kill the crew, if the escape system itself never fails\n")
    P("| BSS-H fails | crew lost |\n|---|---|")
    for f in (20, 50, 100, 200):
        P(f"| 1 launch in {f} | 1 in {f/(boom*late):.0f} |")
    goal = 500
    worst = goal*boom*late
    P(f"\n- to lose a crew in no more than 1 climb in {goal}, our own target, BSS-H may fail no more than 1 launch in {worst:.0f}")
    P(f"- showing that with 95 % confidence takes about {math.log(.05)/math.log(1-1/worst):.0f} launches in a row without a failure")


if __name__ == "__main__":
    main()
