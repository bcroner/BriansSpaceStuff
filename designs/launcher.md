# BSS-H: reusable hydrogen/oxygen launcher

| | Booster | Ship |
|---|---|---|
| Propellant (6 parts oxygen to 1 hydrogen by mass) | 3,300 t | 1,000 t |
| Dry mass (estimated part by part) | 423 t | 187 t |
| Specific impulse in vacuum | 434 s | 458 s |
| Engines | 37 of 1.79 MN | 5 of 2 MN, plus 5 for landing |
| Diameter | 14 m | 14 m |
| Tank length | 62 m | 19 m |
| Recovery | Glides tilted, lands on a platform at sea on 5 engines | Falls belly-first, lands on 5 engines |

Liftoff mass is 5,094 t and thrust is 66.3 MN. Payload to a 200 km orbit:

| Case | Ship dry | Booster dry | Payload, both reused |
|---|---|---|---|
| Everything comes out light | 159 t | 341 t | 251 t |
| **Best estimate** | **187 t** | **423 t** | **184 t** |
| Ship heavy | 233 t | 423 t | 131 t |
| Everything comes out heavy | 233 t | 542 t | 84 t |

With neither stage reused, the best estimate is 253 t.

These come from one simulated flight, from liftoff to booster landing ([RESULTS_launcher.md](../RESULTS_launcher.md)). The ascent is checked against Falcon 9 and Delta IV Medium ([RESULTS_ascent.md](../RESULTS_ascent.md)), and the masses are in [RESULTS_ship-mass.md](../RESULTS_ship-mass.md). `RESULTS.md` still shows the simple first estimate of 129 t. The [benchmarks page](../BENCHMARKS.md) lists what changed.

## Coming home

**Booster.** The stages part at 87 km and 2.62 km/s. Nine engines slow the booster by about 860 m/s before thick air. It then tilts about 15 degrees and glides, which spreads the braking over a longer path. The air peaks at 120 kPa and 5.7 g, and five engines land it. This takes 174 t of propellant.

The earlier design could not do this. It parted at 3.18 km/s and kept too little propellant, so the air pressure would have reached 200 to 470 kPa. Moving 200 t of propellant to the ship fixed it.

**Ship.** It enters belly-first and peaks at about 1,400 °C on the hottest line and 2.9 g, if it holds a lift of 0.3 times its drag. That needs about 67 mm of light silica tile, or 72 mm for a full load. The landing needs about 240 m/s, and 400 is held.

**Coming home loaded.** The ship can launch with, and land with, up to about 165 t, if enough propellant is set aside before launch: 34 t for 150 t of cargo. The first design had three landing engines and could manage only about 50 t. Five engines fixed that for 7 t of payload. **Loads that must come back stay at 150 t or less**, which also covers the engine failures below. A full 184 t load must be released in orbit ([RESULTS_loaded-return.md](../RESULTS_loaded-return.md)).

## Strength and steering

| Check | Result | Limit |
|---|---|---|
| Booster tanks | 112 t | 113 t allowed in the mass estimate |
| Thrust frame, mounts and pipes | 71 t | 81 t allowed |
| Engine tilt to hold straight in a 75 m/s side gust | 1.6 degrees, using 19 of 37 engines | Large engines usually swivel 6 to 10 degrees |

**The oxygen tank stays on top.** Putting it at the bottom would save about 40 t of tank, but the engines would then have to tilt 4.0 degrees in the same gust, which uses up most of the reserve.

**Sloshing.** Up to 530 t of oxygen can swing sideways about once every three seconds. Ring baffles calm it, and with the oxygen on top they are not optional: without them the swaying barely dies away once steering is added. The layout is now:

| Tank | Rings, 0.4 m wide | Mass |
|---|---|---|
| Oxygen | 20, one every 0.85 m | 8.1 t |
| Hydrogen | 11, in the lowest 12 m and from 20 to 30 m up | 4.5 t |

