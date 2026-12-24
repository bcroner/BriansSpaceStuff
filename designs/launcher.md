# BSS-H: reusable hydrogen/oxygen launcher

| | Booster | Ship |
|---|---|---|
| Propellant (6 parts oxygen to 1 hydrogen by mass) | 3,300 t | 1,000 t |
| Dry mass (estimated part by part) | 423 t | 181 t |
| Specific impulse in vacuum | 434 s | 458 s |
| Engines | 37 of 1.79 MN | 5 of 2 MN, plus 3 for landing |
| Diameter | 14 m | 14 m |
| Tank length | 62 m | 19 m |
| Recovery | Glides tilted, lands on a platform at sea on 5 engines | Falls belly-first, lands on 3 engines |

Liftoff mass is 5,095 t and thrust is 66.3 MN. Payload to a 200 km orbit:

| Case | Ship dry | Booster dry | Payload, both reused |
|---|---|---|---|
| Everything comes out light | 152 t | 341 t | 258 t |
| **Best estimate** | **181 t** | **423 t** | **191 t** |
| Ship heavy | 226 t | 423 t | 140 t |
| Everything comes out heavy | 226 t | 542 t | 93 t |

With neither stage reused, the best estimate is 259 t.

These come from one simulated flight, from liftoff to booster landing ([RESULTS_launcher.md](../RESULTS_launcher.md)). The ascent is checked against Falcon 9 and Delta IV Medium ([RESULTS_ascent.md](../RESULTS_ascent.md)), and the masses are in [RESULTS_ship-mass.md](../RESULTS_ship-mass.md). `RESULTS.md` still shows the simple first estimate of 129 t. The [benchmarks page](../BENCHMARKS.md) lists what changed.

## Coming home

**Booster.** The stages part at 87 km and 2.61 km/s. Nine engines slow the booster by about 860 m/s before thick air. It then tilts about 15 degrees and glides, which spreads the braking over a longer path. The air peaks at 120 kPa and 5.7 g, and five engines land it. This takes 173 t of propellant.

The earlier design could not do this. It parted at 3.18 km/s and kept too little propellant, so the air pressure would have reached 200 to 470 kPa. Moving 200 t of propellant to the ship fixed it.

**Ship.** It enters belly-first and peaks at about 1,400 °C on the hottest line and 2.9 g, if it holds a lift of 0.3 times its drag. That needs about 67 mm of light silica tile. The landing needs about 240 m/s, and 400 is held.

## Strength and steering

| Check | Result | Limit |
|---|---|---|
| Booster tanks | 108 t | 113 t allowed in the mass estimate |
| Thrust frame, mounts and pipes | 71 t | 81 t allowed |
| Engine tilt to hold straight in a 75 m/s side gust | 1.6 degrees, using 19 of 37 engines | Large engines usually swivel 6 to 10 degrees |

**The oxygen tank stays on top.** Putting it at the bottom would save about 40 t of tank, but the engines would then have to tilt 4.0 degrees in the same gust, which uses up most of the reserve.

These are hand calculations. Propellant sloshing, vibration and a failed engine are not covered ([RESULTS_structure.md](../RESULTS_structure.md), [RESULTS_booster-frame.md](../RESULTS_booster-frame.md)).

## Booster engine

The first design asked for 27 MPa in the chamber. A power balance shows that does not work: the pumps would need more power than the turbines can give, and the limit is about 26 MPa. The engine now runs at **22 MPa**, which costs only 2 t of payload.

It is a full-flow engine. Nearly all the hydrogen drives one turbine and nearly all the oxygen drives the other, then both burn in the chamber. The hydrogen pump needs about 43 MW and the oxygen pump about 19 MW ([RESULTS_engine-cycle.md](../RESULTS_engine-cycle.md)). Nobody has flown a full-flow hydrogen engine.

## Losing an engine

| Lost from the start of the burn | Can still carry, with both landings |
|---|---|
| None | 191 t |
| 1 booster engine | 184 t |
| 3 booster engines | 170 t |
| 1 ship engine | 168 t |
| 1 of each | 162 t |

With a full 191 t load, any of these still reaches orbit by using up the landing propellant, which loses the booster and ship. **Loads of 160 t or less keep both landings** in every case here. Crewed flights should use that limit ([RESULTS_engine-out.md](../RESULTS_engine-out.md)).

## Where it could beat Starship V3

- **Payload:** 3.7 % of liftoff mass, against about 1.9 % (100 t of about 5,300 t).
- **Exhaust:** mostly water vapor, with no carbon dioxide. Hydrogen made from natural gas still emits carbon elsewhere.
- **Specific impulse:** 434 s in vacuum for the booster engine, against 350 s for the sea-level Raptor 3.

## Design choices that made the difference

1. **The booster lands at sea.** Flying it back to the pad would take much more propellant. The cost is a slower turnaround.
2. **The split is a compromise.** A bigger booster lifts more, but it parts faster and is harder to bring home. At 3,300 and 1,000 t the booster survives and little payload is lost.
3. **The body is 14 m wide.** Hydrogen fills about 73 % of the tank volume. At 14 m the rocket stands about 121 m tall, near Starship's 124 m.

## What could sink it

- **Dry mass is the biggest risk.** Each extra tonne on the ship costs about 1.2 t of payload. The heavy cases above leave little margin, and new rockets usually gain weight as they are built.
- **The engine does not exist.** It needs 22 MPa chamber pressure, a little above the RS-25's 20.6 MPa, at a price that suits 37 per rocket.
- **Hydrogen is hard to handle.** It is stored at 20 K, leaks easily and makes some metals brittle.
- **The model was too kind to hydrogen.** It overestimated Delta IV Medium by 40 %, so the simulation now charges BSS-H a penalty that makes it match that rocket.

## Next work

1. Propellant sloshing.
2. Heating on the booster's tail and grid fins.
3. Fuelling: 471 t of liquid hydrogen on the booster alone, and how long that takes.
