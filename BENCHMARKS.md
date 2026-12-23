# Benchmarks

Each row is updated when a design milestone changes it. Everything about our designs is calculated. Starship and Starlink have flown.

| Benchmark | Ours | SpaceX | Who leads on paper | Main weakness |
|---|---|---|---|---|
| Payload to low orbit, both stages reused | BSS-H: 210 t | Starship V3: over 100 t (goal) | BSS-H | Rests on dry-mass guesses |
| Payload per tonne at liftoff | 4.1 % | about 1.9 % | BSS-H | Same |
| Payload share, 6 km/s deep-space burn | BSS-N: 37 % | methane ship: 15 % | BSS-N | No nuclear thermal engine has flown |
| Low-orbit satellite downlink | BSS-L: not sized | Starlink V3: 1 Tbit/s | SpaceX | |

BSS-V is left out because its engine has no supporting evidence yet.

## History

| Date | Milestone | Result |
|---|---|---|
| 23 Dec 2026 | Ascent simulation, `model/ascent.py` | BSS-H rises from 129 t to 210 t |

**Why the launcher figure rose.** The first estimate charged BSS-H the same total climb losses as Delta IV Medium. That rocket has a very weak upper stage, so it loses far more to gravity than BSS-H would. The simulation flies each rocket with its own thrust. It overshoots both check rockets by about 10 %, so BSS-H pays a 368 m/s penalty, which is the larger of the two errors.