That is 12.6 t, down from 14, and it more than doubles the damping, from 1.4 % to 3.1 %. The gain comes from moving rings to where they matter: only 33 t of hydrogen swings. Damping falls for small swings, to 1.7 % at 0.1 m ([RESULTS_baffles.md](../RESULTS_baffles.md), [RESULTS_sloshing.md](../RESULTS_sloshing.md)).

**Bending.** The whole rocket bends about once a second: 0.94 Hz at liftoff and 1.28 Hz before staging. That is 8 times faster than the steering beat and 2.8 times faster than the sloshing, a little under the usual rules of thumb of ten and three. The steering computer will need a filter so that it does not feed the bending.

**The hydrogen tank wall was too weak. Now fixed.** The first tank check used the thrust at liftoff, but thrust grows as the air thins. The wall fell 3 % short at peak air pressure in calm air, and 19 % short in a 75 m/s side gust. **The hydrogen tank now holds 4.0 bar of gas instead of 2.5**, which holds the wall in shape with 5 % to spare. The tanks go from 109 to 112 t of the 113 t allowed. About 2.5 t more gas stays in the tank, which costs roughly 1 t of payload that the 184 t figure does not yet include. Thickening the wall instead would have added 38 t ([RESULTS_bending.md](../RESULTS_bending.md)).

**Lengthwise shaking.** The oxygen pipes surge at 8.1 Hz, and the rocket's own lengthwise beat rises from 6.8 to 10.1 Hz as it empties. They would match partway up, which can grow until it destroys a rocket. The fix is an old one: a 150 litre gas cushion at the foot of each of the four oxygen pipes. **It is now part of the design.**

**Noise.** About 160 dB at the payload bay at liftoff, or about 150 dB with a water deluge and 135 dB inside. Satellites are commonly tested to around 140 dB ([RESULTS_vibration.md](../RESULTS_vibration.md)).

These are hand calculations and simple models ([RESULTS_structure.md](../RESULTS_structure.md), [RESULTS_booster-frame.md](../RESULTS_booster-frame.md)).

## Heat on the way down

| Booster part | Material | Hottest | Limit |
|---|---|---|---|
| Tail shield | Stainless steel | 230 °C | 830 °C |
| Engine nozzle rims | Nickel alloy | 510 °C | 980 °C |
| Grid fin edges | Stainless steel | 650 °C | 830 °C |
| Tank sides | Bare aluminium | 100 °C | 150 °C |

Titanium fins would reach about 850 °C, past their limit, so the fins are steel or nickel alloy. No tiles are needed on the booster. The fin edges take the most heat, and the estimate there is rough ([RESULTS_booster-heating.md](../RESULTS_booster-heating.md)).

## Launch pad

| | |
|---|---|
| Propellant on board | 614 t of hydrogen (8,700 m3) and 3,686 t of oxygen (3,200 m3) |
| Time to fill | About 5 hours at the rate NASA's Moon rocket pad uses, 3 hours at twice that |
| Hydrogen storage | Two to three spheres of NASA's largest size |
| Hydrogen for each launch, with losses | about 700 t |
| Electricity to make it from water | 45 GWh, which also gives more oxygen than needed |

One launch a week needs about 265 MW running all the time, roughly a quarter of a large nuclear power reactor. This is the real price of using hydrogen ([RESULTS_launch-pad.md](../RESULTS_launch-pad.md)).

## Booster engine

The first design asked for 27 MPa in the chamber. A power balance shows that does not work: the pumps would need more power than the turbines can give, and the limit is about 26 MPa. The engine now runs at **22 MPa**, which costs only 2 t of payload.

It is a full-flow engine. Nearly all the hydrogen drives one turbine and nearly all the oxygen drives the other, then both burn in the chamber. The hydrogen pump needs about 43 MW and the oxygen pump about 19 MW ([RESULTS_engine-cycle.md](../RESULTS_engine-cycle.md)). Nobody has flown a full-flow hydrogen engine.

## Losing an engine

| Lost from the start of the burn | Can still carry, with both landings |
|---|---|
| None | 184 t |
| 1 booster engine | 178 t |
| 3 booster engines | 163 t |
| 1 ship engine | 161 t |
| 1 of each | 155 t |

