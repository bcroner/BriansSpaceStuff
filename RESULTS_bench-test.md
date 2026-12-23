# Results from model/bench_test.py

## Test engine

- 2.45 GHz, free wavelength 122.4 mm
- 90 mm bore: lowest wave starts at 1.95 GHz, the next at 2.55 GHz, so only one wave shape travels
- wavelength in the tube 203 mm, ring spacing (one quarter) 50.6 mm

## Stage 1: 10 W on a lab scale

| push, N per kW | force, mN | scale reads, g |
|---|---|---|
| 3 | 30.00 | 3.059 |
| 1 | 10.00 | 1.020 |
| 0.1 | 1.00 | 0.102 |
| 0.05 | 0.50 | 0.051 |
| 0.01 | 0.10 | 0.010 |

- pass mark 0.05 g = 0.49 mN = 0.049 N per kW
- battery power at 30 % amplifier efficiency: 33 W; a 20 s run warms a 2 kg engine by 0.39 K

## Stage 2: 1 kW in vacuum

- arm 0.5 m each side, 30 kg each end, steel wire 1.6 mm x 1 m
- wire stiffness 0.051 N·m/rad, swing period 108 s, wire stress 293 MPa
- 1 micronewton turns the arm 9.8 microradians, moving its end 4.9 micrometres
- thermal noise over a 60 s run: 0.000010 micronewtons
- battery power 1818 W, 30 Wh per 60 s run, 38 A at 48 V, warms 30 kg by 4.5 K
- light alone, waves let out of an open end: 3.34 micronewtons

False thrusts, in micronewtons:

| source | uncontrolled | controlled | how |
|---|---|---|---|
| Earth's magnetic field on the wiring | 37.879 | 0.008 | twisted pairs, magnetic shield |
| Leftover gas pushed by warm walls | 8.475 | 0.042 | pump to 0.0001 Pa |
| Gas leaking from the can | 0.470 | 0.001 | leak check with helium |
| Uneven heat glow | 0.012 | 0.006 | even black coating |
| Parts shifting as they warm | 0.588 | 0.029 | level to 10 microradians, low-expansion mounts |
| Sum if all push the same way | | 0.09 | |

- design noise 0.3 micronewtons per run; 40 forward and 40 reversed runs give 0.034
- smallest push the test can claim: 0.25 micronewtons at 1 kW = 2.5e-07 N per kW
- that is 13 times smaller than light alone
