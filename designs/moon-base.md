# A first Moon base in four landings

Each landing is one BSS-H launch with a [BSS-M1 lander](launcher.md#moon-cargo-lander-bss-m1), which puts down 29 t. The base houses four people near the Moon's south pole.

![Side view of the Moon base](../drawings/moon-base.png)

Drawn to one scale, but with the distances between things shortened. Only the lander's tanks are sized from the numbers; the rest are plausible shapes.

| Landing | Brings | Mass, with 15 % allowance |
|---|---|---|
| 1. Power and roads | 40 kW reactor, 20 kW of solar, digger, rovers, landing pad | 25.0 t |
| 2. Home | Cabin for four, air and water recycling, airlock, 180 days of supplies | 26.8 t |
| 3. Ice plant | Drill, oven, splitter, tanks, second reactor | 26.4 t |
| 4. Ride and reserve | Sealed rover, workshop, 360 more days of supplies | 27.0 t |

The first three land and are checked before anyone goes. Crews travel on other rockets, since BSS-H carries cargo only.

## What the ice plant gives

| | |
|---|---|
| Power used | 45 kW, three quarters of the time |
| Water dug and split | 25 t a year |
| Oxygen | 22 t a year. Four people breathe about 1.2 t |
| Hydrogen | 2.8 t a year |
| Fills one lander's tanks | every 25 months |

So the first plant easily covers breathing air, but it is far too small to fuel regular flights. That would take about ten times the power.

## Soil over the home

The home needs cover against radiation and small meteoroids. The digger piles about 2 m of soil over it, roughly 400 t. How well 2 m protects the crew has not been worked out here.

## What could sink it

- **Ice:** it has been detected near the poles, but nobody knows how much there is at a given spot or how hard it is to dig.
- **The lander's load:** if every BSS-H part comes out heavy, each landing brings 11 t, and this base needs about ten landings. The cabin would not fit in one piece.
- **Item masses** are estimates, not designs.
- **No Moon reactor has flown.**

The numbers come from `model/moon_base.py`, with output in [RESULTS_moon-base.md](../RESULTS_moon-base.md).
