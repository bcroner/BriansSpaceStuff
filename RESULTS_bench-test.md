# Results from model/bench_test.py

## Wave speed sets the best possible push

- free wavelength at 20 kHz: 15 km

| job | craft speed km/s | wave speed km/s at 70 % | best push N per kW | frequency with a 1.6 m wave |
|---|---|---|---|---|
| aircraft cruise | 0.23 | 0.33 | 3.043 | 0.2 kHz |
| ship starting out | 0.23 | 0.33 | 3.004 | 0.2 kHz |
| ship at 5 km/s | 5.00 | 7.14 | 0.140 | 4.5 kHz |
| ship at Mars-trip top speed | 22.10 | 31.57 | 0.032 | 19.7 kHz |

## Test engine

- 12 flat spiral plates, 33 mm apart, 120 mm across with a 40 mm hole; wave 200 mm long moving at 4 km/s
- best possible push 0.25 N per kW
- each plate: 20 turns, 25 A, 0.15 kg copper, 26 W lost, 104 V across it
- all plates: 316 W lost, peak field in one 12 mT
- 20 kHz fades by 63 % in 0.49 mm of copper, so an uncut copper disc would block the wave
- of 1 kW from the battery, 584 W is left for pushing after 10 % inverter loss and coil heat, so the most it can push is 146 mN
- a real push of 0.1 N must take at least 400 W on top of coil and inverter heat
- 20 kHz fades by 63 % in 0.60 mm of aluminium; a 3 mm can cuts it about 147 times
- worst-case field 0.4 m away, one coil, bare: 8 microtesla; through the can 0.1

## How much dark matter the push needs

Thrown from rest to wave speed, thrust = density x area x wave speed squared at most.

| case | thrust N | plate area m2 | wave speed km/s | least density kg per m3 |
|---|---|---|---|---|
| stage 1 pass mark | 0.0049 | 0.0113 | 4.00 | 2.7e-08 |
| stage 1 at BSS-V level | 0.1 | 0.0113 | 4.00 | 5.5e-07 |
| aircraft cruise, 2 m plates | 21800 | 3.1416 | 0.33 | 6.4e-02 |
| ship starting out, 5 m plates | 15000 | 19.6350 | 0.33 | 6.9e-03 |
| ship at top speed, 5 m plates | 158 | 19.6350 | 31.57 | 8.1e-09 |
| astronomers' estimate near Earth | | | | 7.1e-22 |

## Stage 1: 1 kW on a scale

| push, N per kW | force, mN | scale reads, g |
|---|---|---|
| 0.1 | 100 | 10.2 |
| 0.05 | 50 | 5.1 |
| 0.01 | 10 | 1.0 |
| 0.005 | 5 | 0.5 |

- pass mark 0.5 g = 0.0049 N per kW
- a 10 s run warms a 15 kg engine by 1.2 K
- push of the bare wave on metal nearby, 0.1 m2 at 0.4 m: up to 0.00 mN; through the can 0.000000 mN

## Stage 2: 10 kW in vacuum

- 40 kg each end, wire 1.8 mm x 1 m: stress 308 MPa, period 98 s
- 1 micronewton moves the beam end 3.1 micrometres if held; 10 s of it gives a peak swing of 2.0 micrometres
- battery 10.5 kW, 26 A at 400 V; a 10 s run warms it by 3.8 K
- light of this power could push 33 micronewtons

False thrusts, in micronewtons:

| source | uncontrolled | controlled | how |
|---|---|---|---|
| Wave pushing on the chamber's metal | 128.68 | 0.006 | aluminium can |
| Earth's magnetic field on battery wiring | 26.32 | 0.005 | twisted pairs, magnetic shield |
| Leftover gas pushed by warm walls | 25.42 | 0.127 | pump to 0.0001 Pa |
| Parts shifting as they warm | 0.78 | 0.039 | careful levelling |
| Uneven heat glow | 0.03 | 0.017 | even black coating |

- sum if all push the same way 0.20; design noise 1 micronewton a run, 80 runs, gives 0.11
- smallest push it can claim: 0.8 micronewtons = 7.5e-08 N per kW
