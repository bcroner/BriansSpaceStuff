# Results from model/launcher.py

Booster 3,300 t and ship 1,000 t of propellant. The booster tilts to glide and must stay under 120 kPa.

| case | ship dry t | booster dry t | payload t, both reused | kept for booster landing t |
|---|---|---|---|---|
| everything light | 159 | 341 | 251 | 106 |
| best estimate | 187 | 423 | 184 | 174 |
| ship heavy | 233 | 423 | 131 | 177 |
| everything heavy | 233 | 542 | 84 | 295 |

Best estimate in detail:

- liftoff 5094 t, payload 3.6 %; 253 t if nothing is reused
- stages part at 87 km and 2.62 km/s after 188 s; orbit after 10.2 min
- booster slows by 861 m/s, then peaks at 120 kPa, 5.7 g and 70 kW/m2
- it falls at 198 m/s until 1.4 km up, then lands on five engines
