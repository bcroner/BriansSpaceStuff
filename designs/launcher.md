# BSS-H: reusable hydrogen/oxygen launcher

| | Booster | Ship |
|---|---|---|
| Propellant (6 parts oxygen to 1 hydrogen by mass) | 3,500 t | 800 t |
| Dry mass (assumed) | 420 t | 160 t |
| Specific impulse | 431 s, ascent average | 458 s |
| Diameter | 14 m | 14 m |
| Tank length | 65 m | 15 m |
| Recovery | Lands on a platform at sea | Returns from orbit, lands on engines |

Liftoff mass is 5,009 t and thrust is 66.3 MN from 37 engines of 1.79 MN each. Payload to a 200 km orbit is **210 t** with both stages reused, or 284 t with neither. These come from the ascent simulation in [RESULTS_ascent.md](../RESULTS_ascent.md), which is checked against Falcon 9 and Delta IV Medium. The simple first estimate was 129 t. The [benchmarks page](../BENCHMARKS.md) explains the difference.

## Where it could beat Starship V3

- **Payload:** 4.1 % of liftoff mass, against about 1.9 % (100 t of about 5,300 t).
- **Exhaust:** mostly water vapor, with no carbon dioxide. Hydrogen made from natural gas still emits carbon elsewhere.
- **Specific impulse:** 438 s in vacuum for the booster engine, against 350 s for the sea-level Raptor 3.

## Design choices that made the difference

1. **The booster lands at sea.** In the simple estimate, flying back to the pad costs 30 t. The cost is a slower turnaround.
2. **The booster is large and the ship small.** Every tonne saved on the ship is a tonne of payload.
3. **The body is 14 m wide.** Hydrogen fills about 73 % of the tank volume. At 14 m the rocket stands about 121 m tall, near Starship's 124 m.

## What could sink it

- **Ship dry mass is the biggest risk.** Each extra tonne costs about 1.2 t of payload. If the ship grows from 160 t to about 250 t, BSS-H falls level with Starship. If the booster also grows from 420 t to 580 t, that happens at about 210 t.
- **The engine does not exist.** It needs 27 MPa chamber pressure, above the RS-25's 20.6 MPa, at a price that suits 37 per rocket.
- **Hydrogen is hard to handle.** It is stored at 20 K, leaks easily and makes some metals brittle.
- **The model was too kind to hydrogen.** It overestimated Delta IV Medium by 40 %, so the simulation now charges BSS-H a penalty that makes it match that rocket.

## Next work

1. Re-entry and landing simulation. The ascent is done.
2. Mass estimate for the ship, part by part.
3. Heat shield choice and booster entry heating.
