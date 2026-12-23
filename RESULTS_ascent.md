# Results from model/ascent.py

Most payload to a 200 km circular orbit.

## Check against flown rockets, no correction

| rocket | simulated t | published t | liftoff t | thrust/weight | peak air pressure kPa | staging | orbit |
|---|---|---|---|---|---|---|---|
| Falcon 9 expendable | 25.1 | 22.8 | 575 | 1.35 | 31 | 160 s, 74 km, 2.56 km/s | 8.9 min |
| Delta IV Medium | 10.3 | 9.4 | 263 | 1.22 | 23 | 239 s, 148 km, 3.92 km/s | 18.0 min |

The simulation is too kind by 279 m/s for Falcon 9 and 368 m/s for Delta IV Medium. BSS-H is charged 368 m/s, the larger.

## BSS-H with that correction

| rocket | simulated t | published t | liftoff t | thrust/weight | peak air pressure kPa | staging | orbit |
|---|---|---|---|---|---|---|---|
| BSS-H, both stages reused | 209.8 | - | 5090 | 1.33 | 27 | 206 s, 96 km, 3.20 km/s | 8.9 min |
| BSS-H, expended | 284.0 | - | 5164 | 1.31 | 26 | 215 s, 101 km, 3.38 km/s | 9.3 min |

## If the dry masses grow (payload in t, both stages reused)

| ship dry t | booster 420 t | booster 500 t | booster 580 t |
|---|---|---|---|
| 160 | 210 | 185 | 163 |
| 200 | 161 | 137 | 115 |
| 240 | 113 | 88 | 66 |
| 280 | 65 | 40 | 18 |
