# Results from model/bss_v.py

**These numbers assume the engine works at 3 N per kW. No test has shown that.**

## Spacecraft BSS-V

- reactor and radiators: 50 t
- engine: 5 t
- structure tanks shield: 15 t
- payload: 40 t
- total 110 t, 5 MW electric
- starting thrust 15 kN, acceleration 0.14 m/s2; above 233 m/s the reactor's power is the limit
- thrust at 10 km/s: 350 N

| Trip (straight line, gravity ignored) | distance, million km | days | top speed km/s |
|---|---|---|---|
| Moon | 0.384 | 2.5 | 2.6 |
| Mars, close approach | 60 | 73.4 | 14.2 |
| Mars, average | 225 | 177.1 | 22.1 |
| Jupiter, average | 780 | 405.6 | 33.4 |

Average Mars trip if the assumed grip is wrong:

| grip, N per kW | days |
|---|---|
| 0.001 | 1629 |
| 0.01 | 515 |
| 0.1 | 193 |
| 1 | 177 |
| 3 | 177 |
| 10 | 177 |

- light alone gives 3.3 micronewtons per kW, so 3 N per kW is 899377 times stronger

## Gas-free pushes that are already understood

- magnetic bubble of 100 km2 throwing the solar stream with all 5 MW: at most 1.7 N, or 1.3 m/s a day for 110 t
- magnetic bubble of 1000 km2 throwing the solar stream with all 5 MW: at most 4.6 N, or 3.6 m/s a day for 110 t
- same 100 km2 bubble with no power, on a 500 kg probe: at most 0.13 N, 23 m/s a day, always away from the Sun
- 5 MW of light: 17 millinewtons

## Aircraft BSS-VA

- 40 t, cruising at 230 m/s and 45,000 ft: drag 21.8 kN, 7.3 MW electric
- takeoff thrust 60 kN, 20 MW electric, runway roll 2344 m
- jet fuel in cruise 1351 kg/h; the same aircraft with 80 % efficient electric fans 1183 kg/h
- grip needed to hold cruise at this efficiency: 3.0 N per kW

## Why the aircraft does not fly on to orbit

- energy to reach a 300 km orbit: 33 MJ per kg of craft, 47 MJ electric at 70 %
- jet fuel plus the oxygen to burn it gives 4.4 MJ electric per kg, so fuel alone cannot do it
