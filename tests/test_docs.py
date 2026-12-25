#!/usr/bin/env python3
"""Checks that the written pages quote the latest results. Run: python3 tests/test_docs.py"""
import os
import re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def read(p):
    with open(os.path.join(ROOT, p)) as f:
        return f.read()


def row(text, start):
    line = next(x for x in text.splitlines() if x.startswith("| "+start))
    return [c.strip() for c in line.strip("|").split("|")]


def main():
    r = read("RESULTS_launcher.md")
    cases = {k: row(r, k) for k in ("everything light", "best estimate", "ship heavy", "everything heavy")}
    best, light, heavy = (cases[k][3] for k in ("best estimate", "everything light", "everything heavy"))
    lift = re.search(r"liftoff (\d+) t", r)[1]
    lift = lift[0]+","+lift[1:]
    page, bench, readme = read("designs/launcher.md"), read("BENCHMARKS.md"), read("README.md")
    want = [(page, f"**{cases['best estimate'][1]} t** | **{cases['best estimate'][2]} t** | **{best} t**"),
            (page, f"Liftoff mass is {lift} t"), (bench, f"BSS-H: {best} t ({heavy} to {light} t)"),
            (readme, f"{best} t to low orbit from a {lift} t rocket ({heavy} t if"),
            (read("designs/dark-matter-vectoring-engine.md"), f"estimated {best} t")]
    for k in ("everything light", "ship heavy", "everything heavy"):
        c = cases[k]
        want.append((page, f"| {c[1]} t | {c[2]} t | {c[3]} t |"))
    cost = read("RESULTS_cost.md")
    mine, spacex = (re.search(r"\$(\d+)$", row(cost, "50 ")[i])[1] for i in (1, 3))
    want += [(bench, f"BSS-H: ${mine} a kg"), (readme, f"${mine} against ${spacex}"), (page, f"| 50 | ${mine} a kg |")]
    out = read("RESULTS_engine-out.md")
    for a, b in (("0 booster, 0 ship", "None"), ("1 booster, 0 ship", "1 booster engine"), ("0 booster, 1 ship", "1 ship engine"), ("1 booster, 1 ship", "1 of each")):
        want.append((page, f"| {b} | {row(out, a)[2]} t |"))
    sats = re.search(r"racks: (\d+) satellites", read("RESULTS_broadband.md"))[1]
    want += [(bench, f"{sats} Tbit/s ("), (read("designs/satellites.md"), f"| Per BSS-H launch | {sats}.")]
    warn, bend = read("RESULTS_warning-time.md"), read("RESULTS_bending.md")
    want += [(page, f"about **{re.search(r'about (\d+) launches in a row', warn)[1]} launches in a row"),
             (page, f"{re.search(r'gas in the hydrogen tank, ([0-9.]+) bar in all', bend)[1]} bar of gas instead of 2.5"),
             (page, f"That is {re.search(r'- total ([0-9.]+) t', read('RESULTS_baffles.md'))[1]} t, down from 14")]
    bad = [w for t, w in want if w not in t]
    for w in bad:
        print("MISSING:", w)
    if bad:
        raise SystemExit(1)
    print("ok ", len(want), "quoted figures match the results")


if __name__ == "__main__":
    main()
