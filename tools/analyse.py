#!/usr/bin/env python3
"""Joins the engine log, the scale log and the hidden order, and applies the fixed rules.

    python3 tools/analyse.py log.csv scale.csv key.txt seal.txt

Run it once, after every run is finished. It checks that the hidden order was not changed.
"""
import csv
import math
import os
import statistics as st
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "firmware"))
import plan  # noqa: E402

FULL = 1.37                # predicted grams at full power, from RESULTS_step-a-circuit.md
LOW, HIGH = 1.0/FULL, 1.8/FULL
QUIET, DRIFT = 0.2, 0.2    # grams


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def shift(scale, start, seconds):
    """Mean of the last 5 s of the run minus the 10 s before it, and the drift in those 10 s."""
    before = [(t, g) for t, g in scale if start-10 <= t < start]
    during = [g for t, g in scale if start+seconds-5 <= t < start+seconds]
    if len(before) < 6 or len(during) < 3:
        return None, None
    a = [g for t, g in before if t < start-5]
    b = [g for t, g in before if t >= start-5]
    if not a or not b:
        return None, None
    return st.mean(during)-st.mean(g for _, g in before), st.mean(b)-st.mean(a)


def analyse(log, scale, order, blank=False):
    groups = {"up": [], "down": [], "standing": []}
    dropped, fractions = [], set()
    for row in log:
        k = int(row["run"])
        s, d = shift(scale, float(row["start_s"]), float(row["seconds"]))
        why = None
        if row["result"] != "ok":
            why = "engine: "+row["result"]
        elif s is None:
            why = "scale data missing"
        elif abs(d) > DRIFT:
            why = "drift before run"
        if why:
            dropped.append((k, why))
            continue
        fractions.add(float(row["fraction"]))
        groups[order[k-1]].append(s)
    if len(fractions) > 1:
        raise SystemExit("Runs at different power levels cannot be mixed.")
    res = {"dropped": dropped, "groups": {}, "pass": False}
    if any(len(v) < 5 for v in groups.values()):
        res["verdict"] = "Not enough good runs. No result."
        return res
    for m, v in groups.items():
        res["groups"][m] = (st.mean(v), st.stdev(v)/math.sqrt(len(v)), len(v))
    base, ebase, _ = res["groups"]["standing"]
    scale_to = fractions.pop()**2        # push goes as current squared
    if blank:
        ok = all(abs(res["groups"][m][0]) <= QUIET for m in groups)
        res["pass"], res["verdict"] = ok, "Blank is quiet." if ok else "Blank moved. Find the false push first."
        return res
    ok = abs(base) <= QUIET
    for m, sign in (("up", 1), ("down", -1)):
        d = (res["groups"][m][0]-base)*sign
        e = math.hypot(res["groups"][m][1], ebase)
        res[m] = (d*sign, e)
        ok = ok and LOW*FULL*scale_to <= d <= HIGH*FULL*scale_to and d >= 5*e
    res["pass"] = ok
    res["verdict"] = "PASS" if ok else "FAIL"
    return res


def main():
    blank = "--blank" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--blank"]
    if len(args) != 4:
        raise SystemExit(__doc__+"\nAdd --blank for the plastic tube.")
    log, scale = read(args[0]), [(float(r["t_s"]), float(r["grams"])) for r in read(args[1])]
    with open(args[2]) as f:
        salt, *order = f.read().split()
    with open(args[3]) as f:
        if plan.seal(order, salt) != f.read().strip():
            raise SystemExit("The hidden order does not match its seal. Do not trust these results.")
    r = analyse(log, scale, order, blank)
    for m, (a, e, n) in r["groups"].items():
        print("%-9s %+.3f g  +/- %.3f  (%d runs)" % (m, a, e, n))
    for k, why in r["dropped"]:
        print("run", k, "left out:", why)
    print(r["verdict"])


if __name__ == "__main__":
    main()