With a full 184 t load, any of these still reaches orbit by using up the landing propellant, which loses the booster and ship. **Loads of 150 t or less keep both landings** in every case here ([RESULTS_engine-out.md](../RESULTS_engine-out.md)).

## Cost

**BSS-H carries more than Starship but costs more for each kilogram.**

| Flights by each rocket | BSS-H | Methane booster, hydrogen ship | Starship V3 |
|---|---|---|---|
| 10 | $266 a kg | $242 | $173 |
| 50 | $142 a kg | $132 | $101 |
| 100 | $127 a kg | $118 | $92 |

**Two ideas for cutting cost were flown in simulation, and both failed.**

| Version | Payload | Cost, 50 flights |
|---|---|---|
| Sea landing, aluminium-lithium (the design) | 184 t | $142 a kg |
| Booster caught at the pad | 151 t | $155 |
| Steel tanks | 157 t | $146 |
| Both | 115 t | $175 |

Each makes a launch cheaper but loses too much payload. The last three use the older, lighter landing system, so they are about 6 t too kind. The design stays as it is, and the savings must come from price:

| Step, at 100 flights | Running total |
|---|---|
| As designed | $127 a kg |
| Own hydrogen plant, $5 a kg | $112 |
| Engines at $1.2 million | $106 |
| Structure at $300 a kg | $98 |
| Launch and sea recovery for $4 million | $77 |

Starship is at $92 on the same formula, so BSS-H needs every step to win. With all the guesses varied, it came out cheaper in 12 % of cases: possible but unlikely.

**The methane booster version** carries 136 t and uses under a quarter of the hydrogen. It is kept as an option, not the design.

