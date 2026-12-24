# BSS-N: nuclear deep-space ship

A crew ship assembled and fuelled in orbit. It never lands on Earth.

## Main engine: nuclear thermal

A reactor heats hydrogen, and the hydrogen leaves through a nozzle.

| | |
|---|---|
| Engines | 3 of 110 kN each, on swivels for steering |
| Specific impulse | 900 s |
| Total heat into the jet | about 1,460 MW |
| Departure mass | 400 t |
| Hydrogen for 4.5 km/s | 160 t |
| Burn time | 71 min |
| Everything that is not hydrogen, tanks, engines or truss | 168 t, including the cabin, magnet and supplies |
| Uranium actually split in that burn | about 76 g |

Payload share of departure mass:

| Speed change | Methane/oxygen | Hydrogen/oxygen | BSS-N |
|---|---|---|---|
| 4.5 km/s | 25 % | 30 % | 48 % |
| 6.0 km/s | 15 % | 18 % | 37 % |
| 9.0 km/s | 3 % | 4 % | 19 % |

The assumed tank and engine masses are 5 %, 10 % and 20 % of propellant for tanks, and 1 %, 1 % and 4 % of departure mass for engines.

These use simple tank and engine fractions. The part-by-part estimate below is heavier: 42 % at 4.5 km/s and about 31 % at 6 km/s.

## What fits in 400 t

| Part | Mass |
|---|---|
| Hydrogen for 4.5 km/s | 165 t |
| Tanks, reactors, shield and truss | 56 t |
| Radiation magnet, stops protons to 250 MeV | 38 t |
| Cabin with debris shield, 750 m3 | 36 t |
| Water shelter, life support, food for 6 people and 900 days | 49 t |
| Power, docking, computers | 11 t |
| Growth allowance, 20 % | 38 t |
| **Left for landers and cargo** | **7 t** |

**A 400 t ship like this can only leave.** 4.5 km/s is one departure burn. The Mars version below fixes that with separate, droppable hydrogen modules.

The numbers come from `model/nuclear_ship.py`, with output in [RESULTS_nuclear-ship.md](../RESULTS_nuclear-ship.md).

## Mars and back

![BSS-N Mars ship and its landers](../drawings/mars-ship.png)

The crew ship has three reactors and a cabin. Hydrogen comes in standard modules that are dropped when empty. Six people go, and they land on Earth in a capsule.

| | |
|---|---|
| Crew ship without hydrogen | 153 t, or 199 t with the 38 t radiation magnet and its allowance |
| Hydrogen module | 145 t of hydrogen in a 29 t tank, 12.5 m wide and 22 m long. Fits one BSS-H launch |

| Case | Mass in Earth orbit | BSS-H launches |
|---|---|---|
| Easiest window (June 2035), no magnet | 404 t | 4 |
| Hardest window (2041), no magnet | 480 t | 5 |
| Easiest window, with magnet | 517 t | 6 |
| Hardest window, with magnet | 614 t | 6 |

The trip takes 200 to 210 days each way, with 480 to 540 days at Mars. A methane ship doing the same trip without a magnet would need 791 to 1,140 t in Earth orbit, about twice as much.

The engines burn for up to 153 minutes in total, longer than any such reactor has run.

The numbers come from `model/mars_trip.py`, with output in [RESULTS_mars-trip.md](../RESULTS_mars-trip.md).

### Landers and the whole mission

The crew does not ride on BSS-H. They go up on a smaller rocket with a proven escape system, which adds one launch to the counts below.

Two landers go ahead one window early, each pushed by one reactor. The crew leaves Earth only after both report they are working.

| Lander | Lands | Whole lander |
|---|---|---|
| Ascent craft, with its oxygen brought from Earth | 47 t | 101 t |
| Surface base for 540 days | 35 t | 73 t |

Each uses a 12 m heat shield, then engines from about 11 km up. That is roughly 50 times the heaviest landing so far on Mars, a rover of about 1 t.

| Whole mission | BSS-H launches |
|---|---|
| Without the magnet | 8 to 10 |
| With the 38 t magnet | 10 or 11 |

Making oxygen from Mars air would cut the ascent craft's landed mass from 47 t to about 27 t. It is left out because the crew's ride home should not depend on it at first. The numbers come from `model/mars_lander.py`, with output in [RESULTS_mars-lander.md](../RESULTS_mars-lander.md).

### Keeping hydrogen cold

With foil alone, a module would lose about 100 kg a day, nearly 100 t over the trip. Coolers can stop the loss completely, using 16 kW and 2.9 t for each module. The ship has two modules to cool after leaving Earth, and its 50 kW supply covers that. A cooler this strong at hydrogen temperature has not flown ([RESULTS_cold-storage.md](../RESULTS_cold-storage.md)).

## Fuel: mostly uranium-238

U-238 splits only when hit by fast neutrons, and it absorbs too many of them to keep a chain reaction going alone. The fuel is therefore just under 20 % U-235, with the rest almost entirely U-238. That is the upper limit of the low-enriched class, which avoids weapons-grade material.

Safety rules for the concept:

- The reactor launches unused, so it is only mildly radioactive. It first starts in a high orbit.
- It must stay shut down if it falls into water or is crushed in a launch accident.
- A shadow shield and the hydrogen tank sit between the reactor and the crew.
- After use it is parked in a long-lived orbit, never returned to Earth.

## Dark matter test bay

This section uses the astronomers' meaning of dark matter. The BDECAD meaning, any body smaller than a hydrogen atom, is used in [BSS-V](dark-matter-vectoring-engine.md).

Astronomers infer dark matter from gravity, but nobody has detected a particle of it or found a way to push on it.

The model gives the ceiling, using the usual local density estimate of 0.4 GeV/cm3 and 230 km/s. Catching every particle over one square kilometre would give 38 micronewtons, less than the weight of a grain of rice. Real capture is far lower, since dark matter passes through ordinary matter.

The nose therefore carries an experiment bay with a standard power and data connector. If a dark matter effect is ever found, it can be tested there without redesigning the ship.

## Crew protection

| Threat | Protection |
|---|---|
| Debris under about 1.5 cm | Layered shield: outer sheet, fabric layers, 5 mm inner wall, 20 cm gap. The estimate is 19 mm aluminium at 7 km/s and 15 mm at 14 km/s, head-on |
| Larger tracked debris | Steer around it |
| Solar storms | Magnet plus a shelter ringed with the ship's water |
| Cosmic rays | Partly reduced by the magnet. Shorter trips help most |

**Why the magnet cannot stop debris.** A 1 g aluminium fragment at 10 km/s carries 50 kJ. Crossing the edge of a 10 T field costs it at most 28 J. Nonmetal fragments feel almost nothing.

**What the magnet can do.** Radiation particles are charged. Bending a 100 MeV solar proton takes 1.5 T·m of field, and a 1 GeV cosmic ray takes 5.7 T·m. The coil must keep the field low inside the cabin. A magnet strong enough for 250 MeV protons weighs about 38 t, and one for 1 GeV cosmic rays about 108 t. The first covers most solar storms. The second is too heavy for this ship.

## What could sink it

- No nuclear thermal engine has flown. The US ground-tested them until 1973.
- A 71 min burn is longer than the roughly one-hour full-power runs of that era, so fuel life is a central problem.
- Hydrogen boils off over months and needs active cooling.
- Launching a reactor needs government approval.
