# Results from model/sizing.py

## 1. Booster engine (LOX/LH2)

- RS-25 check: vacuum Isp 452 s, sea-level Isp 373 s, exit pressure 22 kPa, sea-level thrust per exit area 477 kPa
- BSS-H booster engine: vacuum Isp 438 s, sea-level Isp 410 s, exit pressure 75 kPa, sea-level thrust per exit area 1481 kPa
- fitted nozzle efficiency 1.006

## 2. Launcher BSS-H

Method check against flown expendable rockets (public masses, same delta-v target):
- Falcon 9 expendable: model 22.6 t, published 22.8 t
- Delta IV Medium (LOX/LH2): model 13.2 t, published about 9.4 t. Too optimistic for hydrogen,
  so BSS-H is sized to the 10.22 km/s that makes the model match Delta IV

- payload to LEO: 129 t both stages reused, 197 t expended
- payload if the booster flies back to the pad instead of landing at sea: 99 t
- liftoff mass 5009 t, payload fraction 2.58 %
- propellant per kg payload (reused): 33.3 kg
- booster: 3500 t propellant, 420 t dry, ascent-average Isp 431 s
- ship: 800 t propellant, 160 t dry, Isp 458 s
- liftoff thrust 66.3 MN (T/W 1.35): 37 engines of 1.79 MN, nozzle exit 1.24 m, exits fill 29 % of a 14 m base
- bulk propellant density 361 kg/m3; tank lengths 65 m and 15 m at 14 m diameter

Payload (t, both stages reused) if the dry-mass guess is wrong:

| booster dry / propellant | ship 0.16 | ship 0.20 | ship 0.24 | ship 0.28 |
|---|---|---|---|---|
| 0.100 | 184 | 145 | 106 | 67 |
| 0.120 | 168 | 129 | 90 | 51 |
| 0.140 | 154 | 114 | 75 | 36 |
| 0.160 | 140 | 101 | 62 | 23 |

## 3. Deep-space ship BSS-N

Payload as % of departure mass, single burn stage:

| delta-v | methane/oxygen 380 s | hydrogen/oxygen 460 s | nuclear thermal 900 s |
|---|---|---|---|
| 3.6 km/s | 34 | 39 | 56 |
| 4.5 km/s | 25 | 30 | 48 |
| 6.0 km/s | 15 | 18 | 37 |
| 7.5 km/s | 8 | 10 | 27 |
| 9.0 km/s | 3 | 4 | 19 |

- three 110 kN engines: hydrogen flow 37.4 kg/s, jet power 1456 MW
- 400 t ship, 4.5 km/s: 160 t hydrogen, 71 min burn, payload 192 t
- heavy metal fissioned in that burn: 76 g

### Dark matter: the most thrust nature allows

- local density 0.4 GeV/cm3 = 7.1e-22 kg/m3, speed past us 230 km/s
- force if every particle were caught: 3.8e-11 N per m2, or 38 micronewtons per square km
- mass crossing 1 km2 in a year: 5.2 g

## 4. Protection

- 1 g aluminium fragment at 10 km/s carries 50 kJ
- energy a 10 T, 1 m field edge takes from it (upper bound): 28 J = 0.06 %
- magnetic rigidity, solar-storm proton, 100 MeV: 1.5 T·m
- magnetic rigidity, cosmic-ray proton, 1 GeV: 5.7 T·m
- stuffed Whipple check (ISS-like, 4.8 mm wall, 11 cm gap, 7 km/s): stops 13 mm aluminium
- BSS crew shield (5 mm wall, 20 cm gap): stops 19 mm at 7 km/s, 15 mm at 14 km/s, head-on

## 5. Satellites

| orbit | altitude km | period | min round trip ms | one satellite sees (10° elevation) |
|---|---|---|---|---|
| low | 550 | 1.59 h | 7 | 1.7 % of Earth |
| polar imaging | 600 | 1.61 h | 8 | 1.9 % of Earth |
| medium | 8062 | 4.80 h | 108 | 20.8 % of Earth |
| geostationary | 35786 | 23.93 h | 477 | 34.1 % of Earth |

- BSS-G: 553 kg propellant to climb from transfer orbit in about 69 days of thrust (1.7 N at 27 kW); 299 kg for 20 years on station
- the same climb with chemical thrusters: 2619 kg
- BSS-G link: 5 m antenna gain 58 dBi, beam 0.21° (about 131 km), 20 W per 500 MHz carrier, C/N 13.7 dB after 3 dB rain and 3 dB losses, 3.7 bit/s/Hz
- 300 beams x 500 MHz = 553 Gbit/s, 6 kW radio output, about 17 kW direct current at 35 % amplifier efficiency
- BSS-P: 1 m telescope at 600 km resolves 0.37 m on the ground at best (green light)
- BSS-L: 10 years at 550 km (15 m/s/yr) plus disposal 160 m/s: 28 kg argon
