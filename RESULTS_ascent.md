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
| BSS-H, both stages reused | 195.4 | - | 5095 | 1.33 | 27 | 205 s, 96 km, 3.18 km/s | 8.9 min |
| BSS-H, expended | 272.1 | - | 5172 | 1.31 | 26 | 215 s, 101 km, 3.37 km/s | 9.3 min |

## With the mass estimates from model/ship_mass.py

| case | ship dry t | booster dry t | payload t, both reused |
|---|---|---|---|
| everything light | 143 | 348 | 254 |
| best estimate | 169 | 431 | 195 |
| ship heavy | 209 | 431 | 147 |
| everything heavy | 209 | 554 | 111 |
