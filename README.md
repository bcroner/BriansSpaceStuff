# BriansSpaceStuff

Free, open-source concept designs for rockets, a nuclear deep-space ship and satellites. License: AGPLv3.

![Concept lineup](drawings/lineup.png)

| Design | What it is | Compared with SpaceX |
|---|---|---|
| [BSS-H](designs/launcher.md) | Reusable hydrogen/oxygen launcher | 184 t to low orbit from a 5,094 t rocket (84 t if every part comes out heavy), against a 100 t goal from about 5,300 t for Starship V3. On paper only, and at a higher cost per kilogram: about $142 against $101 |
| [Moon base](designs/moon-base.md) | A base for four people near the south pole | Four BSS-H launches of 29 t each, no refuelling |
| [BSS-N](designs/deep-space-ship.md) | Reactor-powered crew ship | At 6 km/s, about 31 % of departure mass is left after propulsion, against 15 % for a methane ship. A full Mars mission with landers takes 8 to 11 launches |
| [BSS-G](designs/satellites.md) | Geostationary satellite | One covers a third of Earth. Starlink has no such satellite, but its delay is far shorter |
| [BSS-V and BSS-VA](designs/dark-matter-vectoring-engine.md) | Dark Matter Vectoring Engine spacecraft and aircraft | **Assumes the engine works, which is untested.** Mars at average distance in 177 days with no propellant |
| [BSS-L, BSS-P, BSS-M](designs/satellites.md) | Low, polar and medium orbit satellites | Open, refuelable designs. No throughput lead over Starlink is claimed |

All comparisons are kept on the [benchmarks page](BENCHMARKS.md).

Starship has flown, and both its stages have been caught. These designs have not flown. An advantage here is a calculation, not a result.

## How the original ideas map to the designs

| Idea | Status in this repository |
|---|---|
| Hydrogen and oxygen rockets | Used as asked, on both stages |
| Dark matter vectoring engine | BSS-V and BSS-VA are designed around it, assuming it works. No test has shown that yet, and the [open test](designs/open-bench-test.md) and [sealed test](designs/engine-bench-test.md) are how to find out. Until then, BSS-N uses proven physics and carries a test bay |
| Uranium-238 fission reactor | U-238 cannot sustain a chain reaction alone. The fuel is about 80 % U-238 with just under 20 % U-235 to keep it going |
| Magnetic fields against debris | Debris is not charged, so a 10 T field takes under 0.1 % of a fragment's energy. Layered shields stop debris. The magnet is used against radiation |

## Check the numbers

    python3 model/sizing.py      # writes the contents of RESULTS.md, needs no packages
    python3 model/bss_v.py       # writes the contents of RESULTS_BSS-V.md
    python3 model/bench_test.py  # writes the contents of RESULTS_bench-test.md
    python3 model/open_test.py   # writes the contents of RESULTS_open-test.md, needs numpy and scipy
    python3 tests/test_step_a.py # checks the bench-test controller code, needs no hardware
    python3 model/launcher.py    # flies the launcher up and lands the booster, needs numpy and scipy, takes minutes
    python3 tests/test_docs.py   # checks that these pages quote the latest results
    python3 drawings/lineup.py   # redraws the lineup, needs matplotlib

## Before anyone builds from this

These are first-order concepts. They have no trajectory, structural, thermal, reactor or safety analysis, and qualified engineers must do that work. Detailed rocket and spacecraft designs can fall under US export rules (ITAR and EAR), even when published free. Get advice from an export-control lawyer before adding manufacturing-level detail.

## Sources for the SpaceX figures

- Starship V3 payload goal: [SatNews, May 2026](https://satnews.com/2026/05/14/spacex-debuts-starship-v3-redefining-heavy-lift-launch-capability/)
- Starship V3 height, liftoff mass (unattributed there) and Raptor 3: [New Space Economy](https://newspaceeconomy.ca/2026/04/16/detailed-review-of-starship-v3/)
- Starlink V3 capacity: [Converge Digest](https://convergedigest.com/starlink-v3-boosts-per-satellite-downlink-capacity-to-1-tbps/), mass: [SatNews, July 2026](https://satnews.com/2026/07/13/spacex-advances-direct-to-device-constellation-matrix-with-starlink-v3-hardware/), 10 Tbit/s generation: [SatNews, October 2026](https://satnews.com/2026/10/04/spacex-unveils-250-kw-starlink-gen3-ai-satellites-featuring-10-tbps-throughput-and-onboard-edge-compute/)

Masses for Falcon 9, Delta IV and the RS-25 are commonly published values entered from general knowledge. Check them before relying on them.
