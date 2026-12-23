# BSS-H: reusable hydrogen/oxygen launcher

| | Booster | Ship |
|---|---|---|
| Propellant (6 parts oxygen to 1 hydrogen by mass) | 3,500 t | 800 t |
| Dry mass (estimated part by part) | 431 t | 169 t |
| Specific impulse in vacuum | 438 s | 458 s |
| Engines | 37 of 1.79 MN | 5 of 2 MN, plus 3 for landing |
| Diameter | 14 m | 14 m |
| Tank length | 65 m | 15 m |
| Recovery | Lands on a platform at sea | Returns from orbit, lands on engines |

Liftoff mass is 5,095 t and thrust is 66.3 MN. Payload to a 200 km orbit:

| Case | Ship dry | Booster dry | Payload, both reused |
|---|---|---|---|
| Everything comes out light | 143 t | 348 t | 254 t |
| **Best estimate** | **169 t** | **431 t** | **195 t** |
| Ship heavy | 209 t | 431 t | 147 t |
| Everything comes out heavy | 209 t | 554 t | 111 t |

With neither stage reused, the best estimate is 272 t.

The payloads come from an ascent simulation checked against Falcon 9 and Delta IV Medium ([RESULTS_ascent.md](../RESULTS_ascent.md)). The masses are in [RESULTS_ship-mass.md](../RESULTS_ship-mass.md). `RESULTS.md` still shows the simpler first estimate of 129 t, and the [benchmarks page](../BENCHMARKS.md) explains the difference.

## Where it could beat Starship V3

- **Payload:** 3.8 % of liftoff mass, against about 1.9 % (100 t of about 5,300 t).
- **Exhaust:** mostly water vapor, with no carbon dioxide. Hydrogen made from natural gas still emits carbon elsewhere.
- **Specific impulse:** 438 s in vacuum for the booster engine, against 350 s for the sea-level Raptor 3.

## Design choices that made the difference

1. **The booster lands at sea.** In the simple estimate, flying back to the pad costs 30 t. The cost is a slower turnaround.
2. **The booster is large and the ship small.** Every tonne saved on the ship is a tonne of payload.
3. **The body is 14 m wide.** Hydrogen fills about 73 % of the tank volume. At 14 m the rocket stands about 121 m tall, near Starship's 124 m.

## What could sink it

- **Dry mass is the biggest risk.** Each extra tonne on the ship costs about 1.2 t of payload. The heavy cases above leave little margin, and new rockets usually gain weight as they are built.
- **The engine does not exist.** It needs 27 MPa chamber pressure, above the RS-25's 20.6 MPa, at a price that suits 37 per rocket.
- **Hydrogen is hard to handle.** It is stored at 20 K, leaks easily and makes some metals brittle.
- **The model was too kind to hydrogen.** It overestimated Delta IV Medium by 40 %, so the simulation now charges BSS-H a penalty that makes it match that rocket.

## Next work

1. Re-entry and landing simulation. The ascent is done.
2. Heat shield choice and booster entry heating. The booster leaves the ship at about 3.2 km/s, faster than Falcon 9 does.
3. Structural check of the tanks and thrust frame, the largest masses.