**What the numbers rest on.** Hydrogen at $8.78 a kg is NASA's [November 2025 contract](https://www.globalhydrogenreview.com/hydrogen/25112025/nasa-awards-liquid-hydrogen-supply-contracts/), $147.2 million for 16,760 t. Starship's $90 million build cost is [an outside model](https://www.thepricer.org/how-much-does-spacex-starship-cost/), since SpaceX does not publish one. The BSS-H build cost of $284 million is our guess, and could easily be off by half. Development cost is left out for all three ([RESULTS_cost.md](../RESULTS_cost.md), [RESULTS_cost-down.md](../RESULTS_cost-down.md), [RESULTS_catch.md](../RESULTS_catch.md)).

## What it is best at: one launch, no refuelling

A hydrogen/oxygen stage rides in the bay and does the rest. Starship is given the same kind of stage inside its own 100 t.

| One launch sends | BSS-H | BSS-H, heavy case | Starship V3 |
|---|---|---|---|
| Toward the Moon | 79 t | 35 t | 42 t |
| Landed on the Moon, with the lander designed below | 29 t | 11 t | 14 t |
| Geostationary orbit | 59 t | 26 t | 31 t |
| Toward Mars | 69 t | 31 t | 37 t |

SpaceX plans to refuel Starship in orbit, which would let it send far more than this, using several tanker flights. That has not been done yet. If every BSS-H part comes out heavy, this lead disappears ([RESULTS_beyond-orbit.md](../RESULTS_beyond-orbit.md)).

### Moon cargo lander, BSS-M1

| | |
|---|---|
| Arrives at the Moon | 79 t |
| Propellant | 40 t of hydrogen and oxygen |
| Lander without propellant | 10 t, with 20 % growth allowance |
| Engines | Four of 89 kN. Two shut down for the last part of the landing |
| Cargo on the ground | **29 t** |

An earlier estimate of 35 t left out the weight of legs, frame and electronics. Four people could not go and come back on one of these: that needs about 31 t on the ground ([RESULTS_moon-lander.md](../RESULTS_moon-lander.md)).

## Crew: do not launch people on BSS-H yet

An escape capsule on the nose can outrun the fireball, but **not a blast that comes without warning.** The motors need time to pull it clear.

| Escape motors | Warning needed on the pad | At peak air pressure | Just before staging |
|---|---|---|---|
| 9 g | 2.6 s | 2.4 s | 1.5 s |
| 12 g | 2.2 s | 2.0 s | 1.3 s |
| 15 g | 2.0 s | 1.8 s | 1.1 s |

With no warning, the blast reaches the capsule at far more than it could take. Some failures build up slowly enough to be detected, such as a leak or an engine going wrong. A sudden tank burst may not be. Flying pieces add to the risk: about a 6 % chance of a hit at 500 m.

The blast is estimated with the [US launch-site safety rule](https://www.govinfo.gov/content/pkg/CFR-2010-title14-vol4/pdf/CFR-2010-title14-vol4-part420-appE.pdf) for hydrogen and oxygen, which counts a full BSS-H as 602 t of TNT. Real explosions are usually weaker. The capsule is assumed to take 50 kPa, which has not been designed ([RESULTS_crew-blast.md](../RESULTS_crew-blast.md), [RESULTS_crew-escape.md](../RESULTS_crew-escape.md)).

**How often would there be time?** NASA's review of more than 30 accidents found that [about 18 % gave under half a second](https://ntrs.nasa.gov/api/citations/20150002597/downloads/20150002597.pdf), and one took nearly a minute. A curve drawn through those two facts gives:

| Moment | Explosions too fast for a 12 g capsule |
|---|---|
| On the pad | 54 % (48 to 65 %) |
| At peak air pressure | 52 % (46 to 62 %) |
| Just before staging | 42 % (38 to 50 %) |

Stronger motors barely help: 15 g cuts these by 2 to 4 points. In another NASA review, [24 of 52 failed US launches](https://ntrs.nasa.gov/api/citations/20170009844/downloads/20170009844.pdf) were destroyed on the way up. Put together, about one BSS-H failure in four would kill the crew. The curve is our own guess between two points, and NASA calls its own warning times partly subjective ([RESULTS_warning-time.md](../RESULTS_warning-time.md)).

**The rule for now:** BSS-H carries cargo only. Crews go up on a smaller rocket with a proven escape system and board in orbit. Our target is to lose a crew in no more than 1 climb in 500. That allows 1 failed launch in 119, and showing it takes about **356 launches in a row without a failure**. A 16 t capsule with 12 g motors is the starting point.

## Where it could beat Starship V3

- **Payload:** 3.6 % of liftoff mass, against about 1.9 % (100 t of about 5,300 t).
- **Exhaust:** mostly water vapor, with no carbon dioxide. Hydrogen made from natural gas still emits carbon elsewhere.
- **Specific impulse:** 434 s in vacuum for the booster engine, against 350 s for the sea-level Raptor 3.

## Design choices that made the difference

1. **The booster lands at sea.** Flying it back to the pad would cut payload to about 151 t. The price is a slower turnaround.
2. **The split is a compromise.** A bigger booster lifts more, but it parts faster and is harder to bring home. At 3,300 and 1,000 t the booster survives and little payload is lost.
3. **The body is 14 m wide.** Hydrogen fills about 73 % of the tank volume. At 14 m the rocket stands about 121 m tall, near Starship's 124 m.

## What could sink it

- **Dry mass is the biggest risk.** Each extra tonne on the ship costs about 1.2 t of payload. The heavy cases above leave little margin, and new rockets usually gain weight as they are built.
- **The engine does not exist.** It needs 22 MPa chamber pressure, a little above the RS-25's 20.6 MPa, at a price that suits 37 per rocket.
- **Hydrogen is hard to handle.** It is stored at 20 K, leaks easily and makes some metals brittle.
- **The model was too kind to hydrogen.** It overestimated Delta IV Medium by 40 %, so the simulation now charges BSS-H a penalty that makes it match that rocket.

## Next work

1. Rerun the payload with the 4 bar hydrogen tank and the new baffles.
2. A steering filter that ignores the bending.
3. Splitting the propellant with stronger bulkheads, so a burst tank gives more warning.
